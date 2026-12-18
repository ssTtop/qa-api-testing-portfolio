"""Unit tests: check one small piece of code alone, with no website involved."""
from decimal import Decimal

import pytest

from price_check import expected_order


def test_unit01_adds_prices_and_tax():
    assert expected_order(["29.99", "9.99"]) == (Decimal("39.98"), Decimal("3.20"), Decimal("43.18"))


def test_unit02_empty_order_costs_nothing():
    assert expected_order([]) == (0, 0, 0)


def test_unit03_half_a_cent_rounds_up():
    # 8% of 0.0625 = exactly 0.005, which must round up to 0.01
    assert expected_order(["0.0625"])[1] == Decimal("0.01")


def test_unit04_negative_price_is_refused():
    with pytest.raises(ValueError):
        expected_order(["-1"])
