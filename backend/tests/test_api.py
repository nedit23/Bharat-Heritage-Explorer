def test_health_endpoint(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert data["database"] == "connected"
    assert data["ai_mode"] in {"gemini_rag", "openai_rag", "grounded_fallback_rag"}


def test_cities_and_extensibility(client):
    resp = client.get("/api/cities")
    assert resp.status_code == 200
    cities = resp.get_json()["cities"]
    assert any(c["slug"] == "mysuru" for c in cities)
    assert len(cities) >= 31
    assert all(c["place_count"] >= 5 for c in cities)

    # Verify adding another Indian city dynamically without code changes
    new_city = client.post(
        "/api/cities",
        json={
            "name": "Thanjavur",
            "state": "Tamil Nadu",
            "latitude": 10.7870,
            "longitude": 79.1378,
            "tagline": "Chola Temple Architecture & Bronze Heritage",
            "description": "Historic Chola capital home to Brihadeeswarar Temple.",
        },
    )
    assert new_city.status_code == 201
    assert new_city.get_json()["city"]["slug"] == "thanjavur"


def test_places_filtering_and_nearby(client):
    resp = client.get("/api/places?city=mysuru")
    assert resp.status_code == 200
    places = resp.get_json()["places"]
    assert len(places) >= 12

    # Distance-based filtering around Mysore Palace
    nearby = client.get("/api/places/mysore-palace/nearby?radius_km=5")
    assert nearby.status_code == 200
    items = nearby.get_json()["nearby_places"]
    assert len(items) > 0
    assert all(item["distance_is_estimate"] is True for item in items)

    # Detail view includes verified sources and IKS connections
    detail = client.get("/api/places/mysore-palace?lang=kn")
    assert detail.status_code == 200
    place = detail.get_json()["place"]
    assert len(place["sources"]) >= 1
    assert len(place["iks_connections"]) >= 1
    assert place["english_name"] == "Mysore Palace (Amba Vilas Palace)"


def test_iks_explorer_all_categories(client):
    resp = client.get("/api/iks")
    assert resp.status_code == 200
    categories = resp.get_json()["iks_categories"]
    assert len(categories) == 7
    assert any(cat["slug"] == "water-conservation" and cat["connection_count"] >= 1 for cat in categories)


def test_hidden_heritage_and_community_verification(client):
    resp = client.get("/api/hidden-heritage?city=mysuru")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data["hidden_places"]) >= 4
    assert len(data["community_submissions"]) >= 3

    create_resp = client.post(
        "/api/community-submissions",
        json={
            "city_slug": "mysuru",
            "submitter_name": "Test Explorer",
            "place_name": "Wellington Lodge, Mysuru",
            "category_name": "Monuments & Palaces",
            "uniqueness_category": "Early Colonial Heritage",
            "locality": "Mysuru",
            "description": "Historic residence associated with Arthur Wellesley.",
        },
    )
    assert create_resp.status_code == 201
    sub = create_resp.get_json()["submission"]
    assert sub["verification_status"] == "pending"

    verify_resp = client.patch(
        f"/api/community-submissions/{sub['id']}/verify",
        json={"verification_status": "verified", "reviewer_notes": "Checked archive record."},
    )
    assert verify_resp.status_code == 200
    assert verify_resp.get_json()["submission"]["verification_status"] == "verified"


def test_personalized_itinerary_crud(client):
    gen = client.post(
        "/api/itineraries/generate",
        json={"city_slug": "mysuru", "available_hours": 4, "interests": ["architecture", "history"]},
    )
    assert gen.status_code == 200
    it = gen.get_json()["itinerary"]
    assert len(it["stops"]) >= 2
    assert it["total_estimated_duration_mins"] > 0

    save = client.post(
        "/api/itineraries",
        json={
            "city_slug": "mysuru",
            "title": "My Custom Mysuru Morning",
            "available_hours": 4,
            "interests": ["architecture"],
            "stops": [
                {"place_id": s["place_id"], "estimated_duration_mins": s["estimated_duration_mins"]}
                for s in it["stops"]
            ],
        },
    )
    assert save.status_code == 201
    saved_id = save.get_json()["itinerary"]["id"]

    upd = client.put(
        f"/api/itineraries/{saved_id}",
        json={"title": "Updated Mysuru Trail"},
    )
    assert upd.status_code == 200
    assert upd.get_json()["itinerary"]["title"] == "Updated Mysuru Trail"

    dele = client.delete(f"/api/itineraries/{saved_id}")
    assert dele.status_code == 200


def test_ai_rag_chat_and_storyteller(client):
    chat = client.post(
        "/api/ai/chat",
        json={"question": "What traditional techniques were used at Daria Daulat Bagh?", "city_slug": "mysuru"},
    )
    assert chat.status_code == 200
    payload = chat.get_json()
    assert "Daria Daulat Bagh" in payload["answer"] or len(payload["matched_places"]) >= 1
    assert len(payload["citations"]) >= 1

    four_hr = client.post(
        "/api/ai/chat",
        json={"question": "What can I explore in Mysuru in four hours?", "city_slug": "mysuru"},
    )
    assert four_hr.status_code == 200
    assert "4" in four_hr.get_json()["answer"]

    story = client.post("/api/ai/storyteller", json={"place_id": 1, "lang": "en"})
    assert story.status_code == 200
    assert "Mysore Palace" in story.get_json()["story"]
