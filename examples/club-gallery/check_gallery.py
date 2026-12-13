# SPDX-License-Identifier: Apache-2.0
"""A fictional club's paper queue. The strings represent drawings, never real files."""

from collections import deque
from itertools import count
import unittest


class Gallery:
    """Single-threaded exercise. Member names stand in for verified callers."""

    pieces = {"poster": 1, "flipbook": 3}

    def __init__(self, review):
        self.review = review
        self.allowed = {"artist": {"poster", "flipbook"}, "helper": {"poster"}}
        self.accepting = set(self.pieces)
        self.numbers = count(1)
        self.line = deque()
        self.receipts = {}
        self.discarded = set()
        self.shelf = {}

    def approved(self, label):
        try:
            return bool(label) and self.review(label) is True
        except TimeoutError:
            return False

    def request(self, member, kind, description, sketch=None):
        if kind not in self.allowed.get(member, set()):
            raise PermissionError
        if kind not in self.accepting:
            raise RuntimeError(f"New {kind} orders are paused. No order was placed.")
        if not self.approved(description) or (sketch is not None and not self.approved(sketch)):
            raise ValueError("Input review incomplete")
        ticket = next(self.numbers)
        self.receipts[ticket] = (member, kind)
        self.line.append(ticket)
        return ticket

    def eligible(self, ticket):
        member, kind = self.receipts[ticket]
        return ticket not in self.discarded and kind in self.allowed[member]

    def serve_next(self, draw):
        """Draw one order. The test may cancel or withdraw access during drawing."""
        while self.line:
            ticket = self.line.popleft()
            if not self.eligible(ticket):
                continue
            _, kind = self.receipts[ticket]
            result = draw(kind)
            # A description such as "sky" has three letters but supplies no cards.
            pages = tuple(result) if isinstance(result, (list, tuple)) else ()
            complete = len(pages) == self.pieces[kind]
            reviewed = complete and self.eligible(ticket) and all(self.approved(page) for page in pages)
            # Permission can change while the reviewer is looking at the pages.
            if reviewed and self.eligible(ticket):
                self.shelf[ticket] = pages
            else:
                self.discarded.add(ticket)
            return

    def check_owner(self, member, ticket):
        if ticket not in self.receipts or self.receipts[ticket][0] != member:
            raise LookupError

    def cancel(self, member, ticket):
        self.check_owner(member, ticket)
        self.discarded.add(ticket)
        self.shelf.pop(ticket, None)

    def collect(self, member, ticket):
        self.check_owner(member, ticket)
        if not self.eligible(ticket) or ticket not in self.shelf:
            raise LookupError
        return self.shelf[ticket]


class ClubExamples(unittest.TestCase):
    def setUp(self):
        # These labels stand in for decisions made by a separate reviewer.
        self.gallery = Gallery(lambda label: label in {"moonrise", "sketch", "east", "high", "west"})
        self.pages = ("east", "high", "west")

    def test_reviewed_orders_stay_in_order(self):
        first = self.gallery.request("helper", "poster", "moonrise", sketch="sketch")
        second = self.gallery.request("artist", "flipbook", "moonrise")
        self.gallery.serve_next(lambda kind: ["high"])
        self.assertEqual(self.gallery.collect("helper", first), ("high",))
        with self.assertRaises(LookupError):
            self.gallery.collect("artist", second)
        self.gallery.serve_next(lambda kind: self.pages)
        self.assertEqual(self.gallery.collect("artist", second), self.pages)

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
