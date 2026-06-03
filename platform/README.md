# Jaxson Initiative Platform

Owned backend and infrastructure for the Jaxson Initiative program—not a third-party-hosted sub-product.

## Components (roadmap)

| Component | Sprint | Status |
|-----------|--------|--------|
| OpenAPI contract (`openapi.stub.yaml`) | 2 (JI-028) | Stub |
| Auth / parent accounts API | 3 (JI-030) | Planned |
| Progress & badges API | 3 (JI-031) | Planned |
| Staging/production deploy | 2 (JI-029) | Planned |

## Client

The React app in `/src` is the **platform client**. It reads `VITE_PLATFORM_API_URL` and syncs via `src/lib/platform/client.ts`.

## Local API (future)

```bash
# Planned — not yet implemented
cd platform/api && npm run dev
```

Default client API URL: `http://localhost:3001`
