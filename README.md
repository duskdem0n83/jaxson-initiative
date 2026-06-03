# Jaxson Initiative

Kindergarten-to-first-grade learning program that **runs on its own platform**—the **Jaxson Initiative Platform** (owned product, APIs, accounts, and deployment). Includes math games, sight words, progress dashboard, and badges.

The repository contains the **platform client** (React SPA). Platform services and infrastructure are defined in `docs/spec.md` and tracked in `docs/backlog.md` (Epic E9).

## Docs

- [Vision](docs/vision.md)
- [Specification](docs/spec.md)
- [Backlog](docs/backlog.md)
- [Prompts](docs/prompts.md)

## Development

```bash
npm install
npm run dev
```

Open http://localhost:5173 (local dev for the platform client; production targets the Jaxson Initiative Platform environment).

## Scripts

| Command | Description |
|---------|-------------|
| `npm run dev` | Start dev server |
| `npm run build` | Production build |
| `npm run test` | Run unit tests |
| `npm run lint` | Typecheck |
