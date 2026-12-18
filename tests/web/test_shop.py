"""Functional tests: use each feature of the shop the way a customer would.

IDs match docs/test-cases.csv. Known bugs are marked xfail with their bug ID.
"""
import re

import pytest
from playwright.sync_api import expect

SHOP = "https://www.saucedemo.com/"


def known_bug(reason):
    return pytest.mark.xfail(reason=reason, strict=True, raises=AssertionError)


def fill_details(page, first="Test", last="Tester", postcode="10330"):
    page.locator("#first-name").fill(first)
    page.locator("#last-name").fill(last)
    page.locator("#postal-code").fill(postcode)
    page.locator("#continue").click()


def wait_until_settled(page):
    """Wait before checking that something is NOT there.

    Without this, the check can run before the page has finished changing
    and pass by mistake.
    """
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(1500)


# ---------- Login ----------
def test_web01_correct_login_opens_products(shop):
    expect(shop).to_have_url(re.compile("inventory.html"))
    expect(shop.locator(".inventory_item")).to_have_count(6)


def test_web02_wrong_password_is_refused(login):
    expect(login(password="wrong").locator("[data-test=error]")).to_contain_text("do not match")


def test_web03_empty_login_asks_for_username(login):
    expect(login("", "").locator("[data-test=error]")).to_contain_text("Username is required")


def test_web04_locked_user_is_refused(login):
    expect(login("locked_out_user").locator("[data-test=error]")).to_contain_text("locked out")


def test_web05_products_need_login(page):
    page.goto(SHOP + "inventory.html")
    expect(page.locator("[data-test=error]")).to_contain_text("when you are logged in")


# ---------- Products ----------
def test_web06_sort_price_low_to_high(shop):
    shop.locator(".product_sort_container").select_option("lohi")
    prices = [float(p.strip("$")) for p in shop.locator(".inventory_item_price").all_inner_texts()]
    assert len(prices) == 6 and prices == sorted(prices)


def test_web07_clicking_a_product_opens_its_page(shop):
    shop.get_by_text("Sauce Labs Backpack", exact=True).click()
    expect(shop.locator(".inventory_details_name")).to_have_text("Sauce Labs Backpack")
    expect(shop.locator(".inventory_details_price")).to_have_text("$29.99")


# ---------- Cart ----------
def test_web08_add_and_remove_updates_cart_number(shop):
    badge = shop.locator(".shopping_cart_badge")
    shop.locator("#add-to-cart-sauce-labs-backpack").click()
    shop.locator("#add-to-cart-sauce-labs-bike-light").click()
    expect(badge).to_have_text("2")
    shop.locator("#remove-sauce-labs-backpack").click()
    expect(badge).to_have_text("1")


@known_bug("BUG-08: the next user on the same browser sees the previous user's cart")
def test_web09_cart_is_private_after_logout(shop, login):
    shop.locator("#add-to-cart-sauce-labs-backpack").click()
    shop.locator("#react-burger-menu-btn").click()
    shop.locator("#logout_sidebar_link").click()
    other = login("error_user")
    expect(other).to_have_url(re.compile("inventory.html"))
    wait_until_settled(other)
    expect(other.locator(".shopping_cart_badge")).to_have_count(0)


@known_bug("BUG-09: product button still says Remove after the cart is reset")
def test_web10_reset_clears_cart_and_buttons(shop):
    shop.locator("#add-to-cart-sauce-labs-backpack").click()
    shop.locator("#react-burger-menu-btn").click()
    shop.locator("#reset_sidebar_link").click()
    expect(shop.locator(".shopping_cart_badge")).to_have_count(0)
    expect(shop.locator("#add-to-cart-sauce-labs-backpack")).to_have_count(1)


# ---------- Checkout ----------
@pytest.mark.parametrize("first, last, postcode, message", [
    ("", "Tester", "10330", "First Name is required"),
    ("Test", "", "10330", "Last Name is required"),
    ("Test", "Tester", "", "Postal Code is required"),
])
def test_web11_missing_details_show_a_message(checkout_form, first, last, postcode, message):
    fill_details(checkout_form, first, last, postcode)
    expect(checkout_form.locator("[data-test=error]")).to_contain_text(message)


@known_bug("BUG-07: checkout accepts names made only of spaces and an invalid postal code")
def test_web12_invalid_details_are_refused(checkout_form):
    fill_details(checkout_form, "   ", "   ", "abc!@#")
    expect(checkout_form.locator("[data-test=error]")).to_have_count(1)


@known_bug("BUG-06: an order can be placed with an empty cart")
def test_web13_empty_cart_cannot_be_ordered(shop):
    shop.locator(".shopping_cart_link").click()
    expect(shop.locator(".cart_item")).to_have_count(0)
    shop.locator("#checkout").click()
    fill_details(shop)
    shop.locator("#finish").click()
    wait_until_settled(shop)
    expect(shop.get_by_text("Thank you for your order!")).to_have_count(0)


@known_bug("BUG-10: the thank-you page opens without placing an order")
def test_web14_thank_you_page_needs_an_order(shop):
    shop.goto(SHOP + "checkout-complete.html")
    wait_until_settled(shop)
    expect(shop.get_by_text("Thank you for your order!")).to_have_count(0)


# ---------- Phone screen ----------
def test_web15_products_fit_a_phone_screen(shop):
    shop.set_viewport_size({"width": 390, "height": 844})
    expect(shop.locator(".inventory_item").first).to_be_visible()
    assert shop.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
