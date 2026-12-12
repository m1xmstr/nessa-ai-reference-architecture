# SPDX-License-Identifier: Apache-2.0
"""Two paper desks, one volunteer and a stack of fictional task cards."""

import unittest


# Each number is in GiB. The volunteer keeps this much aside for ordinary use.
RESERVE = {"booth": 4, "hall": 6}
PEAK = {"rehearsal": 6, "sign": 8, "sky map": 13}


class Club:
    def __init__(self):
        self.round = 1
        self.cards = {}
        self.in_use = {}
        self.disconnected = set()

    def present(self, desk, round_number, free, *, ready):
        """Accept only a card written for the current round."""
        if round_number == self.round and desk not in self.disconnected:
            usable = ready is True and type(free) is int and free >= 0
            self.cards[desk] = free if usable else None

    def disconnect(self, desk):
        self.disconnected.add(desk)
        self.cards.pop(desk, None)
        self.in_use.pop(desk, None)

    def next_round(self):
        self.round += 1
        self.cards.clear()
        self.disconnected.clear()

    def choice(self, desk, task, *, permitted):
        """Check permission before revealing whether a desk is available."""
        if permitted is not True or task not in PEAK or desk not in RESERVE:
            return "hidden"
        if task == "rehearsal" and desk != "booth":
            return "hidden"
        if desk in self.disconnected:
            return "offline"
        free = self.cards.get(desk)
        if desk in self.in_use or free is None or free - RESERVE[desk] < PEAK[task]:
            return "unavailable"
        return "ready"

    def try_desk(self, desk, task, *, permitted):
        """Check the selected desk again just before handing over the job."""
        if self.choice(desk, task, permitted=permitted) != "ready":
            return None
        ticket = object()  # A fresh paper stub for this attempt.
        self.in_use[desk] = ticket
        return ticket

    def collect(self, desk, ticket, *, permitted):
        if ticket is None or self.in_use.get(desk) is not ticket:
            return False
        del self.in_use[desk]
        return permitted is True and self.cards.get(desk) is not None


class ClubChecks(unittest.TestCase):
    def setUp(self):
        self.club = Club()
        self.club.present("booth", 1, 10, ready=True)
        self.club.present("hall", 1, 16, ready=True)

    def test_sky_map_cannot_borrow_from_the_other_desk(self):
        for desk in ("booth", "hall"):
            self.assertIsNone(self.club.try_desk(desk, "sky map", permitted=True))
        self.assertEqual(self.club.in_use, {})

    def test_visitors_cannot_tell_whether_the_booth_is_online(self):
        for permission in (False, None, "yes"):
            self.assertEqual(self.club.choice("booth", "rehearsal", permitted=permission), "hidden")
        self.club.disconnect("booth")
        self.assertEqual(self.club.choice("booth", "rehearsal", permitted=False), "hidden")

    def test_host_can_check_again_without_starting_a_rehearsal(self):
        self.club.disconnect("booth")
        self.assertEqual(self.club.choice("booth", "rehearsal", permitted=True), "offline")
        self.club.next_round()
        self.assertEqual(self.club.choice("booth", "rehearsal", permitted=True), "unavailable")
        self.club.present("booth", 2, 10, ready=True)
        self.assertEqual(self.club.choice("booth", "rehearsal", permitted=True), "ready")
        self.assertEqual(self.club.in_use, {})

    def test_lost_selection_never_moves_a_sign_to_another_ready_desk(self):
        self.club.present("booth", 1, 12, ready=True)
        self.assertEqual(self.club.choice("booth", "sign", permitted=True), "ready")
        self.club.disconnect("booth")
        self.assertIsNone(self.club.try_desk("booth", "sign", permitted=True))
        self.assertEqual(self.club.in_use, {})
        self.assertIsNotNone(self.club.try_desk("hall", "sign", permitted=True))

    def test_two_smaller_jobs_can_run_at_the_same_time(self):
        booth = self.club.try_desk("booth", "rehearsal", permitted=True)
        hall = self.club.try_desk("hall", "sign", permitted=True)
        self.assertTrue(self.club.collect("hall", hall, permitted=True))
        self.assertTrue(self.club.collect("booth", booth, permitted=True))

    def test_recheck_memory_at_the_start(self):
        for free in (9, None, "10"):
            self.club.present("booth", 1, free, ready=True)
            self.assertIsNone(self.club.try_desk("booth", "rehearsal", permitted=True))

    def test_free_memory_alone_cannot_prove_readiness(self):
        for ready in (None, False, "maybe"):
            self.club.present("booth", 1, 10, ready=ready)
            self.assertIsNone(self.club.try_desk("booth", "rehearsal", permitted=True))

    def test_a_late_card_cannot_restore_availability(self):
        self.club.next_round()
        self.club.present("booth", 1, 10, ready=True)
        self.assertIsNone(self.club.try_desk("booth", "rehearsal", permitted=True))
        self.club.present("booth", 2, 10, ready=True)
        self.assertIsNotNone(self.club.try_desk("booth", "rehearsal", permitted=True))

    def test_a_new_card_does_not_free_a_busy_desk(self):
        first = self.club.try_desk("booth", "rehearsal", permitted=True)
        self.club.next_round()
        self.club.present("booth", 2, 10, ready=True)
        self.assertIsNone(self.club.try_desk("booth", "rehearsal", permitted=True))
        self.assertTrue(self.club.collect("booth", first, permitted=True))

    def test_offline_booth_does_not_send_private_work_to_the_hall(self):
        self.club.disconnect("booth")
        self.club.present("booth", 1, 10, ready=True)  # In transit before it left.
        self.assertIsNone(self.club.try_desk("booth", "rehearsal", permitted=True))
        self.assertIsNone(self.club.try_desk("hall", "rehearsal", permitted=True))
        self.assertEqual(self.club.in_use, {})
        self.assertIsNotNone(self.club.try_desk("hall", "sign", permitted=True))

    def test_reconnection_does_not_reopen_an_interrupted_attempt(self):
        first = self.club.try_desk("booth", "rehearsal", permitted=True)
        self.club.disconnect("booth")
        self.club.next_round()
        self.club.present("booth", 2, 10, ready=True)
        second = self.club.try_desk("booth", "rehearsal", permitted=True)
        self.assertFalse(self.club.collect("booth", first, permitted=True))
        self.assertTrue(self.club.collect("booth", second, permitted=True))

    def test_stale_completion_is_discarded(self):
        ticket = self.club.try_desk("booth", "rehearsal", permitted=True)
        self.club.next_round()
        self.assertFalse(self.club.collect("booth", ticket, permitted=True))
        self.assertEqual(self.club.in_use, {})

    def test_permission_is_needed_at_start_and_collection(self):
        self.assertIsNone(self.club.try_desk("booth", "rehearsal", permitted=False))
        ticket = self.club.try_desk("booth", "rehearsal", permitted=True)
        self.assertFalse(self.club.collect("booth", ticket, permitted=False))
        self.assertFalse(self.club.collect("booth", ticket, permitted=True))


if __name__ == "__main__":
    unittest.main()
