# Function Map — `feature-screens/_function-map.md`

> **Step-4 inventory (P0).** Built by `project-docs-feature-screens` from approved PRD + Design Direction BEFORE any per-screen file, and frozen afterwards: `F-XXX` (`F-NNN` sequential) is minted ONLY here and never re-minted or renumbered downstream. One file per project, flat — never split per screen. Presentation (sheet / fullscreen / inline) is NOT decided here — Step 5 decides. Missing information stays `DEFERRED: <question>` — never invented.

## Function inventory

| F-ID | Name (verb+object, never a UI control) | UCs | Type | GoalCrit 1-5 | UserVal 1-5 | Freq 1-5 | Aha 1-5 | DepUnlock 1-5 | Biz 0-5 | Friction 1-5 | Priority P0-P3 | Evidence (PRD/INFERRED/RECOMMENDED) | Depends on (F-IDs) | Screen (FS-XXX + role Primary/Secondary/Supporting) |
|------|----------------------------------------|-----|------|--------------|-------------|----------|-------|---------------|---------|--------------|----------------|-------------------------------------|--------------------|-----------------------------------------------------|
| `F-001` | Generate result (EXAMPLE — delete this row) | `UC-001` | Core | 5 | 5 | 4 | 5 | 3 | 0 | 2 | P0 | PRD | — | `FS-002` Primary |

- **Name** is a user-observable capability/outcome (`verb + object`); a button, spinner, card, or animation is never a function.
- **Type** is exactly one of `Core` / `Input` / `Browse` / `Configure` / `Transform` / `Review` / `Manage` / `Share` / `Recovery` / `Support` / `System`.
- **Priority bands**: `P0` core/required (without it the primary goal fails) / `P1` high / `P2` useful / `P3` supporting/later. `P0` iff `GoalCrit ≥ 4` or a hard constraint applies (legal / safety / auth dependency); a required dependency of a `P0` function is at least `P1`. `Friction` is a placement/optimization penalty only — never a reason to delete a valuable function.
- **Evidence** is exactly one of `PRD` / `INFERRED` / `RECOMMENDED`; anything undecided stays `DEFERRED: <question>`.

## Audit 1 — Duplicates

Label each finding `DUPLICATE` / `VARIANT` / `CONTEXTUAL_DUPLICATE`.

[..]

## Audit 2 — Missing (trigger → input → decision → action → result → confirm → next)

Walk the chain per goal; add absent input/review/manage/recovery/resume/confirm functions.

[..]

## Audit 3 — Coverage (every UC maps to ≥1 function, or explicit NOT MAPPED)

Every UC maps to ≥1 function here, or the row records explicit `NOT MAPPED` with the reason.

[..]

## Audit 4 — Overload flags

Flag `OVERLOADED` per the 7 P0F overload checks; function count alone is not the test.

[..]
