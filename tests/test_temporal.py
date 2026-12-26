"""Tests for effective-date interval validation."""

from datetime import date

import pytest

from envirobase.core.temporal import periods_overlap


@pytest.mark.parametrize(
    ("start_a", "end_a", "start_b", "end_b", "expected"),
    [
        (
            date(2026, 1, 1),
            date(2026, 7, 1),
            date(2026, 6, 1),
            date(2027, 1, 1),
            True,
        ),
        (
            date(2026, 1, 1),
            date(2026, 7, 1),
            date(2026, 7, 1),
            date(2027, 1, 1),
            False,
        ),
        (
            date(2026, 1, 1),
            None,
            date(2027, 1, 1),
            None,
            True,
        ),
        (
            date(2026, 1, 1),
            date(2026, 7, 1),
            date(2027, 1, 1),
            None,
            False,
        ),
        (
            date(2026, 1, 1),
            date(2027, 1, 1),
            date(2026, 3, 1),
            date(2026, 6, 1),
            True,
        ),
    ],
)
def test_periods_overlap(
    start_a,
    end_a,
    start_b,
    end_b,
    expected,
):
    assert (
        periods_overlap(
            start_a,
            end_a,
            start_b,
            end_b,
        )
        is expected
    )


def test_invalid_first_interval():
    with pytest.raises(ValueError):
        periods_overlap(
            date(2026, 1, 1),
            date(2026, 1, 1),
            date(2026, 2, 1),
            None,
        )


def test_invalid_second_interval():
    with pytest.raises(ValueError):
        periods_overlap(
            date(2026, 1, 1),
            None,
            date(2026, 3, 1),
            date(2026, 2, 1),
        )
