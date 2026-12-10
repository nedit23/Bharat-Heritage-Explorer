# Bharat Heritage Explorer

**AI-Powered Indian Heritage & Knowledge Discovery Platform**

Bharat Heritage Explorer is a full-stack, location-based cultural tourism and **Indian Knowledge Systems (IKS)** platform built with **React (Vite + Tailwind CSS + Leaflet)**, **Python Flask (SQLAlchemy + Flask-CORS)**, and **SQLite** (zero-config local database—no external DB server required).

Starting with **Mysuru, Karnataka** as the flagship demonstration city (`12` verified sites) and expanding across **all 28 Indian states plus 3 heritage Union Territories** (`32` cities, `197` verified heritage locations), the platform connects monuments with traditional architecture, Vastu, ancient engineering, water conservation, astronomy, sculpture, manuscripts, and living crafts.

---

## Highlights & Pan-India Coverage

- **32 Heritage Cities | 197 Verified Locations** (minimum `5–12` documented sites per city):
  - **South India**: Mysuru & Hampi (Karnataka), Vijayawada (Andhra Pradesh), Kochi (Kerala), Madurai (Tamil Nadu), Hyderabad (Telangana), Puducherry (UT)
  - **West & Central India**: Jaipur (Rajasthan), Ahmedabad (Gujarat), Chhatrapati Sambhajinagar / Aurangabad (Maharashtra), Old Goa (Goa), Khajuraho (Madhya Pradesh), Sirpur (Chhattisgarh)
  - **North India**: Delhi (NCT), Varanasi (Uttar Pradesh), Amritsar (Punjab), Kurukshetra (Haryana), Shimla (Himachal Pradesh), Haridwar (Uttarakhand), Srinagar (Jammu & Kashmir)
  - **East & Northeast India**: Bodh Gaya (Bihar), Ranchi (Jharkhand), Bhubaneswar (Odisha), Kolkata (West Bengal), Tawang (Arunachal Pradesh), Sivasagar (Assam), Imphal (Manipur), Shillong (Meghalaya), Aizawl (Mizoram), Kohima (Nagaland), Gangtok (Sikkim), Agartala (Tripura)
- **Zero-Setup Database**: Automatically initializes and seeds `backend/bharat_heritage.db` (SQLite) on startup. Optional MySQL/SQL reference scripts remain available in `database/`.
- **Source-Grounded AI (RAG)**: Uses TF-IDF + entity matching over verified database records with optional Google Gemini (`GEMINI_API_KEY`) or OpenAI-compatible (`OPENAI_API_KEY`) LLM integration, plus a deterministic, source-cited fallback when no API key is configured.

---

## Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React 18, Vite, Tailwind CSS, React Router, Axios, Leaflet + OpenStreetMap, Lucide Icons |
| **Backend** | Python Flask, Flask-CORS, SQLAlchemy, scikit-learn (TF-IDF RAG) |
| **Database** | SQLite (auto-initialized default); optional MySQL schema/seed reference in `database/` |
| **AI & Multilingual** | Retrieval-Augmented Generation (Gemini / OpenAI / Grounded Fallback), EN / KN / HI / TA / TE UI & Web Speech API audio narration |

---

## Core Modules

1. **City Discovery (`/cities`)**: Filter cities by state or keyword, browse monuments, forts, temples, museums, heritage streets, and ecological sites, and dynamically register new cities (`POST /api/cities`).
2. **Interactive Heritage Map (`/map`)**: Leaflet + OpenStreetMap explorer with city switching, distance-based radius filtering, device coordinate centering, category filters, and external OpenStreetMap / Google Maps directions.
3. **Historical Information & AI Storyteller (`/places/:slug`)**: Displays verified historical background, period/dynasty, architectural significance, original purpose, cultural importance, image gallery, verified reference URLs, nearby attractions, and an **AI Storyteller** with audio narration.
4. **Indian Knowledge Systems Explorer (`/iks`)**: Connects heritage locations across all 7 IKS pillars:
   - Traditional Indian Architecture & Vastu
   - Ancient Engineering & Construction Methods
   - Water Conservation & Management
   - Astronomy & Mathematics
   - Sculpture & Traditional Arts
   - Literature, Inscriptions & Manuscripts
   - Traditional Crafts & Textiles
5. **Hidden Heritage Discovery (`/hidden-heritage`)**: Curated lesser-known sites (`68` across India) filtered by uniqueness category, plus community-submitted suggestions with administrative verification status (`pending` → `under_review` → `verified` / `rejected`).
6. **Personalised Heritage Itinerary (`/itinerary`)**: Generates geographically ordered routes using Haversine coordinates within a selected time budget (`2–8` hours) and user interests. Supports editing, reordering, adding/removing stops, saving, and map route preview. Distances and durations are explicitly labeled as estimates.
7. **AI Tourist Assistant (`/ai-guide`)**: Conversational pan-India RAG guide with auto-city detection, optional GPS context, verified source citations, and audio playback.
8. **Multilingual Support**: English default with UI & heritage summary support for **Kannada (`kn`)**, **Hindi (`hi`)**, **Tamil (`ta`)**, and **Telugu (`te`)**, plus browser Web Speech API narration.

---

## Project Structure

```text
bharat-heritage-explorer/
├── .env.example
├── .gitignore
├── README.md
├── database/
│   ├── schema.sql
│   └── seed.sql
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── seed_data.py
│   ├── serializers.py
│   ├── requirements.txt
│   ├── seed_catalog/          # Modular verified heritage datasets by region
│   ├── routes/                # REST API blueprints
│   ├── services/              # Geo, itinerary & RAG AI services
│   ├── scripts/init_db.py
│   └── tests/test_api.py
└── frontend/
    ├── package.json
    ├── vite.config.js
    ├── tailwind.config.js
    └── src/
        ├── api/client.js
        ├── i18n/
        ├── components/
        └── pages/
```

---

## Quick Start

### Prerequisites

- **Python** 3.11+
- **Node.js** 18+ and **npm**

### 1. Optional Environment Setup

Copy `.env.example` to `.env` only if you want to customize `PORT` or add `GEMINI_API_KEY` / `OPENAI_API_KEY`:

```bash
cp .env.example .env
```

### 2. Install & Run Backend (Flask + SQLite)

```bash
cd backend
pip install -r requirements.txt
python app.py
```

The API server runs at `http://127.0.0.1:5001` (health check: `http://127.0.0.1:5001/api/health`) and automatically initializes & seeds `backend/bharat_heritage.db`.

### 3. Install & Run Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173** in your browser. Vite proxies `/api` requests to `http://127.0.0.1:5001`.

**Windows Command Prompt One-Liner (launches both terminals):**

```bat
start "Bharat Heritage Backend" cmd /k "cd backend && python app.py" && start "Bharat Heritage Frontend" cmd /k "cd frontend && npm run dev"
```

---

## Key REST API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/api/health` | `GET` | Database connectivity & AI mode status |
| `/api/cities` | `GET`, `POST` | List/search all 32 cities or register a new city |
| `/api/categories` | `GET` | List heritage categories |
| `/api/places` | `GET` | Filter places by `city`, `category`, `q`, `popular`, `hidden_gem`, `lat/lng/radius_km`, `lang` |
| `/api/places/<slug>` | `GET` | Full historical record, images, IKS links, and verified sources |
| `/api/places/<slug>/nearby` | `GET` | Nearby locations sorted by estimated distance |
| `/api/iks` | `GET` | All 7 IKS categories and linked monuments |
| `/api/hidden-heritage` | `GET` | Lesser-known sites (`city=all` or city slug) & community submissions |
| `/api/community-submissions` | `GET`, `POST` | List or submit community heritage suggestions |
| `/api/community-submissions/<id>/verify` | `PATCH` | Administrative verification status update |
| `/api/itineraries/generate` | `POST` | Generate geographically ordered personalized itinerary |
| `/api/itineraries` | `GET`, `POST` | List or save itineraries |
| `/api/itineraries/<id>` | `GET`, `PUT`, `DELETE` | Inspect, edit, or delete saved itineraries |
| `/api/ai/chat` | `POST` | Conversational pan-India RAG tourist assistant |
| `/api/ai/storyteller` | `POST` | Simple-language monument storyteller |

---

## Testing

Run the automated backend API & RAG test suite:

```bash
cd backend
python -m pytest -v -p no:langsmith -p no:anyio tests/test_api.py
```

Build and verify the production frontend bundle:

```bash
cd frontend
npm run build
```
