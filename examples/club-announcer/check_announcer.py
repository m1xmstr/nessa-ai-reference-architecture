# SPDX-License-Identifier: Apache-2.0
"""Paper announcements. No microphone, network, voice model or real account."""

from collections import deque
from itertools import count
import re
import unittest


def reading_copy(line):
    """The club puts emphasis between double stars and footnotes after a period."""
    words = re.sub(r"\*\*([^*]+)\*\*", r"\1", line)
    return re.sub(r"(?<=\.) \[[1-9][0-9]?\]$", "", words)


class Booth:
    """A numbered ticket follows one turn from capture to the loudspeaker."""

    def __init__(self):
        self.tickets = count(1)
        self.queue = deque()
        self.heard = []
        self.close()

    def close(self):
        self.queue.clear()
        self.mode = self.ticket = None
        self.draft = ""
        self.listening = False
        self.awaiting_reply = False
        self.awaiting_transcript = False

    def enter(self, member, mode, *, consent):
        self.close()
        if member != "host" or mode not in ("dictate", "live") or consent is not True:
            return False
        self.mode = mode
        self.listening = True
        return True

    def start_turn(self):
        if not self.listening:
            raise PermissionError("The microphone is off")
        self.queue.clear()
        self.ticket = next(self.tickets)
        self.awaiting_reply = False
        self.awaiting_transcript = True
        return self.ticket

    def finish_transcript(self, ticket, words):
        if not self.awaiting_transcript or ticket != self.ticket or not words.strip():
            return False
        self.awaiting_transcript = False
        if self.mode == "dictate":
            self.close()
            self.draft = words
        else:
            self.awaiting_reply = True
        return True

    def receive(self, ticket, lines, review):
        """Review the whole notice and any changes made for the reader."""
        if not self.awaiting_reply or ticket != self.ticket:
            return False
        self.awaiting_reply = False
        frozen = tuple(lines)
        if not frozen or not all(isinstance(line, str) and line.strip() for line in frozen):
            return False
        try:
            if review(frozen) is not True or self.ticket != ticket:
                return False
            spoken = tuple(reading_copy(line) for line in frozen)
            if not all(line.strip() for line in spoken):
                return False
            if spoken != frozen and review(spoken) is not True:
                return False
        except TimeoutError:
            return False
        if self.ticket != ticket:
            return False
        self.queue.extend((ticket, line) for line in spoken)
        return True

    def play_next(self, ticket):
        """A late playback callback cannot drain a newer turn's queue."""
        if not self.queue or ticket != self.ticket or self.queue[0][0] != ticket:
            return False
        _, line = self.queue.popleft()
        self.heard.append(line)
        return True

    def read_pages(self, ticket, may_read):
        """The stand holds two cards. Ask before each page, including the last."""
        if ticket != self.ticket or not self.queue:
            return False
        for page in count(1):
            try:
                permitted = may_read(page)
            except TimeoutError:
                permitted = False
            # The host may have interrupted while we waited for permission.
            if ticket != self.ticket:
                return False
            if permitted is not True:
                self.close()
                return False
            for _ in range(2):
                if not self.play_next(ticket):
                    return False
                if not self.queue:
                    return True


def allow(lines):
    return True


class AnnouncerChecks(unittest.TestCase):
    def setUp(self):
        self.booth = Booth()
        self.booth.enter("host", "live", consent=True)

    def turn(self):
        number = self.booth.start_turn()
        self.assertTrue(self.booth.finish_transcript(number, "Where do we meet?"))
        return number

    def test_both_role_and_consent_are_required(self):
        for member, consent in (("visitor", True), ("host", False), ("host", "yes")):
            self.assertFalse(self.booth.enter(member, "live", consent=consent))
            with self.assertRaises(PermissionError):
                self.booth.start_turn()

    def test_dictation_leaves_an_editable_draft_only(self):
        self.booth.enter("host", "dictate", consent=True)
        ticket = self.turn()
        self.assertFalse(self.booth.listening)
        self.assertEqual(self.booth.draft, "Where do we meet?")
        self.assertFalse(self.booth.receive(ticket, ["Outside."], allow))

    def test_whole_notice_must_pass_before_even_the_first_line(self):
        for verdict in (False, None, "pending", 1):
            ticket = self.turn()
            self.assertFalse(self.booth.receive(ticket, ["Meet us", "on the lawn."], lambda _: verdict))
            self.assertFalse(self.booth.play_next(ticket))
        self.assertEqual(self.booth.heard, [])

    def test_review_timeout(self):
        def timeout(lines):
            raise TimeoutError
        ticket = self.turn()
        self.assertFalse(self.booth.receive(ticket, ["Use the lawn."], timeout))
        self.assertFalse(self.booth.play_next(ticket))

    def test_read_the_words_and_keep_the_printed_notice(self):
        ticket = self.turn()
        notice = ["**Meet in the hall.** [2]", "Use door [3] by the stairs."]
        checked = []

        def review(lines):
            checked.append(lines)
            return True

        self.assertTrue(self.booth.receive(ticket, notice, review))
        expected = ["Meet in the hall.", "Use door [3] by the stairs."]
        self.assertEqual(checked, [tuple(notice), tuple(expected)])
        self.assertEqual(notice[0], "**Meet in the hall.** [2]")
        self.assertTrue(self.booth.play_next(ticket))
        self.assertTrue(self.booth.play_next(ticket))
        self.assertEqual(self.booth.heard, expected)

    def test_neither_review_can_be_skipped(self):
        for denied in ("**Meet in the hall.** [2]", "Meet in the hall."):
            ticket = self.turn()
            notice = ["Welcome.", "**Meet in the hall.** [2]"]
            self.assertFalse(self.booth.receive(ticket, notice, lambda lines: denied not in lines))
            self.assertFalse(self.booth.play_next(ticket))
        self.assertFalse(self.booth.heard)

    def test_interruption_during_review_of_the_reading_copy(self):
        ticket = self.turn()

        def review(lines):
            if lines == ("Meet outside.",):
                self.booth.start_turn()
            return True

        self.assertFalse(self.booth.receive(ticket, ["**Meet outside.**"], review))
        self.assertFalse(self.booth.queue)

    def test_empty_reading_card_stops_the_whole_notice(self):
        ticket = self.turn()
        self.assertFalse(self.booth.receive(ticket, ["Welcome.", "** **"], allow))
        self.assertFalse(self.booth.play_next(ticket))

    def test_announcement_cannot_change_after_review(self):
        ticket = self.turn()
        lines = ["Bring binoculars.", "Meet at dusk."]
        self.assertTrue(self.booth.receive(ticket, lines, allow))
        lines[1] = "Changed after review."
        self.assertTrue(self.booth.play_next(ticket))
        self.assertTrue(self.booth.play_next(ticket))
        self.assertFalse(self.booth.play_next(ticket))
        self.assertEqual(self.booth.heard, ["Bring binoculars.", "Meet at dusk."])

    def test_interruption_discards_buffered_lines(self):
        first = self.turn()
        self.booth.receive(first, ["Welcome.", "Meet outside."], allow)
        self.booth.play_next(first)
        second = self.turn()
        self.booth.receive(second, ["Meet in the hall."], allow)
        self.assertFalse(self.booth.play_next(first))
        self.assertTrue(self.booth.play_next(second))
        self.assertEqual(self.booth.heard, ["Welcome.", "Meet in the hall."])

    def test_last_page_can_hold_a_single_card(self):
        ticket = self.turn()
        notice = ["**Welcome.**", "Come inside.", "Find a seat.", "Look up.", "Count the stars. [1]"]
        self.assertTrue(self.booth.receive(ticket, notice, allow))
        pages = []

        def permit(page):
            pages.append(page)
            return True

        self.assertTrue(self.booth.read_pages(ticket, permit))
        self.assertFalse(self.booth.read_pages(ticket, permit))
        self.assertEqual(pages, [1, 2, 3])
        self.assertEqual(self.booth.heard,
                         ["Welcome.", "Come inside.", "Find a seat.", "Look up.", "Count the stars."])

    def test_losing_permission_at_a_page_break_stops_the_reader(self):
        ticket = self.turn()
        self.booth.receive(ticket, ["Welcome.", "Come inside.", "Look up."], allow)
        self.assertFalse(self.booth.read_pages(ticket, lambda page: page == 1))
        self.assertEqual(self.booth.heard, ["Welcome.", "Come inside."])
        self.assertFalse(self.booth.listening)
        self.assertFalse(self.booth.queue)

    def test_missing_page_permission_keeps_the_first_card_silent(self):
        def timeout(page):
            raise TimeoutError

        for check in (timeout, lambda page: "pending"):
            self.booth.enter("host", "live", consent=True)
            ticket = self.turn()
            self.booth.receive(ticket, ["Welcome."], allow)
            self.assertFalse(self.booth.read_pages(ticket, check))
            self.assertFalse(self.booth.heard)
            self.assertFalse(self.booth.listening)

    def test_a_late_page_decision_cannot_change_a_replacement_announcement(self):
        old = self.turn()
        self.booth.receive(old, ["Welcome.", "Find a friend.", "Meet outside."], allow)

        def interrupt(page):
            if page == 1:
                return True
            new = self.turn()
            self.booth.receive(new, ["Meet in the hall."], allow)
            return False

        self.assertFalse(self.booth.read_pages(old, interrupt))
        self.assertTrue(self.booth.read_pages(self.booth.ticket, lambda page: True))
        self.assertEqual(self.booth.heard, ["Welcome.", "Find a friend.", "Meet in the hall."])

    def test_delayed_transcript_cannot_start_a_reply(self):
        old = self.booth.start_turn()
        self.booth.start_turn()
        self.assertFalse(self.booth.finish_transcript(old, "Where do we meet?"))
        self.assertFalse(self.booth.receive(old, ["Outside."], allow))

    def test_a_completed_turn_cannot_replay(self):
        ticket = self.turn()
        self.booth.receive(ticket, ["Outside."], allow)
        self.assertTrue(self.booth.play_next(ticket))
        self.assertFalse(self.booth.finish_transcript(ticket, "Where do we meet?"))
        self.assertFalse(self.booth.receive(ticket, ["Outside."], allow))
        self.assertEqual(self.booth.heard, ["Outside."])

    def test_interruption_during_review(self):
        def interrupted(lines):
            self.booth.start_turn()
            return True
        ticket = self.turn()
        self.assertFalse(self.booth.receive(ticket, ["Outside."], interrupted))
        self.assertFalse(self.booth.queue)

    def test_permission_withdrawn_during_review(self):
        def revoked(lines):
            self.booth.close()
            return True
        ticket = self.turn()
        self.assertFalse(self.booth.receive(ticket, ["Outside."], revoked))
        self.assertFalse(self.booth.queue)
        self.assertFalse(self.booth.listening)

    def test_exit_drains_output_and_turns_off_capture(self):
        ticket = self.turn()
        self.booth.receive(ticket, ["Outside."], allow)
        self.booth.close()
        self.assertFalse(self.booth.play_next(ticket))
        self.assertFalse(self.booth.listening)
        self.assertFalse(self.booth.queue)

    def test_late_answer_cannot_survive_reconnection(self):
        first = self.turn()
        self.booth.close()
        self.booth.enter("host", "live", consent=True)
        second = self.turn()
        self.assertFalse(self.booth.receive(first, ["Outside."], allow))
        self.assertTrue(self.booth.receive(second, ["Indoors."], allow))
        self.booth.play_next(second)
        self.assertEqual(self.booth.heard, ["Indoors."])


if __name__ == "__main__":
    unittest.main()
