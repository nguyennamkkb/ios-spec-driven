# WF-012 Entry Detail

**Screen**: `WF-012`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-012 | Entry Detail | FS-012 | UC-023, UC-003 | EI-008 | F-041 | Consumption | IMMEDIATE: mood plus context summary; CONTEXTUAL: media; SECONDARY: health badge plus share; PROGRESSIVE: edit; RARE: delete |

## §A. Domain + Sources

- **Domain scope**: G7 single-entry object view. Full context (mood, timestamp, tags, energy, sleep, stress, journal, media, sync badge) with edit, share, and guarded delete-with-undo.
- **Source UC**: UC-023 (entry detail) plus UC-003 (edit and delete), PRD Product Truth G7. **Source EI**: EI-008 (object reading is headline-first: mood verdict line dominates, evidence below). **Owner function**: F-041 view entry detail.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard reads objects headline-first; the mood verdict with timestamp wins, media supports, chrome stays quiet.
- **Wireframe structural interpretation**: Verdict header (mood plus timestamp plus sync badge); context plus media body in reading order; edit plus share plus guarded delete pinned at the bottom with destructive separation.
- **EI-008 Scan Trace**: 1. Focal (mood verdict plus timestamp) → 2. Supporting (tags, meters, journal, media) → 3. Decision (review, correct, share, remove) → 4. Primary action (edit) → 5. Peripheral (share, badge, delete).
- **Wireframe compositional mapping**: Header zone realizes step 1; body realizes step 2; bottom zone realizes steps 3 through 5.
- **Screen Value Contract**: Primary value is what-happened-that-day in one object. Minimum evidence is mood plus timestamp plus tags plus meters. Supporting information is journal, media, and badge. Deferred information is editing (WF-013) and list context (WF-010). Dominant information carrier is an object view (verdict plus evidence).
- **Entry**: WF-010 row drill; WF-011 result drill with query kept; WF-013 return with refreshed values. **Exit**: Edit to WF-013; delete with confirmation returning to WF-010 with undo; share opening the export path; back restoring origin state.
- **Archetype**: Consumption. **Density**: Medium. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Verdict-led object (selected)**: Mood verdict plus timestamp headlines; tags, meters, journal, and media follow in reading order; edit plus share plus delete pin the bottom. Interaction model is read-first with tap actions (playback, fullscreen photos, edit, share, guarded delete). Hierarchy is headline-first. Disclosure is immediate for summary, contextual for media depth. Navigation is leaf with origin-restoring return. Mental model is object-centric (this day, fully told).
- **Concept B — Media-led story**: Photos plus voice player headline; context renders as captions beneath; verdict compresses to a badge. Interaction model is play-first with tap accessories. Hierarchy is evidence-first. Disclosure matches Concept A. Navigation matches Concept A. Mental model is story-centric (relive the day). Rejected direction: most entries carry no media, so media-first renders an empty hero on the common case while the summary answers every visit.

## §C. Low-Fi Structural Evidence

- **FS-012 / Concept-A / lowfi**: Checked. Distinctness holds (only verdict-led object view). Neutrality holds. EI fidelity holds (verdict dominates, evidence below). UC fidelity holds (full context, badge, edit window, guarded delete with undo, share path).
- **FS-012 / Concept-B / lowfi**: Checked. Distinctness holds (media-dominant object exists nowhere else). Neutrality holds. EI fidelity is weak (evidence outranks the verdict). UC fidelity holds mechanically but the no-media common case degrades.
- **Candidate selection input**: Concept A wins on EI fidelity and common-case coverage; Concept B archived. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype the winner only: interaction is non-trivial and state-heavy (media loading states, guarded delete with timed undo, edit-window gating, share rendering). Static drawings cannot prove the delete-undo interleaving.

- **Prototype-A (Concept A) Function Visibility Matrix**: Mood plus context summary is IMMEDIATE (the whole reason detail exists; frequency is per review, importance is therapy-prep-defining). Media is CONTEXTUAL (evidence for some visits, not all). Health badge is SECONDARY (provenance for sync users). Edit is PROGRESSIVE (next step for correcting visits). Share is SECONDARY (used after reviewing). Delete is RARE (destructive, infrequent, quiet by design).
- **Prototype-A State Sequence**: P0 resolving (placeholders for body plus media) → P1 content (full context with actions) → P2 acting (edit to WF-013, share surface, or guarded delete) → P3 resolved (return to WF-010 with undo affordance, or refreshed P1 after WF-013). Missing branch: P0 → P1m gone message with automatic origin return. Media branch: P1 with unreadable attachment shows inline notice while the rest renders.
- **Prototype-A Task Path**: Review path is 0 taps; edit path is 1 tap; share path is 1 tap; delete path is 2 explicit taps (delete plus confirm) with a 5-second undo. Voice playback and photo fullscreen are single-pointer taps; no path-based or multipoint gesture governs any action. No dead ends: undo restores; gone-entries return automatically; share failure retries inline.
- **Function Placement + Disclosure Model**: Summary always visible; media inline in reading order; delete confirmation discloses as an explicit second step with separation from Edit; undo surfaces on the origin list, never here.
- **Risks**: Discoverability risk is low (three labeled bottom actions). Density risk is medium (full context) contained by reading order. Destructive-action risk is medium, contained by two-tap guard plus undo plus separation. Accessibility risk is destructive-control announcement, mitigated per §G. Implementation complexity is medium (media plus undo plus share).
- **Cross-links**: Edit targets WF-013; delete returns to WF-010 with undo; drill origins are WF-010 and WF-011. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are common-case coverage (summary answers media-less visits) and safe destruction (guard plus undo plus separation). Weakness is scroll length on media-heavy entries, contained by inline media sizing.
- **Remove 30% Stress Test**: Attempted removal of the share control and the health badge. Result: share stays (therapy-prep export is a PRD path) and the badge stays (sync provenance prevents double-logging confusion). What improves is bottom-bar calm; what regresses is export reach and sync trust, so both stay — instead delete compresses to a text control with full 48pt hit area.
- **Power User Stress Test**: Reviewers read with zero taps; correctors reach edit in 1 tap; exporters share in 1 tap; deletion stays deliberately two taps (safety over speed is correct for destruction). Nothing repeated is buried except delete, which must stay buried. Passes.
- **Recommendation**: Approve Prototype-A with text-style delete at full hit size.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus prototype state evidence with visibility matrix (§D) plus stress tests (§E).
- **Decision**: Approve Prototype-A, allocate WF-012.
- **Research law citations**: Hick-Hyman law (three bottom actions bound the decision set; delete hides behind a guard so routine decisions stay at two); Fitts law (48pt edit plus share near the thumb serve frequent corrections; delete keeps distance per the dangerous-control rule); Cowan 2001 (verdict, context, media, actions read as four groups); Gestalt proximity (badge beside timestamp reads as one provenance unit); WCAG SC 2.5.1 (tap-only actions need no gesture equivalent); Apple HIG (44pt floors, destructive separation, confirmation for irreversibility).
- **No silent override**: Headline-first object composition realizes EI-008 exactly.

## §G. Approved Wireframes

Screen value sentence: Entry detail tells one day completely with correction, export, and safe removal one tap away.
Primary meaning and action: Meaning is what happened that day; action is edit (share and delete secondary).
Minimum evidence visible now: Mood verdict with timestamp plus tags plus meters plus journal plus media plus badge plus three bottom actions.
Supporting and deferred information: Supporting is media, badge, and share; deferred is editing mechanics (WF-013) and list context (WF-010).
Dominant information carrier: Object view (verdict plus evidence).
Grouping map and relationship type: Verdict plus timestamp plus badge group by proximity (one headline unit); tags plus meters group by similarity (one context unit); journal separates by distance as narrative; media groups by common region as evidence; bottom actions group by proximity with delete separated by distance as the destructive outlier.
Container inventory with justification: No cards; the object reads as one surface with text headers as boundaries; media cells justify per _common-components.md §10.2; bottom actions justify per §3.1, §3.2, and §3.3 with destructive styling; cards around context bands would be decorative nesting.
Open-space role: Open space separates verdict from evidence (glance before depth) and isolates delete from Edit so destruction is never a mistap away.
Overload / long-content strategy: Body scrolls with end-padding clearing the action bar; media sizes inline; long journals clamp with expansion; Dynamic Type growth to 200% wraps all text with actions pinned.
Empty-state value and next action: Detail never renders empty (bound to one entry); the analogs are First Visit (full render on first open) versus Returning (identical with refreshed values); gone entries redirect to origin with a message instead of rendering blank.
Visual Hierarchy #1 → #4 (eye-priority order): #1 mood verdict with timestamp; #2 tags plus meters plus journal; #3 media attachments; #4 edit action with share and badge peripheral and delete quiet.
Content Zones Map (A/B/C/D): Consumption archetype — Zone A hero equivalent (verdict header); Zone B key info plus sticky CTA equivalent (summary plus pinned action bar); Zone C detailed content (body evidence); Zone D not required.
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navBar §1] Detail back   |
|  [Component:verdictHead §4.1] mood   |
|   + [Component:syncBadge §8.6]       |
|  [Component:ctxBlock §7.1] tags+meters
|  [Component:journalBlock §5.1] text  |
|  [Component:mediaGrid §10.2] photos  |
|  [Component:playRow §3.4] voice      |
|  [Component:editBtn §3.1]            |
|  [Component:shareBtn §3.2]           |
|  [Component:deleteBtn §3.3] guarded  |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: navBar per §1 Nav Bar (standard variant); verdictHead per §4.1 Standard Card (single-level object header); syncBadge per §8.6 Badge; ctxBlock per §7.1 List Row; journalBlock per §5.1 Text Field (read-only variant); mediaGrid per §10.2 Image; playRow per §3.4 Icon Button; editBtn per §3.1 Primary Button; shareBtn per §3.2 Secondary Button; deleteBtn per §3.3 Destructive Button with confirmation.
Layout variants (≥1 for Medium/Dense): Medium ships a default plus a compact variant (meters one line, media two-across) plus a 200% Dynamic Type variant (body wraps, action bar pins, media stacks).
State matrix (7 states): First Visit renders the full object on first open; Returning renders identical content with refreshed values; Loading shows body plus media placeholders; Error shows the gone or unreadable message with origin return; Empty never renders blank (redirects instead); Success shows the full object with all actions live; Disabled shows edit held with an inline notice when outside the edit window while review stays fully available.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); badge taps at 44pt; playback is 48pt; photos tap at 56pt; all three bottom actions are 48pt with delete separated per _app-wide-patterns.md §1.8.
Thumb-zone placement: Edit plus share sit lower-middle in thumb reach; delete keeps distance at the trailing end; badge needs no reach (informational with optional tap).
Meaning-group cap: Four groups maximum (verdict, context, media, actions) at the Cowan limit; share and badge are chrome inside existing groups.
Link/CTA discipline: The single app-wide link color appears only on edit, share accessories, and drill targets; delete uses the destructive treatment, never the link color; badge uses semantic treatment.
Entry / Exit points: Entry is WF-010 drill, WF-011 drill with query kept, WF-013 return refreshed; exits are WF-013 (edit), WF-010 (delete with undo), export path (share), and back restoring origin.
Cross-references: Source UC UC-023 plus UC-003; Source EI EI-008; Owner function F-041.
a11y notes: VoiceOver reads verdict first with timestamp, then context, then media with position labels, then actions with delete announced as destructive per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing, destructive separation); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with pinned actions; Reduce Motion uses fades for media arrival per §1.4.
Reactions: Playback pairs [Haptic §3.1 Light] with [Transition §4.2 Ease]; edit pairs [Haptic §3.1 Light] with [Transition §4.4 Slide]; delete pairs [Destructive Confirm §1.3] with [Haptic §3.3 Heavy] then [Snackbar §2.2] with [Recovery §5.1 Undo toast]; share pairs [Action Sheet §1.4] with [Haptic §3.1 Light]; failures pair [Inline Error §2.3] with [Recovery §5.2 Retry button].
