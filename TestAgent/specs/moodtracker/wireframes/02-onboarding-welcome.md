# WF-002 Onboarding Welcome

**Screen**: `WF-002`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-002 | Onboarding Welcome | FS-002 | UC-031 | EI-008 | F-054 | Action | IMMEDIATE: value headline; CONTEXTUAL: theme preview; PROGRESSIVE: Continue; SECONDARY: Skip |

## §A. Domain + Sources

- **Domain scope**: G10 onboarding premium doorway, first of three onboarding steps. Static persuasion screen whose only job is comprehension before any permission prompt.
- **Source UC**: UC-031 (onboarding, PRD Product Truth G10). **Source EI**: EI-008 (object reading is headline-first: value headline first, supporting points below). **Owner function**: F-054 view onboarding value props.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard reads headline-first; the welcome leads with the value headline, never with chrome.
- **Wireframe structural interpretation**: Single-column pager of three proposition cards under one dominant headline, a static theme preview band beneath, and a bottom-anchored advance zone (Continue plus Skip). The headline wins first glance; Continue stays visually subordinate until the argument lands.
- **EI-008 Scan Trace**: 1. Focal (value headline) → 2. Supporting (proposition cards) → 3. Decision (Continue versus Skip) → 4. Primary action (Continue) → 5. Peripheral (Skip link).
- **Wireframe compositional mapping**: Top zone realizes scan step 1; card stack realizes step 2; bottom advance zone realizes steps 3 and 4; the Skip link realizes step 5.
- **Screen Value Contract**: Primary value is the reason to continue ("log in 10 seconds"). Minimum evidence is the headline plus three one-line propositions. Supporting information is the theme preview. Deferred information is all permissions and personalization. Dominant information carrier is an editorial flow (headline plus proof).
- **Entry**: Handoff from WF-001 on first run only. **Exit**: Continue to WF-003; Skip to WF-005 with defaults.
- **Archetype**: Action. **Density**: Light. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Headline-led card stack (selected)**: Vertical stack. Oversized value headline at top, three proposition cards below (10-second logging, free core charts, private on-device), static theme preview band, Continue plus Skip pinned at the bottom. Interaction model is tap (card expands one supporting line; Continue advances). Hierarchy is single-focal on the headline. Disclosure is immediate for the argument, progressive for Continue emphasis. Navigation is linear forward. Mental model is outcome-centric (what logging buys).
- **Concept B — Preview-led split**: Theme preview illustration dominates the upper half; propositions compress into a three-row list beneath; Continue floats over the preview. Interaction model is tap with horizontal paging through preview states. Hierarchy is comparison (preview versus list). Disclosure is simultaneous. Navigation is linear forward. Mental model is object-centric (what Home will look like). Rejected direction: preview-first wins attention but the preview means nothing to a user who has not yet read why to continue, and it compresses the argument that prevents blind permission denials later.

## §C. Low-Fi Structural Evidence

- **FS-002 / Concept-A / lowfi**: Checked. Distinctness holds (only onboarding screen with a persuasion stack and no input). Neutrality holds (structure only). EI fidelity holds (headline dominates, evidence below). UC fidelity holds (three props plus preview plus two exits, first-run only).
- **FS-002 / Concept-B / lowfi**: Checked. Distinctness holds (preview-dominant split exists nowhere else). Neutrality holds. EI fidelity is weak (preview outranks the headline, contradicting EI-008). UC fidelity holds mechanically but persuasion order inverts.
- **Candidate selection input**: Concept A wins on EI fidelity; Concept B is archived with the reason above. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype skipped with justification: the screen is static content with two navigation exits, no input, no system interaction, no state-heavy behavior, and no progressive disclosure worth proving. The Low-Fi evidence plus the visibility matrix below fully determine placement.

- **Function Visibility Matrix**: F-054 value headline is IMMEDIATE (central question, first-run comprehension). Theme preview is CONTEXTUAL (proof beside the argument). Continue is PROGRESSIVE (next step after reading). Skip is SECONDARY (escape hatch for reinstallers, deliberately quiet).
- **State Sequence**: P0 arrival (content: headline plus cards plus preview plus controls) → P1 advance (Continue to WF-003 or Skip to WF-005). Failure branch: P0 → P1f error (bundle unreadable message plus relaunch) → P0.
- **Task Path**: 1 tap to either exit. No gestures, so no single-pointer equivalent is required. No dead ends: both exits land on defined screens; system exit relaunches through WF-001 with progress unrecorded.
- **Function Placement + Disclosure Model**: Everything visible without scrolling on a reference phone; nothing deferred. Card tap expands one supporting line inline (no new screen).
- **Risks**: Discoverability risk is nil (two labeled exits). Density risk is low (four groups). Accessibility risk is reading order, mitigated per §G. Implementation complexity is low.
- **Cross-links**: Continue targets WF-003; Skip targets WF-005. No other screen links are required here.

## §E. Prototype Comparison

- **Concept A critique**: Strengths are comprehension order (argument before action) and denial prevention downstream (readers grant more). Weakness is slower advance for reinstallers, contained by the Skip hatch.
- **Concept B critique**: Strengths are visual pull (preview is attractive). Weaknesses are inverted persuasion (proof before argument) and compressed reading (three props in list rows lose the one-line-each rhythm).
- **Remove 30% Stress Test**: Attempted removal of the theme preview and one proposition card. Result: the preview stays (first-run trust needs proof) and all three cards stay (each maps to a distinct later fear: speed, paywall, privacy). What improves is advance speed; what regresses is grant rate on WF-003, so nothing is removed.
- **Power User Stress Test**: Reinstallers skip in 1 tap via the Skip link; no repeated action is buried. Passes.
- **Recommendation**: Approve Concept A.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus Function Visibility Matrix and state sequence (§D) plus stress tests (§E).
- **Decision**: Approve Concept A, allocate WF-002.
- **Research law citations**: Hick-Hyman law (two exits maximum keeps decision time flat, which justifies Continue plus Skip and nothing else); Cowan 2001 (three proposition cards plus one headline stay within the 4-chunk working-memory limit); Gestalt similarity (uniform card shape groups the three props as one argument); WCAG contrast discipline (headline legibility at 4.5:1 for small text, 3:1 for large); Apple HIG (44pt hit regions for Continue and the Skip row).
- **No silent override**: Headline-first composition realizes EI-008 exactly.

## §G. Approved Wireframes

Screen value sentence: The welcome screen earns the tap to Continue by stating three concrete reasons in one glance.
Primary meaning and action: Meaning is why this app deserves thirty seconds; action is Continue (or Skip for reinstallers).
Minimum evidence visible now: Value headline plus three proposition cards plus theme preview plus Continue plus Skip.
Supporting and deferred information: Supporting is the preview and expandable card lines; deferred is permissions (WF-003) and personalization (WF-004).
Dominant information carrier: Editorial flow (headline plus proof cards).
Grouping map and relationship type: Headline stands alone as focal by isolation; three cards group by similarity (common shape) into one argument; preview band separates by distance as proof; advance zone groups by proximity at the bottom as the decision pair.
Container inventory with justification: Three proposition cards justified as semantic boundaries (one question answered per card: speed, cost, privacy); no card-in-card nesting; page indicator dots justify as position feedback for the card pager per _common-components.md §11.2.
Open-space role: Open space separates the argument (cards) from the decision (advance zone) so Continue reads as consequence, not interruption.
Overload / long-content strategy: Fixed three-card content cannot overload; card expansion pushes the preview down with scroll fallback; narrow widths stack cards vertically.
Empty-state value and next action: No collection exists; the analog is First Visit (full argument, Continue emphasized) versus Returning (reinstallers see identical content with Skip equally reachable); both carry the same evidence.
Visual Hierarchy #1 → #4 (eye-priority order): #1 value headline; #2 proposition cards; #3 theme preview band; #4 Continue control with Skip peripheral.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (headline); Zone B input area plus primary CTA (cards plus Continue); Zone C not required; Zone D navigation (Skip link plus pager dots).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navTitle §1]  Welcome    |
|  [Component:headlineCard §4.1]       |
|   Log your mood in 10 seconds        |
|  [Component:propCard §4.1] (x3)      |
|  [Component:pageDots §11.2]  o o o   |
|  [Component:themePreview §10.2]      |
|  [Component:btnContinue §3.1]        |
|  [Component:skipLink §16]            |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: headlineCard and propCard per §4.1 Standard Card; pageDots per §11.2 Page Indicator; themePreview per §10.2 Image; btnContinue per §3.1 Primary Button; skipLink per §16 Link discipline (single app-wide link behavior).
Layout variants (≥1 for Medium/Dense): Light density ships one layout; small-height variant allows the card stack to scroll while the advance zone stays pinned; landscape variant places cards and preview side by side with controls pinned right.
State matrix (7 states): First Visit shows the full argument with Continue standard; Returning (reinstall) shows identical content with Skip equally reachable; Loading is not applicable for bundled content and renders as content; Error shows the bundle-unreadable message plus relaunch; Empty is not applicable and renders as content; Success is the content state with all elements legible; Disabled is not applicable for navigation exits and renders as content with both exits live.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); Continue is 52pt high; the Skip link pads to a 44pt row; cards meet 44pt minimum height per _app-wide-patterns.md §1.8.
Thumb-zone placement: Continue sits in the lower-middle thumb reach above the home indicator; Skip sits beside it with 8pt separation; no top-of-screen action needs a fallback.
Meaning-group cap: Four groups maximum (headline, cards, preview, advance), at the Cowan limit; card expansion is inline disclosure, not a fifth group.
Link/CTA discipline: The single app-wide link color appears only on interactive exits (Continue, Skip, expanded card affordance); never on headlines or preview art.
Entry / Exit points: Entry is WF-001 first-run handoff; exits are WF-003 (Continue) and WF-005 (Skip with defaults).
Cross-references: Source UC UC-031; Source EI EI-008; Owner function F-054.
a11y notes: VoiceOver reading order follows headline, cards, preview, controls per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with card text wrapping; Reduce Motion disables pager animation per §1.4.
Reactions: Continue pairs [Haptic §3.1 Light] with [Transition §4.4 Slide]; card expansion uses [Bottom Sheet §1.5] anatomy inline with [Transition §4.2 Ease]; bundle failure pairs [Inline Error §2.3] with [Recovery §5.2 Retry button].
