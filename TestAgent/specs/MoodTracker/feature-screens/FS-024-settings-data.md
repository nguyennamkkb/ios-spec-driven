# Feature Screen — `FS-024` Settings and Data

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-024`
- **PRD feature group**: Account and Growth
- **Trace**: `UC-024` (Product Truth source, PRD §5) **+ `EI-008`** (my data stays mine — export in seconds, deletion double-confirmed and total) + `WF-024` (back-filled Step 6 post Gate).
- **Necessity**: `persistent-state` — the standing data/privacy/consent state of the account
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Gear control on every tab; reminder row deep link from `FS-020` errors; post-purchase receipt row from `FS-023`.
- **Exit targets**: Sub-rows push `FS-020`, `FS-022`, `FS-025`, or `FS-023`; Export opens the share sheet; Delete opens the wipe confirm.
- **Back behavior**: Standard push-pop; export and delete return here with result toasts.

---

## §3. Sections + Components

1. **Account block** — Sign-in-with-Apple state, subscription row, restore link using `COMP / SettingRow`.
   - touch target: rows 52pt height, full-row tap targets.
   - safe-area notes: block starts below the navigation title, clear of the island.
2. **Data block** — Export CSV/PDF, Delete-all with `COMP / DestructiveCTA`, retention note.
   - touch target: export row 52pt; delete 52pt with separation from neighbors.
   - safe-area notes: block scrolls with the page; confirm sheet clears the home indicator.
3. **Preferences block** — analytics opt-out, app icon, about/version, privacy policy link.
   - touch target: toggle rows 52pt; links 44pt minimum.
   - safe-area notes: last row keeps bottom clearance above the tab bar zone.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| analytics_opt | bool | no — defaults on | none | none |
| export_format | enum csv/pdf | no — chosen at export | must be a known format | err_format_unknown |
| wipe_confirm | bool double-confirm | yes to delete | two explicit taps plus full-wipe acknowledgment | err_wipe_aborted |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Export data `F-079` | tap row, pick format | 1+ entries exist | generation spinner | share sheet with file | export_failed → retry offered |
| Delete all data `F-080` | tap delete + confirm twice | acknowledgment checked | wipe spinner | local+iCloud+HealthKit-created data removed, toast shown | wipe_failed → retry; nothing half-deleted |
| Toggle analytics `F-081` | tap switch | always | instant persist | preference stored, SDK silenced | none |
| Manage subscription `F-082` | tap row | premium active | instant | system subscription page opens | none |
| Open sub-screen `F-083` | tap row | always | instant push | FS-020/022/025/023 pushed | none |

---

## §6. Screen States

- **loading**: N/A — settings read synchronously; export uses inline progress, not a screen state.
- **content**: Three blocks with live account and subscription state.
- **empty**: No-entries variant disables Export with the log-first hint.
- **error**: Export failure shows inline retry on the row; settings stay usable.
- **offline**: Account and preferences usable; export works locally; subscription management notes the connection need.
- **permission-denied**: N/A with reason — no permission requested here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| export_failed | UI copy: "Export did not finish — retry." | retry regenerates the file |
| wipe_failed | UI copy: "Delete did not complete — nothing was removed. Retry." | retry; atomicity kept |
| wipe_aborted | No message — second confirm cancelled | stay on FS-024 |
| format_unknown | UI copy: "CSV and PDF are the supported formats." | fallback to CSV |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Account block | `IMMEDIATE` | Answers the screen's central question: who am I here and what do I hold. |
| Data block | `CONTEXTUAL` | Export and deletion beside the account they belong to. |
| Preferences block | `SECONDARY` | Occasional adjustments. |
| Delete control | `SECONDARY` | Irreversible, quiet by design. |
| Version/about row | `RARE` | Support-time detail. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Bury Delete three levels deep to reduce data-loss support tickets. |
| Why it loses | Buried deletion is a trust violation competitors get review-bombed for; reachable, double-confirmed deletion keeps the privacy promise auditable. |
| Chosen anchor | The account block with reachable, guarded deletion. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 2 years of entries When CSV export runs Then the file completes and the share sheet opens.
2. Given Delete confirmed twice with acknowledgment When wipe finishes Then relaunch shows a fresh unlogged state with no entries.
3. Given Delete cancelled at second confirm When it lands Then nothing is removed and FS-024 stays.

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
