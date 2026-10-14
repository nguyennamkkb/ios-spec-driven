**Design System**: VD-001 (derive) — Archetype Management, Density Medium

# WF-012 Data Management

**Screen**: `WF-012`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-012 | FS-017 | UC-016 (delete-all ≤3 taps, settings control) | EI-008 + EI-009 | F-044 | Management |

**First Glance restate (Concept-A Thumb Instrument):** Trust-floor screens lead with consequence context, so the glance anchor is the storage summary — bytes used, entry count, sync state — the exact context every destructive decision below reads against. The export copy (safe alternative with size estimate) sits beside the danger it mitigates; the delete-all zone reveals deliberately below the fold of attention with typed-token friction proportional to irreversibility, per EI-009.

**Scan Trace mapping:** storage summary → export copy row with estimate → separated danger zone (arm → scope list → token field → confirm, disarmed until the token matches) → abandon path via Back that discards the token with nothing touched. Confirmed wipe lands on WF-005 empty-day.

**Screen Value Contract restate:** Destruction is never the first thing seen; the typed token forces comprehension rather than reflex; mismatches keep focus with a message and never lock the reader out; interruptions resume-or-restart with entries never shown as gone until confirmed gone; zero entries hides the danger zone entirely and disables export with reason.

## §B. Divergent Composition Concepts

**Concept B1 — Summary-first with below-fold danger zone.** Storage summary card on top; export row second; visually separated danger zone at scroll end requiring arm → token → confirm; confirm disabled until exact token match. Structural axes: composition consequence-first column; disclosure progressive (danger reveals deliberately); hierarchy context > escape > destruction; mental model informed consent. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_17: summary band above detail, here the storage summary above destructive action). differs-by: irreversibility axis (consent-gated destruction vs review canvas).

**Concept B2 — Export-paired checklist.** Summary on top; export and delete render as an explicit paired checklist ("back up before you burn") with a checklist state showing whether a fresh export completed this session; delete arms only after the pairing is acknowledged. Structural axes: composition paired alternatives; disclosure checklist-gated; hierarchy escape = destruction side by side; mental model pre-flight checklist. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_24: locale-proof text labeling, here the explicit scope list in plain words — entries, tags, notes, revoked Health writes). differs-by: grouping (paired safe/danger checklist vs localized canvas chrome).

**Concept B3 — Stepped confirm sequence.** Summary on top; the danger zone renders as numbered steps (1 scope review → 2 type the token → 3 confirm) with one active step at a time and Back abandoning without effect at any point. Structural axes: composition stepped sequence; disclosure one-step-at-a-time; hierarchy enforced order; mental model ceremony. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_23: honest weak/empty treatment, here the honest zero-state that hides the zone and the mismatch copy that never fabricates progress). differs-by: entry condition (deliberate stepped consent vs recovery-first funnel).

## §C. Low-Fi Structural Evidence

**B1 substance check:** Distinct in composition (single column, danger below fold) and disclosure (scroll-gated rather than step-gated). Neutrally described. EI-008/EI-009 fidelity: summary precedes destruction; token friction is proportional and typed, not a skippable alert. UC-016 fidelity: export with estimate, delete within the tap budget including token entry, Back abandonment safe.

**B2 substance check:** Distinct in grouping (export/delete pairing) and mental model (pre-flight checklist). Neutrally described. EI-008 fidelity: the safe alternative is structurally adjacent to the danger. UC-016 risk: checklist-gating must never add taps beyond the ≤3 budget — acknowledgment rides inside the existing arm step, not as an extra screen.

**B3 substance check:** Distinct in interaction (one active step) and hierarchy enforcement (order is mechanical). Neutrally described. EI-009 fidelity: ceremony scales with irreversibility. UC-016 risk: steps can feel like a funnel taxing an already-decided reader — Back-out must stay one tap from every step.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-017 §8):**

| Element | Visibility | Prototype treatment |
|---------|-----------|---------------------|
| Storage summary | IMMEDIATE | Bytes, entry count, sync state on top |
| Export copy | CONTEXTUAL | Beside the danger it mitigates, with size estimate |
| Delete-all zone | PROGRESSIVE | Separated zone below the fold of attention |
| Typed token + confirm | PROGRESSIVE | Token field + confirm disarmed until exact match |

**State sequence:** P0 resting summary + export + danger zone. P1 Loading deterministic wipe progress plus brief export writing state. P2 Error inline retry on write/wipe failure with data never half-presented as gone; token mismatch keeps focus with message; wipe interruption offers resume-or-restart; zero-entry state (summary reads zero, export disabled with reason, danger zone hidden); offline identical local content.

**Task path (taps + single-pointer equivalents):** WF-011 data row → WF-012 renders → tap export row (≥44pt touch target) → OS share sheet with the personal copy; or tap delete arm (≥44pt) → token field reveals with scope list → type shown token → tap confirm (≥44pt, armed only on exact match) → deterministic wipe with HealthKit revoke → WF-005 empty-day; Back at any point abandons with nothing touched. Typing uses the system keyboard (taps); all other controls are taps — no swipe, drag, or long-press, so the single-pointer equivalent is the tap itself.

**Risks:** Confirm must be structurally disarmed (not just visually greyed) until the token matches. The keyboard must never cover the token field. Interrupted wipes must journal so resume never double-deletes or shows live entries as gone.

## §E. Prototype Comparison + State Matrix

**Per-candidate critique:** B1 is the most direct build of the FS-017 chosen anchor (summary + progressive danger zone) with the fewest states. B2 strengthens the export pairing (saves readers the alert path would abandon) but adds checklist state to maintain. B3 maximizes deliberation through ceremony but risks taxing decided readers and needs per-step Back handling.

**Remove 30% result:** Dropping the scope list and the session export-pairing leaves summary + arm → token → confirm; informed consent thins (scope unread) — acceptable only as an early prototype slice, never release, since the scope list is the comprehension the token prices.

**Power User result:** A reader with 500 entries wants the size estimate, the exact scope, and deterministic wipe feedback; all three concepts deliver these identically — the difference is ceremony weight, where B1 is lightest.

**Comparison + recommendation:** B1 recommended — it carries EI-009 with scroll position and token friction instead of extra machinery, stays inside the ≤3-tap deletion budget, and matches the FS-017 counter-hypothesis verdict (typed comprehension over reflex alerts). B2/B3 archived if deletion-regret or accidental-arm data argues for heavier ceremony.

**7-state table:**

| State | WF-012 treatment |
|-------|------------------|
| First Visit | Summary + export + separated danger zone fully laid out; confirm disarmed |
| Returning | Summary refreshes counts; in-progress token entry is discarded (safe default) |
| Loading | Deterministic wipe progress; brief writing state on export |
| Empty | Zero entries: summary reads zero, export disabled with reason, danger zone hidden |
| Error | Inline retry on write/wipe failure; mismatch message with focus kept; resume-or-restart after interruption |
| Success | Export hands to share sheet; confirmed wipe lands on WF-005 empty-day |
| Disabled | Confirm disarmed until exact token match; export disabled with reason at zero entries |

**touch target row:** export row, delete arm, token field (full-width), and confirm all ≥ 44pt on the 44–48 ladder with ≥ 8pt spacing; summary rows read-only and non-interactive. Number trace: 24px WCAG 2.5.8 floor, 44pt Apple HIG build target, 48dp Material headroom, spacing ≥ 8pt per _app-wide-patterns.md §1.8; dangerous controls carry extra padding and separation per positional guidance.

**Layout variant (≥1 for Medium):** V1 default 390pt single column. V2 AX5 reflow: scope list and estimates wrap fully, token field stays above the keyboard with home-indicator clearance. V3 iPad portrait: summary + export left column, danger zone right column with stronger visual separation.

## §F. UX Direction Gate

**Approve: Concept B1 (summary-first, below-fold danger zone).** Key choices with research law cites: (1) Summary before destruction — Gestalt proximity + EI-008 (the consequence context shares one glance with the decision it informs; an uninformed delete is a dark pattern). (2) Typed token over system alert — Cowan + the FS-017 counter-hypothesis (alerts are skippable reflexes; typed comprehension is the only consent that counts for irreversible loss), with friction proportional per EI-009. (3) Export paired beside delete — Hick's Law used honestly (the safe alternative appears exactly where the destructive decision forms, so "back up before you burn" needs no recall). (4) Disarmed-until-match confirm with keyboard-safe layout — Fitts's Law + Apple HIG 44pt (large, separated, unambiguous targets for the irreversible action) and WCAG 4.5:1 text / 3:1 large+UI contrast on warnings.

**Archive (one line each, full content lives in §G):** §B archive: three divergent compositions logged (below-fold zone, paired checklist, stepped ceremony) with precedent rows and differs-by axes. §C archive: per-concept substance checks passed on distinctness, neutrality, and EI-008/EI-009/UC-016 fidelity. §D archive: prototype sprint ran the FS-017 visibility matrix with tap-only paths to share sheet and WF-005. §E archive: comparison recommends B1; 7-state table, touch-target row, and three layout variants recorded.

## §G. Approved Wireframe

Screen value sentence: Know exactly what exists, keep a copy first, and destroy only through deliberate typed consent — never reflex.
Primary meaning and action: Read the storage summary; export a copy with its estimate; arm, token-confirm, and wipe only with full comprehension.
Minimum evidence visible now: Bytes used, entry count, sync state, export row with size estimate, separated danger zone with scope list and disarmed confirm.
Supporting and deferred information: The share sheet owns export handoff; wipe progress reports deterministically; HealthKit revoke confirms inside the terminal state — none of it front-loads the resting screen.
Dominant information carrier: Plain-words scope and warning text; summary numbers as the secondary carrier.
Grouping map and relationship type: Summary card (proximity group of counts) → export row (similar safe-action treatment) → danger zone (strong enclosure + separation: different container, explicit warning header, token + confirm contained inside).
Container inventory with justification: Summary card [Component: Standard Card §4.1] because counts must read as one context; export row [Component: List Row §7.1]; danger zone [Component: Outlined Card §4.3] with destructive styling because separation must be structural, not decorative; token field [Component: Text Field §5.1] full-width; confirm [Component: Destructive Button §3.3] disarmed until match; wipe progress [Component: Progress Bar §12.2]; mismatch note [Component: Inline Error §8.3].
Open-space role: Wide separation above the danger zone makes destruction unmissable-as-a-boundary (never the first thing seen, never adjacent to casual rows); tight internals keep token + confirm unambiguously paired.
Overload / long-content strategy: Single scroll; danger zone below the fold of attention; zero-entry state hides the zone instead of showing a disabled trap; keyboard-aware layout keeps the token field visible.
Empty-state value and next action: Zero entries reads as honest zero with export disabled-by-reason and no danger zone; failures retry inline with data never half-presented as gone.
Visual Hierarchy #1 → #4 (eye-priority order): #1 storage summary; #2 export copy + estimate; #3 danger zone header + scope list; #4 token field + confirm.
Content Zones Map (A/B/C/D): Management archetype — A summary (hero context), B export (engagement/escape), C delete arm + scope (discovery of consequence), D token + confirm + progress utilities.
ASCII layout with component references:
```
+--------------------------------------+
| Nav: Back + Data           [§1]      |
+--------------------------------------+
| SUMMARY CARD ${surface.card} [§4.1]  |
| ${type.headline} bytes + entries     |
| sync state line ${text.secondary}    |
+--------------------------------------+
| EXPORT ROW [§7.1] ≥44pt → share      |
| JSON/CSV copy + size estimate        |
+--------------------------------------+
| DANGER ZONE [§4.3] (separated)       |
| warning header (plain words)         |
| scope list: entries/tags/notes/      |
|   Health writes revoked              |
| [ Delete arm ≥44pt §3.3 ]            |
| token field full-width [§5.1]        |
| [ Confirm ≥44pt, disarmed ] [§3.3]   |
| progress determinate [§12.2]         |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Nav Bar §1]; [Component: Standard Card §4.1]; [Component: List Row §7.1]; [Component: Outlined Card §4.3]; [Component: Text Field §5.1]; [Component: Destructive Button §3.3]; [Component: Progress Bar §12.2]; [Component: Inline Error §8.3]; [Component: Banner §8.5].
Layout variants (≥1 for Medium/Dense): V1 390pt single column; V2 AX5 reflow with wrapped scope list and keyboard-clear token field; V3 iPad portrait summary/export left with separated danger zone right.
Meaning groups: 4 (summary, export, danger scope, token + confirm) within the ≤4 cap.
Thumb-zone note: export row sits mid-screen in easy reach; delete arm and confirm sit lower-third with wide separation from casual rows (dangerous controls get extra padding + separation); Back abandonment is reachable from every step.
Link-color note: the single app-wide action color marks only the export row and retry — warning and destructive elements use their own destructive treatment with text labels, never the action color, so color always means the same behavior.
A11y notes (_app-wide-patterns.md §1.8 touch targets ≥ 44pt for export, arm, field, and confirm; §1.3 contrast 4.5:1 body text, 3:1 large text and UI components including warning text; §1.2 Dynamic Type to 200% with wrapped scope and estimates; §1.1 VoiceOver: scope list read as the confirm prerequisite, confirm announces disarmed/armed state, wipe progress announced; Reduce Motion renders wipe progress as a static determinate fill per _app-wide-patterns.md §1.4).
Entry/exit matching FS §2: entry from WF-011 data row; exit export → OS share sheet terminal, confirmed delete → WF-005 empty-day, Back → WF-011 with in-progress token abandoned without effect; control destination, pushed and popped.
Source UC/EI/F cites: Source UC-016 (delete-all within tap budget + settings control); Source EI-008 (consequence-visible controls) + EI-009 (confirmation proportional to irreversibility); Owner F-044 with sibling export-copy action present per FS-017 §5.
touch target row: export ≥ 44pt; delete arm ≥ 44pt; token field full-width ≥ 44pt; confirm ≥ 44pt disarmed until match; all on the 44–48 ladder, spacing ≥ 8pt, dangerous controls extra-separated; 24px floor, 44pt build target, 48dp headroom.
