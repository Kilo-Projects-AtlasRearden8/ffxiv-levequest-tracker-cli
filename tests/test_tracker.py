"""Tests for levequest tracker entry logic."""

from __future__ import annotations

import unittest

from levequest_tracker.models import Delivery, Levequest, Reward, Tracker


class TestDelivery(unittest.TestCase):
    def test_mark_delivered_sets_timestamp(self):
        d = Delivery(item="Copper Ingot", quantity=5)
        self.assertFalse(d.delivered)
        self.assertIsNone(d.delivered_at)
        d.mark_delivered()
        self.assertTrue(d.delivered)
        self.assertIsNotNone(d.delivered_at)

    def test_round_trip_dict(self):
        d = Delivery(item="Copper Ingot", quantity=5, delivered=True, delivered_at="2026-01-01T00:00:00+00:00")
        self.assertEqual(Delivery.from_dict(d.to_dict()), d)


class TestLevequest(unittest.TestCase):
    def make_lv(self) -> Levequest:
        return Levequest(name="Test Leve", job="Carpenter", level=10, allowances_total=3)

    def test_allowances_remaining(self):
        lv = self.make_lv()
        self.assertEqual(lv.allowances_remaining, 3)
        lv.use_allowance(2)
        self.assertEqual(lv.allowances_remaining, 1)
        lv.use_allowance()
        self.assertEqual(lv.allowances_remaining, 0)

    def test_use_allowance_cannot_exceed_total(self):
        lv = self.make_lv()
        lv.use_allowance(10)
        self.assertEqual(lv.allowances_used, 3)
        self.assertEqual(lv.allowances_remaining, 0)

    def test_use_allowance_rejects_negative(self):
        lv = self.make_lv()
        with self.assertRaises(ValueError):
            lv.use_allowance(-1)

    def test_add_delivery_rejects_nonpositive_quantity(self):
        lv = self.make_lv()
        with self.assertRaises(ValueError):
            lv.add_delivery("Item", 0)

    def test_complete_requires_all_deliveries(self):
        lv = self.make_lv()
        lv.add_delivery("Copper Ingot", 5)
        with self.assertRaises(ValueError):
            lv.mark_complete()
        lv.deliveries[0].mark_delivered()
        lv.mark_complete()
        self.assertTrue(lv.completed)
        self.assertIsNotNone(lv.completed_at)

    def test_all_deliveries_done_empty_is_false(self):
        lv = self.make_lv()
        self.assertFalse(lv.all_deliveries_done)

    def test_round_trip_dict(self):
        lv = self.make_lv()
        lv.add_delivery("Copper Ingot", 5)
        lv.deliveries[0].mark_delivered()
        lv.use_allowance(1)
        lv.rewards.append(Reward(kind="scrip", amount=12))
        self.assertEqual(Levequest.from_dict(lv.to_dict()), lv)


class TestTracker(unittest.TestCase):
    def test_add_and_find(self):
        tracker = Tracker()
        lv = Levequest(name="Alpha", job="Blacksmith", level=20, allowances_total=2)
        tracker.add(lv)
        found = tracker.find("alpha")
        self.assertIsNotNone(found)
        self.assertEqual(found.name, "Alpha")
        self.assertIsNone(tracker.find("missing"))

    def test_remove(self):
        tracker = Tracker()
        tracker.add(Levequest(name="Alpha", job="Blacksmith", level=20, allowances_total=2))
        self.assertTrue(tracker.remove("alpha"))
        self.assertIsNone(tracker.find("alpha"))
        self.assertFalse(tracker.remove("alpha"))

    def test_pending_and_completed(self):
        tracker = Tracker()
        a = Levequest(name="A", job="Carpenter", level=10, allowances_total=1)
        b = Levequest(name="B", job="Carpenter", level=10, allowances_total=1)
        b.mark_complete() if False else None
        b.completed = True
        tracker.add(a)
        tracker.add(b)
        self.assertEqual(len(tracker.pending()), 1)
        self.assertEqual(len(tracker.completed()), 1)

    def test_total_allowances_used(self):
        tracker = Tracker()
        a = Levequest(name="A", job="Carpenter", level=10, allowances_total=3)
        a.use_allowance(2)
        b = Levequest(name="B", job="Carpenter", level=10, allowances_total=3)
        b.use_allowance(1)
        tracker.add(a)
        tracker.add(b)
        self.assertEqual(tracker.total_allowances_used(), 3)

    def test_round_trip_dict(self):
        tracker = Tracker()
        lv = Levequest(name="A", job="Carpenter", level=10, allowances_total=1)
        tracker.add(lv)
        self.assertEqual(Tracker.from_dict(tracker.to_dict()), tracker)


if __name__ == "__main__":
    unittest.main()
