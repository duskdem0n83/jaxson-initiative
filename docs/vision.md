# Jaxson Initiative — Product Vision

## 1. Executive Summary

**Jaxson Initiative** is a kindergarten-to-first-grade readiness program that **runs on its own platform**—the **Jaxson Initiative Platform**. Families use Jaxson-owned accounts, APIs, and a branded learning experience to practice math, literacy, and (optionally) speech—not a borrowed shell from another company’s app store or LMS.

The platform delivers short, playful sessions: counting and operations games, sight-word and phonics practice, leveled reading, and pronunciation activities with gentle feedback. Parents see progress on a platform dashboard; children earn badges and follow adaptive **learning paths** based on placement and performance.

We are building for families who want structured, standards-aligned practice at home—not ad-heavy games or a full classroom LMS. Success means children return for 5–10 minute sessions on **our** platform, parents trust data handling, and skills improve in counting, operations within 20, sight-word fluency, and decodable reading.

## 2. Problem Statement & Success Metrics

### Problem

Kindergarten-age children often enter first grade with uneven skills. Parents lack one **trustworthy platform** that combines math, literacy, and pronunciation practice with clear progress—without locking data inside a third-party ecosystem Jaxson does not control.

### Success Metrics (12-month horizon)

| Metric | Target |
|--------|--------|
| Registered families on Jaxson Initiative Platform | Growth per release quarter |
| Weekly active learners (per account) | ≥ 3 sessions/week |
| Session completion rate | ≥ 70% of started activities |
| Math: operations within 10 accuracy | ≥ 80% after 4 weeks |
| Literacy: sight words mastered (Dolch pre-primer + primer subset) | ≥ 40 words |
| Parent NPS | ≥ 40 |
| Speech module opt-in (platform setting) | ≥ 50% of accounts |

## 3. User Personas

### Learner — “Jamie” (age 5)

Jamie likes dinosaurs and loses focus after ~8 minutes. Needs big buttons, immediate praise, icon/voice navigation, and sessions that feel like games on the **Jaxson app**.

### Parent — “Alex”

Alex creates a **platform account**, reviews Jamie’s dashboard, controls speech capture, and expects no dark patterns or surprise charges on the Jaxson platform.

### Educator — “Ms. Rivera” (optional)

Wants K–1-aligned activities and a printable platform export of skills practiced—not full roster/LMS features in v1.

## 4. Feature Pillars & User Stories

### Pillar A — Mathematics

| ID | Story |
|----|--------|
| M1 | As a learner, I want counting games on the platform so that I recognize number sequences. |
| M2 | As a learner, I want addition/subtraction games within 10 so that I build fluency. |
| M3 | As a parent, I want math progress on the platform dashboard so that I see which operations need work. |
| M4 | As the platform, I want to adjust difficulty from performance data so that Jamie stays challenged appropriately. |

### Pillar B — Literacy & Reading

| ID | Story |
|----|--------|
| L1 | As a learner, I want leveled reading on the platform so that I practice first-grade-ready text. |
| L2 | As a learner, I want sight-word drills so that I recognize high-frequency words instantly. |
| L3 | As a learner, I want phonics activities so that I can sound out new words. |
| L4 | As a learner, I want comprehension games so that I understand what I read. |

### Pillar C — Speech & Pronunciation

| ID | Story |
|----|--------|
| S1 | As a learner, I want listen-and-repeat on the platform so that I practice pronunciation. |
| S2 | As a learner, I want gentle feedback when I mispronounce so that I can try again without shame. |
| S3 | As a parent, I want a platform setting to enable/disable speech capture so that I control privacy. |
| S4 | As the platform, I want to adapt speech targets per learner account over time. |

### Pillar D — Motivation & Personalization

| ID | Story |
|----|--------|
| G1 | As a learner, I want platform badges when I hit milestones so that I feel proud. |
| G2 | As a learner, I want a platform learning path so that I always know what to do next. |
| G3 | As a parent, I want scores and streaks on the platform dashboard so that I can encourage Jamie. |

## 5. Information Architecture

```
Jaxson Initiative Platform (sign-in)
└── Platform Client — Learning Home
    ├── Math World
    │   ├── Counting
    │   ├── Add & Subtract
    │   └── Math Arcade (mixed)
    ├── Reading World
    │   ├── Stories (leveled)
    │   ├── Sight Words
    │   ├── Phonics Lab
    │   └── Comprehension Games
    ├── Speak & Listen
    │   └── Word / phoneme practice
    ├── My Trophies (badges)
    └── Parent Zone (gate)
        ├── Progress dashboard
        ├── Speech & privacy (platform settings)
        └── Profiles / learner switch (future)
```

## 6. Platform Strategy

### What “own platform” means

| Layer | Jaxson-owned |
|-------|----------------|
| Identity | Parent accounts, learner profiles |
| Data | Progress, badges, paths, speech opt-in |
| APIs | Progress sync, content metadata, analytics |
| Infrastructure | Staging/production deploy, CDN, TLS, domain |
| Brand | Product name, visual identity, parent trust |

Third-party browsers or app stores may **distribute the client**, but they are not the system of record.

### Platform user stories

| ID | Story |
|----|--------|
| P1 | As a parent, I want a Jaxson platform account so that progress follows my child across devices. |
| P2 | As a learner, I want to open the Jaxson client and land on my path without a third-party login. |
| P3 | As engineering, I want versioned platform APIs so that all clients stay in sync. |
| P4 | As an operator, I want deploy pipelines to our environment so that we control uptime and privacy. |

### Platform maturity by phase

| Phase | Platform capability |
|-------|---------------------|
| MVP | Platform client + local cache; API contract defined; staging deploy path |
| v1 | Auth, progress API, production on Jaxson infrastructure |
| v2 | Speech analytics, multi-learner, offline sync to platform |

## 7. Speech & Privacy

- Speech off by default; parent enables in **platform settings** with plain language.
- Audio and profiles stored per **platform account**; no sale of child audio; documented retention.
- No open chat or public child profiles; COPPA-minimized collection.
- Feedback tone: encouraging retry, not punitive failure states.

## 8. Gamification Model

### Scoring

- **Stars** (1–3) from accuracy and completion, stored on platform (cached locally in MVP).
- **XP** and level titles (Explorer → Scholar).
- **Streaks** with low pressure when breaks occur.

### Sample badges

| Badge | Criteria |
|-------|----------|
| Counter Star | Count 1–10 at ≥90% in one session |
| Plus Pro | 20 lifetime correct additions within 5 |
| Word Wizard | 25 sight words mastered on platform |
| Story Explorer | 5 comprehension games completed |
| Brave Speaker | 10 speech practices completed |

### Learning paths

1. Short **placement** on platform (counting, ± within 5, sight words).
2. **Branch**: math-heavy, balanced, or literacy-heavy weekly mix.
3. **Daily queue**: 2–3 activities (~8 minutes).
4. **Re-assess** every 2 weeks on platform data.

## 9. Phased Roadmap

| Phase | Learning features | Platform maturity |
|-------|-------------------|-------------------|
| **MVP (Sprints 1–3)** | Counting, addition, 20 sight words, dashboard, badges | Client shell, local cache, OpenAPI stub, staging deploy |
| **v1 (Sprints 4–8)** | Subtraction, phonics, stories, paths, parent gate | Accounts, progress API, production on Jaxson Platform |
| **v2** | Speech tuning, educator export, multi-learner | Offline PWA + platform sync, analytics |

## 10. Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Platform–client drift (local-only MVP) | Early OpenAPI; platform SDK abstraction in client |
| Speech inaccuracy for young voices | Listen-only fallback; parent confirm |
| Session abandonment | 5–8 minute defaults; resume state in cache/API |
| Scope creep | Sprint boundaries in `docs/backlog.md` |
| Accessibility gaps | WCAG-oriented UI from Sprint 1 |
| Vendor lock-in for hosting | Document portable infra; own domain and exports |

## 11. Open Questions

1. Cloud layout: single tenant vs. CDN + regional API?
2. First native wrapper vs. web-only platform client?
3. Sight-word canon: Dolch, Fry, or custom list?
4. Monetization on platform: subscription vs. one-time?
5. Languages beyond English in v1?

---

*Generated from `docs/prompts.md` (vision prompt v1.1). Do not treat this file as implementation instructions.*
