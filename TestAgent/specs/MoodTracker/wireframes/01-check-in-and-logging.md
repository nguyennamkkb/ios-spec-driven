# 01 — Check-In and Logging

> Part of: Wireframes (master: ../Wireframes.md)
> **Design System**: FUNCTIONAL_MINIMALISM
> Source UC: PRD.md §5 (UC-001..UC-005 + GF-001) | Source FR: `functional-requirements/01-check-in-and-logging.md` (FR-001..FR-005)
> Source FS: FS-002, FS-003, FS-004, FS-005, FS-006 | Source EI: EI-001, EI-002, EI-003

## §A. Domain + Sources

**Domain scope**: The under-10-seconds two-axis logging loop: Today home, emotion sheet, energy sheet, context sheet, confirmation.
**Source UC**: UC-001 (emotion), UC-002 (energy), UC-003 (tags+note), UC-004/UC-005 via FS-009 (domain 02).
**Source FS**: FS-002 Check-In Home, FS-003 Emotion Picker, FS-004 Energy Picker, FS-005 Tags and Note, FS-006 Confirmation.
**Selected direction First Glance (from Design_Direction)**: Today's unfinished business plus its single next action dominates; one feeling per deciding surface; context gathers after naming.
**Wireframe structural interpretation**: Tab-root Today carries exactly one CTA; each sheet carries exactly one decision; tags/note never precede the feeling.
**EI Scan Trace**: 1. Focal (today state / feeling) → 2. Supporting (week strip / echo header) → 3. Decision (pick / dots / save) → 4. Primary action (CTA) → 5. Peripheral (streak pill / skip links).
**Wireframe compositional mapping**: Zone A holds the focal; Zone B holds the single decision control; Zone D holds navigation/exit; peripheral lives below the fold or as quiet links.
**Screen Value Contracts**:
- FS-002: today answers logged-or-not in one glance; minimum evidence = banner state + CTA; supporting = week strip; deferred = everything else.
- FS-003: the feeling gets named; minimum evidence = 5 options; supporting = moment override; deferred = energy/tags.
- FS-004: magnitude gets set; minimum evidence = 5 dots; supporting = echo header; deferred = context.
- FS-005: the feeling gets context; minimum evidence = tag grid + save; supporting = note; deferred = charts.
- FS-006: the loop visibly closes; minimum evidence = hero echo + Done; supporting = streak delta; deferred = insights.
**Entry/exit**: Tab root FS-002 ↔ sheets FS-003→FS-004→FS-005→FS-006; widget deep link enters at FS-002/FS-003; confirmation exits only forward.

---

## §B. Divergent Composition Concepts

### FS-002 / Concept-A / lowfi — Banner-first Today (tab root)
- composition: vertical stack (banner → CTA → week strip → streak pill)
- interaction model: tap (single CTA)
- hierarchy: single focal (banner+CTA block)
- disclosure: immediate (today state fully shown)
- navigation: tab root, no stack
- mental model: object-centric (today as the object)

### FS-002 / Concept-B / lowfi — CTA-hero Today
- composition: hero CTA filling upper half, strip condensed to dots below
- interaction model: tap
- hierarchy: single focal (the action itself, state as caption)
- disclosure: outcome-first (action before evidence)
- navigation: tab root
- mental model: outcome-centric (log now, review later)

### FS-002 / Concept-C / lowfi — Week-first Today
- composition: week strip as hero, banner compressed to one line, CTA sticky bottom
- interaction model: tap + horizontal scroll strip
- hierarchy: comparison (week pattern vs today gap)
- disclosure: context-first (evidence before action)
- navigation: tab root
- mental model: guided (the week tells you what to do)

### FS-003 / Concept-A / lowfi — Glyph grid sheet
- composition: 5-cell grid (2+2+1) with header + footer CTA
- interaction model: tap single-select
- hierarchy: single focal (the grid)
- disclosure: immediate
- navigation: modal sheet step 1 of 3
- mental model: object-centric (feelings as objects)

### FS-003 / Concept-B / lowfi — Vertical feeling list
- composition: 5 full-width rows with glyph + name + one-line descriptor
- interaction model: tap row
- hierarchy: single focal with readable labels
- disclosure: immediate with more text per option
- navigation: modal sheet step 1 of 3
- mental model: guided (descriptors teach the model)

### FS-003 / Concept-C / lowfi — Valence-arousal canvas
- composition: 2D canvas (valence × energy axes), tap-to-place point, nearest emotion resolves
- interaction model: direct manipulation drag/place
- hierarchy: spatial (position is the decision)
- disclosure: progressive (emotion name resolves after placement)
- navigation: modal sheet step 1 of 3
- mental model: spatial (feelings have coordinates)

### FS-005 / Concept-A / lowfi — Sections sheet (tags → note → save)
- composition: vertical sections (summary strip, tag grid, composer, save footer)
- interaction model: tap + type
- hierarchy: single focal (save), context stacked above
- disclosure: progressive (custom-tag row reveals on need)
- navigation: modal sheet step 3 of 3
- mental model: object-centric (annotating the pending entry)

### FS-005 / Concept-B / lowfi — Tabbed context sheet (Tags | Note)
- composition: segmented control switching tag grid vs large composer
- interaction model: tap tabs + type
- hierarchy: comparison (two context modes side by side in time)
- disclosure: immediate per tab
- navigation: modal sheet step 3 of 3
- mental model: outcome-centric (pick your annotation style)

### FS-005 / Concept-C / lowfi — Chat-attach sheet
- composition: conversational prompts ("Anything shaping this?") with chip replies + free text
- interaction model: tap quick-replies + type
- hierarchy: guided sequence
- disclosure: progressive (one question at a time)
- navigation: modal sheet step 3 of 3
- mental model: guided (companion asks, record builds)

### FS-004 / Concept-A / lowfi — Dots row sheet
- composition: echo header + 5 dots + footer duo (skip + continue)
- interaction model: tap single-select; structural twin of FS-003 Concept-A
- hierarchy: single focal; disclosure: immediate; navigation: sheet step 2 of 3; mental model: object-centric

### FS-004 / Concept-B / lowfi — Vertical intensity slider
- composition: echo header + continuous vertical slider (Drained→Buzzing) snapping to 5 stops
- interaction model: drag with snap; hierarchy: spatial; disclosure: immediate; navigation: sheet step 2 of 3; mental model: spatial

### FS-006 / Concept-A / lowfi — Hero receipt sheet
- composition: glyph hero + summary line + streak delta + Done footer
- interaction model: tap Done; hierarchy: single focal; disclosure: immediate; navigation: terminal sheet; mental model: object-centric

### FS-006 / Concept-B / lowfi — Compact toast-sheet
- composition: half-height sheet with one-line summary + streak line + Done
- interaction model: tap Done or swipe down; hierarchy: single focal minimized; disclosure: immediate; navigation: terminal sheet; mental model: outcome-centric (close fast)

---

## §C. Low-Fi Structural Evidence

| Concept | Distinctness | Neutrality | EI/UC fidelity | Result |
|---------|--------------|-------------|----------------|--------|
| FS-002 / Concept-A / lowfi | distinct stack order | neutral, no styling | EI-001 focal+action together | complete |
| FS-002 / Concept-B / lowfi | distinct (action IS the hero) | neutral | EI-001 action-first reading | complete |
| FS-002 / Concept-C / lowfi | distinct (evidence-first) | neutral | EI-001 inverted: evidence outranks action | complete (as rejected input) |
| FS-003 / Concept-A / lowfi | distinct grid | neutral | EI-002 one feeling per surface | complete |
| FS-003 / Concept-B / lowfi | distinct list | neutral | EI-002 with teaching cost | complete |
| FS-003 / Concept-C / lowfi | distinct spatial | neutral | EI-002 broken: placement precedes naming; VoiceOver order fails | revise → rejected (a11y) |
| FS-005 / Concept-A / lowfi | distinct sections | neutral | EI-003 context after naming | complete |
| FS-005 / Concept-B / lowfi | distinct tabs | neutral | EI-003 split attention across tabs | complete |
| FS-005 / Concept-C / lowfi | distinct chat | neutral | EI-003 contradicted: questions precede context the user owns | complete (as rejected input) |
| FS-004 / Concept-A / lowfi | twin of FS-003 A (justified: flow rhyme) | neutral | EI-002 holds | complete |
| FS-004 / Concept-B / lowfi | distinct slider | neutral | EI-002 holds; drag precision risk noted | complete |
| FS-006 / Concept-A / lowfi | distinct receipt | neutral | EI-001 loop closes visibly | complete |
| FS-006 / Concept-B / lowfi | distinct compact | neutral | EI-001 loop closes quietly | complete |

---

## §D. Functional Prototype Sprint

### FS-002 / Prototype-A / P0 — Banner-first, CTA second (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Start/review CTA | `IMMEDIATE` | daily | critical | unlogged/logged | the one next action |
| Today banner state | `CONTEXTUAL` | daily | high | always | frames the CTA |
| Week strip cells | `CONTEXTUAL` | weekly | medium | always | continuity evidence |
| Streak pill | `SECONDARY` | weekly | low | always | quiet proof |
| Past day drill | `SECONDARY` | occasional | medium | on tap | history access |
**State sequence**: P0 entry (tab, unlogged) → P1 CTA tap [Bottom Sheet §1.5] → P2 sheet FS-003 (CTA leaves, strip persists behind) → P3 return logged (banner flips, CTA becomes Review).
**Task path**: 1 decision (start), 1 tap to sheet; no dead ends; recovery = Cancel lands back with nothing stored.
**Function placement/disclosure**: CTA thumb zone; strip condensed to 7 cells; pill below fold of attention; no function needs its own screen.
**Risks**: discoverability high; density low; power-user cost none; a11y linear order clean; implementation trivial.

### FS-002 / Prototype-B / P0 — CTA-hero (from Concept-B)
**Function Visibility Matrix**: CTA `IMMEDIATE`; banner caption `CONTEXTUAL`; strip dots `SECONDARY`; pill `RARE` (moved to streak screen).
**State sequence**: P0 entry → P1 CTA tap → P2 sheet → P3 return.
**Task path**: identical taps; strip dots lose drill-down (dots not tappable).
**Function placement/disclosure**: action dominates; evidence minimized.
**Risks**: week readability lost; returning users lose at-a-glance pattern; power users lose day drill.

### FS-003 / Prototype-A / P0 — Glyph grid (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Emotion grid pick | `IMMEDIATE` | daily | critical | sheet | the single decision |
| Continue CTA | `CONTEXTUAL` | daily | critical | after pick | gated forward |
| Moment override | `SECONDARY` | rare | low | on tap | night-shift correction |
| Cancel | `RARE` | rare | low | always | abandon path |
**State sequence**: P0 sheet (no selection, CTA disabled) → P1 tap cell [Selection §3.0] → P2 CTA enables → P3 Continue to FS-004 (selection carried).
**Task path**: 1 decision, 2 taps; dead end none; recovery = Cancel/swipe-down discards.
**Function placement/disclosure**: grid fills surface; CTA thumb zone; override tucked in header.
**Risks**: 5 fixed options learnable in days; a11y grid order logical; implementation trivial.

### FS-003 / Prototype-B / P0 — Descriptor list (from Concept-B)
**Function Visibility Matrix**: List pick `IMMEDIATE`; Continue `CONTEXTUAL`; override `SECONDARY`; Cancel `RARE`.
**State sequence**: P0 → P1 row tap → P2 CTA → P3 advance (same as Prototype-A).
**Task path**: same taps; rows scroll on SE sizes.
**Function placement/disclosure**: descriptors teach but push CTA lower on small screens.
**Risks**: density higher; SE scroll burden; slower expert repeat use.

### FS-005 / Prototype-A / P0 — Sections sheet (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Save Entry CTA | `IMMEDIATE` | daily | critical | always enabled | finishes the loop |
| Tag grid toggle | `CONTEXTUAL` | daily | high | suggestions+recents | the explanatory context |
| Note composer | `CONTEXTUAL` | often | medium | keyboard | optional depth |
| Custom-tag row | `PROGRESSIVE` | occasional | medium | on demand | revealed when suggestions fail |
| Dictate button | `SECONDARY` | occasional | low | mic granted | alternate input |
| Summary strip | `SECONDARY` | always | low | header | quiet confirmation |
**State sequence**: P0 sheet (echo header, empty context) → P1 tags toggle [Selection §3.0] → P2 note typed (counter live, footer docks to keyboard) → P3 Save [Progress Inline §2.7] → P4 persisted to FS-006.
**Task path**: 2 optional decisions + 1 commit; dead end none (Save always enabled); recovery = Back keeps draft, sheet-dismiss discards.
**Function placement/disclosure**: sections stack; custom row progressive; dictate secondary; nothing duplicated from earlier sheets.
**Risks**: keyboard-vs-footer docking needs care; tag cap messaging inline; implementation moderate.

### FS-005 / Prototype-B / P0 — Tabbed sheet (from Concept-B)
**Function Visibility Matrix**: Save `IMMEDIATE`; active tab content `CONTEXTUAL`; tab switch `CONTEXTUAL`; strip `SECONDARY`.
**State sequence**: P0 tags tab → P1 switch to note tab → P2 type → P3 save.
**Task path**: +1 mode switch vs Prototype-A; users must remember cross-tab state.
**Function placement/disclosure**: halves visible density per tab at the cost of a mode.
**Risks**: mode errors (typed note unseen while on tags tab); power users slowed.

### FS-004 / Prototype-A / P0 — Dots row (from Concept-A, winner by flow rhyme; no second candidate prototyped — simple selector, twin of checked FS-003 grid)
**Function Visibility Matrix**: dots `IMMEDIATE`; echo `CONTEXTUAL`; Continue `CONTEXTUAL`; skip `SECONDARY`; Back `RARE`.
**State sequence**: P0 (echo + unset dots) → P1 dot tap or skip → P2 advance to FS-005.
### FS-006 / Prototype-A / P0 — Hero receipt (from Concept-A; single candidate — terminal screen, no interaction to prototype beyond Done)
**Function Visibility Matrix**: Done `IMMEDIATE`; hero `CONTEXTUAL`; streak line `CONTEXTUAL`; insight link `PROGRESSIVE`.
**State sequence**: P0 appear (entry saved) → P1 Done/insight/streak tap → P2 collapse to origin.

---

## §E. Prototype Comparison

| Candidate | Strengths | Weaknesses | Placement/discoverability | Density/a11y/power-user risk |
|-----------|-----------|------------|---------------------------|------------------------------|
| FS-002 A | banner+CTA together; strip drillable | taller stack | CTA discoverable, evidence adjacent | low risk all dimensions |
| FS-002 B | fastest visual path to action | week unreadable; dots dead | action obvious, history hidden | returning-user + power-user cost |
| FS-003 A | glanceable; fastest repeat | none significant | immediate | low risk |
| FS-003 B | teaches model to newcomers | scroll on SE; slower experts | discoverable but heavy | density + power-user cost |
| FS-005 A | no modes; draft visible at once | keyboard docking work | all context discoverable | implementation risk only |
| FS-005 B | calmer per-tab density | mode switch; hidden cross-tab state | note hidden while tagging | mode-error + power-user cost |

**Remove 30% result**: On FS-002 A, removing the streak pill and past-day drill leaves banner+CTA+strip intact — task unaffected, power users lose day drill (kept: drill stays, pill demoted). On FS-005 A, removing dictate + custom-tag row breaks edge input (kept both; removed nothing — the sheet is already minimal). On FS-003 A, nothing removable without breaking the decision itself.
**Power User result**: Repeat path FS-002 A → FS-003 A → FS-004 A → FS-005 A → Done = 5 taps + optional tags; no sheet restacks; Back preserves state at every step. Prototype-B paths add scroll or mode switches — rejected for the daily loop.
**Recommendation**: FS-002 A, FS-003 A, FS-004 A, FS-005 A, FS-006 A.

---

## §F. UX Direction Gate

**Decision: Approve** (judgment, no weighted rubric).
- concept rationale: Banner-first Today + grid emotion + dots energy + sections context realize Concept-A Timeline Journal without reskinning; flow rhyme across FS-003/FS-004 keeps one-decision-per-surface.
- Low-Fi evidence: 13 doc concepts checked (§C: 11 complete, 1 revised-then-rejected on a11y grounds, Concept-Cs retained as rejected input).
- Prototype evidence: 6 candidates with matrices + P0-P4 sequences (§D substance complete).
- Remove 30%: pill demoted, drill kept; sheets already minimal.
- Power User: 5-tap daily loop, state preserved on Back.
- Dimensions: use-case fidelity (GF-001 Entry→confirm intact), First Glance (focal+action together), Scan (focal→support→decision→action→peripheral), organization (one decision per sheet), efficiency (5 taps), disclosure (progressive custom-tag only), accessibility (linear VO order, 44pt+ targets per _app-wide-patterns §1.8), distinctiveness (two-axis rhyme vs Daylio single dot), complexity (low), ethics (no streak-anxiety hero, no nagging).
- Mobile ergonomics: all tappables ≥44pt; CTA in thumb zone; no overflow at 390pt per _app-wide-patterns §2.1.
No USER OVERRIDE. WF allocation authorized.

---

## §G. Approved Wireframes

### WF-002 — Check-In Home (FS-002; Source EI: EI-001; Source UC: UC-001; Source FR: FR-001)
- Archetype: Action. Density: Medium (banner, CTA, strip, pill).
- Visual Hierarchy: #1 Start/review CTA → #2 today banner state → #3 week strip → #4 streak pill.
- Content Zones (Action): A Context/Summary = banner; B Input+CTA = CTA + strip; D Navigation = tab bar.
- ASCII layout (`${paper-bg}` surface, `${ink}` text, `${primary}` CTA):
```
+--[NavBar §1: Today, ${ink}]--------+
| BANNER Dost thou log? / Logged ✓   |
| [CTA §3.1 Start check-in ${primary}]|
| S M T W T F S  (strip, 7 cells)    |
| (flame) 6-day streak →             |
+--[TabBar §2: Today|Insights|History]+
```
- Components: [NavBar §1 Tab host], [Primary Button §3.1], [Badge §8.6] on strip cells, [Tab Bar §2].
- Layout Variants: SE removes pill to second screenful; iPad centers 520pt column per _app-wide-patterns §2.2.
- 7 States: First Visit (hollow strip + helper), Returning (as spec), Error (retry row), Default (banner+CTA), Loading (skeleton), Empty (starter CTA), Disabled (none — CTA always live).
- a11y: VO order banner→CTA→strip→pill per _app-wide-patterns §1.1; DT to AX5 per §1.2; targets ≥44pt per §1.8; dark pair per §3.
- Entry/Exit: tab root; widget deep link; CTA → WF-003; pill → WF-021; rows → WF-009.

### WF-003 — Emotion Picker (FS-003; Source EI: EI-002; Source UC: UC-001; Source FR: FR-001)
- Archetype: Action (sheet). Density: Light.
- Visual Hierarchy: #1 glyph grid → #2 Continue CTA → #3 question header → #4 cancel.
- Content Zones: A header; B grid + CTA; D sheet grabber/cancel.
- ASCII layout:
```
+--sheet [Bottom Sheet §6.1]---------+
| How are you right now · 9:41       |
| [☺][~][☹]  [EmotionChip ×5 §10.3] |
| [☹][~]                             |
| [CTA Continue (disabled) §3.1]  [x]|
+------------------------------------+
```
- Components: [Tag/Chip §10.3] as EmotionChip, [Primary Button §3.1], [Bottom Sheet §6.1].
- Layout Variants: landscape two-row wrap; AX5 stacks 5 rows.
- 7 States: First Visit (helper line), Returning (same), Error (double-entry banner → Review), Default, Loading (N/A static), Empty (N/A fixed set), Disabled (CTA disabled pre-pick).
- a11y: grid order = visual order §1.1; [Haptic §3.1 Light] on pick; §1.8 targets 64pt cells.
- Entry/Exit: from WF-002/widget; Continue → WF-004; Cancel/swipe → WF-002.

### WF-004 — Energy Picker (FS-004; Source EI: EI-002; Source UC: UC-002; Source FR: FR-002)
- Archetype: Action (sheet). Density: Light.
- Visual Hierarchy: #1 dots row → #2 echo header → #3 Continue → #4 skip link.
- Content Zones: A echo; B dots + footer duo; D grabber.
- ASCII layout:
```
+--sheet-----------------------------+
| (glyph) Calm — set its strength    |
| (1)(2)(3)(4)(5)  [EnergyDots]      |
| Drained                   Buzzing   |
| Skip energy    [CTA Continue §3.1]  |
+------------------------------------+
```
- Components: [Tag/Chip §10.3] as dots, [Primary Button §3.1], [Bottom Sheet §6.1].
- Layout Variants: AX5 vertical stack of dots; landscape centered cluster.
- 7 States: First Visit = Returning (dots unset); Error (carry-lost notice → re-pick); Default; Loading N/A; Empty N/A; Disabled N/A (skip legal).
- a11y: dots expose "Energy N of 5" labels §1.1; §1.8 48pt targets.
- Entry/Exit: from WF-003; → WF-005 (value or null); Back → WF-003 keeps state.

### WF-005 — Tags and Note (FS-005; Source EI: EI-003; Source UC: UC-003; Source FR: FR-003)
- Archetype: Action (sheet). Density: Medium.
- Visual Hierarchy: #1 Save CTA → #2 tag grid → #3 composer → #4 summary strip.
- Content Zones: A summary strip; B grid + composer + CTA; D grabber.
- ASCII layout:
```
+--sheet-----------------------------+
| (glyph) Calm · (2) energy          |
| [work][rest][late coffee][+ more]  |
| note field ...........  (0/280) [mic]|
| [CTA Save Entry §3.1]              |
+------------------------------------+
```
- Components: [Tag/Chip §10.3], [Text Field §5.1], [Primary Button §3.1], [Icon Button §3.4] mic, [Bottom Sheet §6.1].
- Layout Variants: keyboard-up docks footer to toolbar; SE grid scrolls internally.
- 7 States: First Visit (suggestion education), Returning (recents first), Error (save retry keeps draft), Default, Loading (CTA spinner only), Empty (N/A library always), Disabled (N/A save always on).
- a11y: chip toggle states announced §1.1; counter live region; §1.2 wrap; §1.8 44pt chips.
- Entry/Exit: from WF-004; Save → WF-006; Back → WF-004 keeps draft.

### WF-006 — Check-In Confirmation (FS-006; Source EI: EI-001; Source UC: UC-001; Source FR: FR-001)
- Archetype: Consumption. Density: Light.
- Visual Hierarchy: #1 hero echo → #2 Done CTA → #3 streak line → #4 insight link.
- Content Zones: A hero; B summary + CTA; (C/D unused per archetype).
- ASCII layout:
```
+--sheet-----------------------------+
|         (big glyph) Calm           |
|      Calm · energy 2 · tags 3      |
|  (flame) Day 6 in a row →          |
| [CTA Done §3.1]  View insight ›    |
+------------------------------------+
```
- Components: [Primary Button §3.1], [Badge §8.6] flame, [Bottom Sheet §6.1].
- Layout Variants: no-insight variant hides link (free tier); AX5 stacks link below CTA.
- 7 States: First Visit (first-day encouragement), Returning (streak line), Error N/A, Default, Loading N/A, Empty N/A, Disabled N/A.
- a11y: [Haptic §3.4 Success] on appear; VO reads hero first §1.1.
- Entry/Exit: from WF-005 only; Done → WF-002; link → WF-011; line → WF-021.

**Screen value budget, grouping & overload (per-WF, recorded 2026-10-05):**

| WF | Value contract (what the budget protects) | Grouping / containers | Open-space role | Empty / overload strategy |
|----|-------------------------------------------|----------------------|-----------------|---------------------------|
| WF-002 | CTA-first: start/review action outranks banner and strip | A banner context; B CTA + strip input; D tab bar | Banner breathing room under CTA keeps focus | Strip scrolls horizontally; pill wraps below, never pushes CTA off-screen |
| WF-003 | Grid-first: glyph choice fills the sheet | A question header; B grid + CTA; D grabber/cancel | Header whitespace isolates the single question | Grid scrolls internally; CTA stays sticky; cancel always reachable |
| WF-004 | Dots-first: energy choice fills the sheet | A echo header; B dots + footer duo; D grabber | Echo whitespace separates past choice from current | Labels wrap; footer duo sticky; skip never hidden |
| WF-005 | Save-first: CTA + tag grid outrank composer | A summary strip; B grid + composer + CTA; D grabber | Strip whitespace confirms draft state at a glance | Grid scrolls under sticky summary + Save; composer collapses to one line when grid grows |
| WF-006 | Echo-first: hero confirmation dominates | A hero; B summary + CTA; C/D unused | Hero whitespace celebrates without banners | Single viewport, no scroll; insight link truncates to one line |

**Component consistency note**: CTA [Primary Button §3.1] thumb-zone bottom placement identical across WF-003/004/005/006; sheet [Bottom Sheet §6.1] detents identical; chips [Tag/Chip §10.3] shared EmotionChip/TagChip/EnergyDots variants documented, no drift.
