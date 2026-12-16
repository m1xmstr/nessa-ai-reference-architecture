# SPDX-License-Identifier: Apache-2.0
"""Check fictional science club observations. This example has no network access."""

import unittest


def reply_room(*, context, used, weekly_remaining):
    """Count spaces on the club's paper model. Only None means no weekly quota."""
    counts = (context, used) if weekly_remaining is None else (context, used, weekly_remaining)
    if any(type(n) is not int or n < 0 for n in counts) or used > context:
        raise ValueError("Check the token counts and whether the question fits")
    room = context - used
    return room if weekly_remaining is None else min(room, weekly_remaining)


def check_gallery_menu(*, granted, ready, shown):
    """Compare observed actions against this volunteer's grant and table availability."""
    expected = {"poster", "flipbook"}.intersection(granted, ready)
    if set(shown) != expected:
        raise ValueError("Recheck the volunteer and which drawing tables are open")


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


def check_live_preview(*, volunteer, samples, ending, temporary=False):
    """Compare running word counts and observed actions for a fictional rehearsal."""
    if not isinstance(volunteer, str) or not volunteer.strip() or type(temporary) is not bool:
        raise ValueError("Identify the volunteer and choose whether to save before starting")
    previous = (0, 0, 0)
    saw_more_words = False
    for generated, reviewed, visible in samples:
        counts = (generated, reviewed, visible)
        if any(type(n) is not int or n < old for n, old in zip(counts, previous)):
            raise ValueError("Use cumulative word counts for the same rehearsal")
        if not visible <= reviewed <= generated:
            raise ValueError("Only words reviewed together so far can appear")
        if previous[2] and generated > previous[0]:
            saw_more_words = True
        previous = counts

    if ending in (("stopped", "cleared"), ("permission_lost", "cleared")):
        return
    if not saw_more_words:
        raise ValueError("No evidence the writer kept working after the first preview")
    if previous[0] != previous[2]:
        raise ValueError("The last words never reached the reader")
    if temporary:
        if ending != ("approved", "temporary"):
            raise ValueError("A temporary draft must stay out of history")
    elif ending not in (("approved", ("saved_pair", volunteer), "saved_label"),
                        ("approved", "save_unconfirmed")):
        raise ValueError("Confirm a complete exchange for this volunteer before showing Saved")


class ClubLimits(unittest.TestCase):
    def test_quota_and_space_are_independent(self):
        for used, left, expected in [(29, 3, 3), (29, 0, 0), (29, None, 11), (35, None, 5), (40, 12, 0)]:
            with self.subTest(used=used, left=left):
                self.assertEqual(reply_room(context=40, used=used, weekly_remaining=left), expected)

    def test_invalid_counts_cannot_lift_a_limit(self):
        for used, left in [(41, None), (-1, 2), (29, -1), (29, False)]:
            with self.subTest(used=used, left=left), self.assertRaises(ValueError):
                reply_room(context=40, used=used, weekly_remaining=left)

    def test_account_switch_requires_a_fresh_menu(self):
        both = {"poster", "flipbook"}
        check_gallery_menu(granted=both, ready=both, shown=both)
        check_gallery_menu(granted={"poster"}, ready=both, shown={"poster"})
        with self.assertRaises(ValueError):
            check_gallery_menu(granted={"poster"}, ready=both, shown=both)

    def test_paused_table_and_revoked_grant(self):
        check_gallery_menu(granted={"poster"}, ready={"flipbook"}, shown=set())
        with self.assertRaises(ValueError):
            check_gallery_menu(granted={"poster"}, ready={"flipbook"}, shown={"poster"})
        check_gallery_menu(granted=set(), ready={"poster"}, shown=set())
        check_observation(allowed=False, review=None, events=["declined"])
        with self.assertRaises(ValueError):
            check_observation(allowed=False, review=None, events=["queued", "declined"])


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


class RehearsalExamples(unittest.TestCase):
    samples = [(3, 0, 0), (5, 4, 4), (8, 8, 8)]
    saved = ("approved", ("saved_pair", "Priya"), "saved_label")

    def test_reviewed_preview_then_a_saved_exchange(self):
        check_live_preview(volunteer="Priya", samples=self.samples, ending=self.saved)

    def test_revealing_a_finished_answer_slowly_does_not_count(self):
        with self.assertRaises(ValueError):
            check_live_preview(volunteer="Priya", samples=[(8, 4, 4), (8, 8, 8)], ending=self.saved)

    def test_early_word_or_missing_ending(self):
        for samples in ([(5, 4, 5), (8, 8, 8)], [(5, 4, 4), (8, 8, 7)]):
            with self.subTest(samples=samples), self.assertRaises(ValueError):
                check_live_preview(volunteer="Priya", samples=samples, ending=self.saved)

    def test_wrong_volunteer_or_premature_receipt(self):
        with self.assertRaises(ValueError):
            check_live_preview(volunteer="", samples=self.samples, ending=("approved", ("saved_pair", ""), "saved_label"))
        for ending in (("approved", ("saved_pair", "Eli"), "saved_label"),
                       ("approved", "saved_label", ("saved_pair", "Priya")),
                       ("approved", "save_unconfirmed", "saved_label")):
            with self.subTest(ending=ending), self.assertRaises(ValueError):
                check_live_preview(volunteer="Priya", samples=self.samples, ending=ending)
        check_live_preview(volunteer="Priya", samples=self.samples, ending=("approved", "save_unconfirmed"))

    def test_temporary_preview_never_creates_a_saved_pair(self):
        check_live_preview(volunteer="Priya", samples=self.samples, temporary=True, ending=("approved", "temporary"))
        with self.assertRaises(ValueError):
            check_live_preview(volunteer="Priya", samples=self.samples, temporary=True, ending=self.saved)

    def test_interruption_discards_the_preview(self):
        for reason in ("stopped", "permission_lost"):
            check_live_preview(volunteer="Priya", samples=self.samples[:-1], ending=(reason, "cleared"))
            with self.subTest(reason=reason), self.assertRaises(ValueError):
                check_live_preview(volunteer="Priya", samples=self.samples[:-1], ending=(reason, "saved_label"))


if __name__ == "__main__":
    unittest.main()
