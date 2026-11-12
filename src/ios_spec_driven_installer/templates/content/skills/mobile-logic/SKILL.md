---
name: mobile-logic
description: Step 6/7 of the mobile spec set (iOS or Android) — writes the logic that satisfies everything described so far (spec/06-logic/): functional requirements FR in EARS syntax with testable acceptance criteria AC, the data model DM, state machines and edge cases, every FR tracing to a screen block SCR.B or a flow edge FL.E, and a mermaid logic map with an ID on every box so the next agent reads the graph instead of the prose. Covers cross-target data too — `shared-storage` sharing and timeline reloads for widgets, `device-sync` sync for the watch, extension hand-off — plus analytics events for features that carry a KPI. Ends with `trace.py ready`, the go/no-go that says whether the spec can be built. Use whenever the user wants functional requirements, business logic, a data model, acceptance criteria, "the logic part", or calls /mobile-logic.
---

# mobile-logic — Functional requirements and data

Position in the chain: **step 6/7** · Reads `01-prd.md` (targets, features, NFRs), `00-market.md` (KPI events, when it exists), `03-screens/`, `04-wireframes/`, `05-flows.md` · Writes `spec/06-logic/`, rows of `00-figma-todo.md` · Next step: `mobile-roadmap`.

This step turns "what each screen holds" and "where each flow goes" into **testable behaviour**. The goal is completeness (every non-static block and every edge with logic has an FR) without writing code — code belongs to the roadmap and its phases.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` (shared rules; it wins when it disagrees with this file) and `SKILL_DIR/references/ears-guide.md`.
3. Gate: `python3 SKILL_DIR/scripts/trace.py gate 01-prd 03-screens 04-wireframes 05-flows`. Anything not `approved` → stop and name the blocking file.
4. Read the `targets:` frontmatter of `01-prd.md`. Every optional target (`wearable`, `widget`, `extension:<kind>`) adds cross-target data work below.
5. Run `python3 SKILL_DIR/scripts/trace.py scan --layer 6` to get the `[coverage]` errors — blocks, states, feedback surfaces, tips, edges and features with no FR, and FRs with no AC. That list is your work list; Process step 1 adds what the script cannot see.
6. If `spec/06-logic/` already exists, this is an **edit**: keep every ID, edit in place, bump `version`, add a `## Changelog` row. Get new IDs with `trace.py next-id FR` and `trace.py next-id FR-NNN.AC`.

## Process

1. **List what needs logic** — every described function must have an FR that makes it work and an AC that proves it:
   - every `SCR.B` without `Static: true` (on every surface — phone, watch, widget, extension), and every action result `→ data: …` in its wireframe's `## Interactions`;
   - every state of every screen other than `default` (`WF-SCR-NN.S-<state>`): the FR names the `WF.S`, says what puts the screen in it (the `Caused by:` line), which copy keys it shows, and how the user leaves it (the `Way out:` line);
   - every `FBK` and `TIP`: trigger, copy keys, dismissal, and for a TIP the rule that it never shows again;
   - every `FL.E` that carries data (`Data:` other than `none`), has a real `Condition:` or changes state — and always every `Nav: open-app` edge and every edge from `ENTRY:` notification, widget, deeplink, shortcut, ongoing-activity or extension (the payload and the stack built). A plain Back edge needs no FR.
   - every NFR that describes behaviour (named in the FR body), and every Must/Should F — the script fails a feature no FR reaches;
   - onboarding: the "onboarding completed" flag, one FR per personalization-map answer that stores it, and one per "Changes later" entry that applies it on the screen it names; each permission result (granted, denied, revoked later).
2. **Split files by domain**: `FR-<group>.md` (for example `FR-checkin.md`, `FR-history.md`, `FR-reminder.md`, `FR-privacy.md`, `FR-widget.md`, `FR-watch-sync.md`). Copy `SKILL_DIR/assets/FR.template.md` for each group and keep its `##` headings exactly.
3. **Write FRs**: one behaviour per FR — one `WHEN`/`WHILE`/`IF`/`WHERE` clause and one `Trace:`; a state, an action and its dismissal are separate FRs, so the roadmap can assign each. Use one of the 5 EARS patterns, with `Trace:` to the `SCR.B` or `FL.E` it serves and `Data:` naming the `DM` it writes (or `Data: none`); name in the body every `WF.S`, `FBK`, `TIP` or `NFR` it covers. Each FR has ≥ 1 `FR-NNN.ACn` in Given/When/Then form with measurable values; an FR that shows text names the copy keys from the screen's `## Copy`, so the code shows the agreed words.
4. **Make NFRs concrete**: each relevant NFR (local storage, app lock, performance, privacy, `shared-storage` sharing, minimum operating-system version of the `wearable`) becomes FRs with measurable ACs, traced to the block or edge where it happens.
5. **Cross-target data** (only for declared optional targets; each FR still traces the `SCR.B` or `FL.E` where it happens):
   - `widget`: what the app writes to the shared `shared-storage` and when; what the widget reads; which events trigger a widget timeline reload (for example saving an entry, midnight rollover) and the reload budget from the PRD; what the widget shows when the shared store is empty or unreadable. A widget tap that opens the app traces its `open-app` edge and states what data the app receives (for example a deep-link target).
   - `wearable`: what the watch keeps locally, what syncs over `device-sync` and in which direction, the trigger (immediate message vs background transfer), behaviour when the phone is unreachable, and the **conflict rule** when both sides changed the same item (for example last-writer-wins by timestamp, or phone wins). Put the sync states in a state machine.
   - `extension:<kind>`: what the extension saves (and where — `shared-storage`), its size or memory limits, how and when the app picks the hand-off up (next launch, foreground, `open-app` edge), and what happens to a hand-off the app cannot read.
   - Never invent a target: cross-target FRs exist only for targets in `targets:`.
6. **Analytics** — only when a feature or an NFR needs it. When a feature carries `KPI:` and `00-market.md` lists the analytics event that measures that KPI, the FR may name the KPI and the event it emits (for example `emits event mood_logged for KPI-02`), still tracing the `SCR.B` or `FL.E` where the event fires. No KPI, no analytics NFR → no analytics FR.
7. **Data model** (`spec/06-logic/data-model.md` from `SKILL_DIR/assets/data-model.template.md`): each entity `DM-NN` traces to the FR that needs it; fields, types, constraints, relations; storage that fits the NFRs (for example local `local-database`) and a migration strategy. The `## Storage` section also states which entities live in the shared `shared-storage` (widget, extension) and what the watch keeps locally.
8. **State machines**: for anything with several states over time (streaks, reminder schedules, sync), write a state → event → new state table in that group's FR file.
9. **Edge cases**: for each group list the edge cases (time-zone change, midnight, empty data, delete then undo, revoked permission, phone unreachable from the watch, widget reading a store mid-write) and the FR that handles each. When an edge case changes what a screen shows and the screen's `## States` has no row for it, keep the FR, add a `CR` for step 3 (conventions 10.2) and a row in `00-figma-todo.md` (13.5); never add the state to the screen file yourself.
10. **Draw the logic map** (conventions 13.7): `## Logic diagram` in every group and `## Diagram` in `data-model.md`, each one `mermaid` block whose every box is labelled with its ID — `FR_034["FR-034 · …"]`, `WF_SCR_08_S_empty["WF-SCR-08.S-empty · …"]`, `DM_01["DM-01 · …"]` — and whose edges carry the trigger. The map must show every FR of the group plus every state, edge and entity those FRs name: it is how the next agent sees that a state is reachable and an action has a destination.
11. Run `trace.py scan` until no layer-06 errors remain, then `trace.py ready`.

## Self-check (already in the templates — turn ⬜ into ✅/❌)

FR files:
- Every FR follows exactly one EARS pattern, carries one `WHEN`/`WHILE`/`IF`/`WHERE` clause and describes one behaviour.
- Every FR has `Trace:` to an SCR.B or FL.E, `Data:` naming its `DM`s (or `none`), and ≥ 1 AC with measurable values.
- The group's `## Logic diagram` shows every FR, state, edge and entity the file names.
- Every non-default state, FBK and TIP is named by an FR that gives its cause, copy keys and way out; every open-app or data-entry edge has an FR; every Must/Should F reaches an FR.
- Onboarding answers are stored and applied where the personalization map says; permission results are handled.
- No code, class names or implementation details (except the storage choice in the data model).
- Relevant NFRs have become FRs.
- State machines exist for multi-state behaviour, plus an edge-case section.
- No behaviour contradicts an NFR (for example sending data to a server when the NFR says local-only).
- Every edge case that shows something the screen's `## States` lacks has a `CR` and a `00-figma-todo.md` row.
- Cross-target data FRs (only when optional targets exist): each states what is written, where (`shared-storage` / `device-sync`), what triggers it (timeline reload, sync, hand-off pickup), and what happens on failure or conflict; each traces the SCR.B or FL.E (e.g. an `open-app` edge) where it happens.
- Analytics FRs exist only for a feature `KPI:` or an NFR, and name the event from `00-market.md`.

`data-model.md`:
- Every DM traces to an FR that needs it.
- Every field has a type and constraints.
- The storage choice matches the NFRs; shared `shared-storage` entities and watch-local data are named when those targets exist.
- A migration strategy exists.

## End of step (gate)

1. Set every file to `status: review` (never `approved` yourself). `trace.py scan` shows no layer-06 errors, and `trace.py ready` lists what still blocks a build — every remaining line is a gap you either close or name.
2. Present: FR count per group, DM count, the state machines, the important edge cases, the cross-target data rules (shared store, sync, conflict rule, hand-off), the logic maps, the CRs and `00-figma-todo.md` rows raised, and every place where you had to choose between interpretations.
3. Stop and wait for approval. Next step: `mobile-roadmap`.

## Common traps

- **Code instead of requirements**: "use an `@Observable` class MoodStore…" → that is a phase decision, not an FR.
- **Unmeasurable AC**: "loads fast" → "shows within ≤ 300 ms with 365 entries".
- **One FR, several behaviours** joined by "and" → split them, one behaviour per FR, so the roadmap can assign tasks.
- **Over-design**: adding sync, accounts or analytics that the PRD does not ask for → raise a CR.
- **Drawn but not driven**: an `Empty` or `Error` frame in Figma with no FR saying when it appears and how the user leaves it — the code never reaches it.
- **Asked but never used**: an onboarding question whose answer no FR stores or applies — the personalization is a lie.
- **Forgotten flow edges**: a conditional screen change (has today been logged yet?) needs an FR too — and so does every `open-app` edge.
- **Stale widget**: saving data in the app without an FR that reloads the widget timeline → the widget shows yesterday's value.
- **Silent watch conflicts**: syncing both ways without a conflict rule → data loss nobody can test for.
- **Invisible edge case**: an FR for "permission revoked" or "store unreadable" whose screen has no state to show it — the code will have nothing to render; raise the CR and the Figma row.
- **Orphan hand-off**: an extension saves content but no FR says when the app picks it up or what happens to unreadable items.
