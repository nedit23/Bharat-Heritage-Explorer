from models import (
    City,
    CommunitySubmission,
    HeritageCategory,
    HeritagePlace,
    HistoricalSource,
    IksCategory,
    Itinerary,
    ItineraryPlace,
    PlaceIksMapping,
    PlaceImage,
    User,
)


def serialize_city(city: City, place_count: int | None = None) -> dict:
    data = {
        "id": city.id,
        "name": city.name,
        "slug": city.slug,
        "state": city.state,
        "country": city.country,
        "latitude": float(city.latitude),
        "longitude": float(city.longitude),
        "tagline": city.tagline,
        "description": city.description,
        "best_season": city.best_season,
        "hero_image_url": city.hero_image_url,
        "is_active": bool(city.is_active),
    }
    if place_count is not None:
        data["place_count"] = place_count
    return data


def serialize_place_summary(place: HeritagePlace, lang: str = "en", distance_km: float | None = None) -> dict:
    translations = place.translations_json or {}
    lang_data = translations.get(lang, {}) if lang != "en" else {}
    primary_img = next((img.image_url for img in place.images if img.is_primary), None)
    if not primary_img and place.images:
        primary_img = place.images[0].image_url

    result = {
        "id": place.id,
        "city_id": place.city_id,
        "city_name": place.city.name if place.city else None,
        "city_slug": place.city.slug if place.city else None,
        "category_id": place.category_id,
        "category_name": place.category.name if place.category else None,
        "category_slug": place.category.slug if place.category else None,
        "name": lang_data.get("name") or place.name,
        "english_name": place.name,
        "slug": place.slug,
        "short_summary": lang_data.get("short_summary") or place.short_summary,
        "historical_period": place.historical_period,
        "dynasty_or_patron": place.dynasty_or_patron,
        "latitude": float(place.latitude),
        "longitude": float(place.longitude),
        "address": place.address,
        "suggested_duration_mins": place.suggested_duration_mins,
        "documented_timings": place.documented_timings,
        "entry_notes": place.entry_notes,
        "is_popular": bool(place.is_popular),
        "is_hidden_gem": bool(place.is_hidden_gem),
        "uniqueness_category": place.uniqueness_category,
        "verification_status": place.verification_status,
        "primary_image_url": primary_img,
        "iks_tags": [
            {
                "id": m.iks_category.id,
                "name": m.iks_category.name,
                "slug": m.iks_category.slug,
            }
            for m in place.iks_mappings
            if m.iks_category
        ],
    }
    if distance_km is not None:
        result["estimated_distance_km"] = round(distance_km, 2)
        result["distance_is_estimate"] = True
    return result


def serialize_place_detail(place: HeritagePlace, lang: str = "en") -> dict:
    base = serialize_place_summary(place, lang=lang)
    base.update(
        {
            "historical_background": place.historical_background,
            "architectural_significance": place.architectural_significance,
            "original_purpose": place.original_purpose,
            "cultural_importance": place.cultural_importance,
            "translations": place.translations_json or {},
            "images": [
                {
                    "id": img.id,
                    "image_url": img.image_url,
                    "caption": img.caption,
                    "attribution": img.attribution,
                    "is_primary": bool(img.is_primary),
                }
                for img in place.images
            ],
            "sources": [
                {
                    "id": src.id,
                    "title": src.title,
                    "publisher": src.publisher,
                    "source_type": src.source_type,
                    "source_url": src.source_url,
                    "accessed_note": src.accessed_note,
                    "is_verified": bool(src.is_verified),
                }
                for src in place.sources
            ],
            "iks_connections": [
                {
                    "id": m.id,
                    "iks_category_id": m.iks_category_id,
                    "iks_category_name": m.iks_category.name if m.iks_category else None,
                    "iks_category_slug": m.iks_category.slug if m.iks_category else None,
                    "connection_title": m.connection_title,
                    "explanation": m.explanation,
                    "historical_context": m.historical_context,
                    "supporting_reference": m.supporting_reference,
                    "reference_url": m.reference_url,
                }
                for m in place.iks_mappings
            ],
        }
    )
    return base


def serialize_submission(sub: CommunitySubmission) -> dict:
    return {
        "id": sub.id,
        "city_id": sub.city_id,
        "city_name": sub.city.name if sub.city else None,
        "submitter_name": sub.submitter_name,
        "place_name": sub.place_name,
        "category_name": sub.category_name,
        "uniqueness_category": sub.uniqueness_category,
        "locality": sub.locality,
        "latitude": float(sub.latitude) if sub.latitude is not None else None,
        "longitude": float(sub.longitude) if sub.longitude is not None else None,
        "description": sub.description,
        "historical_claim": sub.historical_claim,
        "iks_relevance": sub.iks_relevance,
        "reference_notes": sub.reference_notes,
        "verification_status": sub.verification_status,
        "reviewer_notes": sub.reviewer_notes,
        "verified_place_id": sub.verified_place_id,
        "is_community_submission": True,
        "created_at": sub.created_at.isoformat() if sub.created_at else None,
    }


def serialize_itinerary(itinerary: Itinerary) -> dict:
    return {
        "id": itinerary.id,
        "city_id": itinerary.city_id,
        "city_name": itinerary.city.name if itinerary.city else None,
        "city_slug": itinerary.city.slug if itinerary.city else None,
        "title": itinerary.title,
        "available_hours": float(itinerary.available_hours),
        "interests": itinerary.interests_json or [],
        "total_estimated_distance_km": round(float(itinerary.total_estimated_distance_km or 0.0), 2),
        "total_estimated_duration_mins": int(itinerary.total_estimated_duration_mins or 0),
        "estimates_disclaimer": (
            "Distances are straight-line geographic estimates between coordinates; "
            "visit durations are suggested averages and opening hours should be confirmed locally."
        ),
        "notes": itinerary.notes,
        "created_at": itinerary.created_at.isoformat() if itinerary.created_at else None,
        "updated_at": itinerary.updated_at.isoformat() if itinerary.updated_at else None,
        "stops": [
            {
                "id": item.id,
                "place_id": item.place_id,
                "visit_order": item.visit_order,
                "estimated_duration_mins": item.estimated_duration_mins,
                "distance_from_prev_km": round(float(item.distance_from_prev_km or 0.0), 2),
                "notes": item.notes,
                "place": serialize_place_summary(item.place) if item.place else None,
            }
            for item in itinerary.items
        ],
    }
