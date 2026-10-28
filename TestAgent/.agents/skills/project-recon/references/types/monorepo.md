# Monorepo · Fullstack · Multiple services in one repo

## Quick identification

| Signs | Tooling |
|---|---|
| `pnpm-workspace.yaml`, `"workspaces"` in `package.json` | pnpm/yarn/npm workspaces |
| `turbo.json`, `nx.json`, `lerna.json`, `rush.json` | Turborepo, Nx, Lerna, Rush |
| `go.work`, Cargo `[workspace]`, multi-project Gradle (`settings.gradle` with multiple `include`s), Maven `<modules>` | Language-native workspaces |
| `BUILD`/`BUILD.bazel`, `WORKSPACE`, `pants.toml`, `BUCK` | Bazel/Pants/Buck |
| Multiple folders each with their own manifest, no workspace tooling | "Manual" monorepo — read CI to learn how it builds |
| `apps/` + `packages/` (or `services/` + `libs/`) | Common convention |

## How to recon

A monorepo has **two levels**: repo level (overall L1–L3) and package level (a compressed L1–L6 pass per package, using its own type).

1. **Package map:** list every package/app with: name, type (web/mobile/backend/lib/tool), language, who consumes it.
   ```bash
   # JS workspaces
   find . -name package.json -not -path "*/node_modules/*" -maxdepth 4 | xargs grep -H '"name"'
   pnpm -r ls --depth -1 2>/dev/null ; npx nx show projects 2>/dev/null ; npx turbo ls 2>/dev/null
   # Go / Gradle / Cargo
   cat go.work; grep include settings.gradle*; grep -A20 '\[workspace\]' Cargo.toml
   ```
2. **Inter-package dependency graph:** grep internal dependencies (`"@org/…": "workspace:*"`), `npx nx graph`, or import path aliases in `tsconfig.base.json`. Draw a Mermaid diagram: app → lib.
3. **Shared contracts:** the package holding types/schemas shared between client and server (`packages/types`, `proto/`, `openapi/`, tRPC router, GraphQL schema, Zod schema). This is the "backbone" — changes here propagate to every app.
4. **Build/CI:** does the pipeline build "affected" only? Build order? Caching? How does each app deploy separately?
5. **Splitting work:** hand each large app/package to one subagent with the prompt in `templates.md` §3; each subagent reads the `types/*.md` file matching its type.
6. **Cross-package flows (L5):** trace one fullstack feature: UI (apps/web) → client SDK/hook (packages/api-client) → API (apps/api) → DB; mark the package boundary at each step.

## L4 matrix for fullstack

Add a package column:

| Feature | Web UI | Mobile UI | Shared (types/client) | API | Worker | DB |
|---|---|---|---|---|---|---|
| Place order | `apps/web/app/checkout` | `apps/mobile/src/screens/Checkout` | `packages/api-client/orders.ts` | `apps/api/src/orders` | `apps/worker/jobs/sendReceipt` | `orders`, `order_items` |

## Type-specific risks

- Dependency versions drifting between packages (2 Reacts, 2 ORMs).
- A bloated "shared/utils" package everything depends on — a small change rebuilds everything.
- Circular dependencies between packages.
- Shared client/server code accidentally importing something that only runs on one side (a Node API into the browser bundle).
- Slow/non-affected CI; another package's tests skipped when a shared package changes.
- API contract changes while released mobile clients (which don't update immediately) still use the old one.
