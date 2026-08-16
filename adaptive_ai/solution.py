"""Reference answers for workbook.py. Peek only after you have tried an exercise."""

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
    in_skill,
)


@dataclass
class Attempt:
    activity_id: str
    domain: str
    skill: str
    difficulty: float
    correct: int
    total: int


@dataclass
class LearnerModel:
    ratings: dict[str, float] = field(
        default_factory=lambda: {skill: STARTING_RATING for skill in SKILLS}
    )
    placement_done: bool = False
    results: list[Attempt] = field(default_factory=list)


def predict_success(
    rating: float,
    difficulty: float,
    scale: float = RATING_SCALE,
) -> float:
    x = (rating - difficulty) / scale
    x = max(-20.0, min(20.0, x))
    return 1.0 / (1.0 + math.exp(-x))


def update_rating(
    rating: float,
    difficulty: float,
    actual: float,
    k: float = K_FACTOR,
    scale: float = RATING_SCALE,
) -> float:
    predicted = predict_success(rating, difficulty, scale)
    return rating + k * (actual - predicted)


def pick_activity(
    activities: list[Activity],
    rating: float,
    target_p: float = TARGET_SUCCESS,
) -> Activity:
    def miss(activity: Activity) -> float:
        return abs(predict_success(rating, activity.difficulty) - target_p)

    return min(activities, key=miss)


def domain_accuracy(
    results: list[Attempt],
    domain: str | None = None,
    last_n: int = 5,
) -> float:
    recent = results[-last_n:]
    if domain is not None:
        recent = [r for r in recent if r.domain == domain]
    asked = sum(r.total for r in recent)
    if asked == 0:
        return 0.5
    return sum(r.correct for r in recent) / asked


def next_domain(model: LearnerModel) -> str:
    if not model.placement_done:
        return "placement"
    recent = model.results[-5:]
    seen = {r.domain for r in recent}
    if not seen:
        return DOMAIN_ROTATION[0]
    scored = [(domain_accuracy(recent, domain, last_n=len(recent)), domain) for domain in DOMAIN_ROTATION if domain in seen]
    lowest = min(score for score, _ in scored)
    for domain in DOMAIN_ROTATION:
        if domain in seen and domain_accuracy(recent, domain, last_n=len(recent)) == lowest:
            return domain
    return DOMAIN_ROTATION[0]


def next_activity(model: LearnerModel) -> Activity:
    domain = next_domain(model)
    if domain == "placement":
        done_ids = {r.activity_id for r in model.results}
        for activity_id in PLACEMENT_QUEUE:
            if activity_id not in done_ids:
                return by_id(activity_id)
        return by_id(PLACEMENT_QUEUE[-1])

    domain_skills = []
    for activity in ACTIVITIES:
        if activity.domain == domain and activity.skill not in domain_skills:
            domain_skills.append(activity.skill)
    weakest = min(domain_skills, key=lambda skill: (model.ratings[skill], SKILLS.index(skill)))
    return pick_activity(in_skill(weakest), model.ratings[weakest])


def record_attempt(model: LearnerModel, activity: Activity, correct: int, total: int) -> LearnerModel:
    model.results.append(
        Attempt(
            activity_id=activity.id,
            domain=activity.domain,
            skill=activity.skill,
            difficulty=activity.difficulty,
            correct=correct,
            total=total,
        )
    )
    actual = (correct / total) if total else 0.0
    model.ratings[activity.skill] = update_rating(
        model.ratings[activity.skill],
        activity.difficulty,
        actual,
    )
    done_ids = {r.activity_id for r in model.results}
    if all(activity_id in done_ids for activity_id in PLACEMENT_QUEUE):
        model.placement_done = True
    return model


def daily_queue(model: LearnerModel, n: int = 3) -> list[Activity]:
    planned: list[Activity] = []
    for _ in range(n):
        activity = next_activity(model)
        planned.append(activity)
        rating = model.ratings[activity.skill]
        predicted = predict_success(rating, activity.difficulty)
        correct = round(10 * predicted)
        record_attempt(model, activity, correct, 10)
    return planned
