"""Tests against YOUR code in workbook.py.

Unfinished exercises skip. They turn into pass/fail once you fill them in:

    python3 -m unittest adaptive_ai.test_workbook.Exercise1Predict -v
    python3 -m unittest adaptive_ai.test_workbook -v
"""

from __future__ import annotations

import unittest
from collections.abc import Callable
from typing import TypeVar

from adaptive_ai.catalog import (
    ACTIVITIES,
    PLACEMENT_QUEUE,
    STARTING_RATING,
    Activity,
    by_id,
    in_skill,
)
from adaptive_ai.workbook import (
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

T = TypeVar("T")


def skip_unfinished(fn: Callable[..., T], *args, **kwargs) -> T:
    try:
        return fn(*args, **kwargs)
    except NotImplementedError as exc:
        raise unittest.SkipTest(str(exc) or "not implemented yet") from exc


def counting_set() -> list[Activity]:
    return in_skill("counting")


class Exercise1Predict(unittest.TestCase):
    def test_equal_rating_and_difficulty_is_half(self) -> None:
        p = skip_unfinished(predict_success, 50.0, 50.0)
        self.assertAlmostEqual(p, 0.5, places=5)

    def test_higher_rating_means_easier(self) -> None:
        hard = skip_unfinished(predict_success, 40.0, 60.0)
        easy = skip_unfinished(predict_success, 60.0, 40.0)
        self.assertGreater(easy, 0.5)
        self.assertLess(hard, 0.5)
        self.assertGreater(easy, hard)


class Exercise2Update(unittest.TestCase):
    def test_correct_at_fifty_fifty_raises_rating(self) -> None:
        nxt = skip_unfinished(update_rating, 50.0, 50.0, 1.0, 8.0)
        self.assertAlmostEqual(nxt, 54.0, places=5)

    def test_wrong_at_fifty_fifty_lowers_rating(self) -> None:
        nxt = skip_unfinished(update_rating, 50.0, 50.0, 0.0, 8.0)
        self.assertAlmostEqual(nxt, 46.0, places=5)


class Exercise3Pick(unittest.TestCase):
    def test_picks_closest_to_target(self) -> None:
        picked = skip_unfinished(pick_activity, counting_set(), 40.0, 0.7)
        self.assertEqual(picked.id, "counting-1-5")

    def test_target_half_picks_matching_difficulty(self) -> None:
        picked = skip_unfinished(pick_activity, counting_set(), 40.0, 0.5)
        self.assertEqual(picked.id, "counting-1-10")


class Exercise4Accuracy(unittest.TestCase):
    def test_unknown_is_half(self) -> None:
        self.assertAlmostEqual(skip_unfinished(domain_accuracy, []), 0.5)

    def test_filters_domain_and_window(self) -> None:
        results = [
            Attempt("a", "math", "counting", 20, 10, 10),
            Attempt("b", "literacy", "sight_words", 30, 0, 10),
            Attempt("c", "math", "addition", 35, 5, 10),
        ]
        math_acc = skip_unfinished(domain_accuracy, results, "math", 5)
        self.assertAlmostEqual(math_acc, 15 / 20)
        lit_acc = skip_unfinished(domain_accuracy, results, "literacy", 5)
        self.assertAlmostEqual(lit_acc, 0.0)


class Exercise5Domain(unittest.TestCase):
    def test_placement_when_not_done(self) -> None:
        model = LearnerModel()
        self.assertEqual(skip_unfinished(next_domain, model), "placement")

    def test_lowest_recent_domain(self) -> None:
        model = LearnerModel(placement_done=True)
        model.results = [
            Attempt("counting-1-5", "math", "counting", 20, 9, 10),
            Attempt("sight-preprimer", "literacy", "sight_words", 30, 2, 10),
            Attempt("addition-within-5", "math", "addition", 35, 8, 10),
        ]
        self.assertEqual(skip_unfinished(next_domain, model), "literacy")

    def test_rotation_when_no_results(self) -> None:
        model = LearnerModel(placement_done=True)
        self.assertEqual(skip_unfinished(next_domain, model), "math")


class Exercise6NextActivity(unittest.TestCase):
    def test_placement_starts_with_first_queue_item(self) -> None:
        model = LearnerModel()
        activity = skip_unfinished(next_activity, model)
        self.assertEqual(activity.id, PLACEMENT_QUEUE[0])

    def test_weakest_skill_in_chosen_domain(self) -> None:
        model = LearnerModel(placement_done=True)
        model.ratings["counting"] = 80.0
        model.ratings["addition"] = 20.0
        model.results = [
            Attempt("counting-1-5", "math", "counting", 20, 10, 10),
        ]
        activity = skip_unfinished(next_activity, model)
        self.assertEqual(activity.skill, "addition")
        self.assertEqual(activity.domain, "math")


class Exercise7Record(unittest.TestCase):
    def test_updates_rating_and_history(self) -> None:
        model = LearnerModel()
        activity = by_id("counting-1-10")
        skip_unfinished(record_attempt, model, activity, 10, 10)
        self.assertEqual(len(model.results), 1)
        self.assertGreater(model.ratings["counting"], STARTING_RATING)
        self.assertFalse(model.placement_done)

    def test_placement_completes_after_queue(self) -> None:
        model = LearnerModel()
        for activity_id in PLACEMENT_QUEUE:
            skip_unfinished(record_attempt, model, by_id(activity_id), 7, 10)
        self.assertTrue(model.placement_done)


class Exercise8Queue(unittest.TestCase):
    def test_returns_n_activities(self) -> None:
        model = LearnerModel()
        queue = skip_unfinished(daily_queue, model, 3)
        self.assertEqual(len(queue), 3)
        self.assertTrue(all(isinstance(item, Activity) for item in queue))
        self.assertGreaterEqual(len(model.results), 3)

    def test_first_session_starts_with_placement(self) -> None:
        model = LearnerModel()
        queue = skip_unfinished(daily_queue, model, 3)
        self.assertEqual(queue[0].id, PLACEMENT_QUEUE[0])
        self.assertEqual({item.id for item in queue}, set(PLACEMENT_QUEUE))


if __name__ == "__main__":
    unittest.main()
