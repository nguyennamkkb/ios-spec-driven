# Feature Screen — FS-001 Splash

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-001`
- **PRD feature group**: G8 Privacy Lock Health
- **Trace**: `UC-025` (Product Truth source, PRD §5) + `EI-007` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: the launch gate resolves to exactly one onward route — status first, never a menu)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-001`
- **Necessity**: `entry-point`
- **PRD §8 position**: Row 1, Splash, launch gate with status badge, no dependencies.

---

## §2. Entry / Exit

- **Entry points**: Cold start of the application process (tap on the app icon; return from background after process termination). No tab entry: the tab structure does not exist yet at this point. First-run arrivals and returning-user arrivals both land here before any content.
- **Exit targets**: First run routes to `FS-002` onboarding welcome. Returning run with lock disabled routes to `FS-005` Home Today. Returning run with lock enabled routes through the device authentication gate, then to `FS-005`.
- **Back behavior**: None — this is the process root. System-level exit terminates the process; there is no in-app back destination.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: once the gate passes, control hands to the 4-tab structure (Today, Stats, Calendar, More) with the center check-in control.

---

## §3. Sections + Components

1. **Brand mark zone** — Product wordmark plus version line, centered, referencing the Identity Statement. Transient, visible only while the gate resolves.
   - touch target: exception — no tappable element in this zone by design; the gate auto-advances, so no target is required because there is no user decision here.
   - safe-area notes: vertically centered clear of the notch and Dynamic Island; centered content is unaffected by the home indicator; landscape keeps the mark centered without clipping.
2. **Gate status zone** — Privacy-lock badge plus progress indicator while the store opens and the lock state is read.
   - touch target: exception — status is read-only feedback, not a control; no target required because tapping cannot change gate outcome.
   - safe-area notes: sits below the brand mark, above the home-indicator zone; never overlapped by the indicator; landscape keeps it on the visible half.
3. **Legal footer zone** — Version string and privacy footnote line ("your data stays on this device").
   - touch target: exception — static text, non-interactive; no target required because it carries no action.
   - safe-area notes: pinned above the bottom safe-area inset so the home indicator never covers it; landscape keeps it inside the trailing inset.

---

## §4. Fields (typed)

n/a — this screen captures no input. Authentication is a device-level decision resolved by the operating system, not a typed field, and routing is derived from stored flags (first-run marker, lock preference), never from user-typed data.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Pass launch gate | `F-044` | Application process start completes | Always on launch | Gate check runs: store opens and lock preference is read | First run arrives at `FS-002`; returning run arrives at `FS-005` (after device authentication when lock is on) | `store_unreadable` → gate error message + relaunch retry; `gate_timeout` → gate error message + relaunch retry |

---

## §6. Screen States

- **loading**: Gate check in progress — brand mark plus progress indicator while the store opens.
- **content**: Brand mark with resolved status badge (locked/unlocked state decided, routing imminent).
- **empty**: N/A — this screen never lists data, so there is no empty collection to represent.
- **error**: Store unreadable or gate timeout — message plus relaunch retry control.
- **offline**: N/A — the gate needs no network (local-only store per PRD §7.3), so offline changes nothing; loading/content cover it.
- **permission-denied**: N/A — a missing biometric falls back to device passcode inside the same gate; no separate denied state exists here.

### §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6. Same bridge as `Wireframes.md` §2 State Crosswalk — one mapping, stated twice.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `store_unreadable` | "Could not open your data. Relaunch to try again." | Retry control relaunches the gate check; persistent failure directs to reinstall. |
| `gate_timeout` | "Startup took too long. Relaunch to try again." | Retry control relaunches the gate check. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Gate status indicator | `IMMEDIATE` | Answers the screen's only question — whether entry is granted — within the sub-second launch budget. |
| Brand mark | `SECONDARY` | Confirms which app launched; carries no decision and must not delay the gate verdict. |
| Legal footer line | `RARE` | Reference text for compliance; almost never read during a sub-second gate. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Brand-hero anchor: oversized logo and tagline dominating the launch, gate status as a small spinner beneath. |
| Why it loses | Adds dwell to a gate whose PRD budget is interaction under 1.8s cold start; users learn nothing from branding at every launch, while a stuck gate with no visible status reads as a hang. |
| Chosen anchor | Gate status indicator |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a first-run install When the process starts Then the gate routes to `FS-002` without showing any tab structure.
2. Given a returning user with lock enabled When the gate resolves Then device authentication runs before arrival at `FS-005`.
3. Given a corrupt local store When the gate check runs Then an error message with a relaunch retry appears instead of routing.
4. Given any launch When cold start completes Then arrival at the next context happens inside the PRD launch budget with no user action required.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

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

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
