# Wireframe — WF-030 Tag Manager

**Screen**: `WF-030`
**Owner FS**: `FS-030` Tag Manager | **Source UC**: UC-004 | **Source EI**: EI-006 | **Owner F**: F-060 | **Archetype**: Management | **Importance**: Supporting | **Density**: Light | **Group**: g2

## §A. Domain + Sources

Domain scope: G2 Context Enrichment — owned vocabulary management: stable default tags as reference plus custom tags with rename and delete plus a creation input.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-030 | Tag Manager | FS-030 | UC-004 | EI-006 | F-060 | Management | IMMEDIATE: create section; CONTEXTUAL: custom tags section; SECONDARY: default tags section |

**Selected direction First Glance (from Design_Direction)**: empty states show the next action, never blank pastel — the no-custom-tag state leads with creation, reference lists sit below.
**Wireframe structural interpretation**: the create input leads as the headline object; custom tags follow as the editable collection; default tags close as quiet reference; the next action is never buried under two dozen fixed rows.

**EI-006 Scan Trace**: 1. Focal (create input as the next action) → 2. Supporting (custom tag rows) → 3. Decision (rename, delete, or add) → 4. Primary action (add tap) → 5. Peripheral (default reference rows).
**Wireframe compositional mapping**: Zone B carries the actionable list (create plus custom rows); Zone D carries navigation plus the reference tail; the add control sits in the thumb band.

**Screen Value Contract**: primary value is growing the owned check-in vocabulary; minimum evidence is the name input plus add control plus custom rows; supporting information is the default tag reference; deferred information is check-in usage itself (lives on the check-in surfaces). Dominant carrier is the management list.

Entry: from the More tab via tags row; from the Context Editor via manage-tags control with return param. Exit: system back to origin with created tags persisted immediately.

## §B. Divergent Composition Concepts

Concept A — Create-first manager (composition: vertical list with create section pinned above the keyboard; hierarchy: input first, owned rows second, reference last; disclosure: delete behind row action with confirm for used tags; navigation: pushed from More or Context Editor; mental model: object-centric collection). Duplicate names disable the add control inline.

Concept B — Catalog-first browser (composition: default vocabulary as a browsable grid hero with custom section below; hierarchy: reference first, creation last; disclosure: creation collapsed behind an add row; navigation: same origin; mental model: outcome-centric library). Differs from A on hierarchy (reference first vs input first), disclosure (collapsed vs pinned creation), and pacing (browse-then-add vs add-first).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on headline order; neutral; EI-006 fidelity holds (create action first, never a blank list); UC-004 fidelity holds (create, rename, delete reachable in one pass). Pass.

Concept B check: structurally distinct (catalog hero vs input headline); neutral; EI-006 fidelity fails here (reference catalog wins first glance over the create action); UC-004 management costs a scroll past fixed rows. Pass with fidelity failure recorded.

Candidate selection input: prototype Concept A; Concept B loses because catalog-first reading turns a management task into browsing and buries the next action.

## §D. Functional Prototype Sprint

Prototype: FS-030 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here inline duplicate validation plus rename-in-place plus conditional delete confirmation plus undo make the row interactions state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Manage tags (F-060) create custom tag | IMMEDIATE | medium | high | create zone | grows the owned vocabulary, the screen's task |
| Custom tag rows with rename | CONTEXTUAL | medium | high | owned list | the changeable collection once intent is visible |
| Default tag reference | SECONDARY | low | medium | tail section | stable vocabulary rarely needing attention |
| Delete custom tag | PROGRESSIVE | low | medium | row action | appears per-row, with confirmation for used tags |

State Sequence: P0 entry → P1 Loading (skeleton rows over both sections) → P2 Success content (defaults plus customs plus create) → P3 type name with duplicate check disabling add via [Inline Error §2.3] → P4 add tap with [Progress Inline §2.7] → P5 row appears plus [Toast §2.1] and [Haptic §3.4 Success]. Rename path: tap rename → edit inline → confirm with [Haptic §3.1 Light]. Delete path: row action → confirm when used → removal with [Recovery §5.1 Undo toast]. Failures use [Recovery §5.2 Retry button] with typed names kept.

Task Path: add path is type → tap add (2 steps); rename path is tap rename → edit → confirm; delete path is row action → confirm → undo window. Row actions use explicit controls plus swipe actions with tap equivalents (single-pointer equivalent per WCAG SC 2.5.1). No dead ends.

Function Placement + Disclosure Model: create stays pinned above the keyboard; custom rows stay contextual; defaults stay secondary; delete stays progressive per row; no separate screen needed.

Risks: duplicate-name confusion (mitigated by case-insensitive inline check); used-tag delete regret (mitigated by confirmation plus undo); long custom lists (mitigated by scroll with create pinned).

## §E. Prototype Comparison

Concept A critique: strengths are immediate creation with no scroll tax; weakness is the defaults tail consuming length, acceptable as quiet reference. Concept B critique: strengths are vocabulary discovery; weaknesses are buried creation and contradicted action-first order.

Remove 30% stress test: removed per-row rename buttons into a tap-row-to-rename pattern and dropped the defaults section header to a bare divider line; create plus rows plus delete remain. Result: management intact with fewer visible controls; rename costs one extra tap, confined to a secondary path.

Power User stress test: bulk creation (several tags in a row) keeps focus in the input with the add control fixed; no sheet or mode switch between adds; rename stays reachable per row. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Taps to create | 2 | 3–4 with scroll |
| Headline order | input first | catalog first |
| Rename reachability | 1 tap | 2 taps |

Recommendation: Concept A wins; allocated as WF-030.

Seven-state coverage: First Visit shows defaults plus a next-action line in the custom section; Returning shows the grown custom list; Error shows the retry card; Loading shows skeleton rows; Empty covers zero custom tags with the create control as CTA (defaults always render, so never fully blank); Success is the updated list plus toast; Disabled covers default rows (non-editable) and duplicate-blocked add.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-030. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt similarity (custom rows share one treatment, defaults another); Hick's law (one creation CTA); Cowan cap (3 sections); Fitts's law (add at 52pt in thumb band, row controls 44pt); WCAG touch and contrast floors; Apple HIG list-row minima. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-030 grows and tends the owned tag vocabulary with creation first, custom rows second, and defaults as quiet reference.
Primary meaning and action: the owned collection is the meaning; the add control is the action.
Minimum evidence visible now: name input, add control, custom tag rows.
Supporting and deferred information: supporting is the default tag reference; deferred is check-in usage on the logging surfaces.
Dominant information carrier: management list with pinned creation.
Grouping map and relationship type: create input groups with add by common region as one commit unit; custom rows group by similarity as the owned collection; default rows group by muted similarity as reference; delete attaches per row by connectedness.
Container inventory with justification: one container for the custom collection (semantic boundary of owned vocabulary) plus one for the defaults (reference boundary); create is unboxed and pinned, justified because the next action must not read as list content.
Open-space role: space between custom rows and defaults marks the owned-versus-given boundary; space above the keyboard protects the add control.
Overload / long-content strategy: custom list scrolls; defaults tail scrolls beneath; Dynamic Type growth expands rows without overlap.
Empty-state value and next action: zero custom tags show a next-action line with the create control focused; defaults still render so the screen holds value.
Visual Hierarchy #1 → #4 (eye-priority order): #1 create input plus add; #2 custom tag rows; #3 rename and delete affordances; #4 default reference rows.
Content Zones Map (A/B/C/D): Management archetype — Zone B Actionable List (create plus custom rows plus defaults); Zone D Navigation plus row-action bar; Zone A and Zone C not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; create input [Component:textField §5.1] with add [Component:btnPrimary §3.1]; custom rows [Component:listRow §7.1] with row actions [Component:swipeActions §7.2]; defaults rows muted; duplicate error [Component:inlineError §8.3]; skeleton rows [Component:skeleton §12.4]; undo toast [Component:toast §8.1].
Component list citing _common-components.md §X.Y: navBar §1, textField §5.1, btnPrimary §3.1, listRow §7.1, swipeActions §7.2, inlineError §8.3, skeleton §12.4, toast §8.1.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where rows wrap and the list scrolls with create pinned above the keyboard.
State matrix (7 states): First Visit — defaults plus next-action line; Returning — grown custom list; Error — retry card; Loading — skeleton rows; Empty — zero customs with create CTA; Success — updated list plus toast; Disabled — default rows read-only, duplicate-blocked add.
Touch-target row: name input 44pt; add 52pt; custom rows 44pt; rename and delete 44pt each; defaults read-only keeping 44pt row rhythm; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: add control in the lower-middle thumb band above the keyboard; row actions reachable per row with tap equivalents beside any swipe path.
Meaning-group cap: 3 groups (create, customs, defaults) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on add and retry with identical commit behavior, never decorative.
a11y notes: VoiceOver order create → customs → defaults per _app-wide-patterns.md §1.1; Dynamic Type to 200% with pinned create per §1.2; text contrast 4.5:1 and control contrast 3:1 per §1.3; all controls at 44pt minimum with 8pt spacing per §1.8.
Entry / Exit points: entry from the More tab and the Context Editor; exit by system back with work persisted.
Cross-references: Source UC UC-004; Source EI EI-006; Owner F F-060.
