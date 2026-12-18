# API practice

A small practice project, separate from my [internship work](../README.md). It tests [Restful Booker](https://restful-booker.herokuapp.com/apidoc/index.html),
a public REST API made for practising API testing.

It goes through the same steps as my internship, on a system anyone can open: plan
the testing, write test cases, send the requests, and report what is wrong.
The automated tests were written with the help of an AI coding agent.

![Tests](https://github.com/ssTtop/qa-api-testing-portfolio/actions/workflows/tests.yml/badge.svg)

## Results

**18 test cases: 11 passed, 7 failed, 5 bugs found.**

| Bug ID | Title | Severity |
|---|---|---|
| [BUG-01](docs/bug-reports.md#bug-01-invalid-credentials-return-200-ok-instead-of-401) | Invalid credentials return 200 OK instead of 401 | Major |
| [BUG-02](docs/bug-reports.md#bug-02-missing-required-fields-cause-500-internal-server-error) | Missing required fields cause 500 Internal Server Error | Major |
| [BUG-03](docs/bug-reports.md#bug-03-booking-is-created-with-checkout-before-checkin) | Booking is created with checkout before checkin | Major |
| [BUG-04](docs/bug-reports.md#bug-04-booking-is-created-with-a-negative-total-price) | Booking is created with a negative total price | Major |
| [BUG-05](docs/bug-reports.md#bug-05-success-responses-use-201-created-where-nothing-is-created) | Success responses use 201 Created where nothing is created | Minor |

## What's inside

| File | What it is |
|---|---|
| [`docs/test-plan.md`](docs/test-plan.md) | Scope, approach, test data, entry and exit criteria |
| [`docs/test-cases.csv`](docs/test-cases.csv) | 18 test cases: ID, preconditions, data, steps, expected and actual results |
| [`docs/bug-reports.md`](docs/bug-reports.md) | Bug reports with steps to reproduce, severity and priority |
| [`docs/traceability-matrix.md`](docs/traceability-matrix.md) | Each requirement mapped to its test cases and result |
| [`postman/`](postman/restful-booker.postman_collection.json) | Postman collection with a test script for every request |
| [`tests/`](tests/test_booking_api.py) | Automated regression suite (pytest + requests) |
| [`.github/workflows/`](../.github/workflows/tests.yml) | Runs the suite on every push and every Monday |

## Test design
- **Positive and negative cases** for every endpoint
- **Boundary and invalid values:** dates in the wrong order, negative price, missing fields
- **Authorization:** no token, invalid token, valid token
- **End-to-end flow:** authenticate → create → read → update → delete → confirm deleted
- Each test creates and deletes its own data, so it doesn't depend on other users of the public API
- Known bugs are marked `xfail(strict=True)` with their bug ID, so the suite fails
  if a bug gets fixed or a new one appears

## Run it

**Postman:** Import `postman/restful-booker.postman_collection.json`, then run the
collection. The 7 failing tests are the known bugs.

**pytest:**
```bash
cd api-practice
pip install -r requirements.txt
pytest -v -rx tests
```

## Tech stack
Postman, Python, pytest, requests, GitHub Actions
