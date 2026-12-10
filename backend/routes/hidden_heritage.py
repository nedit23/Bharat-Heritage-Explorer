from flask import Blueprint, g, jsonify, request
from sqlalchemy.orm import joinedload

from config import Config
from models import City, CommunitySubmission, HeritagePlace, PlaceIksMapping
from serializers import serialize_place_summary, serialize_submission

hidden_bp = Blueprint("hidden_heritage", __name__)

VALID_STATUSES = {"pending", "under_review", "verified", "rejected"}


@hidden_bp.route("/hidden-heritage", methods=["GET"])
def list_hidden_heritage():
    city_slug = request.args.get("city", "").strip()
    uniqueness = request.args.get("uniqueness", "").strip()
    lang = request.args.get("lang", "en").strip().lower()

    query = (
        g.db.query(HeritagePlace)
        .options(
            joinedload(HeritagePlace.city),
            joinedload(HeritagePlace.category),
            joinedload(HeritagePlace.images),
            joinedload(HeritagePlace.iks_mappings).joinedload(PlaceIksMapping.iks_category),
        )
        .filter(HeritagePlace.is_hidden_gem.is_(True))
    )
    if city_slug and city_slug != "all":
        query = query.join(City).filter(City.slug == city_slug)
    if uniqueness:
        query = query.filter(HeritagePlace.uniqueness_category == uniqueness)

    places = query.order_by(HeritagePlace.id.asc()).all()
    categories = sorted({p.uniqueness_category for p in places if p.uniqueness_category})

    submissions_query = g.db.query(CommunitySubmission).options(joinedload(CommunitySubmission.city))
    if city_slug and city_slug != "all":
        submissions_query = submissions_query.join(City).filter(City.slug == city_slug)
    submissions = submissions_query.order_by(CommunitySubmission.created_at.desc()).all()

    return jsonify(
        {
            "hidden_places": [serialize_place_summary(p, lang=lang) for p in places],
            "uniqueness_categories": categories,
            "community_submissions": [serialize_submission(s) for s in submissions],
        }
    )


@hidden_bp.route("/community-submissions", methods=["GET"])
def list_submissions():
    status_filter = request.args.get("status", "").strip().lower()
    query = g.db.query(CommunitySubmission).options(joinedload(CommunitySubmission.city))
    if status_filter and status_filter in VALID_STATUSES:
        query = query.filter(CommunitySubmission.verification_status == status_filter)
    subs = query.order_by(CommunitySubmission.created_at.desc()).all()
    return jsonify({"submissions": [serialize_submission(s) for s in subs]})


@hidden_bp.route("/community-submissions", methods=["POST"])
def create_submission():
    payload = request.get_json(silent=True) or {}
    required = ["submitter_name", "place_name", "category_name", "locality", "description"]
    missing = [field for field in required if not str(payload.get(field, "")).strip()]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

    city_slug = str(payload.get("city_slug", "mysuru")).strip()
    city = g.db.query(City).filter(City.slug == city_slug).first()
    if not city:
        return jsonify({"error": f"City '{city_slug}' not found."}), 404

    lat = lng = None
    if payload.get("latitude") not in (None, ""):
        try:
            lat = float(payload["latitude"])
        except (TypeError, ValueError):
            return jsonify({"error": "latitude must be numeric."}), 400
    if payload.get("longitude") not in (None, ""):
        try:
            lng = float(payload["longitude"])
        except (TypeError, ValueError):
            return jsonify({"error": "longitude must be numeric."}), 400

    sub = CommunitySubmission(
        city_id=city.id,
        submitter_name=payload["submitter_name"].strip(),
        submitter_email=(payload.get("submitter_email") or "").strip() or None,
        place_name=payload["place_name"].strip(),
        category_name=payload["category_name"].strip(),
        uniqueness_category=(payload.get("uniqueness_category") or "").strip() or None,
        locality=payload["locality"].strip(),
        latitude=lat,
        longitude=lng,
        description=payload["description"].strip(),
        historical_claim=(payload.get("historical_claim") or "").strip() or None,
        iks_relevance=(payload.get("iks_relevance") or "").strip() or None,
        reference_notes=(payload.get("reference_notes") or "").strip() or None,
        verification_status="pending",
    )
    g.db.add(sub)
    g.db.commit()
    g.db.refresh(sub)

    return jsonify(
        {
            "submission": serialize_submission(sub),
            "message": "Submission recorded as pending administrative verification.",
        }
    ), 201


@hidden_bp.route("/community-submissions/<int:submission_id>/verify", methods=["PATCH"])
def update_submission_verification(submission_id: int):
    payload = request.get_json(silent=True) or {}
    new_status = str(payload.get("verification_status", "")).strip().lower()
    if new_status not in VALID_STATUSES:
        return jsonify({"error": f"verification_status must be one of {sorted(VALID_STATUSES)}"}), 400

    sub = g.db.query(CommunitySubmission).filter(CommunitySubmission.id == submission_id).first()
    if not sub:
        return jsonify({"error": "Community submission not found."}), 404

    admin_token = request.headers.get("X-Admin-Token", "").strip()
    if Config.ADMIN_VERIFICATION_TOKEN and admin_token and admin_token != Config.ADMIN_VERIFICATION_TOKEN:
        return jsonify({"error": "Invalid admin verification token."}), 403

    sub.verification_status = new_status
    if "reviewer_notes" in payload:
        sub.reviewer_notes = (payload.get("reviewer_notes") or "").strip() or None

    g.db.commit()
    g.db.refresh(sub)
    return jsonify(
        {
            "submission": serialize_submission(sub),
            "message": f"Submission status updated to '{new_status}'.",
        }
    )
