import pytest

SHOP = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"  # public practice password, printed on the shop's login page


@pytest.fixture
def login(page):
    """Open the shop and log in. Returns a function so a test can choose the user."""
    def _login(username="standard_user", password=PASSWORD):
        page.goto(SHOP)
        page.locator("#user-name").fill(username)
        page.locator("#password").fill(password)
        page.locator("#login-button").click()
        return page
    return _login


@pytest.fixture
def shop(login):
    """The shop, already logged in as a normal customer."""
    return login()


@pytest.fixture
def checkout_form(shop):
    """The customer-details form, with one product in the cart."""
    shop.locator("#add-to-cart-sauce-labs-backpack").click()
    shop.locator(".shopping_cart_link").click()
    shop.locator("#checkout").click()
    return shop
