from __future__ import annotations
from datetime import date, timedelta
from typing import Optional, Tuple


def week_bounds(ref: date) -> Tuple[date, date]:
    # Monday=0 ... Sunday=6
    start = ref - timedelta(days=ref.weekday())
    end = start + timedelta(days=6)
    return start, end


def phrase_to_range(phrase: Optional[str]) -> Tuple[Optional[date], Optional[date]]:
    if not phrase:
        return None, None
    p = phrase.lower().strip()
    today = date.today()
    if p == "last week":
        start, end = week_bounds(today - timedelta(days=7))
        return start, end
    if p == "this week":
        return week_bounds(today)
    if p == "next week":
        start, end = week_bounds(today + timedelta(days=7))
        return start, end
    return None, None
