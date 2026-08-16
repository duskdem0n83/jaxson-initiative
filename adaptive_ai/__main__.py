"""Watch the adaptive tutor react to a simulated child named Jamie.

    python3 -m adaptive_ai
"""

from __future__ import annotations

import random
import sys

from .solution import predict_success as true_success
from .workbook import LearnerModel, next_activity, record_attempt


# Jamie's *true* skill — the model does not get this. It only sees answers.
JAMIE_TRUE = {
    "counting": 72.0,  # strong
    "addition": 28.0,  # needs support
    "sight_words": 50.0,
    "speech": 45.0,
}


def jamie_answers(skill: str, difficulty: float, rng: random.Random, total: int = 8) -> int:
    p = true_success(JAMIE_TRUE[skill], difficulty)
    return sum(1 for _ in range(total) if rng.random() < p)


def main() -> None:
    try:
        next_activity(LearnerModel())
    except NotImplementedError as exc:
        print("workbook.py still has a TODO:", exc, file=sys.stderr)
        print("Fill it in, then check:", file=sys.stderr)
        print("  python3 -m unittest adaptive_ai.test_workbook -v", file=sys.stderr)
        print("Start at Exercise 1: predict_success", file=sys.stderr)
        raise SystemExit(1) from exc

    rng = random.Random(0)
    model = LearnerModel()
    print("Adaptive tutor for Jaxson — you wrote the model in workbook.py")
    print("Jamie is strong at counting, weak at addition. The model cannot see that.")
    print("It only updates ratings from answers.\n")

    print("Starting ratings:", {k: round(v, 1) for k, v in model.ratings.items()})
    print()

    for day in range(1, 6):
        print(f"--- day {day} ---")
        for _ in range(3):
            activity = next_activity(model)
            correct = jamie_answers(activity.skill, activity.difficulty, rng)
            record_attempt(model, activity, correct, 8)
            print(
                f"  {activity.title:24}  {correct}/8  "
                f"{activity.skill} rating now {model.ratings[activity.skill]:5.1f}"
            )
        print()

    print("Learned ratings:", {k: round(v, 1) for k, v in model.ratings.items()})
    print("Jamie's true skill:", {k: round(v, 1) for k, v in JAMIE_TRUE.items()})
    print()
    print("If addition is the lowest rating, the model noticed what Jamie needs.")
    print("That is adaptive AI for this app: estimate knowledge, pick the next practice.")


if __name__ == "__main__":
    main()
