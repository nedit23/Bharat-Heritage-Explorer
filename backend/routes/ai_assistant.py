from flask import Blueprint, g, jsonify, request
from services.ai_rag_service import answer_heritage_question, generate_place_story

ai_bp = Blueprint("ai_assistant", __name__)


@ai_bp.route("/ai/chat", methods=["POST"])
def ai_chat():
    payload = request.get_json(silent=True) or {}
    question = str(payload.get("question", "")).strip()
    if not question:
        return jsonify({"error": "question is required."}), 400

    city_slug = str(payload.get("city_slug", "all")).strip() or "all"
    lang = str(payload.get("lang", "en")).strip().lower() or "en"

    place_id = payload.get("place_id")
    if place_id is not None:
        try:
            place_id = int(place_id)
        except (TypeError, ValueError):
            return jsonify({"error": "place_id must be an integer."}), 400

    lat = lng = None
    if payload.get("latitude") is not None and payload.get("longitude") is not None:
        try:
            lat = float(payload["latitude"])
            lng = float(payload["longitude"])
        except (TypeError, ValueError):
            return jsonify({"error": "latitude and longitude must be numeric."}), 400

    response = answer_heritage_question(
        db=g.db,
        question=question,
        city_slug=city_slug,
        place_id=place_id,
        latitude=lat,
        longitude=lng,
        lang=lang,
    )
    return jsonify(response)


@ai_bp.route("/ai/storyteller", methods=["POST"])
def ai_storyteller():
    payload = request.get_json(silent=True) or {}
    place_id = payload.get("place_id")
    if place_id is None:
        return jsonify({"error": "place_id is required."}), 400
    try:
        place_id = int(place_id)
    except (TypeError, ValueError):
        return jsonify({"error": "place_id must be an integer."}), 400

    question = payload.get("question")
    lang = str(payload.get("lang", "en")).strip().lower() or "en"
    result = generate_place_story(db=g.db, place_id=place_id, question=question, lang=lang)
    if "error" in result:
        return jsonify(result), 404
    return jsonify(result)
