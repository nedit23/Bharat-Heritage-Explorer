from sqlalchemy.orm import Session, joinedload
from models import City, HeritagePlace, PlaceIksMapping
from serializers import serialize_place_summary
from services.geo_service import estimate_travel_minutes, haversine_km, order_places_geographically


INTEREST_KEYWORDS = {
    "architecture": ["architecture", "vastu", "palace", "indo-saracenic", "neo-gothic", "gopura", "courtyard", "dome"],
    "history": ["history", "wadiyar", "tipu", "ganga", "hoysala", "1897", "1912", "1784", "894"],
    "engineering": ["engineering", "canal", "water", "hydraulic", "stone", "teakwood", "granite", "rail", "tank"],
    "temples": ["temple", "sacred", "shrine", "cathedral", "gopura", "ranganatha", "chamundeshwari"],
    "culture": ["culture", "market", "craft", "folklore", "art", "painting", "mallige", "museum", "dasara"],
    "manuscripts": ["manuscript", "inscription", "arthashastra", "epigraph", "palm-leaf", "library"],
    "hidden": ["hidden", "lesser-known", "lake", "canal", "manuscript", "folklore", "rail"],
}


def _score_place(place: HeritagePlace, interests: list[str], include_hidden_gems: bool) -> float:
    text_blob = " ".join(
        filter(
            None,
            [
                place.name,
                place.short_summary,
                place.historical_background,
                place.architectural_significance,
                place.cultural_importance,
                place.uniqueness_category,
                place.category.name if place.category else "",
                " ".join(m.connection_title + " " + (m.iks_category.name if m.iks_category else "") for m in place.iks_mappings),
            ],
        )
    ).lower()

    score = 1.0
    if place.is_popular:
        score += 1.2
    if include_hidden_gems and place.is_hidden_gem:
        score += 2.5

    for raw_interest in interests:
        key = raw_interest.strip().lower()
        keywords = INTEREST_KEYWORDS.get(key, [key])
        hits = sum(1 for kw in keywords if kw in text_blob)
        score += hits * 1.5
        if key in text_blob:
            score += 2.0

    return score


def generate_personalized_itinerary(
    db: Session,
    city: City,
    available_hours: float,
    interests: list[str] | None = None,
    include_hidden_gems: bool = True,
    max_stops: int = 8,
) -> dict:
    """Build a geographically ordered itinerary within the user's available time budget."""
    interests = [i.strip() for i in (interests or []) if i and i.strip()]
    total_budget_mins = max(60, int(round(available_hours * 60)))

    places = (
        db.query(HeritagePlace)
        .options(
            joinedload(HeritagePlace.category),
            joinedload(HeritagePlace.images),
            joinedload(HeritagePlace.iks_mappings).joinedload(PlaceIksMapping.iks_category),
        )
        .filter(HeritagePlace.city_id == city.id)
        .all()
    )

    if not places:
        return {
            "city_id": city.id,
            "city_name": city.name,
            "title": f"{available_hours:g}-Hour {city.name} Heritage Trail",
            "available_hours": available_hours,
            "interests": interests,
            "total_estimated_distance_km": 0.0,
            "total_estimated_duration_mins": 0,
            "stops": [],
            "estimates_disclaimer": (
                "No documented heritage places found for this city yet."
            ),
        }

    scored = sorted(
        places,
        key=lambda p: _score_place(p, interests, include_hidden_gems),
        reverse=True,
    )

    selected = []
    consumed_mins = 0
    anchor = scored[0]
    cur_lat, cur_lng = float(anchor.latitude), float(anchor.longitude)

    for candidate in scored:
        if len(selected) >= max_stops:
            break
        visit_mins = int(candidate.suggested_duration_mins or 60)
        travel_mins = 0 if not selected else estimate_travel_minutes(
            haversine_km(cur_lat, cur_lng, float(candidate.latitude), float(candidate.longitude))
        )
        if not selected or (consumed_mins + visit_mins + travel_mins <= total_budget_mins):
            selected.append(candidate)
            consumed_mins += visit_mins + travel_mins
            cur_lat, cur_lng = float(candidate.latitude), float(candidate.longitude)

    ordered = order_places_geographically(
        selected,
        start_lat=float(city.latitude),
        start_lng=float(city.longitude),
    )

    stops = []
    total_dist = 0.0
    total_mins = 0
    for idx, entry in enumerate(ordered, start=1):
        place = entry["place"]
        dist = entry["distance_from_prev_km"]
        travel = entry["estimated_travel_mins"]
        visit = int(place.suggested_duration_mins or 60)
        total_dist += dist
        total_mins += visit + travel
        stops.append(
            {
                "place_id": place.id,
                "visit_order": idx,
                "estimated_duration_mins": visit,
                "distance_from_prev_km": dist,
                "estimated_travel_mins_from_prev": travel,
                "notes": f"Suggested visit ~{visit} mins. Verify local opening timings before arrival.",
                "place": serialize_place_summary(place),
            }
        )

    interest_label = ", ".join(interests[:3]) if interests else "Heritage & IKS"
    return {
        "city_id": city.id,
        "city_name": city.name,
        "city_slug": city.slug,
        "title": f"{available_hours:g}-Hour {city.name} {interest_label.title()} Trail",
        "available_hours": available_hours,
        "interests": interests,
        "total_estimated_distance_km": round(total_dist, 2),
        "total_estimated_duration_mins": total_mins,
        "estimates_disclaimer": (
            "Travel distances are straight-line coordinate estimates and durations are suggested averages. "
            "Exact opening hours and road travel times are not fabricated and should be verified locally."
        ),
        "stops": stops,
    }
