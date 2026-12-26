"""Day 2: round-half-even

Python's `round()` uses banker's rounding. Test `round(0.5)`, `round(1.5)`, `round(2.5)`, `round(-0.5)` and `round(2.675, 2)`. Explain the last one in a comment.
"""
from decimal import Decimal, ROUND_HALF_UP

import pytest


# Banker's rounding: an exact .5 goes to the nearest EVEN number, not always up.
@pytest.mark.parametrize("x, expected", [(0.5, 0), (1.5, 2), (2.5, 2), (3.5, 4), (-0.5, 0), (-1.5, -2)])
def test_halves_go_to_even(x, expected):
    assert round(x) == expected


def test_minus_half_rounds_to_zero():
    # round(-0.5) gives 0 (shown as 0, though as a float it would be -0.0).
    assert round(-0.5) == 0


def test_2_675_rounds_down():
    # 2.675 can't be stored exactly in binary. The float is really 2.67499999...,
    # so it is just BELOW the halfway point and rounds down to 2.67, not up to 2.68.
    assert round(2.675, 2) == 2.67
    assert Decimal(2.675) < Decimal("2.675")


def test_decimal_gives_school_rounding():
    # Use Decimal from a string when money needs "round half up".
    assert Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) == Decimal("2.68")
    assert Decimal("2.5").quantize(Decimal("1"), rounding=ROUND_HALF_UP) == Decimal("3")
