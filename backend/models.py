from datetime import datetime, timezone
from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    JSON,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship
from extensions import Base


def utcnow():
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    email = Column(String(190), nullable=False, unique=True)
    role = Column(Enum("explorer", "curator", "admin", name="user_role_enum"), nullable=False, default="explorer")
    preferred_language = Column(Enum("en", "kn", "hi", "ta", "te", name="user_lang_enum"), nullable=False, default="en")
    created_at = Column(DateTime, nullable=False, default=utcnow)


class City(Base):
    __tablename__ = "cities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    slug = Column(String(120), nullable=False, unique=True)
    state = Column(String(120), nullable=False, index=True)
    country = Column(String(80), nullable=False, default="India")
    latitude = Column(Numeric(10, 7), nullable=False)
    longitude = Column(Numeric(10, 7), nullable=False)
    tagline = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    best_season = Column(String(120), nullable=True)
    hero_image_url = Column(String(500), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True, index=True)
    created_at = Column(DateTime, nullable=False, default=utcnow)

    places = relationship("HeritagePlace", back_populates="city", cascade="all, delete-orphan")


class HeritageCategory(Base):
    __tablename__ = "heritage_categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, unique=True)
    slug = Column(String(100), nullable=False, unique=True)
    description = Column(String(255), nullable=False)
    icon_name = Column(String(60), nullable=False, default="landmark")

    places = relationship("HeritagePlace", back_populates="category")


class HeritagePlace(Base):
    __tablename__ = "heritage_places"
    __table_args__ = (CheckConstraint("suggested_duration_mins > 0", name="chk_places_duration"),)

    id = Column(Integer, primary_key=True, autoincrement=True)
    city_id = Column(Integer, ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True)
    category_id = Column(Integer, ForeignKey("heritage_categories.id", ondelete="RESTRICT"), nullable=False, index=True)
    name = Column(String(180), nullable=False)
    slug = Column(String(180), nullable=False, unique=True)
    short_summary = Column(String(500), nullable=False)
    historical_background = Column(Text, nullable=False)
    historical_period = Column(String(160), nullable=True)
    dynasty_or_patron = Column(String(180), nullable=True)
    architectural_significance = Column(Text, nullable=False)
    original_purpose = Column(Text, nullable=False)
    cultural_importance = Column(Text, nullable=False)
    latitude = Column(Numeric(10, 7), nullable=False)
    longitude = Column(Numeric(10, 7), nullable=False)
    address = Column(String(255), nullable=False)
    suggested_duration_mins = Column(Integer, nullable=False, default=60)
    documented_timings = Column(String(160), nullable=True)
    entry_notes = Column(String(255), nullable=True)
    is_popular = Column(Boolean, nullable=False, default=True)
    is_hidden_gem = Column(Boolean, nullable=False, default=False, index=True)
    uniqueness_category = Column(String(120), nullable=True)
    verification_status = Column(
        Enum("verified", "community_verified", "pending", name="place_verification_enum"),
        nullable=False,
        default="verified",
    )
    translations_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, nullable=False, default=utcnow)
    updated_at = Column(DateTime, nullable=False, default=utcnow, onupdate=utcnow)

    city = relationship("City", back_populates="places")
    category = relationship("HeritageCategory", back_populates="places")
    iks_mappings = relationship("PlaceIksMapping", back_populates="place", cascade="all, delete-orphan")
    sources = relationship("HistoricalSource", back_populates="place", cascade="all, delete-orphan")
    images = relationship(
        "PlaceImage",
        back_populates="place",
        cascade="all, delete-orphan",
        order_by="PlaceImage.display_order",
    )


class IksCategory(Base):
    __tablename__ = "iks_categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(160), nullable=False, unique=True)
    slug = Column(String(160), nullable=False, unique=True)
    summary = Column(String(400), nullable=False)
    historical_overview = Column(Text, nullable=False)
    icon_name = Column(String(60), nullable=False, default="book-open")

    place_mappings = relationship("PlaceIksMapping", back_populates="iks_category", cascade="all, delete-orphan")


class PlaceIksMapping(Base):
    __tablename__ = "place_iks_mapping"
    __table_args__ = (
        UniqueConstraint("place_id", "iks_category_id", "connection_title", name="uq_place_iks_title"),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    place_id = Column(Integer, ForeignKey("heritage_places.id", ondelete="CASCADE"), nullable=False, index=True)
    iks_category_id = Column(Integer, ForeignKey("iks_categories.id", ondelete="CASCADE"), nullable=False, index=True)
    connection_title = Column(String(200), nullable=False)
    explanation = Column(Text, nullable=False)
    historical_context = Column(Text, nullable=False)
    supporting_reference = Column(String(255), nullable=False)
    reference_url = Column(String(500), nullable=False)

    place = relationship("HeritagePlace", back_populates="iks_mappings")
    iks_category = relationship("IksCategory", back_populates="place_mappings")


class HistoricalSource(Base):
    __tablename__ = "historical_sources"

    id = Column(Integer, primary_key=True, autoincrement=True)
    place_id = Column(Integer, ForeignKey("heritage_places.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(220), nullable=False)
    publisher = Column(String(160), nullable=False)
    source_type = Column(
        Enum("official_portal", "encyclopedia", "academic", "archive", "municipal", name="source_type_enum"),
        nullable=False,
        default="encyclopedia",
    )
    source_url = Column(String(500), nullable=False)
    accessed_note = Column(String(255), nullable=True)
    is_verified = Column(Boolean, nullable=False, default=True)

    place = relationship("HeritagePlace", back_populates="sources")


class PlaceImage(Base):
    __tablename__ = "place_images"

    id = Column(Integer, primary_key=True, autoincrement=True)
    place_id = Column(Integer, ForeignKey("heritage_places.id", ondelete="CASCADE"), nullable=False, index=True)
    image_url = Column(String(500), nullable=False)
    caption = Column(String(255), nullable=False)
    attribution = Column(String(255), nullable=True)
    is_primary = Column(Boolean, nullable=False, default=False)
    display_order = Column(Integer, nullable=False, default=1)

    place = relationship("HeritagePlace", back_populates="images")


class Itinerary(Base):
    __tablename__ = "itineraries"
    __table_args__ = (CheckConstraint("available_hours > 0", name="chk_itinerary_hours"),)

    id = Column(Integer, primary_key=True, autoincrement=True)
    city_id = Column(Integer, ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    title = Column(String(180), nullable=False)
    available_hours = Column(Float, nullable=False)
    interests_json = Column(JSON, nullable=True)
    total_estimated_distance_km = Column(Float, nullable=False, default=0.0)
    total_estimated_duration_mins = Column(Integer, nullable=False, default=0)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=utcnow)
    updated_at = Column(DateTime, nullable=False, default=utcnow, onupdate=utcnow)

    city = relationship("City")
    items = relationship(
        "ItineraryPlace",
        back_populates="itinerary",
        cascade="all, delete-orphan",
        order_by="ItineraryPlace.visit_order",
    )


class ItineraryPlace(Base):
    __tablename__ = "itinerary_places"

    id = Column(Integer, primary_key=True, autoincrement=True)
    itinerary_id = Column(Integer, ForeignKey("itineraries.id", ondelete="CASCADE"), nullable=False, index=True)
    place_id = Column(Integer, ForeignKey("heritage_places.id", ondelete="CASCADE"), nullable=False)
    visit_order = Column(Integer, nullable=False)
    estimated_duration_mins = Column(Integer, nullable=False, default=60)
    distance_from_prev_km = Column(Float, nullable=False, default=0.0)
    notes = Column(String(255), nullable=True)

    itinerary = relationship("Itinerary", back_populates="items")
    place = relationship("HeritagePlace")


class CommunitySubmission(Base):
    __tablename__ = "community_submissions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    city_id = Column(Integer, ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True)
    submitted_by_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    submitter_name = Column(String(120), nullable=False)
    submitter_email = Column(String(190), nullable=True)
    place_name = Column(String(180), nullable=False)
    category_name = Column(String(100), nullable=False)
    uniqueness_category = Column(String(120), nullable=True)
    locality = Column(String(180), nullable=False)
    latitude = Column(Numeric(10, 7), nullable=True)
    longitude = Column(Numeric(10, 7), nullable=True)
    description = Column(Text, nullable=False)
    historical_claim = Column(Text, nullable=True)
    iks_relevance = Column(String(255), nullable=True)
    reference_notes = Column(String(500), nullable=True)
    verification_status = Column(
        Enum("pending", "under_review", "verified", "rejected", name="submission_status_enum"),
        nullable=False,
        default="pending",
        index=True,
    )
    reviewer_notes = Column(String(500), nullable=True)
    verified_place_id = Column(Integer, ForeignKey("heritage_places.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime, nullable=False, default=utcnow)
    updated_at = Column(DateTime, nullable=False, default=utcnow, onupdate=utcnow)

    city = relationship("City")
