from __future__ import annotations

from datetime import datetime

from dateutil import parser


def parse_date(value: str | None) -> str | None:
    if not value:
        return None
    try:
        parsed = parser.parse(value, fuzzy=True, dayfirst=True)
    except (parser.ParserError, ValueError):
        return None
    return parsed.date().isoformat()


def within_range(value: str | None, since: str | None, until: str | None) -> bool:
    if not value:
        return True
    date_value = datetime.fromisoformat(value).date()
    if since:
        if date_value < datetime.fromisoformat(since).date():
            return False
    if until:
        if date_value > datetime.fromisoformat(until).date():
            return False
    return True
