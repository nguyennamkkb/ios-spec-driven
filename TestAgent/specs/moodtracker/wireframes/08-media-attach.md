# WF-008 Media Attach

**Screen**: `WF-008`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-008 | Media Attach | FS-008 | UC-007 | EI-006 | F-005 | Action | IMMEDIATE: photo source control; CONTEXTUAL: voice recorder; PROGRESSIVE: Done; RARE: storage footnote |

## §A. Domain + Sources

- **Domain scope**: G2 media companion. Photo attachment up to five plus a 60-second voice note, both bound to the open draft, with per-resource permission guidance that never blocks Done.
- **Source UC**: UC-007 (photo plus voice, PRD Product Truth G2). **Source EI**: EI-006 (empty states show the next action: the no-media state is the actionable default, never blank). **Owner function**: F-005 attach photo-voice media.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard treats media as evidence: photos attach anywhere in one tap, voice serves hands-free moments.
- **Wireframe structural interpretation**: Photo source plus thumbnail strip headlines; recorder with duration readout follows; Done plus storage footnote pins the bottom. The no-media state shows source plus record controls with hint copy, never an empty panel.
- **EI-006 Scan Trace**: 1. Focal (photo source control) → 2. Supporting (thumbnail strip, recorder) → 3. Decision (attach or skip) → 4. Primary action (Done) → 5. Peripheral (storage footnote, settings paths).
- **Wireframe compositional mapping**: Photo zone realizes steps 1 and 2; voice zone realizes step 2 for the hands-free case; bottom zone realizes steps 3 through 5.
- **Screen Value Contract**: Primary value is therapy-ready evidence on the draft. Minimum evidence is the source control plus recorder plus Done. Supporting information is thumbnails, duration readout, and permission explainers. Deferred information is viewing and saving elsewhere. Dominant information carrier is a picker object (source plus strip) with a recorder.
- **Entry**: WF-006 media row; WF-007 media row with context preserved. **Exit**: Done to WF-006 with preview updated or cleared; back preserves selections.
- **Archetype**: Action. **Density**: Light. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Photo-led stack (selected)**: Photo source plus strip dominates; recorder sits beneath at natural size; Done pins the bottom. Interaction model is tap (source opens the picker, thumbnails remove inline, recorder taps record-stop-play). Hierarchy is frequency-ordered (photos dominate therapy context). Disclosure is immediate for source, contextual for permission explainers. Navigation is companion modal returning to the draft. Mental model is evidence-centric (show the day).
- **Concept B — Recorder-led stack**: Large record control with waveform headlines; photo strip compresses beneath. Interaction model is tap-hold-free recording with playback. Hierarchy is hands-free-first. Disclosure matches Concept A. Navigation matches Concept A. Mental model is voice-centric (say the day). Rejected direction: voice is the rarer attachment and demands a quiet moment the check-in flow cannot assume; leading with it slows the common photo case.

## §C. Low-Fi Structural Evidence

- **FS-008 / Concept-A / lowfi**: Checked. Distinctness holds (only screen with picker plus recorder). Neutrality holds. EI fidelity holds (actionable no-media default with both controls visible). UC fidelity holds (five-photo cap, 60-second cap with auto-stop, local-only footnote, per-resource denial paths).
- **FS-008 / Concept-B / lowfi**: Checked. Distinctness holds (recorder-dominant layout exists nowhere else). Neutrality holds. EI fidelity holds mechanically but frequency order inverts. UC fidelity holds mechanically.
- **Candidate selection input**: Concept A wins on frequency order and EI fidelity; Concept B archived. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype the winner only: interaction is non-trivial and state-heavy (progressive thumbnails, recorder state machine, dual permission paths, cap handling with trim notice). Static drawings cannot prove the recorder-plus-permission interleaving.

- **Prototype-A (Concept A) Function Visibility Matrix**: Photo source control is IMMEDIATE (most-used media path; frequency is per entry for attachers, importance is therapy-context-defining). Voice recorder is CONTEXTUAL (hands-free alternative for commuters). Done is PROGRESSIVE (exit after media state is visible). Storage footnote is RARE (trust reference, read rarely).
- **Prototype-A State Sequence**: P0 empty (source plus record controls with hint copy) → P1 picking (thumbnails render progressively) or P1r recording (duration live, auto-stop at cap) → P2 committing (Done waiting) → P3 returned (WF-006 preview updated). Cap branch: P1 → P1c limit message with deselect path (photos) or trim notice (voice) → P1. Denial branch: P0 → P0d inline explainer plus settings path per resource with the other path live → P1 or P2.
- **Prototype-A Task Path**: Photo path is source tap plus picks plus Done; voice path is record plus stop plus playback plus Done; removal is one tap per thumbnail. All steps are single-pointer taps; no path-based or multipoint gesture exists, so no alternative path is owed. No dead ends: caps resolve inline; denials keep Done live with remaining options.
- **Function Placement + Disclosure Model**: Source plus recorder always visible; permission explainers disclose inline per resource; footnote stays pinned with Done.
- **Risks**: Discoverability risk is low (both controls visible in the empty state). Density risk is low. Power-user cost is low (repeat attachers skip voice entirely). Accessibility risk is recorder-state announcement, mitigated per §G. Implementation complexity is medium (picker plus recorder plus caps).
- **Cross-links**: Done returns to WF-006. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are frequency order (common case fastest), actionable empty state, and independent denial paths (one denial never kills the other). Weakness is strip growth with five photos, contained by horizontal scroll.
- **Remove 30% Stress Test**: Attempted removal of the voice recorder and the storage footnote. Result: the recorder stays (commuter hands-free case has no substitute) and the footnote stays (on-device trust is product-defining). What improves is compactness; what regresses is coverage and trust, so nothing is removed — instead playback controls compress to one row.
- **Power User Stress Test**: Repeat photo attachers complete source-pick-Done without touching voice; voice users record hands-free with a 64pt record target; removal is one tap per thumbnail. Nothing repeated is buried. Passes.
- **Recommendation**: Approve Prototype-A with compressed playback row.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus prototype state evidence with visibility matrix (§D) plus stress tests (§E).
- **Decision**: Approve Prototype-A, allocate WF-008.
- **Research law citations**: Hick-Hyman law (two media paths plus Done bound the decision set, which justifies the quiet footnote); Fitts law (52pt source plus 64pt record targets serve the two distinct grips: glance-tap versus held attention); Cowan 2001 (photo, voice, Done read as three groups); Gestalt proximity (thumbnail plus its remove control group by proximity into one unit); WCAG SC 2.5.1 (tap-only paths need no gesture equivalent); Apple HIG (44pt floors, dangerous-remove separation from Done).
- **No silent override**: Frequency-ordered evidence composition respects EI-006 exactly (actionable empty default).

## §G. Approved Wireframes

Screen value sentence: Media attach binds photos and a voice note to the open draft with caps and permissions handled inline.
Primary meaning and action: Meaning is what evidence to attach; action is Done (skip is valid with zero media).
Minimum evidence visible now: Photo source plus strip plus recorder with readout plus Done plus footnote.
Supporting and deferred information: Supporting is thumbnails, playback, cap messages, and denial explainers; deferred is fullscreen viewing and saving (WF-006).
Dominant information carrier: Picker object with recorder.
Grouping map and relationship type: Photo source plus strip group by proximity (one evidence question); recorder plus readout group by common region (one capture unit); thumbnail plus remove group by proximity (one removable unit); Done plus footnote group by proximity as the terminal pair.
Container inventory with justification: No cards; strip cells justify per _common-components.md §10.2 image anatomy, recorder per §3.4 icon-button sizing, remove controls per §13.2 dropdown-adjacent anatomy; cards around picker bands would be decorative nesting.
Open-space role: Open space separates the two capture paths so photo and voice never read as one mandatory bundle, and isolates Done from destructive-adjacent remove controls.
Overload / long-content strategy: Strip scrolls horizontally at five photos; recorder readout stays visible while recording; narrow widths keep source full-width with the recorder beneath.
Empty-state value and next action: No-media state shows source plus record controls with hint copy ("Add a photo or voice note") as empty-state value; cleared state restores the same actionable default.
Visual Hierarchy #1 → #4 (eye-priority order): #1 photo source control; #2 thumbnail strip; #3 voice recorder with readout; #4 Done control with footnote peripheral.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (attach title plus draft reference); Zone B input area plus primary CTA (picker, recorder, Done); Zone C not required; Zone D navigation (back to origin).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navTitle §1] Media       |
|  [Component:photoSource §3.2] Add    |
|  [Component:thumbStrip §10.2] (<=5)  |
|   [Component:removeBtn §3.4] each    |
|  [Component:recorder §3.4] rec/stop  |
|  [Component:duration §12.2] 0:42/60  |
|  [Component:denyHelp §8.3] if denied |
|  [Component:btnDone §3.1] + footnote |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: photoSource per §3.2 Secondary Button; thumbStrip per §10.2 Image; removeBtn per §3.4 Icon Button; recorder per §3.4 Icon Button with 64pt record target; duration per §12.2 Progress Bar anatomy (readout variant); denyHelp per §8.3 Inline Error anatomy (guidance variant); btnDone per §3.1 Primary Button.
Layout variants (≥1 for Medium/Dense): Light density ships one layout; small-height variant scrolls the strip under a pinned Done; landscape variant places photo left and recorder right with Done pinned bottom-right.
State matrix (7 states): First Visit shows the actionable no-media default; Returning restores draft media; Loading renders thumbnails progressively with Done waiting; Error shows the message plus retry with selections intact; Empty shows source plus record with hint copy; Success returns with the preview row updated and light haptic; Disabled shows denied resources with inline settings paths while Done stays live on remaining options.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); source is 52pt; thumbnails are 56pt with 44pt remove controls; record is 64pt; stop and playback are 48pt per _app-wide-patterns.md §1.8.
Thumb-zone placement: Source plus recorder fill the mid-screen thumb band; Done pins lower-middle above the home indicator; remove controls keep separation from Done per the dangerous-control rule.
Meaning-group cap: Three groups maximum (photo, voice, Done), within the Cowan limit; denial explainers disclose inside their resource group.
Link/CTA discipline: The single app-wide link color appears only on source, recorder affordance, settings paths, and Done; never on thumbnails, readouts, or the footnote.
Entry / Exit points: Entry is WF-006 media row or WF-007 media row with draft; exits are WF-006 (Done, updated or cleared) and back to origin with selections kept.
Cross-references: Source UC UC-007; Source EI EI-006; Owner function F-005.
a11y notes: VoiceOver names recorder state ("Recording, 42 seconds, stop") and thumbnail position ("Photo 2 of 5, remove") per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with strip scroll; Reduce Motion uses fades for thumbnail arrival per §1.4.
Reactions: Source tap pairs [Action Sheet §1.4] with [Haptic §3.1 Light]; record pairs [Haptic §3.2 Medium] with [Progress Inline §2.7] readout; cap pairs [Inline Error §2.3] with [Haptic §3.5 Warning]; denial pairs [Inline Error §2.3] guidance with [Recovery §5.5 Soft block]; commit pairs [Haptic §3.1 Light] with [Transition §4.4 Slide].
