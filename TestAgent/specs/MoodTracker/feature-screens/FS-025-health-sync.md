# Feature Screen — `FS-025` Health Sync

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-025`
- **PRD feature group**: Account and Growth
- **Trace**: `UC-025` (Product Truth source, PRD §5) **+ `EI-008`** (sync consent stays explicit — what flows each way, stated before it flows) + `WF-025` (back-filled Step 6 post Gate).
- **Necessity**: `persistent-state` — the standing two-way HealthKit sync state and watermark
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Settings row from `FS-024`; first-log suggestion card after the 3rd check-in; entry-detail sync badge from `FS-009`.
- **Exit targets**: Enable opens the system Health permission sheet; Learn-more expands the direction explainer inline; Done returns to origin.
- **Back behavior**: Standard push-pop; denied permission returns here with the manual-logging note.

---

## §3. Sections + Components

1. **Direction explainer** — two rows: what MoodTracker writes (entries as State of Mind) and what it reads (daily mood import).
   - touch target: rows static; learn-more 44pt expands details.
   - safe-area notes: explainer clears the navigation title and island.
2. **Permission switchboard** — write toggle, read toggle, status lines per direction.
   - touch target: toggles 44pt; status lines static.
   - safe-area notes: switchboard keeps side insets; status text wraps fully.
3. **Sync log** — last 10 sync events with timestamps and failure flags.
   - touch target: failed rows 52pt, tappable for retry.
   - safe-area notes: log scrolls with the page; bottom rows clear the tab bar zone.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| write_enabled | bool | no — defaults off | none | none |
| read_enabled | bool | no — defaults off | none | none |
| last_import_day | YYYY-MM-DD or null | no — internal watermark | must not be a future date | err_watermark_future |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Enable write `F-084` | tap toggle | system Health available | system sheet spinner | entries write within 60 seconds | health_denied → manual-logging note shown |
| Enable read `F-085` | tap toggle | system Health available | system sheet spinner | daily import watermark set | health_denied → manual-logging note shown |
| Retry failed sync `F-086` | tap failed row | row flagged failed | brief spinner | event marked synced | sync_failed → row stays flagged, retry kept |
| Disconnect `F-087` | tap footer control | either direction on | instant confirm | both directions off, watermark cleared | none |

---

## §6. Screen States

- **loading**: Skeleton switchboard while HealthKit authorization status resolves.
- **content**: Explainer + toggles with live statuses + sync log.
- **empty**: Never-synced variant shows the enable CTA instead of an empty log.
- **error**: Authorization-query failure shows retry; toggles stay in last known state.
- **offline**: Toggles usable; sync events queue with queued flags until connection returns.
- **permission-denied**: Both toggles off with the manual-logging note; the screen remains the explainer.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| health_denied | UI copy: "Health access stays off — your logs still work fully inside MoodTracker." | stay; manual path noted |
| sync_failed | UI copy: "A sync event failed — retry it here." | per-row retry |
| watermark_future | No message — watermark clamped to today | auto-correct |
| health_unavailable | UI copy: "Health sync needs iOS 17 or later." | screen explains, toggles hidden |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Direction explainer | `IMMEDIATE` | Answers the screen's central question: what flows where. |
| Permission switchboard | `CONTEXTUAL` | The consent act beside the explanation. |
| Sync log | `SECONDARY` | Audit trail for the careful. |
| Disconnect control | `SECONDARY` | Reversible exit, quiet but reachable. |
| Learn-more expander | `PROGRESSIVE` | Detail only for the cautious reader. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Enable both directions by default after one blanket system prompt. |
| Why it loses | Blanket health consent violates the explicit-per-direction rule and repeats the trust failures of data-hungry competitors; each direction earns its own yes. |
| Chosen anchor | The explainer with per-direction toggles. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given write enabled and permission granted When an entry saves Then its State of Mind record appears within 60 seconds.
2. Given permission denied When FS-025 opens Then both toggles show off with the manual-logging note.
3. Given a failed sync row When retried online Then the row flips to synced with a fresh timestamp.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [ ] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [ ] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [ ] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [ ] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [ ] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [ ] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [ ] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [ ] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
