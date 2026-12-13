# Traceability Matrix

| Req ID | Requirement | Endpoint | Test Case IDs | Result |
|---|---|---|---|---|
| R-01 | The service reports that it is running | `GET /ping` | HC-01 | ❌ BUG-05 |
| R-02 | Valid credentials return a token | `POST /auth` | AUTH-01 | ✅ |
| R-03 | Invalid or missing credentials are rejected with an error status | `POST /auth` | AUTH-02, AUTH-03 | ❌ BUG-01 |
| R-04 | Bookings can be listed and filtered | `GET /booking` | BK-01, BK-02 | ✅ |
| R-05 | A booking can be read by ID; unknown IDs return 404 | `GET /booking/{id}` | BK-04, BK-05 | ✅ |
| R-06 | A valid booking can be created | `POST /booking` | BK-03 | ✅ |
| R-07 | Invalid booking data is rejected with 400 | `POST /booking` | BK-06, BK-07, BK-08 | ❌ BUG-02, BUG-03, BUG-04 |
| R-08 | Only authenticated users can update a booking | `PUT`, `PATCH /booking/{id}` | BK-09, BK-10, BK-11, BK-12 | ✅ |
| R-09 | Only authenticated users can delete a booking | `DELETE /booking/{id}` | BK-13, BK-14 | ⚠️ BUG-05 (wrong status code) |
