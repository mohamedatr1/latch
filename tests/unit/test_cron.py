from datetime import UTC, datetime

import pytest

from latch.cron import CronSchedule
from latch.domain import ValidationFailed

UTC = UTC


def test_every_minute():
    cron = CronSchedule("* * * * *")
    assert cron.next_after(datetime(2026, 1, 1, 0, 0, 30, tzinfo=UTC)) == datetime(
        2026, 1, 1, 0, 1, tzinfo=UTC
    )


def test_step_minutes():
    cron = CronSchedule("*/15 * * * *")
    assert cron.next_after(datetime(2026, 1, 1, 0, 7, tzinfo=UTC)) == datetime(2026, 1, 1, 0, 15, tzinfo=UTC)
    assert cron.next_after(datetime(2026, 1, 1, 0, 15, tzinfo=UTC)) == datetime(2026, 1, 1, 0, 30, tzinfo=UTC)


def test_weekday_monday_9am():
    cron = CronSchedule("0 9 * * 1")
    nxt = cron.next_after(datetime(2026, 1, 1, 0, 0, tzinfo=UTC))  # Thursday
    assert nxt == datetime(2026, 1, 5, 9, 0, tzinfo=UTC)
    assert nxt.weekday() == 0


def test_day_of_month_and_range():
    cron = CronSchedule("30 8 1-5 * *")
    nxt = cron.next_after(datetime(2026, 1, 5, 8, 30, tzinfo=UTC))
    assert nxt == datetime(2026, 2, 1, 8, 30, tzinfo=UTC)


def test_dom_dow_or_rule():
    # Both restricted: 1st of month OR Monday.
    cron = CronSchedule("0 0 1 * 1")
    assert cron.next_after(datetime(2026, 1, 2, 0, 0, tzinfo=UTC)) == datetime(
        2026, 1, 5, 0, 0, tzinfo=UTC
    )  # Monday
    nxt = cron.next_after(datetime(2026, 1, 31, 0, 0, tzinfo=UTC))
    assert nxt == datetime(2026, 2, 1, 0, 0, tzinfo=UTC)  # 1st (Sunday)


def test_leap_day():
    cron = CronSchedule("0 0 29 2 *")
    assert cron.next_after(datetime(2025, 3, 1, tzinfo=UTC)) == datetime(2028, 2, 29, 0, 0, tzinfo=UTC)


def test_lists_and_steps_in_range():
    cron = CronSchedule("5,10 9-17/2 * * *")
    nxt = cron.next_after(datetime(2026, 1, 1, 8, 59, tzinfo=UTC))
    assert nxt == datetime(2026, 1, 1, 9, 5, tzinfo=UTC)
    assert cron.next_after(nxt) == datetime(2026, 1, 1, 9, 10, tzinfo=UTC)
    assert cron.next_after(datetime(2026, 1, 1, 9, 10, tzinfo=UTC)) == datetime(2026, 1, 1, 11, 5, tzinfo=UTC)


def test_dow_seven_is_sunday():
    cron = CronSchedule("0 12 * * 7")
    nxt = cron.next_after(datetime(2026, 1, 1, 0, 0, tzinfo=UTC))
    assert nxt.weekday() == 6  # Sunday


@pytest.mark.parametrize(
    "expr",
    [
        "",
        "* * * *",
        "61 * * * *",
        "* 24 * * *",
        "* * 0 * *",
        "* * * 13 *",
        "*/0 * * * *",
        "a b c d e",
        "5-2 * * * *",
    ],
)
def test_invalid_expressions_rejected(expr):
    with pytest.raises(ValidationFailed):
        CronSchedule(expr)


def test_matches_agrees_with_next_after():
    cron = CronSchedule("0 9 * * 1")
    nxt = cron.next_after(datetime(2026, 1, 1, 0, 0, tzinfo=UTC))
    assert cron.matches(nxt)
    assert not cron.matches(nxt.replace(hour=10))
