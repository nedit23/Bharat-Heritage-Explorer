from flask import Blueprint, g, jsonify, request
from sqlalchemy.orm import joinedload

from models import HeritagePlace, IksCategory, PlaceIksMapping
from serializers import serialize_place_summary

iks_bp = Blueprint("iks", __name__)


@iks_bp.route("/iks", methods=["GET"])
def list_iks_categories():
    categories = (
        g.db.query(IksCategory)
        .options(
            joinedload(IksCategory.place_mappings)
            .joinedload(PlaceIksMapping.place)
            .joinedload(HeritagePlace.images)
        )
        .order_by(IksCategory.id.asc())
        .all()
    )

    result = []
    for cat in categories:
        result.append(
            {
                "id": cat.id,
                "name": cat.name,
                "slug": cat.slug,
                "summary": cat.summary,
                "historical_overview": cat.historical_overview,
                "icon_name": cat.icon_name,
                "connection_count": len(cat.place_mappings),
                "connections": [
                    {
                        "id": m.id,
                        "connection_title": m.connection_title,
                        "explanation": m.explanation,
                        "historical_context": m.historical_context,
                        "supporting_reference": m.supporting_reference,
                        "reference_url": m.reference_url,
                        "place": serialize_place_summary(m.place) if m.place else None,
                    }
                    for m in cat.place_mappings
                ],
            }
        )
    return jsonify({"iks_categories": result})


@iks_bp.route("/iks/<slug>", methods=["GET"])
def get_iks_category(slug: str):
    cat = (
        g.db.query(IksCategory)
        .options(
            joinedload(IksCategory.place_mappings)
            .joinedload(PlaceIksMapping.place)
            .joinedload(HeritagePlace.images)
        )
        .filter(IksCategory.slug == slug)
        .first()
    )
    if not cat:
        return jsonify({"error": f"IKS category '{slug}' not found."}), 404

    return jsonify(
        {
            "iks_category": {
                "id": cat.id,
                "name": cat.name,
                "slug": cat.slug,
                "summary": cat.summary,
                "historical_overview": cat.historical_overview,
                "icon_name": cat.icon_name,
                "connections": [
                    {
                        "id": m.id,
                        "connection_title": m.connection_title,
                        "explanation": m.explanation,
                        "historical_context": m.historical_context,
                        "supporting_reference": m.supporting_reference,
                        "reference_url": m.reference_url,
                        "place": serialize_place_summary(m.place) if m.place else None,
                    }
                    for m in cat.place_mappings
                ],
            }
        }
    )
