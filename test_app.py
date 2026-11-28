
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_dashboard_loads(client):
    response = client.get("/")
    assert response.status_code == 200


def test_expenses_page_loads(client):
    response = client.get("/expenses")
    assert response.status_code == 200


def test_invalid_amount_not_saved(client):
    response = client.post(
        "/add",
        data={
            "date": "2026-11-28",
            "category": "Food",
            "description": "Test",
            "amount": "-50"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Please enter valid expense details." in response.data


def test_invalid_month(client):
    response = client.get("/expenses?month=wrong")
    assert response.status_code == 200
    assert b"Month must use YYYY-MM format." in response.data
