# Web frontend: React · Vue · Angular · Svelte · Next/Nuxt/Remix/SvelteKit

## Quick identification

Reading `package.json` (dependencies + scripts) is enough to classify:

| Signs | Conclusion |
|---|---|
| `next` + `app/` | Next.js App Router (Server Components, server actions) |
| `next` + `pages/` | Next.js Pages Router |
| `nuxt`, `@remix-run/*`/`react-router` v7 framework, `@sveltejs/kit`, `astro` | Meta-framework with SSR/file-based routing |
| `vite` + `react`/`vue`/`svelte` | Plain SPA |
| `@angular/core` + `angular.json` | Angular (modules/standalone, its own DI) |
| `react-scripts` | Old CRA — outdated-tooling risk |
| Hand-written `webpack.config.*` | Custom build — read aliases and env carefully |

Also note: TypeScript (`tsconfig.json` — is `strict` on?), styling (Tailwind, CSS modules, styled-components, SCSS, UI kit: MUI/Ant/shadcn), package manager (which lockfile → use that one).

## Typical layer model

| Shared layer | Common names |
|---|---|
| UI | `components/`, `ui/`, `pages/`, `app/**/page.tsx`, `views/`, `*.vue`, `*.svelte`, `*.component.ts` |
| Routing | `app/` / `pages/` (file-based), `router/index.ts`, `routes.tsx`, `app.routes.ts` |
| State | hooks (`use*.ts`), store (redux `slices/`, zustand, pinia `stores/`, NgRx, signals), context |
| Server state/Data | react-query/SWR/Apollo/urql, `api/`, `services/`, `lib/api`, tRPC client, server actions, loaders |
| Domain | `lib/`, `utils/`, `features/*/model` (feature-sliced), validators (zod/yup) |
| Cross-cutting | `middleware.ts`, auth provider, i18n, analytics, error boundary |

With a meta-framework, the **server/client boundary** is the most important layer: which files run on the server (`'use server'`, `getServerSideProps`, `+page.server.ts`, `loader`) vs. in the browser (`'use client'`).

## What to read first

1. `package.json` scripts + dependencies; `.env.example`; `next.config.*`/`vite.config.*`/`nuxt.config.*` (aliases, rewrites, env exposure).
2. Routing → the page list = the L4 feature list.
3. Root layout / `App.tsx` / `main.ts`: which providers wrap the app (auth, query client, theme, i18n, store).
4. The shared API layer: fetch wrapper/axios instance (base URL, interceptors, auth headers, 401 handling).
5. Auth: route-protection middleware, where tokens are stored (httpOnly cookie vs localStorage).
6. One representative page: page → component → hook → API → render (L5).
7. Internal design system (`components/ui`, Storybook `*.stories.tsx`).

## Useful commands

```bash
cat package.json | sed -n '/"scripts"/,/}/p'
ls app pages src/app src/pages src/routes 2>/dev/null           # routing structure
grep -rln "'use client'" --include=*.tsx . | wc -l              # client-component ratio (Next)
grep -rnE "localStorage|sessionStorage" --include=*.{ts,tsx,js,vue} src | head   # browser storage usage
grep -rnE "process\.env\.|import\.meta\.env\." --include=*.{ts,tsx,js,vue} src | grep -oE "(NEXT_PUBLIC_|VITE_|NUXT_)?[A-Z_]{3,}" | sort -u
npx tsc --noEmit ; npm run lint ; npm test                      # safe, run in the working directory
```

## Sample flow trace

User opens `/orders` → route → layout/guard (auth) → page → hook `useOrders()` → query client → API wrapper (`GET /api/orders`) → (Next: route handler/server action → DB/service) → render list → action (mutation) → invalidate cache → UI updates. Record: loading/error UI, optimistic updates, where caching lives.

## Type-specific risks

- Environment variables exposed to the client (`NEXT_PUBLIC_*`, `VITE_*`) containing secrets.
- Tokens in `localStorage` (XSS); `dangerouslySetInnerHTML`/`v-html` with user data.
- Multiple state-management approaches mixed for the same kind of data (redux + react-query + context).
- Giant components (> 500 lines), deep prop drilling, `useEffect` fetching without cleanup.
- Hydration mismatches, logic running on the wrong server/client side.
- Old UI libraries or framework versions (CRA, Vue 2, AngularJS, Next < 13) — costly upgrades.
- No tests, or snapshot-only tests; do e2e tests (Playwright/Cypress) run in CI?
- i18n: hard-coded strings mixed with translation keys.
