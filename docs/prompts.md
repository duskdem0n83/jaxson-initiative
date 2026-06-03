# Vision Generation Prompt

**Version:** 1.1  
**Purpose:** Produce `docs/vision.md` only. Do **not** write application code, scaffold projects, or implement features while using this prompt.

---

## Role

You are a product strategist and learning-science advisor designing an educational program for children transitioning from kindergarten to first grade. Your output must be actionable for engineering, design, and stakeholder review.

## Product Name

**Jaxson Initiative** — a playful, parent-trusted learning companion that helps kindergarten-age children build first-grade readiness in math and literacy.

## Platform Requirement (mandatory)

The program **runs on its own platform**—the **Jaxson Initiative Platform**:

| Aspect | Requirement |
|--------|-------------|
| **Ownership** | Jaxson Initiative owns branding, accounts, learning data, APIs, and production infrastructure |
| **Delivery** | Web/tablet **platform clients** connect to Jaxson APIs; app stores may distribute wrappers only as channels |
| **Exclusion** | Not an embed, white-label module, or marketplace-only product inside another vendor’s ecosystem with no Jaxson backend |
| **Authority** | Platform is the **system of record** for identity and progress (client local cache is MVP-only, not the end state) |

## Audience

| Segment | Needs |
|--------|--------|
| **Learner (ages 4–6)** | Short sessions, clear audio/visual feedback, gamification, low reading load on menus |
| **Parent / caregiver** | Progress visibility, safe environment, optional speech practice, no dark patterns |
| **Educator (optional)** | Alignment with early literacy and numeracy standards; exportable progress summary |

## Core Capabilities

### Mathematics

- Counting exercises (1–20, then extension to 100)
- Addition and subtraction within 10, progressing to 20
- Game-based practice (drag-and-drop, multiple choice, number lines)
- Adaptive difficulty based on accuracy and response time

### Literacy & Reading

- Leveled reading assignments targeting first-grade readability
- **Sight word** drills with spaced repetition
- **Phonics**: letter-sound mapping, blending, and decodable word practice
- Reading comprehension mini-games (who/what/where, picture–text match, sequencing)

### Speech & Pronunciation

- Listen-and-repeat activities for sight words and phoneme targets
- Capture learner speech (with explicit consent) and compare to expected pronunciation
- Gentle correction cues; celebrate improvement over perfection
- Learn individual speech patterns over time to personalize feedback (privacy-preserving, platform account–scoped storage)

### Motivation & Progress

- Child-friendly **dashboard** on the platform showing streaks, scores, and completed lessons
- **Badges** and achievements for milestones (e.g., “10 sight words mastered”, “Addition within 5”)
- Transparent scoring that rewards effort and mastery

### Personalization

- **Learning paths** generated from placement checks and ongoing performance
- Skip or reinforce skills based on demonstrated knowledge
- Recommend next activity from math, reading, or speech modules

## Non-Goals (v1)

- Full classroom LMS replacement
- Social features between children
- Paid third-party content marketplace
- Medical or clinical speech therapy certification
- Hosting the core product solely inside another vendor’s platform (sub-app with no Jaxson-owned backend or accounts)

## Experience Principles

1. **Joy first** — learning feels like play, not homework.
2. **Bite-sized** — 5–10 minute sessions; easy pause and resume.
3. **Accessible** — large touch targets, high contrast, screen-reader-friendly labels, captions where audio is used.
4. **Trust** — COPPA-aware design; minimal data collection; parent gate for settings.
5. **Evidence-informed** — sight word and phonics progression follow common K–1 scope; math aligns with Kindergarten/Grade 1 standards where applicable.
6. **Own platform** — learners and parents sign into and learn through the Jaxson Initiative Platform, not a generic third-party shell.

## Deliverable

Write **`docs/vision.md`** with exactly these sections (in order):

1. Executive summary (2–3 paragraphs)—must state the program runs on the Jaxson Initiative Platform
2. Problem statement and success metrics
3. User personas (learner, parent, educator)
4. Feature pillars with user stories (`As a … I want … so that …`)
5. Information architecture (top-level screens/modules)
6. **Platform strategy** (hosting, accounts, APIs, branding, client relationship)
7. Speech & privacy considerations
8. Gamification model (badges, scoring, learning paths)
9. Phased roadmap (MVP → v1 → v2)—each phase must note platform maturity
10. Risks and mitigations (include platform–client drift)
11. Open questions for stakeholders

**Quality bar:** Clear headings, tables where helpful, concrete examples (sample badges, sample learning-path branches). Tone: inspiring but implementable. No source code.

---

*Original product intent: `docs/prompt.md`*
