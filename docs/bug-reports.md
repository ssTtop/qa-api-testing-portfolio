# Bug Reports

10 bugs: 5 in the online shop, 5 in the booking API. Each one was repeated by an
automated test. Shop bugs were checked on 2026-12-19, API bugs on 2026-12-13 and again on 2026-12-19.

| Bug | What goes wrong | Where | Severity | Test |
|---|---|---|---|---|
| [BUG-06](#bug-06-an-order-can-be-placed-with-an-empty-cart) | An order can be placed with an empty cart | Shop | Major | WEB-13 |
| [BUG-08](#bug-08-the-next-user-sees-the-previous-users-cart) | The next user sees the previous user's cart | Shop | Major | WEB-09 |
| [BUG-07](#bug-07-checkout-accepts-blank-names-and-an-invalid-postal-code) | Checkout accepts blank names and an invalid postal code | Shop | Major | WEB-12 |
| [BUG-10](#bug-10-the-thank-you-page-opens-without-an-order) | The thank-you page opens without an order | Shop | Minor | WEB-14 |
| [BUG-09](#bug-09-button-still-says-remove-after-the-cart-is-reset) | Button still says "Remove" after the cart is reset | Shop | Minor | WEB-10 |
| [BUG-01](#bug-01-invalid-credentials-return-200-ok-instead-of-401) | A failed login is answered with "OK" | API | Major | AUTH-02, AUTH-03 |
| [BUG-02](#bug-02-missing-required-fields-cause-500-internal-server-error) | Missing information makes the server fail | API | Major | BK-06 |
| [BUG-03](#bug-03-booking-is-created-with-checkout-before-checkin) | A booking can end before it starts | API | Major | BK-07 |
| [BUG-04](#bug-04-booking-is-created-with-a-negative-total-price) | A booking can have a negative price | API | Major | BK-08 |
| [BUG-05](#bug-05-success-responses-use-201-created-where-nothing-is-created) | Wrong success code is returned | API | Minor | HC-01, BK-13 |

---

# Online shop

To log in: username `standard_user`, password `secret_sauce` (shown on the shop's login page).

## BUG-06: An order can be placed with an empty cart

**Severity:** Major · **Priority:** High

**Steps to reproduce**
1. Log in and open the cart without adding anything
2. Click **Checkout**, fill in any name and postal code, click **Continue**
3. Click **Finish**

**Expected:** The shop stops you, because there is nothing to buy
**Actual:** "Thank you for your order!" is shown for an order of $0.00

**Impact:** A real shop would receive empty orders that staff must find and cancel.

![Order page with no products and a total of $0.00](screenshots/bug-06-empty-order.png)

---

## BUG-08: The next user sees the previous user's cart

**Severity:** Major · **Priority:** High

**Steps to reproduce**
1. Log in as `standard_user` and add a product to the cart
2. Log out
3. On the same browser, log in as `error_user` and open the cart

**Expected:** The cart is empty
**Actual:** The first user's product is in the cart

**Impact:** On a shared computer, people see each other's shopping and could buy the wrong thing.

![Second user's cart containing the first user's backpack](screenshots/bug-08-other-users-cart.png)

---

## BUG-07: Checkout accepts blank names and an invalid postal code

**Severity:** Major · **Priority:** Medium

**Steps to reproduce**
1. Add a product and go to checkout
2. Type only spaces in both name fields, and `abc!@#` as the postal code
3. Click **Continue**

**Expected:** An error message asks for valid details
**Actual:** The shop accepts them and shows the order page

**Impact:** The order cannot be delivered.

---

## BUG-10: The thank-you page opens without an order

**Severity:** Minor · **Priority:** Medium

**Steps to reproduce**
1. Log in
2. Open `https://www.saucedemo.com/checkout-complete.html` directly

**Expected:** The shop sends you back to the products
**Actual:** "Thank you for your order!" is shown, although nothing was ordered

---

## BUG-09: Button still says "Remove" after the cart is reset

**Severity:** Minor · **Priority:** Low

**Steps to reproduce**
1. Log in and add the backpack to the cart
2. Open the menu and click **Reset App State**

**Expected:** The cart is empty and the button says **Add to cart**
**Actual:** The cart is empty, but the button still says **Remove** until the page is reloaded

![Empty cart while the backpack button still says Remove](screenshots/bug-09-remove-button.png)

---

# Booking API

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

**Impact:** Users get a "server broke" error and no hint about what to fix.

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
