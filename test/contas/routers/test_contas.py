from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_contas():
    response = client.get("/contas")
    assert response.status_code == 200





