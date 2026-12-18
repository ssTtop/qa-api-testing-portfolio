"""API tests for Restful Booker. Test case IDs match docs/test-cases.csv.

Tests assert the correct behaviour. Known defects are marked xfail(strict=True)
with their bug ID, so the suite fails if a bug is fixed or a new one appears.
"""
import pytest



# ---------- Health check ----------
@pytest.mark.xfail(reason='BUG-05: ping returns 201 Created instead of 200 OK', strict=True)
def test_hc01_ping_returns_ok(api, base_url):
    r = api.get(f"{base_url}/ping")
    assert r.status_code == 200


# ---------- Authentication ----------
def test_auth01_valid_credentials_return_token(token):
    assert isinstance(token, str) and len(token) > 0


@pytest.mark.xfail(reason='BUG-01: wrong credentials return 200 OK with {"reason": "Bad credentials"}', strict=True)
def test_auth02_wrong_password_is_rejected(api, base_url):
    r = api.post(f"{base_url}/auth", json={"username": "admin", "password": "wrong"})
    assert r.status_code == 401


@pytest.mark.xfail(reason='BUG-01: missing credentials return 200 OK with {"reason": "Bad credentials"}', strict=True)
def test_auth03_missing_body_is_rejected(api, base_url):
    r = api.post(f"{base_url}/auth", json={})
    assert r.status_code in (400, 401)


# ---------- Read ----------
def test_bk01_list_bookings(api, base_url):
    r = api.get(f"{base_url}/booking")
    assert r.status_code == 200
    assert isinstance(r.json(), list) and "bookingid" in r.json()[0]


def test_bk02_filter_with_no_match_returns_empty_list(api, base_url):
    r = api.get(f"{base_url}/booking", params={"firstname": "NoSuchPerson_9f3a"})
    assert r.status_code == 200
    assert r.json() == []


def test_bk05_get_unknown_id_returns_404(api, base_url):
    r = api.get(f"{base_url}/booking/999999999")
    assert r.status_code == 404


# ---------- Create ----------
def test_bk03_create_valid_booking(api, base_url, booking_payload, token):
    r = api.post(f"{base_url}/booking", json=booking_payload)
    assert r.status_code == 200
    body = r.json()
    assert isinstance(body["bookingid"], int)
    assert body["booking"] == booking_payload
    api.delete(f"{base_url}/booking/{body['bookingid']}", cookies={"token": token})


def test_bk04_get_created_booking_matches(api, base_url, booking_id, booking_payload):
    r = api.get(f"{base_url}/booking/{booking_id}")
    assert r.status_code == 200
    assert r.json() == booking_payload


@pytest.mark.xfail(reason='BUG-02: missing required fields cause 500 Internal Server Error', strict=True)
def test_bk06_missing_required_fields_returns_400(api, base_url):
    r = api.post(f"{base_url}/booking", json={"firstname": "OnlyFirstName"})
    assert r.status_code == 400


@pytest.mark.xfail(reason='BUG-03: checkout date before checkin date is accepted', strict=True)
def test_bk07_checkout_before_checkin_is_rejected(api, base_url, booking_payload):
    booking_payload["bookingdates"] = {"checkin": "2027-01-12", "checkout": "2027-01-10"}
    r = api.post(f"{base_url}/booking", json=booking_payload)
    assert r.status_code == 400


@pytest.mark.xfail(reason='BUG-04: negative total price is accepted', strict=True)
def test_bk08_negative_price_is_rejected(api, base_url, booking_payload):
    booking_payload["totalprice"] = -100
    r = api.post(f"{base_url}/booking", json=booking_payload)
    assert r.status_code == 400


# ---------- Update ----------
def test_bk09_full_update_with_token(api, base_url, booking_id, booking_payload, token):
    booking_payload["firstname"] = "Updated"
    r = api.put(f"{base_url}/booking/{booking_id}", json=booking_payload, cookies={"token": token})
    assert r.status_code == 200
    assert r.json()["firstname"] == "Updated"


def test_bk10_update_without_token_is_forbidden(api, base_url, booking_id, booking_payload):
    r = api.put(f"{base_url}/booking/{booking_id}", json=booking_payload)
    assert r.status_code == 403


def test_bk11_update_with_invalid_token_is_forbidden(api, base_url, booking_id, booking_payload):
    r = api.put(f"{base_url}/booking/{booking_id}", json=booking_payload, cookies={"token": "invalid"})
    assert r.status_code == 403


def test_bk12_partial_update_changes_only_given_field(api, base_url, booking_id, booking_payload, token):
    r = api.patch(f"{base_url}/booking/{booking_id}", json={"totalprice": 2000}, cookies={"token": token})
    assert r.status_code == 200
    expected = {**booking_payload, "totalprice": 2000}
    assert r.json() == expected


# ---------- Delete ----------
@pytest.mark.xfail(reason='BUG-05: DELETE returns 201 Created instead of 200 or 204', strict=True)
def test_bk13_delete_with_token(api, base_url, booking_payload, token):
    bid = api.post(f"{base_url}/booking", json=booking_payload).json()["bookingid"]
    r = api.delete(f"{base_url}/booking/{bid}", cookies={"token": token})
    assert r.status_code in (200, 204)
    assert api.get(f"{base_url}/booking/{bid}").status_code == 404


def test_bk14_delete_without_token_is_forbidden(api, base_url, booking_id):
    r = api.delete(f"{base_url}/booking/{booking_id}")
    assert r.status_code == 403
