"""Regional heritage catalog loader for all Indian states and major heritage UTs."""
from sqlalchemy.orm import Session
from models import City, HeritagePlace, HistoricalSource, PlaceIksMapping, PlaceImage

from seed_catalog.south_india import SOUTH_CITIES
from seed_catalog.west_central_india import WEST_CENTRAL_CITIES
from seed_catalog.north_india import NORTH_CITIES
from seed_catalog.east_northeast_india import EAST_NORTHEAST_CITIES

ALL_REGIONAL_CITIES = (
    SOUTH_CITIES
    + WEST_CENTRAL_CITIES
    + NORTH_CITIES
    + EAST_NORTHEAST_CITIES
)


def seed_regional_catalog(
    db: Session,
    categories_by_slug: dict,
    iks_by_slug: dict,
) -> None:
    """Idempotently insert all additional state cities, places, IKS mappings, and sources."""
    existing_city_slugs = {row[0] for row in db.query(City.slug).all()}
    existing_place_slugs = {row[0] for row in db.query(HeritagePlace.slug).all()}

    for city_spec in ALL_REGIONAL_CITIES:
        c_slug = city_spec["slug"]
        if c_slug in existing_city_slugs:
            city = db.query(City).filter(City.slug == c_slug).first()
        else:
            city = City(
                name=city_spec["name"],
                slug=c_slug,
                state=city_spec["state"],
                country="India",
                latitude=city_spec["latitude"],
                longitude=city_spec["longitude"],
                tagline=city_spec["tagline"],
                description=city_spec["description"],
                best_season=city_spec.get("best_season", "October to March"),
                hero_image_url=city_spec.get("hero_image_url"),
                is_active=True,
            )
            db.add(city)
            db.flush()
            existing_city_slugs.add(c_slug)

        for p_spec in city_spec["places"]:
            p_slug = p_spec["slug"]
            if p_slug in existing_place_slugs:
                continue

            cat = categories_by_slug[p_spec["category_slug"]]
            place = HeritagePlace(
                city_id=city.id,
                category_id=cat.id,
                name=p_spec["name"],
                slug=p_slug,
                short_summary=p_spec["short_summary"],
                historical_background=p_spec["historical_background"],
                historical_period=p_spec.get("historical_period"),
                dynasty_or_patron=p_spec.get("dynasty_or_patron"),
                architectural_significance=p_spec["architectural_significance"],
                original_purpose=p_spec["original_purpose"],
                cultural_importance=p_spec["cultural_importance"],
                latitude=p_spec["latitude"],
                longitude=p_spec["longitude"],
                address=p_spec["address"],
                suggested_duration_mins=p_spec.get("suggested_duration_mins", 60),
                documented_timings=None,
                entry_notes=p_spec.get("entry_notes", "Verify current visiting hours locally before arrival."),
                is_popular=p_spec.get("is_popular", True),
                is_hidden_gem=p_spec.get("is_hidden_gem", False),
                uniqueness_category=p_spec.get("uniqueness_category"),
                verification_status="verified",
                translations_json=p_spec.get("translations_json"),
            )
            db.add(place)
            db.flush()
            existing_place_slugs.add(p_slug)

            for iks_link in p_spec.get("iks_links", []):
                iks_cat = iks_by_slug[iks_link["iks_slug"]]
                db.add(
                    PlaceIksMapping(
                        place_id=place.id,
                        iks_category_id=iks_cat.id,
                        connection_title=iks_link["title"],
                        explanation=iks_link["explanation"],
                        historical_context=iks_link["context"],
                        supporting_reference=iks_link["reference"],
                        reference_url=iks_link["url"],
                    )
                )

            for src in p_spec.get("sources", []):
                db.add(
                    HistoricalSource(
                        place_id=place.id,
                        title=src["title"],
                        publisher=src["publisher"],
                        source_type=src.get("source_type", "encyclopedia"),
                        source_url=src["url"],
                        accessed_note=src.get("note"),
                        is_verified=True,
                    )
                )

            if p_spec.get("image_url"):
                db.add(
                    PlaceImage(
                        place_id=place.id,
                        image_url=p_spec["image_url"],
                        caption=p_spec["name"],
                        attribution="Verified Reference",
                        is_primary=True,
                        display_order=1,
                    )
                )

    db.commit()
