"""Automated unit tests for sports betting odds conversion functions."""
import math

import pytest

from src.odds_math import american_to_decimal, decimal_to_american


@pytest.mark.parametrize("odds, expected", [
    (150, 2.5),
    (-200, 1.5),
    (100, 2.0),
    (-100, 2.0),
    (250, 3.5),
    (-400, 1.25),
    (500, 6.0),
    (-500, 1.2),
    (-175, 1.5714285714285714),
    (175, 2.75),
])
def test_american_to_decimal(odds, expected):
    assert math.isclose(american_to_decimal(odds), expected)


@pytest.mark.parametrize("odds, expected", [
    (2.5, 150),
    (1.5, -200),
    (2.0, 100),
    (3.5, 250),
    (1.25, -400),
    (6.0, 500),
    (1.2, -500),
    (2.75, 175),
    (1.01, -10000),
    (1.91, -109.8901098901099),
])
def test_decimal_to_american(odds, expected):
    assert math.isclose(decimal_to_american(odds), expected)


@pytest.mark.parametrize("odds", [
    0,
    50,
    -50,
    99,
    -99,
])
def test_american_to_decimal_invalid_range(odds):
    with pytest.raises(ValueError):
        american_to_decimal(odds)


@pytest.mark.parametrize("odds", [
    "150",
    None,
    True,
    False,
    [150],
])
def test_american_invalid_type(odds):
    with pytest.raises(TypeError):
        american_to_decimal(odds)


@pytest.mark.parametrize("odds", [
    float("nan"),
    float("inf"),
    float("-inf"),
])
def test_american_nonfinite(odds):
    with pytest.raises(ValueError):
        american_to_decimal(odds)


@pytest.mark.parametrize("odds", [
    1.0,
    0.5,
    0,
    -2.0,
])
def test_decimal_invalid_range(odds):
    with pytest.raises(ValueError):
        decimal_to_american(odds)


@pytest.mark.parametrize("odds", [
    "2.5",
    None,
    True,
    False,
    [2.5],
])
def test_decimal_invalid_type(odds):
    with pytest.raises(TypeError):
        decimal_to_american(odds)


@pytest.mark.parametrize("odds", [
    float("nan"),
    float("inf"),
    float("-inf"),
])
def test_decimal_nonfinite(odds):
    with pytest.raises(ValueError):
        decimal_to_american(odds)


@pytest.mark.parametrize("odds", [
    150,
    -200,
    250,
    -175,
    -110,
    100,
])
def test_round_trip_conversion(odds):
    decimal_odds = american_to_decimal(odds)
    converted_odds = decimal_to_american(decimal_odds)

    assert math.isclose(converted_odds, odds)


def test_even_odds_convention():
    assert decimal_to_american(american_to_decimal(-100)) == 100