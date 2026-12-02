def american_to_decimal(american_odds):
    """Convert valid American odds into decimal odds."""
    if abs(american_odds) < 100:
        raise ValueError("Invalid American odds")

    if american_odds > 0:
        decimal_odds = american_odds / 100 + 1
    else:
        decimal_odds = 100 / abs(american_odds) + 1
    
    return decimal_odds