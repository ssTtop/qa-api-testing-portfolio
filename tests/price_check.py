"""Works out what an order should cost, so tests can compare it with the shop."""
from decimal import ROUND_HALF_UP, Decimal

TAX_RATE = Decimal("0.08")  # the demo shop adds 8% tax
CENT = Decimal("0.01")


def expected_order(prices):
    """Return (item total, tax, total) for a list of prices such as ["29.99", "9.99"]."""
    amounts = [Decimal(p) for p in prices]
    if any(a < 0 for a in amounts):
        raise ValueError("price cannot be negative")
    item_total = sum(amounts, Decimal("0.00"))
    tax = (item_total * TAX_RATE).quantize(CENT, ROUND_HALF_UP)
    return item_total, tax, item_total + tax
