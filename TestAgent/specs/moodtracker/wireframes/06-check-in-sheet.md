# WF-006 Check-In Sheet

**Screen**: `WF-006`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-006 | Check-in Sheet | FS-006 | UC-001, UC-016 | EI-002 | F-001 | Action | IMMEDIATE: four-mood selector; PROGRESSIVE: Save; CONTEXTUAL: context rows; SECONDARY: media row |

## §A. Domain + Sources

- **Domain scope**: G1 quick check-in entry sheet. Four-mood single pick with Save gated on selection, plus summary rows that open enrichment companions without slowing the two-tap core path.
- **Source UC**: UC-001 (log 4-level mood under 10s) plus UC-016 (widget-initiated log), PRD Product Truth G1. **Source EI**: EI-002 (one-tap check-in entry wins over all chrome). **Owner function**: F-001 log mood entry.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard bets the whole product on sub-10-second logging: the mood decision dominates, Save follows, enrichment stays quiet.
- **Wireframe structural interpretation**: Mood selector headlines at top with four large single-pick options; context and journal preview rows summarize enrichment in the middle; media row plus Save pin the bottom with Save disabled until a mood exists.
- **EI-002 Scan Trace**: 1. Focal (mood selector) → 2. Supporting (context preview rows) → 3. Decision (which mood) → 4. Primary action (Save) → 5. Peripheral (media row).
- **Wireframe compositional mapping**: Selector zone realizes steps 1 and 3; preview rows realize step 2; bottom zone realizes steps 4 and 5.
- **Screen Value Contract**: Primary value is a saved mood in two taps. Minimum evidence is four unselected moods plus disabled Save. Supporting information is context and media previews. Deferred information is the editors behind the rows. Dominant information carrier is a selector object (single-pick chips).
- **Entry**: WF-005 center control or quick-log CTA; widget deep link; returns from WF-007 and WF-008 with draft preserved. **Exit**: Save to the WF-009 confirmation over WF-005; rows to WF-007 and WF-008; cancel to WF-005 discarding the draft.
- **Archetype**: Action. **Density**: Medium. **Importance**: Core.

## §B. Divergent Composition Concepts

- **Concept A — Selector-first sheet (selected)**: Four large mood options dominate the upper half; Save pins the bottom at full width; context rows sit between as quiet summaries. Interaction model is tap (pick, then Save); rows drill to companions. Hierarchy is single-focal on the decision. Disclosure is immediate for moods, contextual for companions. Navigation is modal sheet over Today. Mental model is verdict-centric (name the feeling, done).
- **Concept B — Guided stepper sheet**: Three micro-steps (mood, context, confirm) page horizontally with dots; Save lives on the last page. Interaction model is tap plus horizontal paging. Hierarchy is progressive (one question per page). Disclosure is staged. Navigation is modal wizard. Mental model is guided-task (follow the steps).
- **Concept C — Compact inline sheet**: Mood row plus context plus Save compress into one short half-sheet; enrichment opens as expanding inline sections instead of separate screens. Interaction model is tap with inline expansion. Hierarchy is simultaneous (everything visible). Disclosure is inline-contextual. Navigation is modal half-sheet. Mental model is speed-centric (never leave the sheet).

## §C. Low-Fi Structural Evidence

- **FS-006 / Concept-A / lowfi**: Checked. Distinctness holds (only screen with gated Save plus companion rows). Neutrality holds. EI fidelity holds (decision dominates, Save follows, enrichment quiet). UC fidelity holds (4 moods in 2 taps, draft under 500ms, widget context carried).
- **FS-006 / Concept-B / lowfi**: Checked. Distinctness holds (only paged wizard). Neutrality holds. EI fidelity is partial (paging adds a third tap, straining the 2-tap budget). UC fidelity holds mechanically but speed margin shrinks.
- **FS-006 / Concept-C / lowfi**: Checked. Distinctness holds (only inline-expansion sheet). Neutrality holds. EI fidelity holds for speed but strains the Cowan cap (all editors visible at once). UC fidelity holds mechanically.
- **Candidate selection input**: Concepts A and C advance (selector-first versus inline-compact is the genuine speed-structure question); Concept B archived for breaking the 2-tap budget. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Core screen: two mandatory candidates, each with matrix, state sequence, task path, placement, and risks.

- **Prototype-A (Concept A) Function Visibility Matrix**: F-001 four-mood selector is IMMEDIATE (the single decision the sub-10-second budget exists for; frequency is daily, importance is product-defining). Save is PROGRESSIVE (commit follows the decision; disabled until it exists). Context rows are CONTEXTUAL (enrichment for users with seconds to spare). Media row is SECONDARY (rare path, present for discoverability).
- **Prototype-A State Sequence**: P0 fresh (four unselected moods, Save disabled) → P1 picked (mood selected, Save enabled) → P2 saving (Save waiting) → P3 confirmed (handoff to the WF-009 confirmation over WF-005). Companion branch: P1 → P1c context editing on WF-007 or WF-008 → P1 restored with previews updated. Failure branch: P2 → P2f inline message plus retry with selection preserved → P2.
- **Prototype-A Task Path**: Core path is 2 taps (pick, Save). Enriched path adds row drills with draft preserved. Widget path carries context into P0 and converges on the same P2. Every step is a single-pointer tap; no gesture-only step exists. No dead ends: cancel discards explicitly; retry preserves selection.
- **Prototype-A Function Placement + Disclosure Model**: Selector plus Save always visible without scrolling; companions live one drill down; previews summarize without editing inline.
- **Prototype-A Risks**: Discoverability risk is low (rows labeled with previews). Density risk is low. Power-user cost is nil on the core path (2 taps). Accessibility risk is selection-state announcement, mitigated per §G. Implementation complexity is medium (draft persistence plus widget context).
- **Prototype-C (Concept C) Function Visibility Matrix**: Selector is IMMEDIATE; inline context sections are CONTEXTUAL (expand in place); Save is PROGRESSIVE; media inline is SECONDARY.
- **Prototype-C State Sequence**: P0 fresh (compact rows) → P1 picked → P1x expanded (one inline section open, others collapsed) → P2 saving → P3 confirmed. Failure branch mirrors Prototype-A.
- **Prototype-C Task Path**: Core path is 2 taps; enriched path expands inline (fewer screens, more scroll). Single-pointer throughout.
- **Prototype-C Function Placement + Disclosure Model**: Everything reachable without leaving; at most one inline section open at a time (accordion discipline).
- **Prototype-C Risks**: Density risk is medium-high (expansion pushes Save down, risking scroll on small phones); Cowan strain (open section adds a fifth group); otherwise matches Prototype-A.
- **Cross-links**: Save handoff targets WF-009 over WF-005; context rows target WF-007; media row targets WF-008; cancel returns to WF-005. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are guaranteed 2-tap core path with Save always visible and Cowan-safe grouping. Weakness is an extra screen for enrichment (accepted: enrichment is the minority path).
- **Prototype-C critique**: Strengths are zero screen-hops for enrichment. Weaknesses are Save displacement during expansion and fifth-group strain, both worst on the small phones commuters use one-handed.
- **Remove 30% Stress Test**: Attempted removal of the journal preview row and the media row from Prototype-A. Result: journal preview stays (therapy-value discovery), media row stays (one-line discoverability for the attachment path). What improves is vertical calm; what regresses is feature discovery for first-month users, so both stay.
- **Power User Stress Test**: Daily loggers complete pick-plus-Save in 2 taps with no scrolling on either candidate; Prototype-A keeps Save pinned under all states while Prototype-C risks a scroll-to-Save after expansion. Prototype-A wins for repetition.
- **Comparison table**: Tap count ties on the core path; Save stability favors A; enrichment hops favor C; Cowan load favors A; small-phone safety favors A.
- **Recommendation**: Approve Prototype-A.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus two prototype state evidences with matrices (§D) plus stress tests and comparison (§E).
- **Decision**: Approve Prototype-A, allocate WF-006.
- **Research law citations**: Hick-Hyman law (four options plus one Save bound the decision set, which is why enrichment lives one drill down); Fitts law (56pt mood options with gaps plus 52pt pinned Save minimize time for the highest-frequency task); Doherty Threshold (draft under 500ms reserves the sub-400ms perception budget with waiting state on Save); Cowan 2001 (selector, context, media, Save stay at four groups); Gestalt similarity (uniform mood options group as one decision); WCAG SC 2.5.1 (tap-only path needs no gesture equivalent); Apple HIG (44pt floors, primary action in lower-middle reach).
- **No silent override**: Selector-first composition realizes EI-002 exactly.

## §G. Approved Wireframes

Screen value sentence: Check-in turns a feeling into a saved entry in two taps, with enrichment one drill away and never in the way.
Primary meaning and action: Meaning is which mood; action is pick then Save.
Minimum evidence visible now: Four unselected moods plus context previews plus media row plus disabled Save.
Supporting and deferred information: Supporting is preview rows; deferred is the editors behind them (WF-007, WF-008).
Dominant information carrier: Selector object (single-pick options).
Grouping map and relationship type: Four moods group by similarity (uniform options, one decision); context rows group by proximity as the enrichment pair; media row separates by distance as the rare path; Save isolates by position as the terminal commit.
Container inventory with justification: No cards; mood options justify as selection controls per _common-components.md §10.3 with selected-state pairing; rows justify per §7.1; a card around the selector would be decorative nesting.
Open-space role: Open space separates the decision (moods) from the commit (Save) so the two taps read as pick-then-confirm, and cushions rows against mistaps.
Overload / long-content strategy: Fixed content fits without scrolling on a reference phone; preview text truncates to one line; Dynamic Type growth to 200% scrolls rows with Save pinned.
Empty-state value and next action: No collection exists; the analog is First Visit (unselected moods, hint copy) versus Returning (identical fresh draft each visit); both show disabled Save until selection.
Visual Hierarchy #1 → #4 (eye-priority order): #1 four-mood selector; #2 Save control; #3 context preview rows; #4 media row.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (sheet title plus draft state); Zone B input area plus primary CTA (selector plus Save); Zone C not required; Zone D navigation (cancel plus row drills).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:grabber §6.1]            |
|  [Component:sheetTitle §1] Check-in  |
|  [Component:moodPick §10.3] (x4)     |
|   Great Good Low Down                |
|  [Component:ctxRow §7.1] context     |
|  [Component:journalRow §7.1] note    |
|  [Component:mediaRow §7.1] media     |
|  [Component:btnSave §3.1] disabled>  |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: grabber per §6.1 Bottom Sheet; sheetTitle per §1 Nav Bar (modal variant); moodPick per §10.3 Tag/Chip (single-select); ctxRow, journalRow, and mediaRow per §7.1 List Row; btnSave per §3.1 Primary Button with disabled-at-full-size behavior.
Layout variants (≥1 for Medium/Dense): Medium ships a default plus a compact variant (moods in a 2-by-2 grid on short phones, Save pinned) plus a 200% Dynamic Type variant (selector scrolls, Save pinned).
State matrix (7 states): First Visit shows unselected moods with hint copy; Returning shows an identical fresh draft; Loading shows Save waiting while the entry persists; Error shows the inline message plus retry with selection preserved; Empty is not applicable and renders as the fresh draft; Success hands to the WF-009 confirmation with streak delta; Disabled shows Save disabled at full size until a mood is picked.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); moods pad to 56pt; rows are 48pt; Save is 52pt per _app-wide-patterns.md §1.8.
Thumb-zone placement: Moods fill the mid-screen thumb band; Save sits lower-middle above the home indicator; cancel sits top-trailing with no fallback needed (non-critical).
Meaning-group cap: Four groups maximum (moods, context, media, Save), at the Cowan limit; companions disclose on their own screens, never as new groups here.
Link/CTA discipline: The single app-wide link color appears only on the Save control and row drill accessories; never on mood labels or preview text.
Entry / Exit points: Entry is WF-005 CTA or center control, widget deep link, WF-007 return, WF-008 return; exits are WF-009 confirmation over WF-005 (Save), WF-007 (context rows), WF-008 (media row), WF-005 (cancel).
Cross-references: Source UC UC-001 plus UC-016; Source EI EI-002; Owner function F-001.
a11y notes: VoiceOver names each mood with selection state ("Low, selected, 2 of 4") and announces Save enablement per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with pinned Save; Reduce Motion uses fades for selection change per §1.4.
Reactions: Mood pick pairs [Haptic §3.0 Selection] with [Transition §4.2 Ease]; Save pairs [Toast §2.1] with [Haptic §3.4 Success] and [Transition §4.4 Slide]; save failure pairs [Inline Error §2.3] with [Recovery §5.2 Retry button].
