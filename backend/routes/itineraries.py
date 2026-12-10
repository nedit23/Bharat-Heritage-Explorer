from flask import Blueprint, g, jsonify, request
from sqlalchemy.orm import joinedload

from models import City, HeritagePlace, Itinerary, ItineraryPlace
from serializers import serialize_itinerary
from services.geo_service import haversine_km
from services.itinerary_service import generate_personalized_itinerary

itineraries_bp = Blueprint("itineraries", __name__)


def _recompute_stops_metrics(db, city: City, stops_input: list[dict]) -> tuple[list[dict], float, int]:
    """Validate place IDs and calculate geographic step distances and total duration."""
    if not stops_input:
        return [], 0.0, 0

    place_ids = [int(s["place_id"]) for s in stops_input]
    places_map = {
        p.id: p
        for p in db.query(HeritagePlace).filter(HeritagePlace.id.in_(place_ids)).all()
    }

    normalized = []
    total_dist = 0.0
    total_mins = 0
    prev_place = None

    for idx, stop in enumerate(stops_input, start=1):
        pid = int(stop["place_id"])
        place = places_map.get(pid)
        if not place:
            raise ValueError(f"Invalid place_id: {pid}")
        dur = int(stop.get("estimated_duration_mins") or place.suggested_duration_mins or 60)
        if dur <= 0:
            dur = 60

        if prev_place is None:
            dist = 0.0
        else:
            dist = round(
                haversine_km(
                    float(prev_place.latitude),
                    float(prev_place.longitude),
                    float(place.latitude),
                    float(place.longitude),
                ),
                2,
            )

        total_dist += dist
        total_mins += dur
        normalized.append(
            {
                "place_id": pid,
                "visit_order": idx,
                "estimated_duration_mins": dur,
                "distance_from_prev_km": dist,
                "notes": (stop.get("notes") or "").strip() or None,
            }
        )
        prev_place = place

    return normalized, round(total_dist, 2), total_mins


@itineraries_bp.route("/itineraries/generate", methods=["POST"])
def generate_itinerary_endpoint():
    payload = request.get_json(silent=True) or {}
    city_slug = str(payload.get("city_slug", "mysuru")).strip()
    city = g.db.query(City).filter(City.slug == city_slug).first()
    if not city:
        return jsonify({"error": f"City '{city_slug}' not found."}), 404

    try:
        available_hours = float(payload.get("available_hours", 4.0))
    except (TypeError, ValueError):
        return jsonify({"error": "available_hours must be numeric."}), 400

    if available_hours <= 0 or available_hours > 24:
        return jsonify({"error": "available_hours must be between 0.5 and 24."}), 400

    interests = payload.get("interests") or []
    if not isinstance(interests, list):
        return jsonify({"error": "interests must be an array of strings."}), 400

    include_hidden_gems = bool(payload.get("include_hidden_gems", True))
    generated = generate_personalized_itinerary(
        db=g.db,
        city=city,
        available_hours=available_hours,
        interests=[str(i) for i in interests],
        include_hidden_gems=include_hidden_gems,
    )
    return jsonify({"itinerary": generated})


@itineraries_bp.route("/itineraries", methods=["GET"])
def list_itineraries():
    itineraries = (
        g.db.query(Itinerary)
        .options(
            joinedload(Itinerary.city),
            joinedload(Itinerary.items).joinedload(ItineraryPlace.place).joinedload(HeritagePlace.images),
            joinedload(Itinerary.items).joinedload(ItineraryPlace.place).joinedload(HeritagePlace.category),
        )
        .order_by(Itinerary.updated_at.desc())
        .all()
    )
    return jsonify({"itineraries": [serialize_itinerary(it) for it in itineraries]})


@itineraries_bp.route("/itineraries/<int:itinerary_id>", methods=["GET"])
def get_itinerary(itinerary_id: int):
    itinerary = (
        g.db.query(Itinerary)
        .options(
            joinedload(Itinerary.city),
            joinedload(Itinerary.items).joinedload(ItineraryPlace.place).joinedload(HeritagePlace.images),
        )
        .filter(Itinerary.id == itinerary_id)
        .first()
    )
    if not itinerary:
        return jsonify({"error": "Itinerary not found."}), 404
    return jsonify({"itinerary": serialize_itinerary(itinerary)})


@itineraries_bp.route("/itineraries", methods=["POST"])
def save_itinerary():
    payload = request.get_json(silent=True) or {}
    city_slug = str(payload.get("city_slug", "mysuru")).strip()
    city = g.db.query(City).filter(City.slug == city_slug).first()
    if not city:
        return jsonify({"error": f"City '{city_slug}' not found."}), 404

    title = str(payload.get("title", "")).strip()
    if not title:
        return jsonify({"error": "title is required."}), 400

    try:
        available_hours = float(payload.get("available_hours", 4.0))
    except (TypeError, ValueError):
        return jsonify({"error": "available_hours must be numeric."}), 400

    stops_input = payload.get("stops") or []
    if not isinstance(stops_input, list) or not stops_input:
        return jsonify({"error": "stops must be a non-empty list."}), 400

    try:
        normalized_stops, total_dist, total_mins = _recompute_stops_metrics(g.db, city, stops_input)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    itinerary = Itinerary(
        city_id=city.id,
        title=title,
        available_hours=available_hours,
        interests_json=payload.get("interests") or [],
        total_estimated_distance_km=total_dist,
        total_estimated_duration_mins=total_mins,
        notes=(payload.get("notes") or "").strip() or None,
    )
    g.db.add(itinerary)
    g.db.flush()

    for stop in normalized_stops:
        g.db.add(ItineraryPlace(itinerary_id=itinerary.id, **stop))

    g.db.commit()
    saved = (
        g.db.query(Itinerary)
        .options(
            joinedload(Itinerary.city),
            joinedload(Itinerary.items).joinedload(ItineraryPlace.place).joinedload(HeritagePlace.images),
        )
        .filter(Itinerary.id == itinerary.id)
        .first()
    )
    return jsonify({"itinerary": serialize_itinerary(saved), "message": "Itinerary saved."}), 201


@itineraries_bp.route("/itineraries/<int:itinerary_id>", methods=["PUT"])
def update_itinerary(itinerary_id: int):
    itinerary = g.db.query(Itinerary).options(joinedload(Itinerary.city)).filter(Itinerary.id == itinerary_id).first()
    if not itinerary:
        return jsonify({"error": "Itinerary not found."}), 404

    payload = request.get_json(silent=True) or {}
    if "title" in payload and str(payload["title"]).strip():
        itinerary.title = str(payload["title"]).strip()
    if "available_hours" in payload:
        try:
            hours = float(payload["available_hours"])
            if hours > 0:
                itinerary.available_hours = hours
        except (TypeError, ValueError):
            return jsonify({"error": "available_hours must be numeric."}), 400
    if "notes" in payload:
        itinerary.notes = (payload.get("notes") or "").strip() or None
    if "interests" in payload and isinstance(payload["interests"], list):
        itinerary.interests_json = payload["interests"]

    if "stops" in payload:
        stops_input = payload["stops"]
        if not isinstance(stops_input, list) or not stops_input:
            return jsonify({"error": "stops must be a non-empty list."}), 400
        try:
            normalized_stops, total_dist, total_mins = _recompute_stops_metrics(g.db, itinerary.city, stops_input)
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400

        g.db.query(ItineraryPlace).filter(ItineraryPlace.itinerary_id == itinerary.id).delete()
        for stop in normalized_stops:
            g.db.add(ItineraryPlace(itinerary_id=itinerary.id, **stop))
        itinerary.total_estimated_distance_km = total_dist
        itinerary.total_estimated_duration_mins = total_mins

    g.db.commit()
    updated = (
        g.db.query(Itinerary)
        .options(
            joinedload(Itinerary.city),
            joinedload(Itinerary.items).joinedload(ItineraryPlace.place).joinedload(HeritagePlace.images),
        )
        .filter(Itinerary.id == itinerary.id)
        .first()
    )
    return jsonify({"itinerary": serialize_itinerary(updated), "message": "Itinerary updated."})


@itineraries_bp.route("/itineraries/<int:itinerary_id>", methods=["DELETE"])
def delete_itinerary(itinerary_id: int):
    itinerary = g.db.query(Itinerary).filter(Itinerary.id == itinerary_id).first()
    if not itinerary:
        return jsonify({"error": "Itinerary not found."}), 404
    g.db.delete(itinerary)
    g.db.commit()
    return jsonify({"message": "Itinerary deleted."})
