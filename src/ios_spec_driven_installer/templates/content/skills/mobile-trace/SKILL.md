---
name: mobile-trace
description: ID gatekeeper of the mobile spec set (iOS or Android) (mobile-prd → mobile-roadmap) — runs a script over spec/ to build the ID registry and traceability matrix, and flags orphan, duplicate, undefined and vanished IDs, coverage gaps, market/PRD mode mismatches, undeclared or uncovered targets and surfaces, release and phase-order problems, unmeasured KPIs, stale (drifted) files, layout leaking into wireframes, and approval gates. Use whenever the user asks about IDs, the matrix, coverage, "what is missing", "is the spec consistent", whether a target (watch, widget, extension) is covered, the impact of changing an item, wants to record an upstream change request (CR), or calls /mobile-trace.
---

# mobile-trace — Traceability and spec checks

Position in the chain: **utility, any step** · Writes `spec/00-registry.md`, `spec/00-matrix.md` (generated) and `spec/00-change-requests.md` · Called by every other skill.

This skill writes no spec content. It runs a script that answers with certainty the questions a model tends to miscount: which ID has no screen, which screen has no wireframe, which FR has no task, which declared target has no surface, which file was written from an old version of its upstream. The seven writing skills run this script at the start (gate) and end (scan) of every step; the user can also call it directly.

The chain it checks, in order: `00-market.md` (optional, `mobile-prd` step A) → `01-prd.md` → `02-design-direction.md` → `03-wireframes/` → `04-screens/_assets.md` → `05-flows.md` → `06-logic/` → `07-roadmap.md`.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` when you need to explain a rule (checks in section 5.4, CRs in 10.2, commands in 11).
3. Run every command from the project root (where `spec/` lives). Python 3.8+, nothing to install.

## Commands

| Purpose | Command |
|---|---|
| Scan and check everything, write `00-registry.md` + `00-matrix.md` | `python3 SKILL_DIR/scripts/trace.py scan` |
| Only report errors up to one layer | `python3 SKILL_DIR/scripts/trace.py scan --layer 3` |
| Also verify the Figma mapping against a read-only snapshot | `python3 SKILL_DIR/scripts/trace.py scan --figma snapshot.json` — fails on claimed node ids that no longer exist, frames no document claims, and nodes claimed by two screens (`[figma-map]`) |
| Check approval gates | `python3 SKILL_DIR/scripts/trace.py gate 01-prd 03-wireframes` |
| Go/no-go for building | `python3 SKILL_DIR/scripts/trace.py ready` — one line per condition; exit code 1 and the blocking list when the spec is not buildable |
| Next ID | `python3 SKILL_DIR/scripts/trace.py next-id F` (or `SCR-05.B`, `FL-02.E`, `FR-018.AC`, `PH-09.T`, `CR`) |
| Context / impact of one ID | `python3 SKILL_DIR/scripts/trace.py context SCR-05` |
| Write `status: stale` into drifted files | `python3 SKILL_DIR/scripts/trace.py mark-stale` (only after the user agrees) |

`scan` infers the current layer from the files present (once `03-wireframes/` exists it checks up to layer 3; once `04-screens/_assets.md` exists, layer 4), so errors like "state has no Figma node id" do not appear before the drawing step.

`gate 00-market` passes when `01-prd.md` says `market: skipped` — research was skipped on purpose, so there is no file to approve.

## Handling requests

**"Check the spec" / "what is missing":** run `scan`. Present findings grouped as in the table below, and for each group name **the skill that should fix it**. Never fix content of another step yourself — only point to it.

**"Can we build it?" / "ready for product":** run `ready`. It walks the build conditions — features, blocks, states, feedback, edges, ACs, NFRs, declared data, mermaid maps, roadmap tasks, approvals, CRs, open Figma rows, stale pins — and prints `READY` or `NOT READY` with the blocking list. `ready` is the only answer to "is the spec finished": `scan` can be clean while a whole state, edge or entity is still missing.

**"What happens if I change X":** run `context X`. List the downstream items that need review, by file.

**"Is target T covered?"** (watch, widget, `extension:<kind>`): run `scan` and report the `[target]` findings for T — declared in `targets:`, at least one `F` with `Target: T`, at least one `SCR` with `Surface: T`, roadmap tasks. No `[target]` finding for T means it is covered up to the current layer; say which layers are not written yet.

**Stale files:** tell the user which files were written from an old version of their upstream. Ask whether to re-run that layer's skill now, or mark them `stale` (`mark-stale`) to handle later.

**The user wants to change an approved upstream layer from a downstream step:** add a `CR` to `spec/00-change-requests.md` (create it from `SKILL_DIR/assets/00-change-requests.template.md` if missing), ID from `next-id CR`, `Status: open`. Only the user changes a CR's status.

## Reading the results

Every line starts with a tag. Group them like this:

| Group | Tags | Fixed by |
|---|---|---|
| Structure | `[structure]`, `[file]`, `[heading]`, `[frontmatter]`, `[self-check]`, `[placeholder]`, `[format]`, `[state]` | the skill that owns the file |
| IDs | `[orphan]`, `[field]`, `[sub-item]`, `[duplicate]`, `[undefined]`, `[vanished]`, `[deprecated]` | the skill that owns the file |
| Market / PRD mode | `[prd]` (`market:` does not match whether `00-market.md` exists) | `mobile-prd` |
| Targets and surfaces | `[target]` in `01-prd.md` (unknown or missing `phone`, undeclared `Target:`, target with no `F`) | `mobile-prd` |
| | `[target]` on a screen (undeclared `Surface:`, target with no `SCR`) | `mobile-wireframe` |
| | `[target] … has no roadmap task` | `mobile-roadmap` |
| Releases | `[release]` on an `F` (Must not in `MVP`, Won't with a release; a missing `Release:` shows as `[field]`) | `mobile-prd` |
| | `[release] … ships in MVP but its tasks only sit in …` | `mobile-roadmap` |
| KPI | `[kpi]` (KPI not measured by any `F`) | `mobile-prd` (add `KPI:` to a feature, or drop the KPI) |
| Coverage | `[coverage]` — F without screen, a screen without its wireframe document, a capability without its states, or unused DD/TOK → `mobile-wireframe`; SCR.B, non-default WF.S, FBK, TIP, open-app / data-entry edge or Must/Should F without FR, FR without AC → `mobile-logic`; FR, CMP or SCR without task → `mobile-roadmap` | as listed |
| Screens | `[order]` (read from the inventory `Order` column as written: unique and strictly increasing, splash first, consecutive onboarding, exactly one `Kind: home`, inner screens after home; missing Order/Name columns or rows), `[onboarding]` (not 7–13 onboarding screens) | `mobile-wireframe` with `mobile-onboarding` |
| Screen data | `[states]` (no `WF.S` for `default`, or `default` missing a declared appearance (13.3), a `largest-text` state (it is a step‑4 check), a widget without `placeholder`, a capability whose states are missing — camera without permission, storage without saving/save-error, network without offline/error, search without no-results, list/grid without loading/empty/error — bad state or undeclared appearance), `[copy]` (key not `area.screen.element`), `[appearance]` (`appearances:` not `dark\|light`) | `mobile-wireframe` / `mobile-design-direction` |
| Figma | `[figma]` at layer 2 (no `figma:` frontmatter, DD without ≥ 2 `Evidence:` node ids, colour row or `TOK` without its variable, `CMP` without its node id) | `mobile-design-direction` |
| | `[proof]` (no `### Direction proof`, fewer than 3 proof screens, a row without its `F`, `DD` or Light/Dark node id; warning: a `DD` no proof screen shows) | `mobile-design-direction` |
| | `[figma]` at layer 4 (screen without `Figma:` section id, `WF.S` without a standard frame name or node id, empty `## Figma index`) and `[figma-map]` (only with `--figma snapshot.json`: claimed node id missing from the file, unclaimed `SCR/FBK/TIP` frame, node claimed by two screens, frame outside its screen's section) | `mobile-screens` (sync) |
| Direction | `[direction]` (Direction check without a DD or `Vocabulary: PRD §8` line, `built_from` without the design direction, Direction brief missing a DD) | `mobile-design-direction` for the brief, otherwise the file's owner |
| Naming | `[naming]` on a screen (no `Name:`, name differs from the inventory, duplicate name) | `mobile-wireframe` |
| | `[naming]` on a wireframe (file not named `03-wireframes/WF-SCR-NN-<slug>.md` with the slug from the screen `Name:`) | `mobile-wireframe` |
| Assets | `[asset]` (image slot without `AST`, missing `Source:` or spec line, invalid aspect, generated prompt with hex outside the Imagery palette, onboarding wireframe without an image) | `mobile-wireframe` for slots, `mobile-screens` for `_assets.md` (palette: `mobile-design-direction`) |
| Logic | `[data]` (FR without `Data:`, `Data:` naming a non-DM or an undefined id, an FR that says `none` but persists something), `[diagram]` (missing `## Logic diagram` / `## Diagram`, a non-mermaid block, an ID that the spec does not define, or a state/edge/entity the map leaves out), `[ears]` (an FR with several conditional clauses) | `mobile-logic` |
| Change requests | `[CR]` — an open CR on an approved file is an **error**, and `gate` fails on any file an open CR affects | the user accepts or rejects the CR first |
| Flow | `[flow]` (screen not in any edge, unreachable, dead end incl. a sheet with no way out, a wireframe interaction `→ SCR-NN` with no edge) | `mobile-flow` |
| Roadmap | `[roadmap]` (too few phases, bad `Depends:`, phase without tasks, phases not ordered by `Release:`) | `mobile-roadmap` |
| Wireframe | `[wireframe-forbidden]`, `[wireframe]` (colors, px/pt, coordinates, box drawing) | `mobile-wireframe` |
| Review | `[vague]`, `[stale]`, `[pin]` (a `built_from` that names a version its upstream does not have), `[gate]` (a layer-6+ file built on an upstream file that is not `approved`) | the user decides / the file's owner |

- **Errors (❌)** block moving `review` → `approved`.
- **Warnings (⚠️)** need a human decision: unused tokens, traces piling onto one ID (suspected token tracing), vague words, references to deprecated items, unmeasured KPIs, stale files, an onboarding wireframe without an image.
- `00-registry.md` and `00-matrix.md` are generated — never edit them by hand; fix the source and run `scan` again.

## Do not

- Never set `status` to `approved` (only the user decides).
- Never delete an ID to clear an error — use `Status: deprecated`.
- Never add a `Trace:` line just to silence the script; if there is no real relationship, the gap is real and must be fixed at the right layer.
