"""Utilities for validating effective-dated relationships."""

from datetime import date


def periods_overlap(
    start_a: date,
    end_a: date | None,
    start_b: date,
    end_b: date | None,
) -> bool:
    """Determine whether two half-open date intervals overlap.

    Intervals include their start date and exclude their end date.
    A missing end date represents an open-ended interval.

    Both intervals must have a valid start date and, when provided,
    an end date strictly after the start date.
    """
    if end_a is not None and end_a <= start_a:
        raise ValueError("The first interval has an invalid end date.")

    if end_b is not None and end_b <= start_b:
        raise ValueError("The second interval has an invalid end date.")

    return (end_a is None or start_b < end_a) and (end_b is None or start_a < end_b)
