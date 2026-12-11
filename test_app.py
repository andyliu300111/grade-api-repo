import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "version" in data

def test_grade_normal_passing(client):
    response = client.get("/grade?score=88")
    assert response.status_code == 200
    data = response.get_json()
    assert data["grade"] == "A"
    assert data["passed"] is True

def test_grade_upper_boundary(client):
    for score in [90, 100]:
        response = client.get(f"/grade?score={score}")
        assert response.status_code == 200
        assert response.get_json()["grade"] == "A+"

def test_grade_lower_boundary_and_fail(client):
    response = client.get("/grade?score=60")
    assert response.status_code == 200
    data = response.get_json()
    assert data["grade"] == "C"
    assert data["passed"] is True
    for score in [59, 0]:
        response = client.get(f"/grade?score={score}")
        assert response.status_code == 200
        data = response.get_json()
        assert data["grade"] == "F"
        assert data["passed"] is False

def test_grade_missing_parameter(client):
    response = client.get("/grade")
    assert response.status_code == 400

def test_grade_out_of_range_and_non_integer(client):
    for score in ["101", "-5", "abc"]:
        response = client.get(f"/grade?score={score}")
        assert response.status_code == 400
