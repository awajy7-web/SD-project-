import pytest

from rules import can_create, order_status

# Boundary cases for group size and minimum order total.
LIMIT_CASES = [
    (3, 150, True),   # Normal valid order
    (6, 100, True),   # TC1: maximum allowed group size
    (7, 100, False),  # TC2: above maximum group size
]

# Special cases around the minimum order total.
SPECIAL_CASES = [
    (150, "ready"),   # Normal order above the minimum
    (99, "on_hold"),  # TC3: below minimum order total
    (100, "ready"),   # TC4: exactly the minimum order total
]


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    result = can_create(people, total_sar)
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    result = order_status(total_sar)
    assert result == expected
