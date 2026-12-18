# Bug Reports

Found while running the test cases on 2026-12-13 against
`https://restful-booker.herokuapp.com`.

| Bug ID | Title | Severity | Priority | Test Cases |
|---|---|---|---|---|
| BUG-01 | Invalid credentials return 200 OK instead of 401 | Major | High | AUTH-02, AUTH-03 |
| BUG-02 | Missing required fields cause 500 Internal Server Error | Major | High | BK-06 |
| BUG-03 | Booking is created with checkout before checkin | Major | Medium | BK-07 |
| BUG-04 | Booking is created with a negative total price | Major | Medium | BK-08 |
| BUG-05 | Success responses use 201 Created where nothing is created | Minor | Low | HC-01, BK-13 |

---

## BUG-01: Invalid credentials return 200 OK instead of 401

**Severity:** Major · **Priority:** High

**Steps to reproduce**
1. `POST /auth`
2. Body: `{"username": "admin", "password": "wrong"}` (or an empty body `{}`)

**Expected:** `401 Unauthorized`
**Actual:** `200 OK` with body `{"reason": "Bad credentials"}`

**Impact:** A client that checks only the status code treats a failed login as
a success and continues without a token.

---

## BUG-02: Missing required fields cause 500 Internal Server Error

**Severity:** Major · **Priority:** High

**Steps to reproduce**
1. `POST /booking`
2. Body: `{"firstname": "OnlyFirstName"}`

**Expected:** `400 Bad Request` with a message naming the missing fields
**Actual:** `500 Internal Server Error`

**Impact:** The server does not validate input before using it. Users get no hint
about what to fix, and the error suggests an unhandled exception on the server.

---

## BUG-03: Booking is created with checkout before checkin

**Severity:** Major · **Priority:** Medium

**Steps to reproduce**
1. `POST /booking` with a valid body, but
   `"bookingdates": {"checkin": "2027-01-12", "checkout": "2027-01-10"}`

**Expected:** `400 Bad Request`
**Actual:** `200 OK`, and the booking is saved with impossible dates

---

## BUG-04: Booking is created with a negative total price

**Severity:** Major · **Priority:** Medium

**Steps to reproduce**
1. `POST /booking` with a valid body, but `"totalprice": -100`

**Expected:** `400 Bad Request`
**Actual:** `200 OK`, and the booking is saved with a price of -100

---

## BUG-05: Success responses use 201 Created where nothing is created

**Severity:** Minor · **Priority:** Low

**Steps to reproduce**
1. `GET /ping` → returns `201 Created` (expected `200 OK`)
2. `DELETE /booking/{id}` with a valid token → returns `201 Created`
   (expected `200 OK` or `204 No Content`). The booking is deleted correctly.

**Impact:** Status codes do not follow HTTP meaning, which can confuse clients
and monitoring tools.
