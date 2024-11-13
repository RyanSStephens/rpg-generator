from fastapi.testclient import TestClient


def test_health():
    """Smoke test that the app boots and health endpoint responds."""
    # import inline to avoid DB connection issues in unit tests
    from rpg_generator.main import app

    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
