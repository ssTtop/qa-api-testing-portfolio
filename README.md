# QA Testing Portfolio

**I test software to find problems before users do.** This project shows how,
using a practice online shop and a practice hotel booking system that anyone can open.

[อ่านภาษาไทย](README.th.md)

![Tests](https://github.com/ssTtop/qa-api-testing-portfolio/actions/workflows/tests.yml/badge.svg)

| 39 test cases | 27 passed | 12 failed | 10 bugs reported |
|---|---|---|---|

![The practice online shop being tested](docs/screenshots/shop.png)

## An example: one test from start to finish

1. **Question:** What happens if a customer checks out with nothing in the cart?
2. **Expected:** The shop stops them.
3. **I tried it:** Open the empty cart → Checkout → fill in a name → Finish.
4. **What happened:** The shop said "Thank you for your order!" for **$0.00**.
5. **Result:** Failed. I wrote [a bug report](docs/bug-reports.md#bug-06-an-order-can-be-placed-with-an-empty-cart)
   with the steps, a screenshot and why it matters, so a developer can repeat it and fix it.

Every test in this project follows the same five steps.

## The four kinds of testing

| Kind | In plain words | Example | Cases | Failed |
|---|---|---|---|---|
| **Functional** | Click through each feature like a customer | Does a wrong password get refused? | 15 | 5 |
| **End-to-end** | Do one whole journey without stopping | Log in → choose → pay → order confirmed, with the right total | 2 | 0 |
| **API** | Skip the screen and talk to the system directly | Can a booking have a price of -100? | 18 | 7 |
| **Unit** | Check one small piece of code alone | Is 8% tax on $39.98 equal to $3.20? | 4 | 0 |

## The most important bugs

| Bug | Why it matters |
|---|---|
| [An order can be placed with an empty cart](docs/bug-reports.md#bug-06-an-order-can-be-placed-with-an-empty-cart) | Staff receive orders with nothing in them |
| [The next user sees the previous user's cart](docs/bug-reports.md#bug-08-the-next-user-sees-the-previous-users-cart) | Private information is visible on a shared computer |
| [A booking can have a negative price](docs/bug-reports.md#bug-04-booking-is-created-with-a-negative-total-price) | The hotel would owe the guest money |

[All 10 bug reports →](docs/bug-reports.md)

## Where to look

| I want to see... | Open |
|---|---|
| What was tested, with steps and results | [Test cases](docs/test-cases.csv) |
| The problems found | [Bug reports](docs/bug-reports.md) |
| What I chose to test and why | [Test plan](docs/test-plan.md) |
| The automated tests | [tests/](tests) |
| The API requests for Postman | [postman/](postman/restful-booker.postman_collection.json) |

## How this relates to my internship

As a QA tester intern I wrote test cases and tested a web system and its API, from single
functions to end-to-end, on the dev and UAT environments. That work is confidential, so
nothing from it is here. This project uses the same test case format on public systems.

The automated tests were written with the help of an AI coding agent.

## Run the tests

```bash
pip install -r requirements.txt
playwright install chromium
pytest -v -rx
```

The 12 failing cases show as `xfailed`, meaning "this bug is already known". If a bug gets
fixed, its test alerts me. The tests run on GitHub after every change and every Monday.
(WEB-11 runs three times, once for each field, so pytest counts 41 runs for 39 cases.)

**Tools:** Playwright, Postman, Python, pytest, GitHub Actions
