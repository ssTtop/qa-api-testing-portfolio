# Test Plan: Restful Booker API

## 1. Objective
Check that the booking API works correctly for normal use, rejects invalid input,
and protects write operations with authentication.

## 2. System under test
[Restful Booker](https://restful-booker.herokuapp.com/apidoc/index.html), a public
REST API made for practising API testing. It is reset regularly and contains
intentional defects.

## 3. Scope

| In scope | Out of scope |
|---|---|
| `GET /ping` health check | Performance and load testing |
| `POST /auth` token creation | Security testing beyond token checks |
| `GET`, `POST`, `PUT`, `PATCH`, `DELETE` on `/booking` | UI testing (the API has no UI) |
| Status codes, response body, data validation | XML request and response formats |

## 4. Approach
- **Test design:** equivalence partitioning and boundary values for input data
  (dates, price, required fields), plus positive and negative cases for each endpoint.
- **Test levels:** each endpoint on its own (functional), then the full booking
  flow end to end: authenticate → create → read → update → delete → confirm deleted.
- **Tools:** Postman for exploratory and manual runs; pytest + requests for the
  automated regression suite; GitHub Actions runs the suite on every push and weekly.
- **Expected results come from the requirement, not from current behaviour.**
  A test that fails because of a known defect is marked as an expected failure
  with its bug ID, so the suite alerts us if the defect is fixed or a new one appears.

## 5. Test data
Each test creates its own booking and deletes it afterwards, so tests do not depend
on data that other users of the public API may change.

## 6. Entry and exit criteria
- **Entry:** `GET /ping` responds and valid credentials return a token.
- **Exit:** all test cases run; every failure is logged as a bug with steps to
  reproduce, severity and priority.

## 7. Deliverables
- [Test cases](test-cases.csv) with expected and actual results
- [Bug reports](bug-reports.md)
- [Traceability matrix](traceability-matrix.md)
- [Postman collection](../postman/restful-booker.postman_collection.json)
- [Automated tests](../tests/test_booking_api.py)
