from app.main import app


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_positions():
    client = app.test_client()
    response = client.get("/positions")

    assert response.status_code == 200
    assert response.get_json()["total_balance"] == 100000
