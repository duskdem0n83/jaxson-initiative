# Adaptive AI for the Jaxson app

You write this. It is the model your platform actually needs.

A chatbot (the tiny LLM in `tiny_llm/`) predicts the next *character*.
This tutor predicts the next *practice*: what Jamie should do, and how hard.

That is Epic E5 in `docs/spec.md`: placement, then the weakest domain, then a daily queue.

## Files

| File | What you do |
| --- | --- |
| **`workbook.py`** | **Edit this.** Each `raise NotImplementedError` is one exercise. |
| `catalog.py` | Jaxson activities and difficulties. Read it; do not edit. |
| `test_workbook.py` | Run after each exercise. Skips unfinished work. |
| `solution.py` | Answers. Open only after you have tried. |

No numpy. No GPU. Standard library only.

## The idea

Keep a **rating** per skill (`counting`, `addition`, `sight_words`, `speech`), starting at 40.

1. **Predict** `P(correct)` from `(rating - difficulty)`.
2. **Update** the rating after each round: surprise in the right direction raises it.
3. **Pick** the activity whose predicted success is closest to 70% (Goldilocks zone).
4. **Path** follows the spec: placement first, then the lowest recent domain, then the weakest skill in that domain.

The model never sees a “true skill number”. It only sees answers. Over a few sessions the ratings move toward what the child can actually do.

## Setup

From the **repo root**:

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise1Predict -v
```

## Exercises

Do them in order.

### 1. Predict success

Sigmoid: `1 / (1 + exp(-(rating - difficulty) / 10))`. Equal rating and difficulty → `0.5`.

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise1Predict -v
```

### 2. Update rating

`new = old + K * (actual - predicted)` with `K = 8`. `actual` is the fraction correct (`1.0`, `0.0`, or `6/10`).

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise2Update -v
```

### 3. Pick an activity

Among a list, choose the item whose predicted success is closest to `0.7`.

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise3Pick -v
```

### 4. Domain accuracy

`correct / total` on the last 5 attempts, optionally filtered by domain. Empty → `0.5`.

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise4Accuracy -v
```

### 5. Next domain (spec §3.4)

1. Placement if not finished  
2. Lowest-accuracy domain in the last 5 results  
3. Otherwise `math`

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise5Domain -v
```

### 6. Next activity

Placement queue, or weakest skill in the chosen domain + Goldilocks pick.

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise6NextActivity -v
```

### 7. Record an attempt

This is the function the React app would call after a round. Update history, rating, and `placement_done`.

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise7Record -v
```

### 8. Daily queue

Three activities for a 5–10 minute session. After each pick, simulate a round and record it so the next pick can adapt.

```bash
python3 -m unittest adaptive_ai.test_workbook.Exercise8Queue -v
python3 -m adaptive_ai
```

The demo simulates Jamie (strong counting, weak addition). If your model works, addition becomes the lowest rating.

## How this plugs into the app later

The platform client already stores `ActivityResult` (`src/types/index.ts`). `record_attempt` is the same event. Later you can port these functions to TypeScript and drive the home-screen “Start Learning” button from `next_activity` / `daily_queue` (backlog JI-019, JI-020).

## All tests

```bash
python3 -m unittest adaptive_ai.test_workbook -v
python3 -m unittest adaptive_ai.test_solution -v
```
