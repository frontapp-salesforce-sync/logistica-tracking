"""Delivery date estimates shown on the customer tracking page."""
from datetime import date, timedelta

from transit_times import TRANSIT_DAYS


def estimate_delivery_date(ship_date: date, country_code: str) -> date:
    """Return the estimated delivery date for a parcel shipped on ship_date."""
    try:
        days = TRANSIT_DAYS[country_code.upper()]
    except KeyError:
        raise ValueError(f"No transit time defined for country {country_code!r}")
    return ship_date + timedelta(days=days)


def tracking_message(ship_date: date, country_code: str) -> str:
    """Text displayed on the tracking page."""
    eta = estimate_delivery_date(ship_date, country_code)
    return f"Estimated delivery: {eta.strftime('%d %B %Y')}"
