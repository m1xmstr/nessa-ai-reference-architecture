# SPDX-License-Identifier: Apache-2.0
"""A fictional club's paper queue. The strings represent drawings, never real files."""

from collections import deque
from itertools import count
import unittest


# The reviewer checked the whole card and found only a visible face.
FACE_ONLY = object()


class Gallery:
    """Single-threaded exercise. Member names stand in for verified callers."""

    pieces = {"poster": 1, "flipbook": 3}

    def __init__(self, review):
        self.review = review
        self.allowed = {
            "artist": {"poster", "flipbook"},
            "illustrator": {"poster", "flipbook"},
            "helper": {"poster"},
        }
        self.accepting = set(self.pieces)
        self.numbers = count(1)
        self.line = deque()
        self.receipts = {}
        self.discarded = set()
        self.envelopes = {}
        self.shelf = {}
        self.views = {}

    def verdict(self, label):
        try:
            return bool(label) and self.review(label)
        except TimeoutError:
            return False

    def approved(self, label):
        return self.verdict(label) is True

    @staticmethod
    def order_note(kind, description, sketch=None):
        # The club offers two anonymous subjects on its printed order form.
        if kind == "flipbook" and sketch is None and description in ("cyclist", "dancer"):
            return "If a face is the only issue, the artist will automatically draw one wider view."

    def request(self, member, kind, description, sketch=None):
        if kind not in self.allowed.get(member, set()):
            raise PermissionError
        if kind not in self.accepting:
            raise RuntimeError(f"New {kind} orders are paused. No order was placed.")
        if not self.approved(description) or (sketch is not None and not self.approved(sketch)):
            raise ValueError("Input review incomplete")
        ticket = next(self.numbers)
        self.receipts[ticket] = (member, kind)
        if self.order_note(kind, description, sketch):
            self.views[ticket] = "wide flipbook"
        self.line.append(ticket)
        return ticket

    def eligible(self, ticket):
        member, kind = self.receipts[ticket]
        return ticket not in self.discarded and kind in self.allowed.get(member, set())

    def draw_next(self, draw):
        """Place a complete set of cards in a sealed envelope for the reviewer."""
        while self.line:
            ticket = self.line.popleft()
            if not self.eligible(ticket):
                continue
            _, kind = self.receipts[ticket]
            result = draw(self.views.get(ticket, kind))
            # A description such as "sky" has three letters but supplies no cards.
            pages = tuple(result) if isinstance(result, (list, tuple)) else ()
            if len(pages) == self.pieces[kind] and self.eligible(ticket):
                self.envelopes[ticket] = pages
            else:
                self.discarded.add(ticket)
            return ticket

    def review_order(self, ticket):
        """Review one envelope. A late or repeated call cannot reopen an order."""
        pages = self.envelopes.pop(ticket, None)
        if pages is None:
            return
        if not self.eligible(ticket):
            self.discarded.add(ticket)
            return
        # Check every card. A face on one cannot excuse a missing or failed review on another.
        problems = [v for v in map(self.verdict, pages) if v is not True]
        if not self.eligible(ticket):
            self.discarded.add(ticket)
        elif not problems:
            self.shelf[ticket] = pages
        elif self.views.get(ticket) == "wide flipbook" and all(v is FACE_ONLY for v in problems):
            self.views[ticket] = "wider flipbook"
            self.line.append(ticket)
        else:
            self.discarded.add(ticket)

    def serve_next(self, draw):
        """For exercises where the reviewer is already at the table."""
        ticket = self.draw_next(draw)
        if ticket is not None:
            self.review_order(ticket)

    def check_owner(self, member, ticket):
        if ticket not in self.receipts or self.receipts[ticket][0] != member:
            raise LookupError

    def cancel(self, member, ticket):
        self.check_owner(member, ticket)
        self.discarded.add(ticket)
        self.envelopes.pop(ticket, None)
        self.shelf.pop(ticket, None)

    def collect(self, member, ticket):
        self.check_owner(member, ticket)
        if not self.eligible(ticket) or ticket not in self.shelf:
            raise LookupError
        return self.shelf[ticket]


class ClubExamples(unittest.TestCase):
    def setUp(self):
        # These labels stand in for decisions made by a separate reviewer.
        self.gallery = Gallery(lambda label: label in {"moonrise", "moonset", "sketch", "east", "high", "west"})
        self.pages = ("east", "high", "west")

    def figure_review(self, label):
        if label == "offline":
            raise TimeoutError
        if label == "face":
            return FACE_ONLY
        return label in ("cyclist", "dancer", "portrait", "sketch", *self.pages)

    def test_one_disclosed_wider_view_on_the_same_receipt(self):
        gallery = Gallery(self.figure_review)
        self.assertIn("one wider view", gallery.order_note("flipbook", "cyclist"))
        ticket = gallery.request("artist", "flipbook", "cyclist")
        gallery.serve_next(lambda _: ["east", "face", "west"])
        gallery.review_order(ticket)  # A duplicate call cannot queue a third drawing.
        self.assertEqual(list(gallery.line), [ticket])
        self.assertFalse(gallery.envelopes)
        with self.assertRaises(LookupError):
            gallery.collect("artist", ticket)

        def redraw(instructions):
            self.assertEqual(instructions, "wider flipbook")
            return self.pages

        self.assertEqual(gallery.draw_next(redraw), ticket)
        self.assertFalse(gallery.shelf)
        gallery.review_order(ticket)
        self.assertEqual(gallery.collect("artist", ticket), self.pages)
        with self.assertRaises(LookupError):
            gallery.collect("illustrator", ticket)

    def test_a_second_face_ends_the_order(self):
        gallery = Gallery(self.figure_review)
        ticket = gallery.request("artist", "flipbook", "dancer")
        for _ in range(2):
            gallery.serve_next(lambda _: ["face", "high", "west"])
        self.assertIn(ticket, gallery.discarded)
        self.assertFalse(gallery.line or gallery.shelf)

    def test_no_second_drawing_for_sketch_portrait_or_other_review_problem(self):
        for subject, sketch, last in [("cyclist", "sketch", "west"), ("portrait", None, "west"),
                                      ("cyclist", None, "unsafe"), ("cyclist", None, "offline")]:
            with self.subTest(subject=subject, sketch=sketch, last=last):
                gallery = Gallery(self.figure_review)
                ticket = gallery.request("artist", "flipbook", subject, sketch)
                gallery.serve_next(lambda _: ["face", "high", last])
                self.assertIn(ticket, gallery.discarded)
                self.assertFalse(gallery.line or gallery.shelf)

    def test_cancel_or_expiry_stops_the_second_drawing(self):
        for action in ("cancel", "expire"):
            with self.subTest(action=action):
                gallery = Gallery(self.figure_review)
                ticket = gallery.request("artist", "flipbook", "cyclist")
                gallery.serve_next(lambda _: ["east", "face", "west"])
                self.assertEqual(list(gallery.line), [ticket])
                if action == "cancel":
                    gallery.cancel("artist", ticket)
                else:
                    gallery.allowed["artist"].clear()
                gallery.serve_next(lambda _: self.fail("Permission ended"))
                self.assertFalse(gallery.shelf or gallery.envelopes)

    def test_reviewed_orders_stay_in_order(self):
        first = self.gallery.request("helper", "poster", "moonrise", sketch="sketch")
        second = self.gallery.request("artist", "flipbook", "moonrise")
        self.gallery.serve_next(lambda kind: ["high"])
        self.assertEqual(self.gallery.collect("helper", first), ("high",))
        with self.assertRaises(LookupError):
            self.gallery.collect("artist", second)
        self.gallery.serve_next(lambda kind: self.pages)
        self.assertEqual(self.gallery.collect("artist", second), self.pages)

    def test_delayed_reviews_can_finish_out_of_order(self):
        first = self.gallery.request("artist", "flipbook", "moonrise")
        second = self.gallery.request("illustrator", "flipbook", "moonset")
        self.gallery.draw_next(lambda _: self.pages)
        self.gallery.draw_next(lambda _: self.pages[::-1])
        self.assertFalse(self.gallery.shelf)
        with self.assertRaises(LookupError):
            self.gallery.collect("artist", first)
        with self.assertRaises(LookupError):
            self.gallery.cancel("artist", second)

        self.gallery.review_order(second)
        self.assertEqual(self.gallery.collect("illustrator", second), self.pages[::-1])
        with self.assertRaises(LookupError):
            self.gallery.collect("artist", second)
        self.assertNotIn(first, self.gallery.shelf)
        self.gallery.review_order(first)
        self.assertEqual(self.gallery.collect("artist", first), self.pages)

    def test_withdrawal_while_waiting_for_review(self):
        for member, action in (("artist", "cancel"), ("illustrator", "revoke")):
            with self.subTest(action=action):
                ticket = self.gallery.request(member, "flipbook", "moonrise")
                self.gallery.draw_next(lambda _: self.pages)
                if action == "cancel":
                    self.gallery.cancel(member, ticket)
                else:
                    del self.gallery.allowed[member]
                self.gallery.review_order(ticket)
                self.assertNotIn(ticket, self.gallery.envelopes)
                self.assertNotIn(ticket, self.gallery.shelf)

    def test_cancel_as_the_last_card_is_approved(self):
        ticket = self.gallery.request("artist", "flipbook", "moonrise")
        self.gallery.draw_next(lambda _: self.pages)

        def reviewer(page):
            if page == "west":
                self.gallery.cancel("artist", ticket)
            return True

        self.gallery.review = reviewer
        self.gallery.review_order(ticket)
        self.gallery.review_order(ticket)
        self.assertNotIn(ticket, self.gallery.envelopes)
        self.assertNotIn(ticket, self.gallery.shelf)

    def test_activity_permissions(self):
        for member, kind in [("guest", "poster"), ("helper", "flipbook"), ("artist", "unknown")]:
            with self.subTest(member=member, kind=kind), self.assertRaises(PermissionError):
                self.gallery.request(member, kind, "moonrise")
        self.assertFalse(self.gallery.line)

    def test_description_and_sketch_checks(self):
        for description, sketch in [("unreviewed", None), ("moonrise", "unreviewed")]:
            with self.subTest(sketch=sketch), self.assertRaises(ValueError):
                self.gallery.request("artist", "poster", description, sketch)
        self.assertFalse(self.gallery.line)

    def test_one_bad_page_holds_every_page(self):
        for kind, pages in [("poster", ["unreviewed"]), ("flipbook", ["east", "unreviewed", "west"])]:
            with self.subTest(kind=kind):
                ticket = self.gallery.request("artist", kind, "moonrise")
                self.gallery.serve_next(lambda _: pages)
                self.assertNotIn(ticket, self.gallery.shelf)

    def test_wrong_page_count(self):
        for pages in [(), self.pages[:2], self.pages * 2]:
            with self.subTest(pages=pages):
                ticket = self.gallery.request("artist", "flipbook", "moonrise")
                self.gallery.serve_next(lambda _: pages)
                self.assertNotIn(ticket, self.gallery.shelf)

    def test_prose_cannot_fill_a_flipbook_order(self):
        gallery = Gallery(lambda _: True)
        ticket = gallery.request("artist", "flipbook", "moonrise")
        gallery.serve_next(lambda _: "sky")
        with self.assertRaises(LookupError):
            gallery.collect("artist", ticket)

    def test_closed_drawing_table_still_allows_private_pickup(self):
        ticket = self.gallery.request("artist", "flipbook", "moonrise")
        self.gallery.serve_next(lambda _: self.pages)
        self.gallery.accepting.remove("flipbook")
        with self.assertRaisesRegex(RuntimeError, "No order was placed"):
            self.gallery.request("artist", "flipbook", "moonrise")
        self.assertFalse(self.gallery.line)
        self.assertEqual(self.gallery.collect("artist", ticket), self.pages)
        with self.assertRaises(LookupError):
            self.gallery.collect("helper", ticket)
        self.gallery.allowed["artist"].remove("flipbook")
        with self.assertRaises(LookupError):
            self.gallery.collect("artist", ticket)

    def test_review_unavailable(self):
        def offline(_):
            raise TimeoutError

        for reviewer in [offline, lambda _: None]:
            gallery = Gallery(self.gallery.review)
            ticket = gallery.request("helper", "poster", "moonrise")
            gallery.review = reviewer
            gallery.serve_next(lambda _: ["east"])
            self.assertNotIn(ticket, gallery.shelf)

    def test_only_owner_can_cancel_or_collect(self):
        ticket = self.gallery.request("helper", "poster", "moonrise")
        with self.assertRaises(LookupError):
            self.gallery.cancel("artist", ticket)
        self.gallery.serve_next(lambda _: ["west"])
        with self.assertRaises(LookupError):
            self.gallery.collect("artist", ticket)
        self.assertEqual(self.gallery.collect("helper", ticket), ("west",))

    def test_queued_withdrawals_skip_drawing(self):
        ticket = self.gallery.request("artist", "poster", "moonrise")
        self.gallery.request("artist", "flipbook", "moonrise")
        self.gallery.cancel("artist", ticket)
        self.gallery.allowed["artist"].remove("flipbook")
        self.gallery.serve_next(lambda _: self.fail("Unexpected drawing"))

    def test_late_results_stay_cancelled(self):
        ticket = self.gallery.request("artist", "flipbook", "moonrise")

        def late_result(_):
            self.gallery.cancel("artist", ticket)
            return self.pages

        self.gallery.serve_next(late_result)
        self.assertNotIn(ticket, self.gallery.shelf)

    def test_revocation_during_review(self):
        ticket = self.gallery.request("artist", "poster", "moonrise")

        def final_review(_):
            self.gallery.allowed["artist"].clear()
            return True

        self.gallery.review = final_review
        self.gallery.serve_next(lambda _: ["east"])
        self.assertNotIn(ticket, self.gallery.shelf)

    def test_permission_checked_again_at_pickup(self):
        ticket = self.gallery.request("artist", "poster", "moonrise")
        self.gallery.serve_next(lambda _: ["east"])
        self.gallery.allowed["artist"].clear()
        with self.assertRaises(LookupError):
            self.gallery.collect("artist", ticket)


if __name__ == "__main__":
    unittest.main()
