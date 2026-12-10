-- Bharat Heritage Explorer - MySQL 8.0 Database Schema
-- Charset: utf8mb4 for full English, Kannada, Hindi, Tamil, and Telugu support

CREATE DATABASE IF NOT EXISTS bharat_heritage_explorer
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE bharat_heritage_explorer;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS community_submissions;
DROP TABLE IF EXISTS itinerary_places;
DROP TABLE IF EXISTS itineraries;
DROP TABLE IF EXISTS place_images;
DROP TABLE IF EXISTS historical_sources;
DROP TABLE IF EXISTS place_iks_mapping;
DROP TABLE IF EXISTS iks_categories;
DROP TABLE IF EXISTS heritage_places;
DROP TABLE IF EXISTS heritage_categories;
DROP TABLE IF EXISTS cities;
DROP TABLE IF EXISTS users;
SET FOREIGN_KEY_CHECKS = 1;

-- 1. Users (optional for MVP, supports saved itineraries & community review attribution)
CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  email VARCHAR(190) NOT NULL UNIQUE,
  role ENUM('explorer', 'curator', 'admin') NOT NULL DEFAULT 'explorer',
  preferred_language ENUM('en', 'kn', 'hi', 'ta', 'te') NOT NULL DEFAULT 'en',
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Cities (extensible to Hampi, Bengaluru, Jaipur, Varanasi, Madurai, etc.)
CREATE TABLE cities (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  slug VARCHAR(120) NOT NULL UNIQUE,
  state VARCHAR(120) NOT NULL,
  country VARCHAR(80) NOT NULL DEFAULT 'India',
  latitude DECIMAL(10, 7) NOT NULL,
  longitude DECIMAL(10, 7) NOT NULL,
  tagline VARCHAR(255) NOT NULL,
  description TEXT NOT NULL,
  best_season VARCHAR(120) NULL,
  hero_image_url VARCHAR(500) NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_cities_state (state),
  INDEX idx_cities_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Heritage Categories (Monuments, Forts, Temples, Museums, Heritage Streets, Cultural Attractions)
CREATE TABLE heritage_categories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL UNIQUE,
  slug VARCHAR(100) NOT NULL UNIQUE,
  description VARCHAR(255) NOT NULL,
  icon_name VARCHAR(60) NOT NULL DEFAULT 'landmark'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 4. Heritage Places
CREATE TABLE heritage_places (
  id INT AUTO_INCREMENT PRIMARY KEY,
  city_id INT NOT NULL,
  category_id INT NOT NULL,
  name VARCHAR(180) NOT NULL,
  slug VARCHAR(180) NOT NULL UNIQUE,
  short_summary VARCHAR(500) NOT NULL,
  historical_background TEXT NOT NULL,
  historical_period VARCHAR(160) NULL,
  dynasty_or_patron VARCHAR(180) NULL,
  architectural_significance TEXT NOT NULL,
  original_purpose TEXT NOT NULL,
  cultural_importance TEXT NOT NULL,
  latitude DECIMAL(10, 7) NOT NULL,
  longitude DECIMAL(10, 7) NOT NULL,
  address VARCHAR(255) NOT NULL,
  suggested_duration_mins INT NOT NULL DEFAULT 60,
  documented_timings VARCHAR(160) NULL,
  entry_notes VARCHAR(255) NULL,
  is_popular BOOLEAN NOT NULL DEFAULT TRUE,
  is_hidden_gem BOOLEAN NOT NULL DEFAULT FALSE,
  uniqueness_category VARCHAR(120) NULL,
  verification_status ENUM('verified', 'community_verified', 'pending') NOT NULL DEFAULT 'verified',
  translations_json JSON NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_places_city FOREIGN KEY (city_id) REFERENCES cities(id) ON DELETE CASCADE,
  CONSTRAINT fk_places_category FOREIGN KEY (category_id) REFERENCES heritage_categories(id) ON DELETE RESTRICT,
  CONSTRAINT chk_places_duration CHECK (suggested_duration_mins > 0),
  INDEX idx_places_city (city_id),
  INDEX idx_places_category (category_id),
  INDEX idx_places_hidden (is_hidden_gem),
  INDEX idx_places_coords (latitude, longitude)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 5. Indian Knowledge Systems (IKS) Categories
CREATE TABLE iks_categories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(160) NOT NULL UNIQUE,
  slug VARCHAR(160) NOT NULL UNIQUE,
  summary VARCHAR(400) NOT NULL,
  historical_overview TEXT NOT NULL,
  icon_name VARCHAR(60) NOT NULL DEFAULT 'book-open'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. Place <-> IKS Mapping
CREATE TABLE place_iks_mapping (
  id INT AUTO_INCREMENT PRIMARY KEY,
  place_id INT NOT NULL,
  iks_category_id INT NOT NULL,
  connection_title VARCHAR(200) NOT NULL,
  explanation TEXT NOT NULL,
  historical_context TEXT NOT NULL,
  supporting_reference VARCHAR(255) NOT NULL,
  reference_url VARCHAR(500) NOT NULL,
  CONSTRAINT fk_place_iks_place FOREIGN KEY (place_id) REFERENCES heritage_places(id) ON DELETE CASCADE,
  CONSTRAINT fk_place_iks_cat FOREIGN KEY (iks_category_id) REFERENCES iks_categories(id) ON DELETE CASCADE,
  UNIQUE KEY uq_place_iks_title (place_id, iks_category_id, connection_title),
  INDEX idx_place_iks_cat (iks_category_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 7. Historical Sources
CREATE TABLE historical_sources (
  id INT AUTO_INCREMENT PRIMARY KEY,
  place_id INT NOT NULL,
  title VARCHAR(220) NOT NULL,
  publisher VARCHAR(160) NOT NULL,
  source_type ENUM('official_portal', 'encyclopedia', 'academic', 'archive', 'municipal') NOT NULL DEFAULT 'encyclopedia',
  source_url VARCHAR(500) NOT NULL,
  accessed_note VARCHAR(255) NULL,
  is_verified BOOLEAN NOT NULL DEFAULT TRUE,
  CONSTRAINT fk_sources_place FOREIGN KEY (place_id) REFERENCES heritage_places(id) ON DELETE CASCADE,
  INDEX idx_sources_place (place_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 8. Place Images
CREATE TABLE place_images (
  id INT AUTO_INCREMENT PRIMARY KEY,
  place_id INT NOT NULL,
  image_url VARCHAR(500) NOT NULL,
  caption VARCHAR(255) NOT NULL,
  attribution VARCHAR(255) NULL,
  is_primary BOOLEAN NOT NULL DEFAULT FALSE,
  display_order INT NOT NULL DEFAULT 1,
  CONSTRAINT fk_images_place FOREIGN KEY (place_id) REFERENCES heritage_places(id) ON DELETE CASCADE,
  INDEX idx_images_place (place_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 9. Itineraries
CREATE TABLE itineraries (
  id INT AUTO_INCREMENT PRIMARY KEY,
  city_id INT NOT NULL,
  user_id INT NULL,
  title VARCHAR(180) NOT NULL,
  available_hours DECIMAL(4, 1) NOT NULL,
  interests_json JSON NULL,
  total_estimated_distance_km DECIMAL(6, 2) NOT NULL DEFAULT 0.00,
  total_estimated_duration_mins INT NOT NULL DEFAULT 0,
  notes TEXT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_itineraries_city FOREIGN KEY (city_id) REFERENCES cities(id) ON DELETE CASCADE,
  CONSTRAINT fk_itineraries_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
  CONSTRAINT chk_itinerary_hours CHECK (available_hours > 0),
  INDEX idx_itineraries_city (city_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 10. Itinerary Places
CREATE TABLE itinerary_places (
  id INT AUTO_INCREMENT PRIMARY KEY,
  itinerary_id INT NOT NULL,
  place_id INT NOT NULL,
  visit_order INT NOT NULL,
  estimated_duration_mins INT NOT NULL DEFAULT 60,
  distance_from_prev_km DECIMAL(6, 2) NOT NULL DEFAULT 0.00,
  notes VARCHAR(255) NULL,
  CONSTRAINT fk_ip_itinerary FOREIGN KEY (itinerary_id) REFERENCES itineraries(id) ON DELETE CASCADE,
  CONSTRAINT fk_ip_place FOREIGN KEY (place_id) REFERENCES heritage_places(id) ON DELETE CASCADE,
  INDEX idx_ip_itinerary_order (itinerary_id, visit_order)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 11. Community Submissions (Hidden Heritage suggestions & admin verification workflow)
CREATE TABLE community_submissions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  city_id INT NOT NULL,
  submitted_by_user_id INT NULL,
  submitter_name VARCHAR(120) NOT NULL,
  submitter_email VARCHAR(190) NULL,
  place_name VARCHAR(180) NOT NULL,
  category_name VARCHAR(100) NOT NULL,
  uniqueness_category VARCHAR(120) NULL,
  locality VARCHAR(180) NOT NULL,
  latitude DECIMAL(10, 7) NULL,
  longitude DECIMAL(10, 7) NULL,
  description TEXT NOT NULL,
  historical_claim TEXT NULL,
  iks_relevance VARCHAR(255) NULL,
  reference_notes VARCHAR(500) NULL,
  verification_status ENUM('pending', 'under_review', 'verified', 'rejected') NOT NULL DEFAULT 'pending',
  reviewer_notes VARCHAR(500) NULL,
  verified_place_id INT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_sub_city FOREIGN KEY (city_id) REFERENCES cities(id) ON DELETE CASCADE,
  CONSTRAINT fk_sub_user FOREIGN KEY (submitted_by_user_id) REFERENCES users(id) ON DELETE SET NULL,
  CONSTRAINT fk_sub_place FOREIGN KEY (verified_place_id) REFERENCES heritage_places(id) ON DELETE SET NULL,
  INDEX idx_sub_status (verification_status),
  INDEX idx_sub_city (city_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
