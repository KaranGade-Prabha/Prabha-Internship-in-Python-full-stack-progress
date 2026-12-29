import pytest
from app import create_app

@pytest.fixture
def client():
    app=create_app(); app.config["TESTING"]=True
    return app.test_client()

def test_health(client):
    response=client.get("/health")
    assert response.status_code==200
    assert response.json["status"]=="ok"

def test_add(client):
    response=client.post("/api/add",json={"a":4,"b":5})
    assert response.status_code==200
    assert response.json["result"]==9

def test_invalid_add(client):
    assert client.post("/api/add",json={"a":"four","b":5}).status_code==400
