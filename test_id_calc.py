from id_calc import sum_of_odds_from_id


def test_valid_id_sequence():
    """
    Valid Student ID
    Digit sum = 17
    Odd numbers from 1 to 17 = 81
    """
    assert sum_of_odds_from_id("2023000000181") == 81


def test_empty_or_spaced_input():
    """
    Empty string or whitespace should return 0
    """
    assert sum_of_odds_from_id("") == 0
    assert sum_of_odds_from_id("      ") == 0


def test_invalid_characters():
    """
    Input containing letters should return 0
    """
    assert sum_of_odds_from_id("2023A00000181") == 0
    assert sum_of_odds_from_id("ABC123") == 0