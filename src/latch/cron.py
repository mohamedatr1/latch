"""Minimal 5-field cron parser (minute hour day-of-month month day-of-week).

Supports ``*``, ``*/n``, ``a-b``, ``a-b/n`` and comma lists. Day-of-week:
0-7 where both 0 and 7 mean Sunday (standard cron). When both
day-of-month and day-of-week are restricted, a day matches when either
matches (classic Vixie cron rule). Pure stdlib; all times UTC.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from latch.domain import ValidationFailed

_RANGES = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 7)]


def _parse_field(expr: str, lo: int, hi: int) -> set[int]:
    values: set[int] = set()
    for part in expr.split(","):
        part = part.strip()
        if not part:
            raise ValidationFailed(f"empty cron field component in {expr!r}")
        step = 1
        range_part = part
        if "/" in part:
            range_part, step_part = part.split("/", 1)
            try:
                step = int(step_part)
            except ValueError:
                raise ValidationFailed(f"invalid cron step {step_part!r}") from None
            if step < 1:
                raise ValidationFailed("cron step must be >= 1")
        if range_part == "*":
            start, end = lo, hi
        elif "-" in range_part:
            a, b = range_part.split("-", 1)
            try:
                start, end = int(a), int(b)
            except ValueError:
                raise ValidationFailed(f"invalid cron range {range_part!r}") from None
        else:
            try:
                start = end = int(range_part)
            except ValueError:
                raise ValidationFailed(f"invalid cron value {range_part!r}") from None
        if start < lo or end > hi or start > end:
            raise ValidationFailed(f"cron value {part!r} outside allowed range {lo}-{hi}")
        values.update(range(start, end + 1, step))
    return values


class CronSchedule:
    def __init__(self, expression: str):
        fields = expression.split()
        if len(fields) != 5:
            raise ValidationFailed("cron expression must have 5 fields: minute hour dom month dow")
        self.expression = " ".join(fields)
        self.minutes, self.hours, self.dom, self.months, dow_raw = (
            _parse_field(f, lo, hi) for f, (lo, hi) in zip(fields, _RANGES, strict=False)
        )
        self.dow = {0 if d == 7 else d for d in dow_raw}
        self._dom_restricted = fields[2] != "*"
        self._dow_restricted = fields[4] != "*"

    def _day_matches(self, dt: datetime) -> bool:
        dom_ok = dt.day in self.dom
        cron_dow = (dt.weekday() + 1) % 7  # Sunday=0
        dow_ok = cron_dow in self.dow
        if self._dom_restricted and self._dow_restricted:
            return dom_ok or dow_ok
        return dom_ok and dow_ok

    def matches(self, dt: datetime) -> bool:
        return (
            dt.minute in self.minutes
            and dt.hour in self.hours
            and dt.month in self.months
            and self._day_matches(dt)
        )

    def next_after(self, dt: datetime) -> datetime:
        """First minute boundary strictly after ``dt`` that matches."""
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=UTC)
        candidate = dt.replace(second=0, microsecond=0) + timedelta(minutes=1)
        deadline = candidate + timedelta(days=366 * 5)
        while candidate <= deadline:
            if candidate.month not in self.months:
                # Jump to the first day of the next month.
                if candidate.month == 12:
                    candidate = candidate.replace(year=candidate.year + 1, month=1, day=1, hour=0, minute=0)
                else:
                    candidate = candidate.replace(month=candidate.month + 1, day=1, hour=0, minute=0)
                continue
            if not self._day_matches(candidate):
                candidate = (candidate + timedelta(days=1)).replace(hour=0, minute=0)
                continue
            if candidate.hour not in self.hours:
                candidate = (candidate + timedelta(hours=1)).replace(minute=0)
                continue
            if candidate.minute not in self.minutes:
                candidate += timedelta(minutes=1)
                continue
            return candidate
        raise ValidationFailed(f"cron expression {self.expression!r} has no occurrence within 5 years")
