from flask import Blueprint, g, jsonify, request
from sqlalchemy import func
from sqlalchemy.orm import joinedload

from models import City, HeritageCategory, HeritagePlace, PlaceIksMapping
from serializers import serialize_place_detail, serialize_place_summary
from services.geo_service import haversine_km

places_bp = Blueprint("places", __name__)


def _parse_bool(val: str | None) -> bool | None:
    if val is None or val == "":
        return None
    if val.lower() in ("true", "1", "yes"):
        return True
    if val.lower() in ("false", "0", "no"):
        return False
    return None


def _base_place_query():
    return g.db.query(HeritagePlace).options(
        joinedload(HeritagePlace.city),
        joinedload(HeritagePlace.category),
        joinedload(HeritagePlace.images),
        joinedload(HeritagePlace.sources),
        joinedload(HeritagePlace.iks_mappings).joinedload(PlaceIksMapping.iks_category),
    )


@places_bp.route("/places", methods=["GET"])
def list_places():
    city_slug = request.args.get("city", "").strip()
    category_slug = request.args.get("category", "").strip()
    q = request.args.get("q", "").strip().lower()
    lang = request.args.get("lang", "en").strip().lower()
    popular = _parse_bool(request.args.get("popular"))
    hidden_gem = _parse_bool(request.args.get("hidden_gem"))

    lat_raw = request.args.get("lat")
    lng_raw = request.args.get("lng")
    radius_raw = request.args.get("radius_km")

    query = _base_place_query()
    if city_slug:
        query = query.join(City).filter(City.slug == city_slug)
    if category_slug:
        query = query.join(HeritageCategory).filter(HeritageCategory.slug == category_slug)
    if popular is not None:
        query = query.filter(HeritagePlace.is_popular.is_(popular))
    if hidden_gem is not None:
        query = query.filter(HeritagePlace.is_hidden_gem.is_(hidden_gem))
    if q:
        pat = f"%{q}%"
        query = query.filter(
            (func.lower(HeritagePlace.name).like(pat))
            | (func.lower(HeritagePlace.short_summary).like(pat))
            | (func.lower(HeritagePlace.historical_background).like(pat))
            | (func.lower(HeritagePlace.dynasty_or_patron).like(pat))
            | (func.lower(HeritagePlace.uniqueness_category).like(pat))
        )

    places = query.order_by(HeritagePlace.is_popular.desc(), HeritagePlace.id.asc()).all()

    ref_lat = ref_lng = radius_km = None
    if lat_raw is not None and lng_raw is not None:
        try:
            ref_lat = float(lat_raw)
            ref_lng = float(lng_raw)
            radius_km = float(radius_raw) if radius_raw else None
        except ValueError:
            return jsonify({"error": "lat, lng, and radius_km must be numeric."}), 400

    serialized = []
    for p in places:
        dist = None
        if ref_lat is not None and ref_lng is not None:
            dist = haversine_km(ref_lat, ref_lng, float(p.latitude), float(p.longitude))
            if radius_km is not None and dist > radius_km:
                continue
        serialized.append((dist if dist is not None else 0.0, serialize_place_summary(p, lang=lang, distance_km=dist)))

    if ref_lat is not None and ref_lng is not None:
        serialized.sort(key=lambda x: x[0])

    return jsonify({"places": [item[1] for item in serialized], "count": len(serialized)})


@places_bp.route("/places/<identifier>", methods=["GET"])
def get_place(identifier: str):
    lang = request.args.get("lang", "en").strip().lower()
    query = _base_place_query()
    if identifier.isdigit():
        place = query.filter(HeritagePlace.id == int(identifier)).first()
    else:
        place = query.filter(HeritagePlace.slug == identifier).first()

    if not place:
        return jsonify({"error": "Heritage place not found."}), 404

    return jsonify({"place": serialize_place_detail(place, lang=lang)})


@places_bp.route("/places/<identifier>/nearby", methods=["GET"])
def nearby_places(identifier: str):
    lang = request.args.get("lang", "en").strip().lower()
    try:
        radius_km = float(request.args.get("radius_km", 15.0))
    except ValueError:
        return jsonify({"error": "radius_km must be numeric."}), 400

    query = _base_place_query()
    if identifier.isdigit():
        anchor = query.filter(HeritagePlace.id == int(identifier)).first()
    else:
        anchor = query.filter(HeritagePlace.slug == identifier).first()

    if not anchor:
        return jsonify({"error": "Anchor heritage place not found."}), 404

    others = _base_place_query().filter(HeritagePlace.id != anchor.id).all()
    nearby = []
    for p in others:
        dist = haversine_km(float(anchor.latitude), float(anchor.longitude), float(p.latitude), float(p.longitude))
        if dist <= radius_km:
            nearby.append((dist, serialize_place_summary(p, lang=lang, distance_km=dist)))

    nearby.sort(key=lambda x: x[0])
    return jsonify(
        {
            "anchor_place": {"id": anchor.id, "name": anchor.name, "slug": anchor.slug},
            "radius_km": radius_km,
            "nearby_places": [item[1] for item in nearby],
        }
    )
