"""How a small amount of money is written in a line for a person.

A cost per request on a cheap model is often less than $0.0001, so a fixed
four decimals writes it as `$0.0000`. `usd` keeps two significant digits
below one cent."""

from __future__ import annotations

import math


def usd(value: float, decimals: int = 4) -> str:
    """`$0.0123` at one cent and above (`decimals` decimals, four by
    default), and two significant digits below it: `$0.000053`. Zero is
    `$0`."""
    if value == 0:
        return "$0"
    size = abs(value)
    if size >= 0.01:
        return f"${value:.{decimals}f}"
    decimals = 1 - math.floor(math.log10(size))
    return f"${value:.{decimals}f}"
