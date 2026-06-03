# Jaxson Initiative — Product Backlog

**Last updated:** 2026-06-03  
**Reference:** `docs/vision.md`, `docs/spec.md`

**Platform mandate:** The program runs on the **Jaxson Initiative Platform**—owned hosting, accounts, APIs, and branded experience—not as a dependent product inside another vendor’s ecosystem.

---

## Epics

| Epic ID | Title | Description | Target |
|---------|-------|-------------|--------|
| E9 | Jaxson Initiative Platform | Owned API, auth, deploy env, domain, client–platform sync | Sprints 2–4 |
| E1 | Platform Client & Shell | Vite/React client for Jaxson platform, routing, theme, layout | Sprint 1 |
| E2 | Math Activities | Counting, addition, subtraction games | Sprints 1–2 |
| E3 | Literacy Activities | Sight words, phonics, stories, comprehension | Sprints 2–4 |
| E4 | Progress & Gamification | XP, stars, badges, dashboard, streaks | Sprints 1–3 |
| E5 | Learning Paths | Placement, recommendations, daily queue | Sprint 3–4 |
| E6 | Speech Module | Listen-repeat, pronunciation feedback | Sprint 5+ |
| E7 | Parent Zone | PIN gate, settings, privacy controls | Sprint 4 |
| E8 | Deploy & Quality | CI, tests, deploy to Jaxson platform environments | Sprint 2–3 |

---

## Sprints

### Sprint 1 — Foundation (current)

**Goal:** Jaxson **platform client** with home navigation, counting, addition, sight words, progress dashboard, badges, and platform branding/API stub.

| Issue | Title | Epic | Points | Status |
|-------|-------|------|--------|--------|
| JI-001 | Scaffold Vite + React + TypeScript project | E1 | 2 | Done |
| JI-002 | App shell, routing, kid-friendly theme | E1 | 3 | Done |
| JI-003 | Progress store (localStorage) + types | E4 | 3 | Done |
| JI-004 | Home hub with domain navigation | E1 | 2 | Done |
| JI-005 | Counting activity (1–10) | E2 | 5 | Done |
| JI-006 | Addition within 5 activity | E2 | 5 | Done |
| JI-007 | Sight word flashcards (20 words) | E3 | 5 | Done |
| JI-008 | Trophies page + Counter Star badge | E4 | 3 | Done |
| JI-009 | Progress dashboard (XP, recent results) | E4 | 3 | Done |
| JI-032 | Platform client config & Jaxson branding | E1 | 2 | Done |

**Sprint 1 total:** 33 points

---

### Sprint 2 — Math depth & polish

**Goal:** Subtraction, math arcade, improved feedback animations, unit tests for scoring.

| Issue | Title | Epic | Points |
|-------|-------|------|--------|
| JI-010 | Subtraction within 10 | E2 | 5 |
| JI-011 | Math Arcade mixed round | E2 | 3 |
| JI-012 | Plus Pro badge + XP level titles | E4 | 3 |
| JI-013 | Vitest: scoring and badge rules | E8 | 3 |
| JI-014 | ESLint + CI build workflow | E8 | 2 |
| JI-015 | Responsive layout for tablet | E1 | 3 |
| JI-028 | Platform API contract (OpenAPI) for progress & accounts | E9 | 3 |
| JI-029 | Staging deploy on Jaxson Initiative Platform infrastructure | E9 | 5 |

---

### Sprint 3 — Literacy expansion

**Goal:** Comprehension mini-game, learning path stub, streak tracking.

| Issue | Title | Epic | Points |
|-------|-------|------|--------|
| JI-016 | Picture–text comprehension game | E3 | 5 |
| JI-017 | Word Wizard badge (25 words) | E4 | 2 |
| JI-018 | Streak counter on dashboard | E4 | 2 |
| JI-019 | Learning path daily queue (stub) | E5 | 5 |
| JI-020 | Placement check (short) | E5 | 5 |
| JI-030 | Platform auth (parent account) + client login shell | E9 | 8 |
| JI-031 | Sync local progress to platform API | E9 | 5 |

---

### Sprint 4 — Stories & parent gate

| Issue | Title | Epic | Points |
|-------|-------|------|--------|
| JI-021 | Leveled story reader (3 stories) | E3 | 8 |
| JI-022 | Parent PIN gate | E7 | 5 |
| JI-023 | Speech settings toggle (UI only) | E7 | 2 |
| JI-024 | Story Explorer badge | E4 | 2 |

---

### Sprint 5 — Speech MVP

| Issue | Title | Epic | Points |
|-------|-------|------|--------|
| JI-025 | Web Speech listen-and-repeat | E6 | 8 |
| JI-026 | Pronunciation feedback heuristics | E6 | 5 |
| JI-027 | Brave Speaker badge | E4 | 2 |

---

## Issue Details (Sprint 1)

### JI-001 — Scaffold project
- Initialize Vite react-ts template
- Add folder structure per spec
- **Done when:** `npm run dev` serves app

### JI-002 — App shell
- Routes: `/`, `/math`, `/math/counting`, `/math/addition`, `/reading`, `/reading/words`, `/trophies`, `/dashboard`
- Header with back navigation
- **Done when:** All routes render placeholder or real content

### JI-003 — Progress store
- `loadProgress()`, `saveProgress()`, default learner profile
- **Done when:** State survives page reload

### JI-004 — Home hub
- Cards: Math World, Reading World, My Trophies, Dashboard link
- **Done when:** Each card navigates correctly

### JI-005 — Counting activity
- 10 rounds, random 1–10, object display
- Record `ActivityResult`
- **Done when:** Summary shows stars; progress updated

### JI-006 — Addition activity
- 8 problems, `a+b ≤ 5`, multiple choice
- **Done when:** Same as JI-005

### JI-007 — Sight words
- 20-word pack, mark mastered
- **Done when:** Mastered list in progress state

### JI-008 — Trophies
- Show badges locked/unlocked
- Counter Star at 90% on counting session
- **Done when:** Badge unlocks once criteria met

### JI-009 — Dashboard
- XP, last 5 activities, mastered word count
- **Done when:** Reflects live progress data

### JI-032 — Platform client config
- `src/lib/platform/config.ts`, `client.ts`; env `VITE_PLATFORM_API_URL`
- Shell shows Jaxson Initiative Platform name
- **Done when:** Config readable in app; stub client callable without errors

---

## GitHub Issues Export

Issues below map 1:1 for `gh issue create` when repository is initialized.

```
Sprint 1: JI-001 through JI-009, JI-032
Sprint 2: JI-010 through JI-015
Sprint 3: JI-016 through JI-020
Sprint 4: JI-021 through JI-024
Sprint 5: JI-025 through JI-027
Platform: JI-028 through JI-031
```

---

## Definition of Done (global)

- [ ] TypeScript compiles without errors
- [ ] Works in Chrome + Edge latest
- [ ] Touch targets ≥ 48px
- [ ] Progress persists locally (MVP) or via platform API (v1+)
- [ ] Client targets Jaxson Initiative Platform APIs when backend is available
- [ ] Production builds deploy to owned platform environment (not third-party-only as end state)
- [ ] No console errors on happy path
