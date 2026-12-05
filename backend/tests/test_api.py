from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_and_track_shipment():
    created = client.post("/api/v1/shipments", json={
        "recipient": "Alex Novak",
        "destination": "Prague 1, Czechia"
    })
    assert created.status_code == 201
    body = created.json()
    assert body["tracking_code"].startswith("PF-")
    assert body["status"] == "CREATED"

    tracked = client.get(f"/api/v1/shipments/{body['tracking_code']}")
    assert tracked.status_code == 200
    assert tracked.json()["tracking_code"] == body["tracking_code"]

def test_unknown_tracking_code_returns_404():
    response = client.get("/api/v1/shipments/PF-DOESNOTEXIST")
    assert response.status_code == 404

def test_invalid_shipment_payload_is_rejected():
    response = client.post("/api/v1/shipments", json={
        "recipient": "A",
        "destination": "X"
    })
    assert response.status_code == 422
