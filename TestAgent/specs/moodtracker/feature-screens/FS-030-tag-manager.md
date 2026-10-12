# Feature Screen — FS-030 Tag Manager

## §1. Identity + Trace

- **ID**: `FS-030`
- **PRD feature group**: G2 Context Enrichment
- **Trace**: `UC-004` (Product Truth source, PRD §5) + `EI-006` (perceptual rationale: empty states show the next action, never blank pastel, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-030`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From the More tab through the tags row navigation link; from Context Editor through the manage-tags navigation link with return-to-editor param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Back navigation returns to More or to Context Editor with the tag set refreshed in place.
- **Back behavior**: System back returns to the originating screen; created tags persist immediately so exit never loses work.

## §3. Sections + Components

1. **Default tags section** — the 24 built-in tags rendered as non-editable rows referencing COMP / MoodChip grammar, grouped as the stable vocabulary users learn once.
   - touch target: exception — default rows are read-only reference with no target; the section keeps 44pt row height so layout rhythm matches the editable section below.
   - safe-area notes: section starts below the notch and Dynamic Island; rows wrap cleanly at 390pt width.
2. **Custom tags section** — user-created tags with rename and delete affordances, grouped as the owned vocabulary that check-in draws from.
   - touch target: each custom tag row at 44pt height; rename and delete controls at 44pt each.
   - safe-area notes: swipe actions stay clear of the home indicator; landscape keeps row controls tappable.
3. **Create section** — custom tag name input plus add control referencing COMP / CTAPill, grouped last so the next action closes the management loop.
   - touch target: name input at 44pt height minimum; add control at 52pt height minimum inside the thumb zone.
   - safe-area notes: create section floats above the keyboard and clear of the home indicator.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| custom_tag_name | string | yes — a tag needs a label to appear in check-in | 1 to 24 characters after trimming; must not duplicate an existing default or custom tag ignoring case | err_tag_name_taken |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Create custom tag | `F-060` | Tap add control | Enabled when custom_tag_name is non-blank and not a duplicate | Add control shows progress inline [Progress Inline §2.7] | Tag appears in the custom list plus [Toast §2.1] and [Haptic §3.4 Success] | tag-save-failed → §7 row 1 |
| Rename custom tag | `F-060` | Tap rename on a custom tag row | Enabled for custom tags only; default tags stay disabled | Row shows progress inline while the rename writes | Row shows the new label with [Haptic §3.1 Light] | tag-rename-failed → §7 row 2 |
| Delete custom tag | `F-060` | Tap delete on a custom tag row | Enabled for custom tags with zero attached entries, plus used tags with confirmation | Row shows progress inline while the delete writes | Tag leaves the list plus [Toast §2.1] with [Recovery §5.1 Undo toast] | tag-delete-failed → §7 row 3 |

## §6. Screen States

- **loading**: Skeleton rows over both tag sections while the tag store loads.
- **content**: Default tag rows plus custom tag rows plus the create section.
- **empty**: Custom section with zero custom tags shows a next-action line plus the create control focused as the CTA; default tags always render so the screen is never fully blank.
- **error**: Tag store unreadable → error card with Retry that re-runs the tag load.
- **offline**: N/A with reason — tags live in the on-device store with no network dependency.
- **permission-denied**: N/A with reason — managing tags requests no system permission.

### §6.1 WF State Crosswalk

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| tag-save-failed | Quoted copy: "Tag not created — try again." | Retry re-attempts creation with the typed name intact [Recovery §5.2 Retry button]; cancel clears the input |
| tag-rename-failed | Quoted copy: "Rename not saved — try again." | Retry re-attempts the rename; cancel restores the prior label |
| tag-delete-failed | Quoted copy: "Tag not deleted — try again." | Retry re-attempts the delete; cancel keeps the tag with no data change |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Create section | `IMMEDIATE` | Answers the screen's central question — growing the owned vocabulary — and carries the next action EI-006 demands |
| Custom tags section | `CONTEXTUAL` | Shows the owned tags the user can change once creation intent is visible |
| Default tags section | `SECONDARY` | Serves as stable reference that rarely needs attention after first learning |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the default tags section — lead with the full 24-tag vocabulary as a browsable catalog |
| Why it loses | A catalog-first layout turns a management task into reading; users arriving to add one tag would scroll past two dozen fixed rows before reaching the input, which contradicts the next-action-first EI-006 thesis |
| Chosen anchor | Create section |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the tag name Overtime When the user taps add Then Overtime appears in the custom list and becomes selectable at check-in.
2. Given the tag name Work differing only by case from an existing work tag When the user taps add Then the add control stays disabled with the taken-name error.
3. Given a custom tag with attached entries When the user deletes it Then confirmation precedes removal and entries keep their other context.
4. Given zero custom tags When the screen loads Then the custom section shows the next-action line with the create control.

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
