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

_PART = re.compile(r"(\d+)\s*([wdhms])", re.IGNORECASE)


def parse_duration(spec: str) -> int:
    """Convert a duration string like '1h30m' or '2d4h' into total seconds.

    Units are weeks (``w``), days (``d``), hours (``h``), minutes (``m``) and
    seconds (``s``). They may be upper or lower case and may be separated from
    the number by spaces. Parts are summed in the order given.
    """
    total = 0
    for amount, unit in _PART.findall(spec):
        total += int(amount) * _UNITS[unit.lower()]
    return total
