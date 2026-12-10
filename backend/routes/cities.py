import re
from flask import Blueprint, g, jsonify, request
from sqlalchemy import func
from models import City, HeritageCategory, HeritagePlace
from serializers import serialize_city

cities_bp = Blueprint("cities", __name__)


def _slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")


@cities_bp.route("/cities", methods=["GET"])
def list_cities():
    q = request.args.get("q", "").strip().lower()
    query = g.db.query(City).filter(City.is_active.is_(True))
    if q:
        like_pat = f"%{q}%"
        query = query.filter(
            (func.lower(City.name).like(like_pat))
            | (func.lower(City.state).like(like_pat))
            | (func.lower(City.tagline).like(like_pat))
        )

    cities = query.order_by(City.id.asc()).all()
    counts = dict(
        g.db.query(HeritagePlace.city_id, func.count(HeritagePlace.id))
        .group_by(HeritagePlace.city_id)
        .all()
    )
    return jsonify({"cities": [serialize_city(c, place_count=counts.get(c.id, 0)) for c in cities]})


@cities_bp.route("/cities/<slug>", methods=["GET"])
def get_city(slug: str):
    city = g.db.query(City).filter(City.slug == slug).first()
    if not city:
        return jsonify({"error": f"City '{slug}' not found."}), 404
    count = g.db.query(func.count(HeritagePlace.id)).filter(HeritagePlace.city_id == city.id).scalar()
    return jsonify({"city": serialize_city(city, place_count=count)})


@cities_bp.route("/cities", methods=["POST"])
def create_city():
    """Extensible endpoint to add new Indian cities (e.g. Hampi, Jaipur, Varanasi) without code changes."""
    payload = request.get_json(silent=True) or {}
    required = ["name", "state", "latitude", "longitude", "tagline", "description"]
    missing = [f for f in required if not str(payload.get(f, "")).strip()]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

    try:
        lat = float(payload["latitude"])
        lng = float(payload["longitude"])
    except (TypeError, ValueError):
        return jsonify({"error": "latitude and longitude must be valid numbers."}), 400

    if not (-90 <= lat <= 90 and -180 <= lng <= 180):
        return jsonify({"error": "latitude or longitude out of valid geographic range."}), 400

    slug = _slugify(payload.get("slug") or payload["name"])
    if g.db.query(City).filter(City.slug == slug).first():
        return jsonify({"error": f"A city with slug '{slug}' already exists."}), 409

    city = City(
        name=payload["name"].strip(),
        slug=slug,
        state=payload["state"].strip(),
        country=str(payload.get("country", "India")).strip(),
        latitude=lat,
        longitude=lng,
        tagline=payload["tagline"].strip(),
        description=payload["description"].strip(),
        best_season=(payload.get("best_season") or "").strip() or None,
        hero_image_url=(payload.get("hero_image_url") or "").strip() or None,
        is_active=True,
    )
    g.db.add(city)
    g.db.commit()
    return jsonify({"city": serialize_city(city, place_count=0), "message": "City created successfully."}), 201


@cities_bp.route("/categories", methods=["GET"])
def list_categories():
    categories = g.db.query(HeritageCategory).order_by(HeritageCategory.id.asc()).all()
    return jsonify(
        {
            "categories": [
                {
                    "id": c.id,
                    "name": c.name,
                    "slug": c.slug,
                    "description": c.description,
                    "icon_name": c.icon_name,
                }
                for c in categories
            ]
        }
    )
