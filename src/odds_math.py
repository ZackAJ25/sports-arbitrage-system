import math


def american_to_decimal(american_odds: int | float) -> float:
    """
    Convert American odds to decimal odds.

    Args:
        american_odds: American odds as an integer or float.

    Returns:
        The equivalent decimal odds as a float.

    Raises:
        TypeError: If the input is not a supported numeric type.
        ValueError: If the odds are not finite or are outside
            the valid American odds range.

    Examples:
        >>> american_to_decimal(150)
        2.5
        >>> american_to_decimal(-200)
        1.5
    """

    if not isinstance(american_odds, (int, float)) or isinstance(american_odds, bool):
        raise TypeError("Odds must be an integer or float")

    if not math.isfinite(american_odds):
        raise ValueError("Odds must be finite")

    if abs(american_odds) < 100:
        raise ValueError("Invalid American Odds")

    if american_odds > 0:
        decimal_odds = american_odds / 100 + 1
    else:
        decimal_odds = 100 / abs(american_odds) + 1

    return decimal_odds


def decimal_to_american(decimal_odds: int | float) -> float:
    """
    Convert decimal odds to American odds.

    Args:
        decimal_odds: Decimal odds as an integer or float
            greater than 1.

    Returns:
        The equivalent American odds as a float.
        Decimal odds of 2.0 return positive 100.

    Raises:
        TypeError: If the input is not a supported numeric type.
        ValueError: If the odds are not finite or are less
            than or equal to 1.

    Examples:
        >>> decimal_to_american(2.5)
        150.0
        >>> decimal_to_american(1.5)
        -200.0
        >>> decimal_to_american(2.0)
        100.0
    """

    if not isinstance(decimal_odds, (int, float)) or isinstance(decimal_odds, bool):
        raise TypeError("Odds must be an integer or float")

    if not math.isfinite(decimal_odds):
        raise ValueError("Odds must be finite")
    
    if decimal_odds <= 1:
        raise ValueError("Invalid Decimal Odds")

    if decimal_odds >= 2:
        american_odds = 100 * (decimal_odds - 1)
    else:
        american_odds = -100 / (decimal_odds - 1)

    return american_odds