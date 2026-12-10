import math
from typing import Iterable


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate great-circle distance in kilometers between two WGS84 points."""
    earth_radius_km = 6371.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = math.sin(d_phi / 2.0) ** 2 + math.cos(phi1) * math.cos(phi2) * (math.sin(d_lambda / 2.0) ** 2)
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return earth_radius_km * c


def estimate_travel_minutes(distance_km: float) -> int:
    """Rough urban transit estimate (~22 km/h average city speed + 5 min buffer), clearly marked as estimate."""
    if distance_km <= 0.15:
        return 5
    return max(5, round((distance_km / 22.0) * 60) + 5)


def order_places_geographically(places: Iterable, start_lat: float, start_lng: float) -> list[dict]:
    """Order places using nearest-neighbor traversal from a starting coordinate."""
    remaining = list(places)
    ordered = []
    cur_lat, cur_lng = start_lat, start_lng

    while remaining:
        best_idx = 0
        best_dist = float("inf")
        for idx, place in enumerate(remaining):
            d = haversine_km(cur_lat, cur_lng, float(place.latitude), float(place.longitude))
            if d < best_dist:
                best_dist = d
                best_idx = idx

        chosen = remaining.pop(best_idx)
        dist_from_prev = 0.0 if not ordered else haversine_km(
            float(ordered[-1]["place"].latitude),
            float(ordered[-1]["place"].longitude),
            float(chosen.latitude),
            float(chosen.longitude),
        )
        ordered.append(
            {
                "place": chosen,
                "distance_from_prev_km": round(dist_from_prev, 2),
                "estimated_travel_mins": 0 if not ordered else estimate_travel_minutes(dist_from_prev),
            }
        )
        cur_lat, cur_lng = float(chosen.latitude), float(chosen.longitude)

    return ordered
