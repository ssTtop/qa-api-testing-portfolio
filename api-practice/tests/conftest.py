import os

import pytest
import requests

BASE_URL = os.environ.get("BASE_URL", "https://restful-booker.herokuapp.com")
# Public demo credentials published by Restful Booker for practice.
USERNAME = os.environ.get("RB_USERNAME", "admin")
PASSWORD = os.environ.get("RB_PASSWORD", "password123")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    return s


@pytest.fixture(scope="session")
def token(api, base_url):
    r = api.post(f"{base_url}/auth", json={"username": USERNAME, "password": PASSWORD})
    assert r.status_code == 200
    return r.json()["token"]


@pytest.fixture
def booking_payload():
    return {
        "firstname": "Test",
        "lastname": "Tester",
        "totalprice": 1500,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking_id(api, base_url, booking_payload, token):
    r = api.post(f"{base_url}/booking", json=booking_payload)
    assert r.status_code == 200
    bid = r.json()["bookingid"]
    yield bid
    api.delete(f"{base_url}/booking/{bid}", cookies={"token": token})
