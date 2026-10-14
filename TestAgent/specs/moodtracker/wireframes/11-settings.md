**Design System**: VD-001 (derive) — Archetype Management, Density Medium

# WF-011 Settings

**Screen**: `WF-011`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-011 | FS-016 | UC-016 (settings control: theme, language, haptics) | EI-008 | F-041 | Management |

**First Glance restate (Concept-A Thumb Instrument):** Settings is the control room reached from toolbar gears, so its glance anchor is the set of current-value subtitles — plan state, theme, language, haptics, lock, storage — answering "what is on" before offering "change it." Change paths attach to the values they modify inside four stable groups (account, preferences, data + privacy, support); the diagnostics toggle and version trivia stay rare and below the everyday scan.

**Scan Trace mapping:** account + subscription group with consequence subtitles → preferences group with current values → data + privacy group with storage/lock subtitles → support group with diagnostics toggle and about expansion. Recovery arrivals with a highlight param settle on the named row after one flash.

**Screen Value Contract restate:** Every row shows its consequence without opening anything; all prefs render synchronously from cache; the diagnostics toggle persists with an effect line or reverts with an inline note; subtitles wrap fully at large text sizes with zero truncation at 390pt width.

## §B. Divergent Composition Concepts

**Concept B1 — Four grouped sections with consequence subtitles.** Account, preferences, data + privacy, and support render as separated groups; every row carries a current-value subtitle; destinations push and pop back with scroll retained. Structural axes: composition grouped list; disclosure immediate subtitles with pushed detail; hierarchy values > paths > tooling; mental model control room. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_01: per-dimension keys beside each grid, here the subtitle as the key beside each row). differs-by: mental model (control destination vs month canvas).

**Concept B2 — Sectioned list with inline diagnostics drawer.** Same top three groups, but support tooling (diagnostics toggle, version/build sheet) leaves the group system entirely and lives in a separate enclosed drawer container at the list end that expands and collapses inline; recovery highlight opens the drawer first when the named row lives inside it, then settles on the row. Structural axes: composition grouped list plus one enclosed drawer container (container-level delta, not a fourth group); interaction expand/collapse on the drawer vs direct scroll; disclosure drawer-gated rarity; hierarchy values > paths > hatched tooling; mental model console with a service hatch. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_24: fully localized chrome proving text-label rows survive locale growth, applied to consequence subtitles). differs-by: navigation (push rows within a control room vs persistent tab bar).

## §C. Low-Fi Structural Evidence

**B1 substance check:** Distinct in composition (flat grouped list, tooling as a plain group) and disclosure (everything one scroll away). Neutrally described. EI-008 fidelity: consequence subtitles on every row by construction. UC-016 fidelity: theme, language, haptics rows plus data row to WF-012, all with live values.

**B2 substance check:** Distinct in disclosure (tooling behind a drawer) and hierarchy enforcement (rarity is structural, not just positional). Neutrally described. EI-008 fidelity holds because the drawer affects only RARE tooling — no consequential control hides. UC-016 risk: recovery highlight must still reach drawer rows, so highlight expands the drawer when the named row lives inside it.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-016 §8):**

| Element | Visibility | Prototype treatment |
|---------|-----------|---------------------|
| Current-value subtitles | IMMEDIATE | Every row shows its value/consequence without opening |
| Destination rows | CONTEXTUAL | Grouped push rows for account, preferences, data, support |
| Diagnostics toggle | RARE | Support-area toggle with plain-language effect line |
| About expansion | RARE | Inline version/build expansion on demand |

**State sequence:** P0 resting grouped rows with live subtitles. P1 highlight arrival (flash once, settle scroll; unknown params ignored silently). P2 Error inline note with toggle revert on persist failure; everything else synchronous from cache, identical offline.

**Task path (taps + single-pointer equivalents):** Toolbar gear on WF-005 or WF-006 → WF-011 renders → tap destination row (≥44pt touch target) → WF-012 data, WF-013 subscription, WF-015 reminders, WF-016 theme, WF-017 language, WF-018 lock, WF-019 health, or WF-020 widget; Back pops with scroll retained. Flip diagnostics toggle (≥44pt) → persists with effect-line update. Expand about row → version sheet inline. All controls are taps or a tap-flip toggle; no swipe, drag, or long-press, so the single-pointer equivalent is the tap itself.

**Risks:** Subtitles must never truncate at AX sizes (wrap, don't clip). Unknown highlight params must render normally with no error state. Toggle failure must revert visibly with an inline note, never a blocking screen.

## §E. Prototype Comparison + State Matrix

**Per-candidate critique:** B1 is the simplest correct build — four groups, subtitles, pushes — and matches the FS-016 chosen anchor exactly. B2 additionally guarantees tooling never taxes the everyday scan, at the cost of one drawer control and highlight-must-expand logic.

**Remove 30% result:** Dropping the support group (diagnostics + about) leaves account, preferences, and data rows; daily control tasks survive fully — support tooling is RARE by classification, so this is a clean prototype slice.

**Power User result:** A reader auditing every consequence (plan renewal, lock state, storage used, haptic mode) wants all subtitles in one scan; B1 shows them with zero interaction, B2 identical for the top three groups — no power-user loss either way.

**Comparison + recommendation:** B1 recommended — with roughly twenty rows in four stable groups, learned-once/scanned-forever beats drawer machinery, and the FS-016 counter-hypothesis already rejects search-first for the same reason (subtitles are the value). B2 archived if diagnostics usage data shows accidental flips.

**7-state table:**

| State | WF-011 treatment |
|-------|------------------|
| First Visit | All four groups visible with live subtitles; support group at scroll end |
| Returning | Restores scroll position after pushed destinations pop back |
| Loading | Not applicable — rows render synchronously from cached prefs (no skeleton) |
| Empty | Not applicable — control surface, never data-dependent; rows always present |
| Error | Persist failure shows inline note on the toggle and reverts it; no error screen |
| Success | Grouped rows with current values (resting state) |
| Disabled | Diagnostics toggle reverts to last persisted state on failure; data row notes empty-data state with reason |

**touch target row:** all rows and the toggle ≥ 44pt on the 44–48 ladder with ≥ 8pt spacing; subtitles non-interactive; about expansion full-row target. Number trace: 24px WCAG 2.5.8 floor, 44pt Apple HIG build target, 48dp Material headroom, spacing ≥ 8pt per _app-wide-patterns.md §1.8.

**Layout variant (≥1 for Medium):** V1 default 390pt single column. V2 AX5 reflow: subtitles wrap to full multi-line with zero truncation, lock/storage consequence lines stack. V3 iPad portrait: two-column group grid (account + preferences left, data + support right) with identical row order per column.

## §F. UX Direction Gate

**Approve: Concept B1 (grouped subtitles list).** Key choices with research law cites: (1) Consequence subtitles as the IMMEDIATE element — Gestalt similarity (value + path in one row read as one decidable unit) and the EI-008 rule (nothing consequential hides). (2) Four stable groups, no search — Hick's Law inverted correctly (20-odd stable rows are learned once; search would add machinery for hundreds of rows that will never exist) plus Cowan's cap (4 groups). (3) Diagnostics and about as RARE trailing content — Doherty-friendly scanning (everyday answers in the first viewport, tooling one scroll away, no interaction cost). (4) 44pt rows with wrap-don't-clip subtitles — Fitts's Law + Apple HIG 44pt + WCAG 4.5:1 text / 3:1 large+UI contrast with Dynamic Type to 200%.

**Archive (one line each, full content lives in §G):** §B archive: two divergent compositions logged (flat grouped list vs tooling-drawer console) with precedent rows and differs-by axes. §C archive: per-concept substance checks passed on distinctness, neutrality, and EI-008/UC-016 fidelity. §D archive: prototype sprint ran the FS-016 visibility matrix with tap-only push paths to WF-012/013/015/016/017/018/019/020. §E archive: comparison recommends B1; 7-state table, touch-target row, and three layout variants recorded.

## §G. Approved Wireframe

Screen value sentence: See what is on across the whole app, then change exactly that — with the consequence visible before any tap.
Primary meaning and action: Read current values; tap a row to adjust it in its dedicated screen; flip diagnostics only when asked.
Minimum evidence visible now: Plan/subscription state, theme, language, haptics, notification, lock, storage, and support rows — each with its live subtitle.
Supporting and deferred information: Every adjustment defers to its destination screen; version trivia and diagnostics effects defer behind expansion; nothing consequential hides behind a default.
Dominant information carrier: Current-value subtitle text; row titles as the secondary carrier.
Grouping map and relationship type: Four proximity groups (account → preferences → data + privacy → support); rows within a group share similarity treatment; diagnostics toggle and about expansion enclose the RARE tail.
Container inventory with justification: Grouped rows [Component: List Row §7.1] with subtitles because uniform rows plus values scan as one control room; section containers ${surface.section} separate the four groups tonally; diagnostics toggle [Component: Switch §9.1] with text state label; about expansion [Component: Standard Card §4.1]; inline persist note [Component: Inline Error §8.3].
Open-space role: Group gaps separate decision domains (money vs preference vs data vs help) so a mis-tap across domains is unlikely; tight row rhythm inside groups keeps the scan fast.
Overload / long-content strategy: Single scroll of roughly twenty rows; subtitles wrap without fixed heights; about expansion grows the scroll; no search (rejected — stable groups are learned once).
Empty-state value and next action: No empty state by design (control surface always present); empty-data conditions surface as reason-labeled subtitles on the data row, routing to WF-012.
Visual Hierarchy #1 → #4 (eye-priority order): #1 current-value subtitles in account + preferences; #2 destination row titles; #3 data + privacy consequence lines; #4 diagnostics toggle and about expansion.
Content Zones Map (A/B/C/D): Management archetype — A account group (hero control), B preferences group (engagement), C data + privacy group (discovery of consequences), D support utilities.
ASCII layout with component references:
```
+--------------------------------------+
| Nav: Settings              [§1]      |
+--------------------------------------+
| ACCOUNT ${surface.section}           |
| Premium state + renewal sub [§7.1]   |
| Restore purchases row [§7.1] → WF-013|
+--------------------------------------+
| PREFERENCES                          |
| Theme: current value [§7.1] → WF-016 |
| Language: value [§7.1] → WF-017      |
| Haptics: on + effect line [§7.1]     |
| Notifications row [§7.1] → WF-015    |
+--------------------------------------+
| DATA + PRIVACY                       |
| Data: storage used [§7.1] → WF-012   |
| Export row [§7.1] → WF-010           |
| Health row: grant state [§7.1]→WF-019|
| Lock row: state [§7.1] → WF-018      |
| Widget row [§7.1] → WF-020           |
+--------------------------------------+
| SUPPORT (rare)                       |
| Diagnostics toggle + label [§9.1]    |
| About expansion: version [§4.1]      |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Nav Bar §1]; [Component: List Row §7.1]; [Component: Switch §9.1]; [Component: Standard Card §4.1]; [Component: Inline Error §8.3]; [Component: Badge §8.6].
Layout variants (≥1 for Medium/Dense): V1 390pt single column; V2 AX5 reflow with fully wrapped subtitles and stacked consequence lines; V3 iPad portrait two-column group grid preserving per-column row order.
Meaning groups: 4 (account, preferences, data + privacy, support) within the ≤4 cap.
Thumb-zone note: the most-tapped rows (theme, data, export) sit mid-scroll in comfortable thumb range; trailing support tooling is a deliberate scroll away; top-placed account rows have full-row ≥44pt targets with no reachability trap.
Link-color note: the single app-wide action color marks only interactive rows and the toggle — never subtitles, values, or decorative marks.
A11y notes (_app-wide-patterns.md §1.8 touch targets ≥ 44pt for every row and the toggle; §1.3 contrast 4.5:1 body text, 3:1 large text and UI components; §1.2 Dynamic Type to 200% with wrap-don't-clip subtitles; §1.1 VoiceOver: each row announces title + current value + destination as one label; §1.9 visible focus order matches visual order on iPad keyboard; Reduce Motion settles highlight arrivals statically with no flash animation per _app-wide-patterns.md §1.4).
Entry/exit matching FS §2: entry from toolbar gears on WF-005 and WF-006, plus highlighted recovery arrivals carrying a row param; exit pushes to WF-012, WF-013, WF-015, WF-016, WF-017, WF-018, WF-019, WF-020, and about expansion inline; pops return with scroll retained, tab-root arrival backgrounds on system back.
Source UC/EI/F cites: Source UC-016 (theme, language, haptics, data control); Source EI-008 (options with consequences visible); Owner F-041 with sibling highlight-recovery action present per FS-016 §5.
touch target row: every row ≥ 44pt; diagnostics toggle ≥ 44pt with text state label; about expansion full-row ≥ 44pt; all on the 44–48 ladder, spacing ≥ 8pt; 24px floor under the 44pt build target with 48dp headroom.
