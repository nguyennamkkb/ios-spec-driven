# Feature Screen — `FS-016` Settings

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-016`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (settings, theme, language, haptics), `UC-012` (lock toggle surface), `UC-017` (Dynamic Type and accessibility controls live here) **+ `EI-005`** (control is felt as private-by-default — every row here acts on-device)
- **Status**: Draft
- **Necessity**: `top-level-area` (the control room reached from the toolbar gear on Today and History; an independently accessed destination)
- **Wireframe**: `WF-016` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: toolbar gear on `FS-005` and `FS-008` (no params); `FS-004` re-grant path lands on the reminder row (param: row id)
- **Exit targets**: `FS-017` data row; `FS-020` reminder row; `FS-021` theme row; `FS-022` language row; `FS-023` lock row; `FS-018` subscription row; back to the entry surface
- **Back behavior**: back returns to the exact entry surface; toggles apply immediately with no save step, so back never loses state
- **Route table + time budget**: N/A with reason — not an entry-point screen (a control destination)

## §3. Sections + Components

1. **Account-free identity row** — sync state (local-only vs iCloud Premium) with the subscription row beneath; grouped because identity and entitlement explain each other
   - touch target: rows 48pt tall with full-row navigation
   - safe-area notes: top-anchored below the header; rows reflow at AX5 without clipping
2. **Preference rows** — reminders, theme, language, haptics, lock, each opening its dedicated surface; grouped as one-tap doors, never inline editors (complex controls deserve their own surfaces)
   - touch target: rows 48pt; the lock toggle 44pt with its label always visible (never placeholder-only)
   - safe-area notes: scrollable middle region; no horizontal overflow at 390pt width
3. **Data and trust rows** — data management, export, privacy policy, delete path entry; grouped last as the irreversible-adjacent zone with extra spacing
   - touch target: rows 48pt; nothing destructive fires from this surface directly
   - safe-area notes: above the bottom edge; destructive-adjacent rows carry explicit consequence labels

## §4. Fields (typed)

n/a — preferences here are toggles and navigation rows owned by §5 actions and dedicated surfaces; no direct text input, no validation, no error keys on this surface.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Change a preference | `F-034` | tap row / flip toggle | always | none (applies immediately) | value applies + persists + `[Haptic §3.1 Light]` | persist-failed → toggle reverts with inline notice |
| Toggle privacy lock | `F-035` | flip lock toggle | biometrics available, else PIN fallback offered | brief enrollment check | lock state applies immediately | enroll-failed → toggle reverts with the fallback path offered |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — preferences read from the local store synchronously; nothing loads
- **content**: identity + preference + trust rows (normal control room)
- **empty**: N/A with reason — the row set is fixed inventory, never data-dependent
- **error**: persist failure reverts the toggle with an inline notice; enrollment failure offers the fallback path
- **offline**: full function (all preferences are local)
- **permission-denied**: N/A with reason — rows that need permissions route to their owning surfaces' soft-block states

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| persist-failed | UI copy: "That setting didn't stick — retry." | inline revert + retry on the row; value never silently wrong |
| enroll-failed | UI copy: "Biometrics didn't enroll — use passcode instead?" | fallback path offered inline; lock stays off until enrolled |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Preference rows | `IMMEDIATE` | They answer the screen's central question — what can I change — and the control room fails if doors are hard to find |
| Account-free identity row | `SECONDARY` | Sync state matters at purchase and device-change moments, not during daily control visits |
| Data and trust rows | `SECONDARY` | Irreversible-adjacent destinations must be findable but never prominent enough to invite mis-taps |
| Subscription row | `CONTEXTUAL` | Entitlement becomes relevant when a locked feature was just met; otherwise it stays a quiet door |

**Counter Hypothesis** — the alternative was inline editors (all preferences expanded on one long page). It loses because inline expansion mixes trivial toggles with complex surfaces (reminder times, locales), producing a page that is both overwhelming and shallow; doors keep each decision at the depth its complexity deserves.

| | |
|---|---|
| Counter hypothesis | Inline editors: every preference expanded on one page |
| Why it loses | Mixes trivial and complex decisions at one depth; overwhelming yet shallow |
| Chosen anchor | Preference rows |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given any entry surface When Settings opens Then every preference row navigates to its dedicated surface
2. Given the lock toggle When flipped on with biometrics available Then the lock applies immediately without a save step
3. Given a persist failure When toggling Then the toggle reverts with an inline notice and the stored value stays correct
4. Given VoiceOver When navigating rows Then each row announces its name, value, and destination action

## §10. Checklist

- [x] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [x] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [x] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [x] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [x] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [x] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [x] **[REQUIRED]** No screen inflation: this `FS-XXX` marks a change of context — Modal / Bottom Sheet / Accordion / Dialog / Tooltip and Error/Empty/Loading states are UI States of the parent screen, never a separate FS (§10)
- [x] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [x] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [x] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [x] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [x] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [x] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [x] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state`) + `alt-intent` — no aspect, prompt, or style here (Stage 5 owns the asset spec) (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
