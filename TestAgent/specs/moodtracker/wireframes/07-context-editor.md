# WF-007 Context Editor

**Screen**: `WF-007`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-007 | Context Editor | FS-007 | UC-004, UC-005, UC-006 | EI-002 | F-003 | Action | IMMEDIATE: tag chip grid; CONTEXTUAL: meter rows; SECONDARY: journal input; PROGRESSIVE: Done |

## §A. Domain + Sources

- **Domain scope**: G2 context enrichment companion. Tag multi-pick plus energy, sleep, and stress meters plus a 500-char journal input, all attaching to the open draft without leaving the check-in flow.
- **Source UC**: UC-004 (tags) plus UC-005 (energy, sleep, stress) plus UC-006 (journal), PRD Product Truth G2. **Source EI**: EI-002 (one-tap check-in entry wins over chrome; enrichment must never slow the core path). **Owner function**: F-003 enrich with tags-energy-sleep-stress (journal rides the same Done commit).
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard treats context as spice: tags answer fastest, meters add depth, journal adds therapy value last.
- **Wireframe structural interpretation**: Tag grid headlines (fastest input first); three meter rows follow (numeric depth); journal input with counter plus Done closes the screen. Done returns with everything attached.
- **EI-002 Scan Trace**: 1. Focal (tag grid) → 2. Supporting (meter rows) → 3. Decision (what shaped today) → 4. Primary action (Done) → 5. Peripheral (journal counter, media row link).
- **Wireframe compositional mapping**: Tag zone realizes steps 1 and 3; meters realize step 2; bottom zone realizes steps 4 and 5.
- **Screen Value Contract**: Primary value is attached context in seconds (tags first). Minimum evidence is the tag grid plus three meter rows plus journal input. Supporting information is live counters and validation messages. Deferred information is media (WF-008) and the save itself (WF-006). Dominant information carrier is an editor (chips plus meters plus text).
- **Entry**: WF-006 context rows; WF-008 return with context preserved; tag-manager deep link returning here. **Exit**: Done to WF-006 with rows updated; media row to WF-008; back preserves all entries.
- **Archetype**: Action. **Density**: Medium. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Tags-first stack (selected)**: Tag grid dominates the upper half; meters compress to three labeled rows; journal input with counter sits above pinned Done. Interaction model is tap (tags toggle, meters drag or step, journal types). Hierarchy is speed-ordered (fastest input first). Disclosure is immediate for tags, contextual for meters, secondary for journal length. Navigation is companion modal returning to the draft. Mental model is spice-centric (season the entry fast).
- **Concept B — Journal-first editorial**: Large journal input headlines with the counter prominent; tags compress to a horizontal strip; meters collapse into one expandable row. Interaction model is type-first with tap accessories. Hierarchy is depth-first (richest input leads). Disclosure is immediate for journal, progressive for meters. Navigation matches Concept A. Mental model is diary-centric (write it out). Rejected direction: typing is the slowest input and breaks the sub-10-second budget for the tag-only majority, while burying the meters that power correlation charts.

## §C. Low-Fi Structural Evidence

- **FS-007 / Concept-A / lowfi**: Checked. Distinctness holds (only screen with grid plus meters plus journal). Neutrality holds. EI fidelity holds (fastest input first, slowest last, Done progressive). UC fidelity holds (24 defaults plus customs, 1-to-5 energy and stress, half-hour sleep steps, 500-char cap).
- **FS-007 / Concept-B / lowfi**: Checked. Distinctness holds (journal-dominant editor exists nowhere else). Neutrality holds. EI fidelity is weak (slowest input leads, straining EI-002). UC fidelity holds mechanically.
- **Candidate selection input**: Concept A wins on EI fidelity and budget compliance; Concept B archived. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype the winner only: interaction is non-trivial and state-heavy (multi-select grid, three meter types with distinct gestures, live counter with cap, Done commit with partial failure). Static drawings cannot prove the commit interleaving.

- **Prototype-A (Concept A) Function Visibility Matrix**: Tag grid is IMMEDIATE (answers what shaped today in one tap per tag; frequency is per entry, importance is correlation-fueling). Meter rows are CONTEXTUAL (numeric depth for users with seconds to spare). Journal input is SECONDARY (richest but slowest; quiet by design). Done is PROGRESSIVE (exit after context is visible).
- **Prototype-A State Sequence**: P0 fresh (unset rows with hint copy) or prefilled (return visit reflects draft) → P1 editing (tags toggle, meters move, counter live) → P2 committing (Done waiting) → P3 returned (WF-006 rows updated). Validation branch: P1 → P1v over-cap or unknown-tag notice (inline, text preserved) → P1. Failure branch: P2 → P2f inline message plus retry with selections intact → P2.
- **Prototype-A Task Path**: Tags path is N taps for N tags; meters path is drag or stepper taps; journal path is type plus Done. Meter drags carry single-pointer equivalents (stepper buttons beside each slider; journal has no gesture). No multipoint gesture exists. No dead ends: validation holds inline with focus; retry preserves everything; back preserves all entries.
- **Function Placement + Disclosure Model**: Grid plus meters plus journal all visible with scroll; nothing needs a separate screen; media link stays a quiet row; entered data redisplays across back trips and validation cycles.
- **Risks**: Discoverability risk is low (all editors visible). Density risk is medium (three editor kinds) contained by speed ordering. Power-user cost is low (tags-only users ignore the rest). Accessibility risk is meter value announcement plus counter announcement, mitigated per §G. Implementation complexity is medium (three input kinds, one commit).
- **Cross-links**: Done returns to WF-006; media row targets WF-008. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are speed ordering (tags first, typing last) and single-commit simplicity (one Done for all context). Weakness is scroll length on small phones, contained by pinned Done.
- **Remove 30% Stress Test**: Attempted removal of the stress meter row and the journal counter display. Result: the stress row stays (correlation input per PRD scope) and the counter stays (cap feedback prevents truncation surprise). What improves is compactness; what regresses is data completeness and trust, so nothing is removed — instead the journal input starts collapsed to three lines.
- **Power User Stress Test**: Tag-only users toggle and Done in seconds without touching meters or journal; repeat tag sets are visible without searching; meter power users drag with stepper fallback. Nothing repeated is buried. Passes.
- **Recommendation**: Approve Prototype-A with the collapsed-by-default journal height.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus prototype state evidence with visibility matrix (§D) plus stress tests (§E).
- **Decision**: Approve Prototype-A, allocate WF-007.
- **Research law citations**: Cowan 2001 (tags, meters, journal, Done read as four groups; journal starts collapsed so open groups stay at four); Hick-Hyman law (24 tags are recognition picks, not recall decisions, which is why the grid outranks typing); Fitts law (44pt chips with gaps plus 48pt meter grab areas keep high-frequency targets near the thumb); Gestalt similarity (uniform chips group as one question; uniform meter rows group as one depth question); WCAG SC 2.5.1 (every drag carries a stepper single-pointer equivalent); Apple HIG (44pt floors, keyboard-avoidance for the journal).
- **No silent override**: Speed-ordered composition respects EI-002 exactly (enrichment never slows the core path).

## §G. Approved Wireframes

Screen value sentence: The context editor seasons the open draft with tags, meters, and an optional note in one commit.
Primary meaning and action: Meaning is what shaped today; action is Done (media via quiet row).
Minimum evidence visible now: Tag grid plus three meter rows plus journal input with counter plus Done.
Supporting and deferred information: Supporting is counters and validation messages; deferred is media editing (WF-008) and saving (WF-006).
Dominant information carrier: Editor (chips plus meters plus text).
Grouping map and relationship type: Tag grid groups by similarity (one multi-pick question); meter rows group by uniform row shape (one depth question); journal separates by distance as the slow path; Done isolates by position as the single commit.
Container inventory with justification: No cards; chips justify per _common-components.md §10.3, meter rows per §9.4 value-display anatomy, journal per §5.1 text field; cards around editor bands would be decorative nesting.
Open-space role: Open space separates the fast band (tags) from the slow band (journal) so tag-only users feel done early, and cushions meter thumbs against mistaps.
Overload / long-content strategy: Grid wraps with scroll; meters stay one line each; journal starts collapsed and grows to a capped height with scroll; Done pins above the keyboard.
Empty-state value and next action: Fresh draft shows hint copy ("Add what shaped today") as empty-state value with Done live; cleared-after-entry is impossible here (draft still open).
Visual Hierarchy #1 → #4 (eye-priority order): #1 tag chip grid; #2 meter rows; #3 journal input with counter; #4 Done control.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (editor title plus draft reference); Zone B input area plus primary CTA (grid, meters, journal, Done); Zone C not required; Zone D navigation (back to WF-006, media row link).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navTitle §1] Context     |
|  [Component:tagGrid §10.3] 24+custom |
|  [Component:meterRow §9.4] energy    |
|  [Component:meterRow §9.4] sleep     |
|  [Component:meterRow §9.4] stress    |
|  [Component:journal §5.1] + counter  |
|  [Component:mediaLink §7.1]          |
|  [Component:btnDone §3.1]            |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: tagGrid per §10.3 Tag/Chip; meterRow per §9.4 Stepper value display; journal per §5.1 Text Field; mediaLink per §7.1 List Row; btnDone per §3.1 Primary Button.
Layout variants (≥1 for Medium/Dense): Medium ships a default plus a compact variant (meters collapse labels, journal starts one line) plus a 200% Dynamic Type variant (grid scrolls, Done pinned, meters keep 48pt grab areas).
State matrix (7 states): First Visit shows unset rows with hint copy; Returning (back-trip or second entry) restores entered values; Loading shows Done waiting while values attach; Error shows the inline message plus retry with selections intact; Empty shows the fresh-draft hint state with Done live; Success returns with updated preview rows and light haptic; Disabled shows over-cap journal holding Done with the counter flagged until valid.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); chips pad to 44pt; meter thumbs grab across 48pt tracks; Done is 52pt per _app-wide-patterns.md §1.8.
Thumb-zone placement: Grid fills the mid-screen band; Done pins lower-middle above the keyboard; meter steppers sit trailing within thumb range; no top action needs a fallback.
Meaning-group cap: Four groups maximum at the Cowan limit; journal collapse keeps open groups at four; media link is chrome, not a fifth group.
Link/CTA discipline: The single app-wide link color appears only on selected chips' affordance, Done, and the media link accessory; never on labels or counters.
Entry / Exit points: Entry is WF-006 rows, WF-008 return, tag-manager return; exits are WF-006 (Done with context) and WF-008 (media row), plus back with values preserved.
Cross-references: Source UC UC-004 plus UC-005 plus UC-006; Source EI EI-002; Owner function F-003.
a11y notes: VoiceOver names chip state, announces meter values on change, and reads the counter plus validation messages per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with pinned Done; Reduce Motion uses fades for grid toggles per §1.4.
Reactions: Tag toggle pairs [Haptic §3.0 Selection] with [Transition §4.2 Ease]; meter set pairs [Haptic §3.1 Light] with [Inline Success §2.4] on valid commit; over-cap pairs [Inline Error §2.3] with [Haptic §3.5 Warning]; commit failure pairs [Inline Error §2.3] with [Recovery §5.2 Retry button].
