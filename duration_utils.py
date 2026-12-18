"""Duration parser helper."""

from __future__ import annotations

import re

# Seconds per unit. Supported: weeks, days, hours, minutes, seconds.
_UNITS = {
    "w": 604800,
    "d": 86400,
    "h": 3600,
    "m": 60,
    "s": 1,
}

_TOKEN_RE = re.compile(r"(\d+)\s*([wdhms])", re.IGNORECASE)


def parse_duration(spec: str) -> int:
    """Convert a duration string like '1h30m' or '2d4h' into total seconds.

    Unknown unit tokens are ignored. Units are case-insensitive.
    """
    total = 0
    for amount, unit in _TOKEN_RE.findall(spec):
        seconds = _UNITS.get(unit.lower())
        if seconds is not None:
            total += int(amount) * seconds
    return total
