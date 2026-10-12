# Feature Screen — FS-012 Entry Detail

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-012`
- **PRD feature group**: G7 History and Export
- **Trace**: `UC-023`, `UC-003` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: object reading is headline-first — the mood verdict line dominates, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-012`
- **Necessity**: `distinct-object`
- **PRD §8 position**: Row 12, Entry Detail, full context plus media plus edit plus delete plus Health badge, follows Timeline.

---

## §2. Entry / Exit

- **Entry points**: Entry row from `FS-010` carrying the entry identifier; result row from `FS-011` carrying the entry identifier with the query kept for return; return from `FS-013` after edits with refreshed values.
- **Exit targets**: Edit control opens `FS-013` with the entry identifier; delete control with its confirmation removes the entry and returns to `FS-010` with an undo affordance; share control opens the export path for this entry.
- **Back behavior**: Returns to the origin — `FS-010` restoring scroll and filters, or `FS-011` restoring the query and results.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: detail is a leaf off history browsing beside the 4-tab structure (Today, Stats, Calendar, More) and always returns to it.

---

## §3. Sections + Components

1. **Mood and timestamp header zone** — Mood verdict with timestamp plus Health sync badge referencing `COMP / BadgeDisc` when the entry synced with HealthKit.
   - touch target: header is read-only at 72pt minimum height; Health badge at 44pt tappable for sync provenance; smallest interactive element meets the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island; spans leading and trailing insets; landscape keeps verdict and badge on one line.
2. **Context and media body zone** — Tags, energy, sleep, stress, journal text, and photo/voice attachments in reading order.
   - touch target: voice playback control at 48pt; photos tappable across 56pt for fullscreen viewing; journal text is static.
   - safe-area notes: scrolling body with end-padding clearing the home indicator; media scales inside insets; landscape preserves reading order.
3. **Edit and delete controls zone** — Edit control plus delete control with its confirmation step plus share control.
   - touch target: Edit and share at 48pt; delete control at 48pt with the confirmation requiring an explicit second tap; smallest element meets the minimum.
   - safe-area notes: pinned above the bottom safe-area inset clear of the home indicator; destructive control keeps separation from Edit; landscape keeps all three reachable.

---

## §4. Fields (typed)

n/a — this screen is read-only. Every value shown is a stored fact of one entry; corrections are typed on `FS-013`, and deletion is an action (see §5), not a field.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| View entry detail | `F-041` | Arrival with an entry identifier | Entry exists in the local store | Detail resolving; waiting placeholders on slow media | Full context rendered: mood, tags, energy, journal, media, Health badge | `entry_missing` → gone message + return to origin (see §7) |
| Delete entry with undo | `F-007` | Tap on delete, then explicit confirmation | Entry exists and is deletable | Deletion applying; origin list updating | Return to `FS-010` with a 5-second undo affordance via [Snackbar §2.2] and [Recovery §5.1 Undo toast] plus [Haptic §3.2 Medium] | `delete_failed` → inline message + retry (see §7) |
| Open edit for this entry | `F-006` | Tap the Edit control | Entry exists and is within the 30-day edit window | Editor opening | `FS-013` opens prefilled with this entry's values | `edit_unavailable` → inline notice + stay on detail (see §7) |
| Share this entry as image | `F-042` | Tap the share control | Entry exists with rendered context | Share image rendering | System share surface opens with the entry image | `share_failed` → inline message + retry (see §7) |

---

## §6. Screen States

- **loading**: Detail resolving — waiting placeholders for body and media while the entry loads.
- **content**: Full entry context with edit, delete, and share controls.
- **empty**: N/A — detail is always bound to one entry; a deleted entry redirects to origin instead of rendering empty.
- **error**: Entry missing or media unreadable — message plus return control (see §7).
- **offline**: Full render from the local store; no network dependency per PRD §7.3, so offline renders identically with no banner.
- **permission-denied**: N/A — viewing a stored entry requests no permission.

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
| `entry_missing` | "This entry is gone. Returning to your timeline." | Automatic return to the origin (`FS-010` or `FS-011`); no retry possible. |
| `delete_failed` | "Delete could not complete. Try again." | Retry on the delete control; entry remains intact until deletion confirms. |
| `media_unreadable` | "One attachment could not load." | Inline notice on the affected thumbnail; remaining context renders normally. |
| `edit_unavailable` | "This entry cannot be edited right now." | Stay on detail; retry the Edit control after the store settles. |
| `share_failed` | "Share image not ready — try again." | Retry re-renders the entry image; cancel stays on detail with data unchanged. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Mood and context summary | `IMMEDIATE` | Answers the screen's central question — what happened that day — which is the whole reason detail exists as its own object. |
| Media attachments | `CONTEXTUAL` | Evidence supporting the summary; valued by therapy prep but not needed for every glance. |
| Health sync badge | `SECONDARY` | Provenance signal for sync users; irrelevant to the emotional content. |
| Edit control | `PROGRESSIVE` | Next step for the fraction of visits that correct rather than review. |
| Delete control | `RARE` | Destructive and infrequent; present for completeness, quiet by design. |
| Share control | `SECONDARY` | Image export for therapy prep or sharing; used after reviewing, never the first glance. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Media-first anchor: photos and voice player dominating, context as captions beneath. |
| Why it loses | Most entries carry no media, so media-first renders an empty hero on the common case; the mood-plus-context summary answers every visit while media serves only some. |
| Chosen anchor | Mood and context summary |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival with a valid entry identifier When detail renders Then mood, timestamp, tags, energy, journal, media, and the Health badge (when synced) are all visible.
2. Given delete tapped and confirmed When deletion completes Then return lands on `FS-010` with a 5-second undo affordance.
3. Given arrival with a deleted entry identifier When detail resolves Then the gone message appears with return to origin.
4. Given an unreadable attachment When detail renders Then the remaining context shows normally with an inline notice on the affected item.
5. Given the Edit control on an entry within 30 days When tapped Then `FS-013` opens prefilled with that entry's values.
6. Given the share control When tapped Then the system share surface opens with the entry image.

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
