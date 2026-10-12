# WF-003 Onboarding Permissions

**Screen**: `WF-003`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-003 | Onboarding Permissions | FS-003 | UC-031 | EI-008 | F-055 | Action | IMMEDIATE: explainer list; CONTEXTUAL: per-row grant controls; SECONDARY: Continue |

## §A. Domain + Sources

- **Domain scope**: G10 onboarding permissions step. Three optional system grants (notifications, HealthKit, widgets), each explained before its system prompt, with progress never blocked by declines.
- **Source UC**: UC-031 (onboarding, PRD Product Truth G10). **Source EI**: EI-008 (object reading is headline-first: permission headline first, per-permission rows below). **Owner function**: F-055 grant onboarding permissions.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard reads headline-first; the explainer list wins attention, grant controls ride beneath each benefit line.
- **Wireframe structural interpretation**: One headline plus three explainer rows, each row pairing a benefit line with its grant control and live status, plus a quiet bottom Continue that stays available under every grant combination.
- **EI-008 Scan Trace**: 1. Focal (permission headline) → 2. Supporting (benefit lines) → 3. Decision (grant per row) → 4. Primary action (Continue) → 5. Peripheral (settings paths on declined rows).
- **Wireframe compositional mapping**: Headline zone realizes step 1; explainer rows realize steps 2 and 3; bottom zone realizes step 4; inline declined-row explainers realize step 5.
- **Screen Value Contract**: Primary value is informed consent (what each access buys). Minimum evidence is the three benefit lines with statuses. Supporting information is per-row grant controls. Deferred information is personalization (WF-004). Dominant information carrier is an object list (rows with state).
- **Entry**: Arrival from WF-002 via Continue. **Exit**: Continue to WF-004 under any grant combination; back to WF-002 with states preserved.
- **Archetype**: Action. **Density**: Light. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Explainer-led rows (selected)**: Benefit line dominates each row; grant control sits at the trailing edge subordinate to the text; status (undecided, granted, declined) renders as a row badge; declined rows expand an inline settings path. Interaction model is tap per row (opens the system grant flow). Hierarchy is headline-first, rows second. Disclosure is immediate for benefits, contextual for settings paths. Navigation is linear forward with back preservation. Mental model is consent-centric (understand, then decide).
- **Concept B — Control-led rows**: Large Allow buttons dominate each row with benefit text as caption beneath; statuses render as button states. Interaction model is tap-to-grant directly. Hierarchy is action-first. Disclosure is simultaneous. Navigation is linear forward. Mental model is task-centric (clear the checklist). Rejected direction: deciding before understanding raises reflexive denials on the scariest grant (HealthKit), and the rescue (settings round-trip) converts worse than one read line now.

## §C. Low-Fi Structural Evidence

- **FS-003 / Concept-A / lowfi**: Checked. Distinctness holds (only screen with per-row system-grant states). Neutrality holds. EI fidelity holds (headline and benefit lines outrank controls). UC fidelity holds (three optional grants, Continue unconditional, back preservation).
- **FS-003 / Concept-B / lowfi**: Checked. Distinctness holds (button-dominant rows exist nowhere else). Neutrality holds. EI fidelity is weak (controls outrank the headline). UC fidelity holds mechanically but denial risk rises.
- **Candidate selection input**: Concept A wins on EI fidelity and consent quality; Concept B archived. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype the winner only: interaction is non-trivial and state-heavy (three rows times three states, system sheet interleaving, inline settings paths, unconditional Continue). A static drawing cannot prove the state interleaving.

- **Prototype-A (Concept A) Function Visibility Matrix**: F-055 explainer list is IMMEDIATE (answers what each access buys before any prompt; frequency is once per install, importance is grant-rate-defining). Per-row grant controls are CONTEXTUAL (meaningless without their benefit line). Continue is SECONDARY (necessary exit kept quiet so users read). Settings paths are RARE (appear only on declined rows).
- **Prototype-A State Sequence**: P0 arrival (three undecided rows plus Continue) → P1 system sheet pending (tapped row shows waiting) → P2 granted (row badge updates, Continue unchanged) or P2d declined (inline explainer plus settings path, Continue unchanged) → P3 Continue to WF-004 with flags recorded. Progress preservation: grant flags and row states persist across back navigation to WF-002 and return.
- **Prototype-A Task Path**: 1 tap per grant plus 1 tap Continue; worst case 4 taps. System sheets are platform-owned; every in-app step is a single-pointer tap. Single-pointer equivalents are inherent (no path-based or multipoint gesture anywhere). No dead ends: declines never block; settings paths are optional detours that return to P2d.
- **Function Placement + Disclosure Model**: All three rows visible without scrolling; settings paths disclose inline only on decline; Continue stays pinned and always enabled.
- **Risks**: Discoverability risk is low (rows are full-width tappables). Density risk is low. Power-user cost is nil (one pass). Accessibility risk is status announcement per row, mitigated per §G. Platform fit is native (system sheets). Implementation complexity is medium (three independent async grant states).
- **Cross-links**: Continue targets WF-004; back targets WF-002. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are consent order (read before decide), non-blocking declines, and state clarity per row. Weakness is vertical length on small phones, contained by compact rows.
- **Remove 30% Stress Test**: Attempted removal of the widgets row and the per-row benefit lines (icons plus Allow buttons only). Result: the widgets row stays (discoverability for the front-door pattern) and benefit lines stay (they are the grant-rate mechanism). What improves is compactness; what regresses is informed consent, so nothing is removed.
- **Power User Stress Test**: Reinstallers who grant nothing still advance in 1 tap; previously granted states show granted badges without re-prompting. No repeated action is buried. Passes.
- **Recommendation**: Approve Prototype-A.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus prototype state evidence with visibility matrix (§D) plus stress tests (§E).
- **Decision**: Approve Prototype-A, allocate WF-003.
- **Research law citations**: Hick-Hyman law (one decision per row, never three at once, keeps each grant decision fast); Fitts law (56pt full-width rows place large targets near the thumb, minimizing time); Gestalt proximity (benefit line plus control in one row reads as one consent unit); WCAG SC 2.5.1 (every grant path is single-pointer, no gesture-only step); Apple HIG (44pt minimum hit regions, status pairing by label plus badge rather than badge alone).
- **No silent override**: Headline-first consent composition realizes EI-008 exactly.

## §G. Approved Wireframes

Screen value sentence: The permissions screen converts system prompts into understood choices so grants happen here, not in Settings later.
Primary meaning and action: Meaning is what each access buys; action is per-row grant with unconditional Continue.
Minimum evidence visible now: Headline plus three benefit rows with statuses plus Continue.
Supporting and deferred information: Supporting is per-row controls and declined-row settings paths; deferred is personalization (WF-004).
Dominant information carrier: Object list with per-row state.
Grouping map and relationship type: Headline isolates as focal; each row groups by proximity (benefit plus control plus badge as one consent unit); settings paths group by common region inside declined rows; Continue separates by distance as the quiet exit.
Container inventory with justification: No cards; rows use dividers as boundaries because each row is one tappable unit with inline state, and cards would add nesting without a semantic boundary; status badges justify per _common-components.md §8.6.
Open-space role: Open space between rows prevents mistaps on adjacent grant controls and keeps each consent decision independent.
Overload / long-content strategy: Fixed three-row content cannot overload; declined-row expansion scrolls with Continue pinned; narrow widths keep rows full-width with wrapped benefit lines.
Empty-state value and next action: No collection exists; the analog is First Visit (all rows undecided) versus Returning (re-entry shows recorded states); both keep Continue live.
Visual Hierarchy #1 → #4 (eye-priority order): #1 permission headline; #2 benefit lines; #3 per-row grant controls with status badges; #4 Continue control.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (headline); Zone B input area plus primary CTA (rows plus Continue); Zone C not required; Zone D navigation (back to WF-002).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navTitle §1]  Permissions |
|  [Component:headlineRow §7.1]        |
|   What each access buys you          |
|  [Component:permRow §7.1] (x3)       |
|   benefit + [Component:badge §8.6]   |
|   + [Component:grantBtn §3.2]        |
|  [Component:inlineHelp §8.3]         |
|   (declined rows only)               |
|  [Component:btnContinue §3.1]        |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: headlineRow and permRow per §7.1 List Row; badge per §8.6 Badge; grantBtn per §3.2 Secondary Button; inlineHelp per §8.3 Inline Error anatomy (guidance variant); btnContinue per §3.1 Primary Button.
Layout variants (≥1 for Medium/Dense): Light density ships one layout; small-height variant compacts rows to 52pt with Continue pinned; landscape variant keeps rows full-width with the headline on one line.
State matrix (7 states): First Visit shows three undecided rows; Returning shows recorded grant states; Loading shows the tapped row waiting while the system sheet resolves; Error is not applicable for decisions and renders declined-row guidance instead; Empty is not applicable and renders as content; Success shows granted badges with confirmation haptic; Disabled shows declined rows with inline settings paths while Continue stays enabled.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); rows are 56pt; grant controls pad to 44pt; Continue is 52pt per _app-wide-patterns.md §1.8.
Thumb-zone placement: Rows fill the mid-screen thumb band; Continue sits lower-middle above the home indicator; no top-of-screen action needs a fallback.
Meaning-group cap: Four groups maximum (headline plus three rows), at the Cowan limit; Continue is the exit, not a fifth group; settings paths disclose inside their row.
Link/CTA discipline: The single app-wide link color appears only on grant controls, settings paths, and Continue; never on benefit text or badges.
Entry / Exit points: Entry is WF-002 Continue; exits are WF-004 (Continue, any grant mix) and back to WF-002 with states preserved.
Cross-references: Source UC UC-031; Source EI EI-008; Owner function F-055.
a11y notes: VoiceOver labels name each row action plus state ("Allow notifications, undecided") per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with benefit lines wrapping; Reduce Motion uses fades for row expansion per §1.4.
Reactions: Row tap pairs [Haptic §3.1 Light] with system sheet presentation; granted rows pair [Inline Success §2.4] with [Haptic §3.0 Selection]; declined rows pair [Inline Error §2.3] guidance anatomy with [Recovery §5.5 Soft block].
