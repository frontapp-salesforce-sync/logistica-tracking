from datetime import date

import pytest

from delivery import estimate_delivery_date, tracking_message


def test_italy_is_next_day():
    assert estimate_delivery_date(date(2026, 12, 8), "IT") == date(2026, 12, 9)


def test_unknown_country_raises():
    with pytest.raises(ValueError):
        estimate_delivery_date(date(2026, 12, 8), "XX")


def test_tracking_message_format():
    assert tracking_message(date(2026, 12, 8), "IT") == "Estimated delivery: 09 December 2026"
