# Feature Screen — FS-008 Media Attach

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-008`
- **PRD feature group**: G2 Context Enrichment
- **Trace**: `UC-007` (Product Truth source, PRD §5) + `EI-006` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: empty states show the next action — the no-media state is the actionable default with source and record controls visible, never blank pastel)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-008`
- **Necessity**: `focus-task`
- **PRD §8 position**: Row 8, Media Attach, photo picker plus 60-second voice recorder, follows the Context Editor.

---

## §2. Entry / Exit

- **Entry points**: Arrival from `FS-006` through the media row; arrival from `FS-007` through its media row; both carry the in-progress draft so attached media has a home.
- **Exit targets**: Done control returns to `FS-006` with attached media shown in the media preview row; removing all media and tapping Done returns with the preview cleared.
- **Back behavior**: Returns to the origin (`FS-006` or `FS-007`); selected photos and recorded voice are kept on the draft across the round trip.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: media attachment is a companion step of the check-in flow rooted at the Today tab, and it never alters the 4-tab structure (Today, Stats, Calendar, More).

---

## §3. Sections + Components

1. **Photo zone** — Photo source control plus thumbnail strip for up to 5 photos, each thumbnail removable.
   - touch target: source control at 52pt; each thumbnail at 56pt with a 44pt remove control; smallest element meets the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island; strip scrolls horizontally inside insets; landscape keeps source control visible.
2. **Voice zone** — Recorder with record, stop, and playback controls plus duration readout capped at 60 seconds.
   - touch target: record control at 64pt; stop and playback at 48pt each; smallest element meets the minimum.
   - safe-area notes: mid-body band with no notch interaction; duration readout stays visible while recording; landscape preserves control spacing.
3. **Done zone** — Done control plus storage footnote (media stays on this device, local cache cap applies).
   - touch target: Done control at 52pt height inside the thumb zone; footnote is static text with no target.
   - safe-area notes: pinned above the bottom safe-area inset clear of the home indicator; landscape keeps Done reachable with one thumb.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| photo_assets | list of photo references, max 5 | no — empty means no photos | Count within 5; each asset readable from the photo library | media_limit |
| voice_duration | int seconds, max 60 | no — absent means no voice note | Integer within 1–60; recording auto-stops at 60 | voice_too_long |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Attach media | `F-005` | Tap on Done with photos or voice present (or cleared) | In-progress draft exists; counts within caps | Media persisting and thumbnails rendering; Done shows waiting state | Return to `FS-006` with the media preview row updated, confirmed with [Haptic §3.1 Light] | `media_save_failed` → inline message + retry; `media_limit` → inline message + deselect path; `voice_too_long` → trimmed to cap with notice (see §7) |

---

## §6. Screen States

- **loading**: Media persisting — thumbnails render progressively and Done shows a waiting state until the attach completes.
- **content**: Photo strip plus recorder plus Done reflecting current draft media.
- **empty**: No media attached — source control plus record control with hint copy ("Add a photo or voice note"); distinct from cleared because the draft never had media.
- **error**: Media save failure — inline message plus retry (see §7).
- **offline**: Fully operational — media queues locally with no cloud upload in MVP per PRD §5; identical behavior offline.
- **permission-denied**: Photo or microphone access declined — inline explainer per resource with a settings path; Done stays available with remaining options.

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
| `media_save_failed` | "Media could not attach. Try again." | Retry on Done re-attempts; selected media stays on screen. |
| `media_limit` | "Up to 5 photos per entry. Remove one to add another." | Inline message with a deselect path; no data lost. |
| `voice_too_long` | "Voice notes stop at 60 seconds." | Recording auto-stops at the cap; playback confirms the kept portion. |
| `photo_access_denied` | "Photo access is off. Enable it in Settings to attach photos." | Inline settings path [Recovery §5.5 Soft block]; voice path stays available. |
| `mic_denied` | "Microphone access is off. Enable it in Settings to record." | Inline settings path; photo path stays available. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Photo source control | `IMMEDIATE` | Answers the screen's central question — what evidence to attach — through the most-used media path (photos dominate therapy context per PRD §2). |
| Voice recorder | `CONTEXTUAL` | Hands-free alternative for commuters; supports the photo path without rivaling it. |
| Done control | `PROGRESSIVE` | The exit that follows attachment; appears as the next step once media state is visible. |
| Storage footnote | `RARE` | Reference reassurance about on-device storage; read rarely, needed for trust. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Recorder-first anchor: large record control dominating, photo strip as accessory. |
| Why it loses | Voice notes are the rarer attachment and recording demands a quiet moment the check-in flow cannot assume; photos attach in one tap anywhere, so leading with voice slows the common case. |
| Chosen anchor | Photo source control |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival with no media When the screen opens Then the photo source control, the recorder, and hint copy are visible with an empty strip.
2. Given 5 photos attached When a 6th is picked Then the `media_limit` message appears and the existing 5 stay intact.
3. Given recording When duration reaches 60 seconds Then recording auto-stops and playback confirms the kept portion.
4. Given photo access declined When the screen opens Then the photo inline explainer with a settings path appears while the voice path stays usable.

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
