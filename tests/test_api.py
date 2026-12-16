from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_retrieve_order():
    payload = {
        "customer_email": "buyer@example.com",
        "item_name": "Desk lamp",
        "quantity": 2,
        "unit_price": 24.50,
    }
    created = client.post("/orders", json=payload)
    assert created.status_code == 201
    order_id = created.json()["id"]

    retrieved = client.get(f"/orders/{order_id}")
    assert retrieved.status_code == 200
    assert retrieved.json()["item_name"] == "Desk lamp"


def test_missing_order_returns_404():
    response = client.get("/orders/999999")
    assert response.status_code == 404
