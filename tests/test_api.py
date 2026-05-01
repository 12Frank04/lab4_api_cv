from fastapi.testclient import TestClient
from lab4_api_cv.api.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200