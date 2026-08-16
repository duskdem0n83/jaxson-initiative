"""Sanity checks for the reference solution (not the file you should edit)."""

from __future__ import annotations

import unittest

from adaptive_ai.catalog import PLACEMENT_QUEUE, STARTING_RATING, by_id, in_skill
from adaptive_ai.solution import (
    Attempt,
    LearnerModel,
    daily_queue,
    domain_accuracy,
    next_activity,
    next_domain,
    pick_activity,
    predict_success,
    record_attempt,
    update_rating,
)


class PredictTests(unittest.TestCase):
    def test_equal_is_half(self) -> None:
        self.assertAlmostEqual(predict_success(50.0, 50.0), 0.5, places=5)

    def test_monotonic(self) -> None:
        self.assertGreater(predict_success(60.0, 40.0), predict_success(40.0, 60.0))


class UpdateTests(unittest.TestCase):
    def test_correct_raises(self) -> None:
        self.assertAlmostEqual(update_rating(50.0, 50.0, 1.0, 8.0), 54.0, places=5)

    def test_wrong_lowers(self) -> None:
        self.assertAlmostEqual(update_rating(50.0, 50.0, 0.0, 8.0), 46.0, places=5)


class PickTests(unittest.TestCase):
    def test_target_07(self) -> None:
        self.assertEqual(pick_activity(in_skill("counting"), 40.0, 0.7).id, "counting-1-5")

    def test_target_05(self) -> None:
        self.assertEqual(pick_activity(in_skill("counting"), 40.0, 0.5).id, "counting-1-10")


class AccuracyTests(unittest.TestCase):
    def test_empty(self) -> None:
        self.assertAlmostEqual(domain_accuracy([]), 0.5)

    def test_math_window(self) -> None:
        results = [
            Attempt("a", "math", "counting", 20, 10, 10),
            Attempt("b", "literacy", "sight_words", 30, 0, 10),
            Attempt("c", "math", "addition", 35, 5, 10),
        ]
        self.assertAlmostEqual(domain_accuracy(results, "math", 5), 0.75)


class PathTests(unittest.TestCase):
    def test_needs_placement(self) -> None:
        self.assertEqual(next_domain(LearnerModel()), "placement")

    def test_lowest_domain(self) -> None:
        model = LearnerModel(placement_done=True)
        model.results = [
            Attempt("counting-1-5", "math", "counting", 20, 9, 10),
            Attempt("sight-preprimer", "literacy", "sight_words", 30, 2, 10),
            Attempt("addition-within-5", "math", "addition", 35, 8, 10),
        ]
        self.assertEqual(next_domain(model), "literacy")

    def test_weakest_skill(self) -> None:
        model = LearnerModel(placement_done=True)
        model.ratings["counting"] = 80.0
        model.ratings["addition"] = 20.0
        model.results = [Attempt("counting-1-5", "math", "counting", 20, 10, 10)]
        self.assertEqual(next_activity(model).skill, "addition")


class RecordAndQueueTests(unittest.TestCase):
    def test_record_raises_on_success(self) -> None:
        model = LearnerModel()
        record_attempt(model, by_id("counting-1-10"), 10, 10)
        self.assertGreater(model.ratings["counting"], STARTING_RATING)

    def test_placement_flag(self) -> None:
        model = LearnerModel()
        for activity_id in PLACEMENT_QUEUE:
            record_attempt(model, by_id(activity_id), 7, 10)
        self.assertTrue(model.placement_done)

    def test_daily_queue_is_placement(self) -> None:
        model = LearnerModel()
        queue = daily_queue(model, 3)
        self.assertEqual([a.id for a in queue], list(PLACEMENT_QUEUE))
