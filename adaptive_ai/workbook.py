"""YOUR code: an adaptive tutor for the Jaxson app.

This is the AI your app actually needs. It does not write sentences.
It answers: "what should this child practice next, and how hard?"

After each exercise:

    python3 -m unittest adaptive_ai.test_workbook.Exercise1Predict -v
    python3 -m unittest adaptive_ai.test_workbook -v

Then:

    python3 -m adaptive_ai

Do not open solution.py until you have tried the exercise.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from .catalog import (
    ACTIVITIES,
    DOMAIN_ROTATION,
    K_FACTOR,
    PLACEMENT_QUEUE,
    RATING_SCALE,
    SKILLS,
    STARTING_RATING,
    TARGET_SUCCESS,
    Activity,
    by_id,
    in_domain,
    in_skill,
)


@dataclass
class Attempt:
    """One finished activity, same shape as the platform client's ActivityResult."""

    activity_id: str
    domain: str
    skill: str
    difficulty: float
    correct: int
    total: int


@dataclass
class LearnerModel:
    """Per-skill ratings plus the session history the path engine reads."""

    ratings: dict[str, float] = field(
        default_factory=lambda: {skill: STARTING_RATING for skill in SKILLS}
    )
    placement_done: bool = False
    results: list[Attempt] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Exercise 1 — predict success
# ---------------------------------------------------------------------------
#
# The model’s only “intelligence” is a probability:
#
#   P(correct) = 1 / (1 + exp(-(rating - difficulty) / scale))
#
# If rating == difficulty, P should be 0.5.
# If rating is much higher than difficulty, P should be close to 1.
#
# Clip the exponent to [-20, 20] so exp() never explodes.


def predict_success(
    rating: float,
    difficulty: float,
    scale: float = RATING_SCALE,
) -> float:
    """Return P(this learner gets this item right), a number in (0, 1)."""
    raise NotImplementedError("Exercise 1: predict_success")


# ---------------------------------------------------------------------------
# Exercise 2 — update the rating (Elo-style)
# ---------------------------------------------------------------------------
#
# After an attempt:
#
#   new_rating = old_rating + K * (actual - predicted)
#
# ``actual`` is 1.0 for a perfect round, 0.0 for none correct, or
# correct/total for a mixed round (e.g. 6/10 → 0.6).
# If they did better than the model expected, the rating goes up.


def update_rating(
    rating: float,
    difficulty: float,
    actual: float,
    k: float = K_FACTOR,
    scale: float = RATING_SCALE,
) -> float:
    """Return the updated skill rating. ``actual`` is 0.0–1.0 (fraction correct)."""
    raise NotImplementedError("Exercise 2: update_rating")


# ---------------------------------------------------------------------------
# Exercise 3 — pick an activity in the Goldilocks zone
# ---------------------------------------------------------------------------
#
# Kids learn fastest near ~70% success (not too easy, not too hard).
# Among the given activities, pick the one whose predict_success(rating, difficulty)
# is closest to TARGET_SUCCESS (0.7).
#
# If two are equally close, pick the one that appears first in the list.


def pick_activity(
    activities: list[Activity],
    rating: float,
    target_p: float = TARGET_SUCCESS,
) -> Activity:
    """Return the activity whose predicted success is closest to target_p."""
    raise NotImplementedError("Exercise 3: pick_activity")


# ---------------------------------------------------------------------------
# Exercise 4 — domain accuracy from recent results
# ---------------------------------------------------------------------------
#
# Look at the last `last_n` attempts (or only those in `domain` if given).
# Accuracy = total correct / total questions.
# If there are no matching attempts, return 0.5 (we do not know yet).


def domain_accuracy(
    results: list[Attempt],
    domain: str | None = None,
    last_n: int = 5,
) -> float:
    """Return accuracy in [0, 1] for recent attempts."""
    raise NotImplementedError("Exercise 4: domain_accuracy")


# ---------------------------------------------------------------------------
# Exercise 5 — next domain (Jaxson spec §3.4)
# ---------------------------------------------------------------------------
#
# Priority:
#   1. If placement is not done, return "placement"
#   2. Else among domains that appear in the last 5 results, return the
#      lowest domain_accuracy. Ties: the one that appears first in
#      DOMAIN_ROTATION.
#   3. If there are no results yet (but placement is done), return
#      DOMAIN_ROTATION[0] ("math")


def next_domain(model: LearnerModel) -> str:
    """Return 'placement' or a domain name: math, literacy, or speech."""
    raise NotImplementedError("Exercise 5: next_domain")


# ---------------------------------------------------------------------------
# Exercise 6 — next activity for this learner
# ---------------------------------------------------------------------------
#
#   If next_domain is "placement":
#       return the first PLACEMENT_QUEUE activity whose id is not already
#       in model.results. If all placement activities are done, return the
#       last one anyway (the caller will mark placement_done).
#
#   Otherwise:
#       take ACTIVITIES in that domain
#       among those, find the skill with the lowest model.ratings[skill]
#       (ties: first skill in SKILLS)
#       return pick_activity(in_skill(that_skill), model.ratings[that_skill])


def next_activity(model: LearnerModel) -> Activity:
    """Return the single best next activity for this learner."""
    raise NotImplementedError("Exercise 6: next_activity")


# ---------------------------------------------------------------------------
# Exercise 7 — record an attempt (this is what the app calls after a round)
# ---------------------------------------------------------------------------
#
# 1. Build an Attempt from the activity + correct/total
# 2. Append it to model.results
# 3. actual = correct / total  (0.0 if total is 0)
# 4. Write update_rating(...) into model.ratings[activity.skill]
# 5. If every PLACEMENT_QUEUE id now appears in results, set placement_done True
#
# Return the updated model (you may mutate it and return the same object).


def record_attempt(model: LearnerModel, activity: Activity, correct: int, total: int) -> LearnerModel:
    """Update ratings, history, and placement flag after one activity."""
    raise NotImplementedError("Exercise 7: record_attempt")


# ---------------------------------------------------------------------------
# Exercise 8 — daily queue (a 5–10 minute session)
# ---------------------------------------------------------------------------
#
# Return `n` activities. For a real session we would record results between
# picks. Here, after each pick, pretend the child scored `total=10` with
# `correct = round(10 * predict_success(rating, difficulty))` using the
# CURRENT rating, call record_attempt, then pick again.
#
# That way the queue can adapt inside one session (e.g. placement then math).


def daily_queue(model: LearnerModel, n: int = 3) -> list[Activity]:
    """Return n planned activities, updating the model as you go."""
    raise NotImplementedError("Exercise 8: daily_queue")


# Re-export names tests and the demo import.
__all__ = [
    "Attempt",
    "LearnerModel",
    "daily_queue",
    "domain_accuracy",
    "next_activity",
    "next_domain",
    "pick_activity",
    "predict_success",
    "record_attempt",
    "update_rating",
]
