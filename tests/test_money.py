"""How a cost is written in a line (`kiln_harness_tuner.money.usd`)."""

from __future__ import annotations

import pytest

from kiln_harness_tuner.money import usd


@pytest.mark.parametrize(
    ("value", "text"),
    [
        (0.0, "$0"),
        (12.5, "$12.5000"),
        (0.0123, "$0.0123"),
        (0.01, "$0.0100"),
        (0.0001, "$0.00010"),
        (0.0000532, "$0.000053"),
        (0.000187, "$0.00019"),
        (0.0000095, "$0.0000095"),
    ],
)
def test_a_cost_below_one_cent_keeps_two_significant_digits(value, text):
    assert usd(value) == text
