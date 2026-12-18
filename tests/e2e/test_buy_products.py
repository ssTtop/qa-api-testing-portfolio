"""End-to-end tests: one complete customer journey, from the first page to the last."""
from decimal import Decimal

from playwright.sync_api import expect

from price_check import expected_order


def money(page, selector):
    return Decimal(page.locator(selector).inner_text().split("$")[1])


def test_e2e01_customer_buys_two_products(shop):
    # 1. choose two products
    shop.locator("#add-to-cart-sauce-labs-backpack").click()
    shop.locator("#add-to-cart-sauce-labs-bike-light").click()
    # 2. check the cart
    shop.locator(".shopping_cart_link").click()
    expect(shop.locator(".inventory_item_name")).to_have_text(["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    prices = [p.strip("$") for p in shop.locator(".inventory_item_price").all_inner_texts()]
    # 3. fill in the customer details
    shop.locator("#checkout").click()
    shop.locator("#first-name").fill("Test")
    shop.locator("#last-name").fill("Tester")
    shop.locator("#postal-code").fill("10330")
    shop.locator("#continue").click()
    # 4. check the money
    shown = tuple(money(shop, s) for s in (".summary_subtotal_label", ".summary_tax_label", ".summary_total_label"))
    assert shown == expected_order(prices)
    # 5. place the order
    shop.locator("#finish").click()
    expect(shop.get_by_text("Thank you for your order!")).to_be_visible()
    expect(shop.locator(".shopping_cart_badge")).to_have_count(0)


def test_e2e02_customer_cancels_and_keeps_the_cart(checkout_form):
    checkout_form.locator("#cancel").click()
    expect(checkout_form.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")
