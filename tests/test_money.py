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


def test_a_cap_keeps_two_decimals_at_one_cent_and_above():
    assert usd(0.05, 2) == "$0.05"
    assert usd(3.0, 2) == "$3.00"
    assert usd(0.002, 2) == "$0.0020"


def test_an_arm_budget_below_one_cent_is_not_written_as_zero():
    """Seen live: a planner capped two arms at $0.002, and the lines read
    `budget $0.00 (planner: ...)` and `capped at $0.00 after 8 items`."""
    from kiln_harness_tuner.budget import Budget
    from kiln_harness_tuner.stop_rules import Evidence, capped_line

    line = Budget(usd=0.002, source="planner", reason="one train pass").line
    assert line == "budget $0.0020 (planner: one train pass)"
    assert (
        Budget(usd=0.05, source="default", reason="").line == "budget $0.05 (default)"
    )
    assert capped_line(0.002, Evidence(objective="quality")).startswith(
        "capped at $0.0020 after 0 items"
    )
