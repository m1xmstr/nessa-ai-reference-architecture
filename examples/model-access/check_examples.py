# SPDX-License-Identifier: Apache-2.0
"""Check fictional science club observations. This example has no network access."""

import unittest


def check_observation(*, allowed, review, events, source="model"):
    """Compare an expected permission and review result with observed events."""
    trace = tuple(events)
    if not allowed:
        if trace != ("declined",):
            raise ValueError("A declined request must end before generation")
        return

    if review == "unavailable":
        if trace != ("paused",) and not (source == "model" and trace == ("generating", "paused")):
            raise ValueError("A review outage must leave draft text private")
        return

    if review == "blocked":
        if source != "model" or trace != ("generating", "blocked"):
            raise ValueError("A blocked draft must stay private")
        return

    if review != "approved":
        raise ValueError("Missing review result")

    if source == "guide":
        if trace != ("approved", "guide_label", "visible"):
            raise ValueError("Credit the approved guide before showing its text")
        return
    if source != "model" or trace != ("generating", "approved", "visible"):
        raise ValueError("Only a complete approved draft can be shown")


class ScienceClubExamples(unittest.TestCase):
    def test_approved_guide(self):
        check_observation(allowed=True, review="approved", source="guide",
                          events=["approved", "guide_label", "visible"])

    def test_detects_wrong_source_and_missing_review(self):
        for events in (["generating", "approved", "visible"], ["approved", "visible"],
                       ["guide_label", "visible"], ["approved", "visible", "guide_label"]):
            with self.subTest(events=events), self.assertRaises(ValueError):
                check_observation(allowed=True, review="approved", source="guide", events=events)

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
