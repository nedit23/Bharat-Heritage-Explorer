import re
import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy.orm import Session, joinedload

from config import Config
from models import City, HeritagePlace, PlaceIksMapping
from services.geo_service import haversine_km
from services.itinerary_service import generate_personalized_itinerary


LANGUAGE_NAMES = {
    "en": "English",
    "kn": "Kannada",
    "hi": "Hindi",
    "ta": "Tamil",
    "te": "Telugu",
}


def _detect_city_in_question(db: Session, question: str) -> str | None:
    """Detect if the user explicitly mentioned any city or state in the database."""
    q_lower = question.lower()
    cities = db.query(City).filter(City.is_active.is_(True)).all()
    for c in cities:
        if c.name.lower() in q_lower or c.slug.replace("-", " ") in q_lower:
            return c.slug
    for c in cities:
        if c.state.lower() in q_lower:
            return c.slug
    return None


def _build_corpus(db: Session, city_slug: str | None = None, place_id: int | None = None):
    query = db.query(HeritagePlace).options(
        joinedload(HeritagePlace.city),
        joinedload(HeritagePlace.category),
        joinedload(HeritagePlace.sources),
        joinedload(HeritagePlace.iks_mappings).joinedload(PlaceIksMapping.iks_category),
    )
    if place_id is not None:
        query = query.filter(HeritagePlace.id == place_id)
    elif city_slug and city_slug != "all":
        query = query.join(City).filter(City.slug == city_slug)

    places = query.all()
    docs = []
    for p in places:
        iks_text = " ".join(
            f"{m.iks_category.name if m.iks_category else ''}: {m.connection_title}. {m.explanation} {m.historical_context}"
            for m in p.iks_mappings
        )
        doc_text = " ".join(
            filter(
                None,
                [
                    p.name,
                    p.city.name if p.city else "",
                    p.city.state if p.city else "",
                    p.category.name if p.category else "",
                    p.short_summary,
                    p.historical_background,
                    p.historical_period,
                    p.dynasty_or_patron,
                    p.architectural_significance,
                    p.original_purpose,
                    p.cultural_importance,
                    p.uniqueness_category,
                    iks_text,
                ],
            )
        )
        docs.append({"place": p, "text": doc_text})
    return docs


def _retrieve_relevant_places(question: str, docs: list[dict], top_k: int = 4) -> tuple[list[dict], float]:
    if not docs:
        return [], 0.0

    q_lower = question.lower()
    scored = []
    texts = [d["text"] for d in docs]

    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(texts + [question])
        sims = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
    except ValueError:
        sims = [0.0] * len(docs)

    for idx, d in enumerate(docs):
        place = d["place"]
        score = float(sims[idx])
        name_tokens = [t for t in re.split(r"[\s(),'-]+", place.name.lower()) if len(t) > 3]
        for token in name_tokens:
            if token in q_lower:
                score += 0.45
        if place.slug.replace("-", " ") in q_lower:
            score += 0.8
        scored.append((score, d))

    scored.sort(key=lambda item: item[0], reverse=True)
    best_score = scored[0][0] if scored else 0.0
    top = [item[1] for item in scored[:top_k] if item[0] > 0.04]
    return (top if top else [item[1] for item in scored[: min(3, len(scored))]]), best_score


def _collect_citations(places: list[HeritagePlace]) -> list[dict]:
    seen_urls = set()
    citations = []
    for p in places:
        for src in p.sources:
            if src.source_url not in seen_urls:
                seen_urls.add(src.source_url)
                citations.append(
                    {
                        "place_name": p.name,
                        "source_title": src.title,
                        "publisher": src.publisher,
                        "source_type": src.source_type,
                        "source_url": src.source_url,
                    }
                )
        for m in p.iks_mappings:
            if m.reference_url and m.reference_url not in seen_urls:
                seen_urls.add(m.reference_url)
                citations.append(
                    {
                        "place_name": p.name,
                        "source_title": m.supporting_reference,
                        "publisher": "IKS Reference",
                        "source_type": "iks_reference",
                        "source_url": m.reference_url,
                    }
                )
    return citations


def _format_context_for_llm(places: list[HeritagePlace]) -> str:
    blocks = []
    for p in places:
        src_lines = "\n".join(
            f"  - {s.title} ({s.publisher}): {s.source_url}" for s in p.sources
        )
        iks_lines = "\n".join(
            f"  - [{m.iks_category.name if m.iks_category else 'IKS'}] {m.connection_title}: {m.explanation} (Ref: {m.supporting_reference} | {m.reference_url})"
            for m in p.iks_mappings
        )
        blocks.append(
            f"PLACE: {p.name} ({p.city.name if p.city else ''}, {p.city.state if p.city else ''})\n"
            f"Category: {p.category.name if p.category else ''}\n"
            f"Verification Status: {p.verification_status}\n"
            f"Coordinates: {float(p.latitude)}, {float(p.longitude)}\n"
            f"Period: {p.historical_period or 'Not specified'}\n"
            f"Dynasty/Patron: {p.dynasty_or_patron or 'Not specified'}\n"
            f"Summary: {p.short_summary}\n"
            f"History: {p.historical_background}\n"
            f"Architecture: {p.architectural_significance}\n"
            f"Original Purpose: {p.original_purpose}\n"
            f"Cultural Importance: {p.cultural_importance}\n"
            f"IKS Connections:\n{iks_lines or '  - None recorded'}\n"
            f"Verified Sources:\n{src_lines or '  - None recorded'}"
        )
    return "\n\n---\n\n".join(blocks)


def _call_llm_if_configured(prompt: str, system_prompt: str) -> tuple[str | None, str | None]:
    """Call Gemini or OpenAI-compatible API if configured; return (text, mode) or (None, None)."""
    if Config.GEMINI_API_KEY:
        try:
            url = (
                f"https://generativelanguage.googleapis.com/v1beta/models/"
                f"{Config.GEMINI_MODEL}:generateContent?key={Config.GEMINI_API_KEY}"
            )
            payload = {
                "system_instruction": {"parts": [{"text": system_prompt}]},
                "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.2, "maxOutputTokens": 700},
            }
            resp = requests.post(url, json=payload, timeout=15)
            if resp.ok:
                data = resp.json()
                candidates = data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    text = "".join(part.get("text", "") for part in parts).strip()
                    if text:
                        return text, "gemini_rag"
        except Exception:
            pass

    if Config.OPENAI_API_KEY:
        try:
            url = f"{Config.OPENAI_BASE_URL.rstrip('/')}/chat/completions"
            headers = {
                "Authorization": f"Bearer {Config.OPENAI_API_KEY}",
                "Content-Type": "application/json",
            }
            payload = {
                "model": Config.OPENAI_MODEL,
                "temperature": 0.2,
                "max_tokens": 700,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt},
                ],
            }
            resp = requests.post(url, headers=headers, json=payload, timeout=15)
            if resp.ok:
                data = resp.json()
                text = (
                    data.get("choices", [{}])[0]
                    .get("message", {})
                    .get("content", "")
                    .strip()
                )
                if text:
                    return text, "openai_rag"
        except Exception:
            pass

    return None, None


def _deterministic_grounded_answer(
    db: Session,
    question: str,
    retrieved_places: list[HeritagePlace],
    city_slug: str,
    latitude: float | None,
    longitude: float | None,
    lang: str,
) -> str:
    q = question.lower()

    # Intent 1: Time-based exploration / itinerary query
    hour_match = re.search(r"(\d+(?:\.\d+)?)\s*(?:hour|hours|hr|hrs)", q)
    if hour_match or "itinerary" in q or "explore in" in q or "what can i explore" in q:
        hours = float(hour_match.group(1)) if hour_match else 4.0
        target_slug = "mysuru" if city_slug == "all" else city_slug
        city = db.query(City).filter(City.slug == target_slug).first() or db.query(City).first()
        if city:
            plan = generate_personalized_itinerary(db, city=city, available_hours=hours, interests=["architecture", "history", "culture"])
            lines = [
                f"Based on verified records for **{city.name}, {city.state}**, here is a suggested **{hours:g}-hour** exploration route (ordered geographically):"
            ]
            for stop in plan["stops"]:
                p = stop["place"]
                dist_note = "Starting point" if stop["distance_from_prev_km"] == 0 else f"~{stop['distance_from_prev_km']} km (est.) from previous stop"
                lines.append(
                    f"{stop['visit_order']}. **{p['name']}** — {p['short_summary']} "
                    f"*(Suggested duration: ~{stop['estimated_duration_mins']} mins; {dist_note})*"
                )
            lines.append(
                "\n*Note: Distances are straight-line coordinate estimates and durations are suggested averages. Please verify local opening hours on official portals.*"
            )
            return "\n".join(lines)

    # Intent 2: Nearby places query
    if "near me" in q or "nearby" in q or "closest" in q or "around" in q:
        target_slug = "mysuru" if city_slug == "all" else city_slug
        city = db.query(City).filter(City.slug == target_slug).first()
        ref_lat = latitude if latitude is not None else (float(city.latitude) if city else 12.2958)
        ref_lng = longitude if longitude is not None else (float(city.longitude) if city else 76.6394)
        coord_label = (
            f"your provided coordinates ({ref_lat:.4f}, {ref_lng:.4f})"
            if latitude is not None and longitude is not None
            else f"{city.name if city else 'Mysuru'} central reference ({ref_lat:.4f}, {ref_lng:.4f})"
        )

        all_places = db.query(HeritagePlace).all()
        if "lesser" in q or "hidden" in q:
            filtered = [p for p in all_places if p.is_hidden_gem]
            heading = f"Lesser-known heritage places nearest to {coord_label}:"
        else:
            filtered = all_places
            heading = f"Verified heritage locations nearest to {coord_label}:"

        with_dist = sorted(
            [
                (haversine_km(ref_lat, ref_lng, float(p.latitude), float(p.longitude)), p)
                for p in filtered
            ],
            key=lambda x: x[0],
        )[:5]

        lines = [heading]
        for dist, p in with_dist:
            lines.append(
                f"- **{p.name}** ({p.city.name if p.city else ''}, ~{dist:.2f} km straight-line estimate) — {p.short_summary}"
            )
        return "\n".join(lines)

    # Intent 3: Hidden / lesser-known heritage query
    if "lesser-known" in q or "lesser known" in q or "hidden" in q or "offbeat" in q:
        query = db.query(HeritagePlace).filter(HeritagePlace.is_hidden_gem.is_(True))
        if city_slug and city_slug != "all":
            query = query.join(City).filter(City.slug == city_slug)
        hidden = query.limit(8).all()
        lines = ["Here are verified **lesser-known heritage sites** in our database:"]
        for p in hidden:
            lines.append(
                f"- **{p.name}** ({p.city.name if p.city else ''} • *{p.uniqueness_category or 'Heritage Gem'}*): {p.short_summary}"
            )
        return "\n".join(lines)

    # Intent 4: Construction / engineering / IKS / Vastu techniques
    if any(kw in q for kw in ["technique", "construct", "engineering", "vastu", "water", "canal", "manuscript", "iks", "built"]):
        target_places = retrieved_places[:2]
        lines = ["Here is what our verified records document on **traditional techniques & Indian Knowledge Systems (IKS)**:"]
        for p in target_places:
            lines.append(f"\n**{p.name}** ({p.city.name if p.city else ''}, {p.city.state if p.city else ''})")
            lines.append(f"- *Architecture & Materials*: {p.architectural_significance}")
            for m in p.iks_mappings:
                cat_name = m.iks_category.name if m.iks_category else "IKS"
                lines.append(f"- *[{cat_name}] {m.connection_title}*: {m.explanation} *(Context: {m.historical_context})*")
        return "\n".join(lines)

    # Intent 5: General place history / storytelling
    primary = retrieved_places[0] if retrieved_places else None
    if primary:
        city_label = f"{primary.city.name}, {primary.city.state}" if primary.city else ""
        lines = [
            f"### {primary.name} ({city_label})",
            f"**Period & Patronage:** {primary.historical_period or 'Documented heritage period'} — {primary.dynasty_or_patron or 'Regional patronage'}.",
            f"\n**Historical Background:** {primary.historical_background}",
            f"\n**Architecture & Original Purpose:** {primary.architectural_significance} Originally built as: {primary.original_purpose}",
            f"\n**Cultural Importance:** {primary.cultural_importance}",
        ]
        if primary.iks_mappings:
            iks_summary = "; ".join(f"{m.connection_title} ({m.iks_category.name})" for m in primary.iks_mappings if m.iks_category)
            lines.append(f"\n**Indian Knowledge Systems (IKS) Links:** {iks_summary}")

        if lang != "en" and primary.translations_json and lang in primary.translations_json:
            tr = primary.translations_json[lang]
            lines.append(
                f"\n**{LANGUAGE_NAMES.get(lang, lang)} Summary:** {tr.get('name', primary.name)} — {tr.get('short_summary', '')}"
            )
        return "\n".join(lines)

    return "I could not find a verified record matching that query in the current heritage database. Please select a city or ask about Indian monuments, architecture, or Indian Knowledge Systems."


def answer_heritage_question(
    db: Session,
    question: str,
    city_slug: str = "all",
    place_id: int | None = None,
    latitude: float | None = None,
    longitude: float | None = None,
    lang: str = "en",
) -> dict:
    """RAG pipeline: retrieve verified DB records across cities -> optional LLM API -> grounded fallback."""
    detected_city = _detect_city_in_question(db, question) if place_id is None else None
    effective_city = detected_city or city_slug or "all"

    docs = _build_corpus(db, city_slug=effective_city if place_id is None else None, place_id=place_id)
    retrieved, best_score = _retrieve_relevant_places(question, docs, top_k=4)

    # If scoped to a specific city and score is weak, fall back to pan-India search
    if place_id is None and effective_city != "all" and best_score < 0.35:
        all_docs = _build_corpus(db, city_slug="all")
        all_retrieved, all_score = _retrieve_relevant_places(question, all_docs, top_k=4)
        if all_score > best_score + 0.15:
            retrieved = all_retrieved
            if all_retrieved and all_retrieved[0]["place"].city:
                effective_city = all_retrieved[0]["place"].city.slug

    places = [d["place"] for d in retrieved]
    citations = _collect_citations(places)
    context_str = _format_context_for_llm(places)
    target_lang = LANGUAGE_NAMES.get(lang, "English")

    system_prompt = (
        "You are Bharat Heritage Explorer's AI Tourist Guide and Storyteller. "
        "Answer ONLY using the VERIFIED HERITAGE RECORDS provided below. "
        "Do NOT invent historical dates, dynasties, opening hours, ticket prices, or URLs. "
        "If information is not in the records, state that it is not documented in the verified database. "
        "Distinguish verified history from estimates. "
        f"Respond clearly in {target_lang} (keep proper nouns accurate) and reference the place names."
    )
    user_prompt = (
        f"VERIFIED HERITAGE RECORDS:\n{context_str}\n\n"
        f"USER QUESTION: {question}\n"
        f"USER COORDINATES (if provided): {latitude}, {longitude}\n\n"
        "Provide a clear, engaging, factually grounded answer."
    )

    llm_answer, mode = _call_llm_if_configured(user_prompt, system_prompt)
    if llm_answer:
        answer_text = llm_answer
    else:
        mode = "grounded_fallback_rag"
        answer_text = _deterministic_grounded_answer(
            db=db,
            question=question,
            retrieved_places=places,
            city_slug=effective_city,
            latitude=latitude,
            longitude=longitude,
            lang=lang,
        )

    return {
        "answer": answer_text,
        "mode": mode,
        "language": lang,
        "matched_places": [
            {
                "id": p.id,
                "name": p.name,
                "slug": p.slug,
                "city_name": p.city.name if p.city else None,
                "verification_status": p.verification_status,
            }
            for p in places
        ],
        "citations": citations,
        "disclaimer": (
            "AI-generated explanation grounded strictly in Bharat Heritage Explorer's verified historical database. "
            "Check official source links for exact current visiting hours."
        ),
        "suggested_followups": [
            "What traditional techniques were used to construct it?",
            "Are there lesser-known heritage places nearby?",
            "What can I explore in Jaipur in four hours?",
        ],
    }


def generate_place_story(db: Session, place_id: int, question: str | None = None, lang: str = "en") -> dict:
    """Place-specific AI Storyteller explaining history in simple language."""
    place = (
        db.query(HeritagePlace)
        .options(
            joinedload(HeritagePlace.city),
            joinedload(HeritagePlace.category),
            joinedload(HeritagePlace.sources),
            joinedload(HeritagePlace.iks_mappings).joinedload(PlaceIksMapping.iks_category),
        )
        .filter(HeritagePlace.id == place_id)
        .first()
    )
    if not place:
        return {"error": "Heritage place not found"}

    if question and question.strip():
        return answer_heritage_question(db, question=question.strip(), place_id=place.id, lang=lang)

    context_str = _format_context_for_llm([place])
    target_lang = LANGUAGE_NAMES.get(lang, "English")
    system_prompt = (
        "You are a warm, knowledgeable heritage storyteller. Explain the monument's history, "
        "architectural craft, and Indian Knowledge Systems connections in simple, accessible language "
        f"in {target_lang}, using ONLY the verified facts provided. Never invent facts or opening hours."
    )
    user_prompt = f"VERIFIED RECORD:\n{context_str}\n\nTell the story of {place.name} in simple language for a visitor."

    llm_story, mode = _call_llm_if_configured(user_prompt, system_prompt)
    if not llm_story:
        mode = "grounded_fallback_rag"
        iks_notes = " ".join(
            f"Its link to {m.iks_category.name} appears in {m.connection_title}: {m.explanation}"
            for m in place.iks_mappings
            if m.iks_category
        )
        llm_story = (
            f"**Welcome to {place.name}** ({place.historical_period or 'documented heritage era'}).\n\n"
            f"In simple terms, this site began as {place.original_purpose.lower()} "
            f"{place.historical_background}\n\n"
            f"**What to notice in its design:** {place.architectural_significance}\n\n"
            f"**Why it matters today:** {place.cultural_importance}"
            + (f"\n\n**Traditional Knowledge Connection:** {iks_notes}" if iks_notes else "")
        )
        if lang != "en" and place.translations_json and lang in place.translations_json:
            tr = place.translations_json[lang]
            llm_story = f"**{tr.get('name', place.name)}**\n{tr.get('short_summary', '')}\n\n{llm_story}"

    return {
        "place_id": place.id,
        "place_name": place.name,
        "story": llm_story,
        "mode": mode,
        "language": lang,
        "citations": _collect_citations([place]),
        "disclaimer": "Story grounded in verified historical records; AI summary is clearly separated from primary citations.",
    }
