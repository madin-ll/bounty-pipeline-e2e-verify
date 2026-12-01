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


def parse_duration(spec: str) -> int:
    """Convert a duration string like '1h30m' or '2d4h' into total seconds.

    Supported units are weeks (``w``), days (``d``), hours (``h``), minutes
    (``m``) and seconds (``s``). The fix for #1 is a single entry in the unit
    table: ``"d": 86400``. Parsing itself is unchanged from before: components
    are summed in the order given, and input that matches no component
    contributes 0 (``parse_duration("1d")`` used to return 0 only because the
    ``d`` entry was missing from the table).
    """
    total = 0
    for amount, unit in re.findall(r"(\d+)([wdhms])", spec):
        if unit in _UNITS:
            total += int(amount) * _UNITS[unit]
    return total
