# Jaxson Initiative — Software Engineering Specification

**Version:** 0.2  
**Status:** Draft  
**Source:** `docs/vision.md` (prompt v1.1 — Jaxson Initiative Platform)

---

## 1. System Overview

Jaxson Initiative is a learning program that **runs on its own platform**—the **Jaxson Initiative Platform**—comprising owned infrastructure (APIs, accounts, content delivery, analytics) and a **platform client** (SPA today; native wrappers later) that talks to that platform.

The MVP client may use **local persistence** (`localStorage`) as a temporary offline cache; the architectural target is **platform-authoritative** storage with the client syncing to Jaxson-owned services. The product is not designed to live exclusively inside third-party LMS, social, or marketplace shells.

### 1.1 Goals

- Fast, playful UX for ages 4–6 on the Jaxson platform client
- Modular activity engine (math, literacy, speech)
- Durable progress, badges, and learning-path state **owned by the platform** (local cache until APIs ship)
- Accessible UI (WCAG 2.1 AA-oriented)
- Clear path from MVP client to full **Jaxson Initiative Platform** deployment

### 1.2 Non-Goals (MVP)

- Multi-tenant classroom roster
- Server-side speech ML training
- Native iOS/Android apps (until platform APIs are stable)
- Shipping as a dependent sub-app with no Jaxson-owned backend or accounts

---

## 2. Architecture

### 2.0 Jaxson Initiative Platform (target)

```
┌──────────────────────────────────────────────────────────────────┐
│              Jaxson Initiative Platform (owned)                   │
│  ┌────────────┐  ┌─────────────┐  ┌──────────┐  ┌─────────────┐ │
│  │ Auth /     │  │ Progress &  │  │ Content  │  │ Speech &    │ │
│  │ accounts   │  │ badges API  │  │ CDN      │  │ analytics   │ │
│  └────────────┘  └─────────────┘  └──────────┘  └─────────────┘ │
└────────────────────────────▲─────────────────────────────────────┘
                             │ HTTPS (platform API)
┌────────────────────────────┴─────────────────────────────────────┐
│              Platform client (React SPA → future native)          │
│  ┌─────────────┐  ┌──────────────┐  ┌─────────────────────────┐  │
│  │   React UI   │  │ Activity     │  │ Platform SDK / cache    │  │
│  │   (routes)   │──│ Engine       │──│ (localStorage → sync)   │  │
│  └─────────────┘  └──────────────┘  └─────────────────────────┘  │
│                    Web Speech API (optional)                        │
└──────────────────────────────────────────────────────────────────┘
```

**MVP note:** Client runs standalone with `localStorage`; platform APIs and deploy pipeline are introduced per `docs/backlog.md` Epic E9.

### 2.1 Technology Stack

| Layer | Choice | Rationale |
|-------|--------|-----------|
| UI | React 18 + TypeScript | Component model, ecosystem |
| Build | Vite | Fast dev, simple deploy |
| Styling | CSS modules or vanilla CSS | Kid-friendly themes without heavy deps |
| State | React Context + hooks | MVP simplicity |
| Persistence | `localStorage` JSON | Zero infra; migrate to IndexedDB if size grows |
| Speech | Web Speech API (`SpeechRecognition`, `speechSynthesis`) | Browser-native MVP |
| Testing | Vitest + React Testing Library | Unit + component tests |
| Platform API | REST (future) + OpenAPI contract | Single source of truth for progress and accounts |
| Deploy | **Jaxson Initiative Platform** environment (owned domain/CDN) | Not third-party-only hosting as the long-term system of record |

### 2.2 Repository Layout

```
/
├── docs/                 # Vision, spec, backlog, prompts
├── platform/             # (planned) API, infra, deploy configs for owned platform
├── public/               # Static assets, favicon
├── src/
│   ├── main.tsx
│   ├── App.tsx
│   ├── components/       # Shared UI (Button, Card, Badge, etc.)
│   ├── pages/            # Route-level screens
│   ├── activities/       # Per-game logic + configs
│   ├── content/          # Sight words, math seeds, stories (JSON/TS)
│   ├── lib/              # progress, scoring, learning-path
│   ├── types/            # Shared TypeScript types
│   └── styles/           # Global + theme tokens
├── package.json
├── tsconfig.json
└── vite.config.ts
```

### 2.3 Platform client module (`src/lib/platform/`)

| Module | Responsibility |
|--------|----------------|
| `config.ts` | `PLATFORM_NAME`, `API_BASE_URL` from env (Vite `import.meta.env`) |
| `client.ts` | `syncProgress()`, `fetchProgress()` stubs; throws nothing in MVP |
| `platform/openapi.stub.yaml` | Contract placeholder for Sprint 2 (JI-028) |

Environment variables (client):

| Variable | Default | Purpose |
|----------|---------|---------|
| `VITE_PLATFORM_API_URL` | `http://localhost:3001` | Platform API base (staging/prod override) |
| `VITE_PLATFORM_NAME` | `Jaxson Initiative Platform` | Display name in shell |

---

## 3. Domain Model

### 3.1 Core Types

```typescript
type SkillDomain = 'math' | 'literacy' | 'speech' | 'comprehension';

interface LearnerProfile {
  id: string;
  displayName: string;
  createdAt: string;
}

interface ActivityResult {
  activityId: string;
  domain: SkillDomain;
  stars: 0 | 1 | 2 | 3;
  score: number;        // 0–100
  correct: number;
  total: number;
  completedAt: string;
}

interface ProgressState {
  learner: LearnerProfile;
  xp: number;
  streakDays: number;
  lastSessionDate: string | null;
  results: ActivityResult[];
  masteredSightWords: string[];
  badges: string[];       // badge ids earned
  placement: PlacementScores | null;
}

interface PlacementScores {
  countingLevel: number;
  additionLevel: number;
  sightWordsKnown: number;
}
```

### 3.2 Activity Contract

Every activity implements:

```typescript
interface ActivityDefinition {
  id: string;
  title: string;
  domain: SkillDomain;
  estimatedMinutes: number;
  config: Record<string, unknown>;
}

interface ActivitySession {
  definition: ActivityDefinition;
  /** Generate next prompt; return null when complete */
  next(): ActivityPrompt | null;
  submit(answer: unknown): Feedback;
  getSummary(): ActivityResult;
}
```

### 3.3 Scoring Rules

- **Stars:** 3 = ≥90% accuracy; 2 = ≥70%; 1 = completed &lt;70%; 0 = abandoned.
- **XP:** `stars * 10 + bonus(perfectRound)`.
- **Badge evaluation:** Runs after each `ActivityResult` persisted; idempotent unlock.

### 3.4 Learning Path (v1 engine; stub in MVP)

Priority queue:

1. Incomplete placement (if null)
2. Lowest-performing domain from last 5 results
3. Default rotation: math → sight words → optional speech

---

## 4. Functional Requirements

### 4.1 MVP (Sprints 1–3)

| ID | Requirement | Acceptance Criteria |
|----|-------------|---------------------|
| FR-01 | Home hub with navigation to Math, Reading, Trophies | 3 tiles navigate without error |
| FR-02 | Counting activity 1–10 | 10 prompts; stars recorded |
| FR-03 | Addition within 5 | Multiple choice; 8–10 problems |
| FR-04 | Sight word flashcards (20 words) | Mark known/learning; persist list |
| FR-05 | Progress dashboard | Shows XP, stars, recent activity |
| FR-06 | Badge: Counter Star | Unlocks at counting criteria |
| FR-07 | Local persistence | Refresh retains progress |
| FR-08 | Kid UI | Min 48px touch targets; readable fonts |
| FR-09 | Platform client identity | UI shows Jaxson Initiative Platform branding; `platformConfig` exposes API base URL (stub in dev) |
| FR-10 | Platform SDK stub | `platformClient` no-ops until API live; progress uses local cache with sync hook points |

### 4.2 v1 Additions

- Subtraction, phonics CVC module, 3 leveled stories, comprehension quiz
- Parent gate (PIN) for settings
- Speech listen-and-repeat with Web Speech API
- Full learning path placement flow

---

## 5. UI / UX Specification

### 5.1 Design Tokens

| Token | Value |
|-------|-------|
| Primary | `#4F46E5` (indigo) |
| Accent | `#F59E0B` (amber) |
| Success | `#10B981` |
| Font display | `Nunito`, system-ui fallback |
| Base font size | 18px (child), 16px (parent zone) |
| Border radius | 16px cards, 24px buttons |

### 5.2 Key Screens (MVP)

1. **Home** — mascot greeting, “Start Learning” CTA, domain cards
2. **Math → Counting** — number line or “how many?” objects
3. **Math → Addition** — equation + 3 choices
4. **Reading → Sight Words** — flip card, “Got it” / “Practice more”
5. **Trophies** — grid of badges (locked/unlocked)
6. **Dashboard** — XP bar, streak, last 5 results

### 5.3 Accessibility

- All interactive elements: `aria-label` or visible text
- Focus rings on keyboard navigation
- `prefers-reduced-motion` disables confetti animations
- Color is not sole indicator of correctness (icons + text)

---

## 6. Content Specification

### 6.1 Sight Words (MVP pack)

Dolch pre-primer subset (20): `the, to, and, a, I, you, it, in, said, for, up, look, is, go, we, little, down, can, see, not`

### 6.2 Math Seeds

- Counting: random `target` in 1–10, show `target` objects
- Addition: `a + b ≤ 5`, non-negative integers

### 6.3 Content Format

```json
{
  "sightWords": [{ "id": "the", "word": "the", "sentence": "The cat ran." }],
  "badges": [{ "id": "counter-star", "title": "Counter Star", "rule": "counting_90" }]
}
```

---

## 7. Security & Privacy

All production data for accounts and progress ultimately resides on the **Jaxson Initiative Platform**, subject to its privacy policy and COPPA-aware retention rules.

| Concern | MVP | v1+ |
|---------|-----|-----|
| PII | Display name only, local cache | Platform accounts (parent email, learner profile) |
| Speech audio | Not stored MVP | Encrypted upload if enabled |
| Parent gate | N/A MVP | 4-digit PIN hash in localStorage |
| CSP | Default Vite; no inline scripts in prod | Harden for deploy |

---

## 8. Performance

- First Contentful Paint &lt; 2s on mid-tier tablet
- Activity bundle lazy-loaded per route
- Total JS &lt; 500KB gzipped MVP

---

## 9. Testing Strategy

| Level | Scope |
|-------|--------|
| Unit | `scoring.ts`, `badges.ts`, `learningPath.ts` |
| Component | Activity shells, flashcard |
| E2E (later) | Playwright: complete counting → badge |

---

## 10. CI/CD

- `npm run lint` (ESLint)
- `npm run test` (Vitest)
- `npm run build` on PR
- Deploy platform client `dist/` to **Jaxson Initiative Platform** staging/production (owned infrastructure—not a generic anonymous static page as the product home)

---

## 11. Sprint Mapping

See `docs/backlog.md` for epics, issues, and sprint assignments.

---

## 12. Open Technical Decisions

1. Platform stack: managed API (e.g., Node/Fastify or .NET) vs. BaaS with Jaxson-owned tenant
2. Custom domain and TLS for production platform (e.g., `app.jaxsoninitiative.org`)
3. IndexedDB migration trigger: &gt; 100KB progress blob before platform sync
4. Speech: browser compatibility matrix (Safari limitations)
5. i18n: defer until v2 unless required

---

*Specification implements `docs/vision.md` for engineering execution.*
