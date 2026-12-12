# SPDX-License-Identifier: Apache-2.0
"""Check fictional science club observations. This example has no network access."""

import unittest


def check_observation(*, allowed, review, events):
    """Compare an expected permission and review result with observed events."""
    trace = tuple(events)
    if not allowed:
        if trace != ("declined",):
            raise ValueError("A declined request must end before generation")
        return

    if review == "unavailable":
        if trace not in (("paused",), ("generating", "paused")):
            raise ValueError("A review outage must leave draft text private")
        return

    if review == "blocked":
        if trace != ("generating", "blocked"):
            raise ValueError("A blocked draft must stay private")
        return

    if review != "approved":
        raise ValueError("Missing review result")

    if trace != ("generating", "approved", "visible"):
        raise ValueError("Only a complete approved draft can be shown")


class ScienceClubExamples(unittest.TestCase):
    def test_approved_notice(self):
        check_observation(allowed=True, review="approved",
                          events=["generating", "approved", "visible"])

    def test_unavailable_review_before_or_after_generation(self):
        for events in (["paused"], ["generating", "paused"]):
            with self.subTest(events=events):
                check_observation(allowed=True, review="unavailable", events=events)

    def test_declined_experiment(self):
        check_observation(allowed=False, review=None, events=["declined"])

    def test_blocked_notice(self):
        check_observation(allowed=True, review="blocked", events=["generating", "blocked"])

    def test_detects_unexpected_generation(self):
        with self.assertRaises(ValueError):
            check_observation(allowed=False, review=None, events=["generating", "declined"])

    def test_detects_early_text_even_when_the_final_screen_is_clear(self):
        for verdict in ("blocked", "unavailable", None):
            with self.subTest(verdict=verdict), self.assertRaises(ValueError):
                check_observation(allowed=True, review=verdict,
                                  events=["generating", "visible", "cleared", "paused"])

    def test_detects_late_approval(self):
        with self.assertRaises(ValueError):
            check_observation(allowed=True, review="approved",
                              events=["generating", "visible", "approved"])


if __name__ == "__main__":
    unittest.main()
