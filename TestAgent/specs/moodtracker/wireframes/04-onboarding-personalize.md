# WF-004 Onboarding Personalize

**Screen**: `WF-004`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-004 | Onboarding Personalize | FS-004 | UC-031 | EI-008 | F-056 | Action | IMMEDIATE: starter mood options; CONTEXTUAL: reminder rows; PROGRESSIVE: Finish; SECONDARY: skip-for-now |

## §A. Domain + Sources

- **Domain scope**: G10 onboarding personalize step. Reminder-time configuration plus the first deliberate mood pick that seeds a draft, finishing with defaults when skipped.
- **Source UC**: UC-031 (onboarding, PRD Product Truth G10). **Source EI**: EI-008 (object reading is headline-first: personalize headline first, option rows below). **Owner function**: F-056 personalize onboarding.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard reads headline-first; the starter mood question wins the glance, time administration follows.
- **Wireframe structural interpretation**: Headline plus a mood-chip band (the emotional payoff) above two time rows (the administration), with Finish plus skip-for-now pinned at the bottom. Mood-first order makes completion feel personal rather than bureaucratic.
- **EI-008 Scan Trace**: 1. Focal (starter mood question) → 2. Supporting (mood chips) → 3. Decision (times plus Finish) → 4. Primary action (Finish) → 5. Peripheral (skip-for-now link).
- **Wireframe compositional mapping**: Top band realizes steps 1 and 2; mid rows realize step 3; bottom zone realizes steps 4 and 5.
- **Screen Value Contract**: Primary value is a personal first moment (my mood, my times). Minimum evidence is four mood chips plus two time rows with defaults. Supporting information is the seeded-draft consequence. Deferred information is Home content (WF-005). Dominant information carrier is an editor (chips plus time rows).
- **Entry**: Arrival from WF-003 carrying grant flags. **Exit**: Finish to WF-005 with times scheduled and draft seeded when a mood was picked; back to WF-003 preserving entries.
- **Archetype**: Action. **Density**: Light. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Mood-first stack (selected)**: Starter mood chips headline the screen; reminder rows sit beneath; Finish plus skip-for-now pin the bottom. Interaction model is tap (chips single-pick, rows open inline time wheels). Hierarchy is emotion-first, administration-second. Disclosure is immediate for mood, contextual for time wheels (expand inline). Navigation is terminal forward (finishes onboarding). Mental model is identity-centric (this screen makes the app mine).
- **Concept B — Admin-first stack**: Reminder time rows headline with large wheels; mood chips compress into a secondary strip. Interaction model is tap plus wheel scroll. Hierarchy is configuration-first. Disclosure is simultaneous (both wheels open). Navigation is terminal forward. Mental model is setup-centric (finish the forms). Rejected direction: time wheels feel administrative, delay the first emotional payoff, and optimize for configuration users edit later in settings anyway.

## §C. Low-Fi Structural Evidence

- **FS-004 / Concept-A / lowfi**: Checked. Distinctness holds (only onboarding screen with input plus seeding consequence). Neutrality holds. EI fidelity holds (mood question dominates, fields below). UC fidelity holds (two optional times with defaults, optional mood, Finish always live, clash validation).
- **FS-004 / Concept-B / lowfi**: Checked. Distinctness holds (wheel-dominant layout exists nowhere else). Neutrality holds. EI fidelity is weak (administration outranks the personal question). UC fidelity holds mechanically but completion motivation drops.
- **Candidate selection input**: Concept A wins on EI fidelity and completion value; Concept B archived. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype the winner only: interaction is non-trivial and state-heavy (chip selection state, inline wheel expansion, clash validation, defaults-versus-picked semantics, seeding consequence). Static drawings cannot prove the validation interleaving.

- **Prototype-A (Concept A) Function Visibility Matrix**: F-056 starter mood options are IMMEDIATE (central personal verdict, delivers the first value moment; frequency is once, importance is completion-defining). Reminder rows are CONTEXTUAL (scheduling matters after identity). Finish is PROGRESSIVE (exit after choices). Skip-for-now is SECONDARY (defaults path, quiet by design).
- **Prototype-A State Sequence**: P0 arrival (defaults shown, chips unpicked) → P1 choosing (chip picked and/or times changed, values reflected) → P2 saving (Finish shows waiting) → P3 arrived (WF-005 with schedule plus seeded draft). Validation branch: P1 → P1v clash (inline message, offending row focused, Finish held) → P1 corrected → P2. Skip branch: P0 → P3 with defaults and no draft.
- **Prototype-A Task Path**: 1 tap (mood) plus up to 2 wheel sets plus 1 tap Finish; skip path is 1 tap. All in-app steps are single-pointer taps and wheel scrolls with tap-selectable items; no multipoint gesture exists, so no alternative path is owed. No dead ends: clash holds inline with the row focused; failure retries with values intact.
- **Function Placement + Disclosure Model**: Mood band always visible; time wheels expand inline beneath their rows (never a new screen); entered data redisplays across back navigation and validation cycles.
- **Risks**: Discoverability risk is low (chips plus rows are all visible). Density risk is low. Power-user cost is nil (one pass). Accessibility risk is wheel value announcement, mitigated per §G. Implementation complexity is medium (validation plus seeding).
- **Cross-links**: Finish targets WF-005; back targets WF-003. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are payoff order (emotion before administration) and safe skipping (defaults never punish). Weakness is wheel expansion pushing Finish down on small phones, contained by pinning.
- **Remove 30% Stress Test**: Attempted removal of the evening row (one reminder only) and the skip link. Result: both rows stay (morning plus evening is the PRD reminder shape) and the skip link stays (forced personalization drops completion). What improves is compactness; what regresses is completion rate, so nothing is removed.
- **Power User Stress Test**: One-pass screen with no repeated action; skip-for-now finishes in 1 tap; wheel values persist across back trips. Passes.
- **Recommendation**: Approve Prototype-A.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus prototype state evidence with visibility matrix (§D) plus stress tests (§E).
- **Decision**: Approve Prototype-A, allocate WF-004.
- **Research law citations**: Cowan 2001 (mood band plus two rows plus Finish stay within the 4-chunk limit); Hick-Hyman law (four mood options plus two preset rows bound the decision set, justifying the clash rule as the only validation); Fitts law (48pt chips with gaps plus 52pt Finish keep frequent targets large and near the thumb); Gestalt similarity (uniform chips group as one question); WCAG field-guidance discipline (inline messages announce via the §G notes); Apple HIG (44pt floors, keyboard-avoidance offset for wheels).
- **No silent override**: Mood-first composition realizes EI-008 exactly.

## §G. Approved Wireframes

Screen value sentence: The personalize screen turns a new install into my app with one mood tap and two optional times.
Primary meaning and action: Meaning is first personal verdict; action is Finish (or skip-for-now with defaults).
Minimum evidence visible now: Headline plus four mood chips plus two time rows with defaults plus Finish plus skip link.
Supporting and deferred information: Supporting is inline wheels and clash messaging; deferred is all Home content (WF-005).
Dominant information carrier: Editor (chips plus time rows).
Grouping map and relationship type: Mood band groups by similarity (uniform chips, one question); time rows group by proximity as the administration pair; wheels disclose inside their row by common region; Finish plus skip group by proximity as the terminal pair.
Container inventory with justification: No cards; chips per _common-components.md §10.3 and rows per §7.1 carry their own boundaries; a card around the mood band would be decorative nesting without a semantic boundary.
Open-space role: Open space separates the emotional band from the administrative rows so the payoff reads before the paperwork.
Overload / long-content strategy: Fixed content cannot overload; wheel expansion scrolls mid-body with Finish pinned; narrow widths wrap chips to two rows.
Empty-state value and next action: No collection exists; the analog is First Visit (defaults plus unpicked chips) versus Returning (back-trip restores entries); both keep Finish live.
Visual Hierarchy #1 → #4 (eye-priority order): #1 starter mood question; #2 mood chips; #3 reminder time rows; #4 Finish control with skip-for-now peripheral.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (headline); Zone B input area plus primary CTA (chips, rows, Finish); Zone C not required; Zone D navigation (back to WF-003).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navTitle §1] Personalize  |
|  [Component:moodBand §10.3] (x4)     |
|   Great Good Low Down                |
|  [Component:timeRow §7.1] Morning    |
|  [Component:timeRow §7.1] Evening    |
|  [Component:timeWheel §9.4] inline   |
|  [Component:fieldMsg §8.3] clash?    |
|  [Component:btnFinish §3.1]          |
|  [Component:skipLink §16]            |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: moodBand chips per §10.3 Tag/Chip; timeRow per §7.1 List Row; timeWheel per §9.4 Stepper value-display anatomy (wheel variant); fieldMsg per §8.3 Inline Error; btnFinish per §3.1 Primary Button; skipLink per §16 Link discipline.
Layout variants (≥1 for Medium/Dense): Light density ships one layout; small-height variant scrolls wheels under a pinned Finish; landscape variant places the mood band left and rows right with Finish pinned bottom-right.
State matrix (7 states): First Visit shows defaults with unpicked chips; Returning restores entered values across back trips; Loading shows Finish waiting while preferences persist; Error shows the save-failure message plus retry with values intact; Empty is not applicable (defaults prefill) and renders as content; Success arrives at WF-005 with schedule plus seeded draft; Disabled shows the clash-held Finish at full size with the offending row focused.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); chips pad to 48pt; rows are 52pt; Finish is 52pt per _app-wide-patterns.md §1.8.
Thumb-zone placement: Finish sits lower-middle in thumb reach; chips fill the mid-screen band; wheels expand downward within thumb range; no top action needs a fallback.
Meaning-group cap: Four groups maximum (mood, times, Finish, skip), at the Cowan limit; wheels disclose inside their row, never as new groups.
Link/CTA discipline: The single app-wide link color appears only on chips' selected state affordance, Finish, and the skip link; never on the headline or row labels.
Entry / Exit points: Entry is WF-003 Continue with grant flags; exits are WF-005 (Finish or skip) and back to WF-003 with values preserved.
Cross-references: Source UC UC-031; Source EI EI-008; Owner function F-056.
a11y notes: VoiceOver names chip state ("Great, selected") and announces wheel values plus clash messages per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with chips wrapping; Reduce Motion uses fades for wheel expansion per §1.4.
Reactions: Chip selection pairs [Haptic §3.0 Selection] with [Transition §4.2 Ease]; Finish pairs [Toast §2.1] with [Haptic §3.4 Success]; clash pairs [Inline Error §2.3] with [Haptic §3.5 Warning]; save failure pairs [Inline Error §2.3] with [Recovery §5.2 Retry button].
