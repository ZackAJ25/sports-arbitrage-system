import math
import pytest

from src.odds_math import american_to_decimal, decimal_to_american

@pytest.mark.parametrize("odds, expected", [
    (150, 2.5),
    (-200, 1.5),
    (100, 2.0),
    (-100, 2.0),
])
def test_american_to_decimal(odds, expected):
    assert math.isclose(american_to_decimal(odds), expected)