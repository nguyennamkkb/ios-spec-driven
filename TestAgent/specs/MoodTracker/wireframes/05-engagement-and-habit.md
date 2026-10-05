# 05 — Engagement and Habit

> Part of: Wireframes (master: ../Wireframes.md)
> **Design System**: FUNCTIONAL_MINIMALISM
> Source UC: PRD.md §5 (UC-019..UC-021 + GF-005) | Source FR: `functional-requirements/05-engagement-and-habit.md` (FR-019..FR-021)
> Source FS: FS-020, FS-021, FS-022 | Source EI: EI-007

## §A. Domain + Sources

**Domain scope**: Quiet habit machinery — one reminder, honest streaks, glanceable widgets.
**Source UC**: UC-019..UC-021. **Source FS**: FS-020..FS-022.
**Selected direction First Glance**: Progress feels kept and quiet, never demanded or gamified loud.
**Wireframe structural interpretation**: Settings read as calm forms; streaks as a shelf, not a casino; widgets as glyphs, never leaking text.
**EI Scan Trace**: 1. Focal (switch+time / counter / previews) → 2. Supporting (tone/days / shelf / guide) → 3. Decision (save / share / add) → 4. Primary action (CTA) → 5. Peripheral (test / rescue / privacy note).
**Screen Value Contracts**:
- FS-020: one nudge configured once; minimum evidence = switch + time; supporting = tone/days; deferred = extra reminders (forbidden).
- FS-021: continuity recorded kindly; minimum evidence = counter; supporting = shelf; deferred = purchasable freezes (forbidden).
- FS-022: home-screen glance without leaks; minimum evidence = previews + Add; supporting = guide; deferred = note text (forbidden).
**Entry/exit**: Settings rows; streak pill/links; system widget sheet handoff.

---

## §B. Divergent Composition Concepts

### FS-020 / Concept-A / lowfi — Single form (switch + time + days + tone + save)
- composition: vertical calm form, one screen, no sections hidden
- interaction model: tap + wheel
- hierarchy: single focal (switch+time)
- disclosure: immediate
- navigation: pushed settings
- mental model: object-centric

### FS-020 / Concept-B / lowfi — Stepped setup (when → which days → how it sounds)
- composition: 3-step wizard with progress dots
- interaction model: tap through steps
- hierarchy: guided sequence
- disclosure: progressive
- navigation: pushed wizard
- mental model: guided

### FS-021 — Commodity: skip with justification
Counter + milestone shelf + miss note is the exhaustive structure for a number with history; wizards or games around it would manufacture the pressure the product forbids.
### FS-022 — Commodity: skip with justification
Previews + 3-step system guide + privacy note is dictated by the OS widget flow; structural alternatives live in Apple's sheet, not ours.

---

## §C. Low-Fi Structural Evidence

| Concept | Distinctness | Neutrality | EI/UC fidelity | Result |
|---------|--------------|-------------|----------------|--------|
| FS-020 / Concept-A / lowfi | distinct single form | neutral | EI-007 quiet once | complete |
| FS-020 / Concept-B / lowfi | distinct wizard | neutral | EI-007 contradicted: 3 steps for 1 setting teaches weight it lacks | complete |

---

## §D. Functional Prototype Sprint

### FS-020 / Prototype-A / P0 — Single form (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Switch + time | `IMMEDIATE` | once | critical | always | when do you nudge me |
| Tone picker | `CONTEXTUAL` | once | medium | always | voice of the nudge |
| Quiet days | `CONTEXTUAL` | occasional | medium | always | exceptions |
| Save CTA | `CONTEXTUAL` | once | high | always | commits schedule |
| Test control | `SECONDARY` | once | low | always | confidence check |
**State sequence**: P0 entry (current schedule) → P1 edits (dirty, save enables) → P2 save (schedule rebuilt) / test (sample in 10s).
**Task path**: configure = 3 taps; test = 1 tap; Back with unsaved edits offers keep-or-discard.
**Function placement/disclosure**: everything visible; no wizard, no hidden sections.
**Risks**: time-wheel vs typed entry (wheel chosen, 44pt rows); permission-denied inline path.

### FS-020 / Prototype-B / P0 — Stepped wizard (from Concept-B)
**Function Visibility Matrix**: step content `IMMEDIATE`; dots `CONTEXTUAL`; next/back `CONTEXTUAL`; summary `PROGRESSIVE` (step 3 only).
**State sequence**: P0 when-step → P1 days-step → P2 tone-step → P3 save.
**Task path**: 3 screens for one setting; Back rewalks steps.
**Function placement/disclosure**: tone hidden until step 3.
**Risks**: abandonment mid-wizard leaves nothing saved; overkill evident.

---

## §E. Prototype Comparison

| Candidate | Strengths | Weaknesses | Placement/discoverability | Density/a11y/power-user risk |
|-----------|-----------|------------|---------------------------|------------------------------|
| FS-020 A | everything visible; 3 taps | longer single screen | all discoverable | low risk |
| FS-020 B | hand-holding | 3 screens for 1 setting; abandon risk | tone hidden till step 3 | abandonment + overhead |

**Remove 30% result**: FS-020 A without test control still configures (kept: one-time confidence matters for a notification users cannot preview otherwise).
**Power User result**: Reconfiguration is the same 3 taps in both; wizard adds Back-rewalking — rejected.
**Recommendation**: FS-020 A; FS-021/FS-022 direct to §G.

---

## §F. UX Direction Gate

**Decision: Approve**.
- concept rationale: Single calm form + shelf counter + OS-dictated gallery keep habit machinery quiet; wizard/gamified alternatives contradict EI-007.
- Low-Fi evidence: 2 doc concepts checked complete (§C).
- Prototype evidence: 2 candidates with matrices + sequences (§D).
- Remove 30%: test control kept with cause.
- Power User: 3-tap configuration, no rewalking.
- Dimensions: GF-005 set→nudge→log→streak intact; First Glance kept-quiet; ethics (1/day cap, silent-when-logged, kind misses, no purchasable continuity).
- Mobile ergonomics: ≥44pt controls; no 390pt overflow per _app-wide-patterns §2.1.
No USER OVERRIDE. WF allocation authorized.

---

## §G. Approved Wireframes

### WF-020 — Reminder Settings (FS-020; Source EI: EI-007; Source UC: UC-019; Source FR: FR-019)
- Archetype: Management. Density: Light.
- Visual Hierarchy: #1 switch+time → #2 tone → #3 quiet days → #4 save.
- Content Zones: B actionable form; D save footer.
- ASCII layout:
```
+[NavBar §1: < back Reminders]-------+
| Remind me (o)  [time wheel 20:00]  |
| M T W T F S S  (quiet-day chips)   |
| Tone: (gentle)(direct)(playful)    |
| [Send test]   [CTA Save §3.1]      |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Switch §9.1], [Tag/Chip §10.3] day/tone chips, [Primary Button §3.1].
- Layout Variants: denied-permission variant (Settings-app path row); AX5 stacks save below test.
- 7 States: First Visit (preset from onboarding), Returning (current schedule), Error (schedule retry), Default, Loading N/A, Empty N/A, Disabled (toggle off state).
- a11y: switch labeled with time §1.1; wheel rows 44pt §1.8.
- Entry/Exit: from FS-024/001/021; Save rebuilds + returns; Back keep-or-discard when dirty.

### WF-021 — Streaks and Milestones (FS-021; Source EI: EI-007; Source UC: UC-020; Source FR: FR-020)
- Archetype: Discovery. Density: Light.
- Visual Hierarchy: #1 counter → #2 shelf → #3 miss note → #4 share.
- Content Zones: A counter hero; B shelf; D note/share.
- ASCII layout:
```
+[NavBar §1: < back Streak]----------+
| (flame) 6 days · longest 21        |
| [7 ✓ 10/4][30 ○][100 ○][365 ○]     |
| Missed yesterday? Today still      |
| counts — [fix reminders →]         |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Badge §8.6] flame/badges.
- Layout Variants: zero-day variant (starter CTA, no shame copy); milestone-earned share row.
- 7 States: First Visit (starter), Returning (counter+shelf), Error (recompute retry + stale flag), Default, Loading (midnight recompute), Empty (zero-day), Disabled N/A.
- a11y: counter is heading; badges announce earned/locked + dates §1.1.
- Entry/Exit: from pill/confirmation/milestone push; badge share sheet; rescue → WF-020.

### WF-022 — Widget Gallery (FS-022; Source EI: EI-007; Source UC: UC-021; Source FR: FR-021)
- Archetype: Consumption. Density: Light.
- Visual Hierarchy: #1 previews → #2 Add → #3 guide → #4 privacy note.
- Content Zones: A previews; B guide + CTA.
- ASCII layout:
```
+[NavBar §1: < back Widgets]---------+
| [small preview][medium] [Add 44]   |
| 1 Long-press home  2 Tap +         |
| 3 Pick MoodTracker                  |
| Shows glyph + count only — no notes |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Primary Button §3.1] Add, [Icon Button §3.4].
- Layout Variants: installed-badge variant per size; lock-screen row variant.
- 7 States: First Visit = Returning (previews + guide), Error (stale badge + refresh), Default, Loading N/A, Empty N/A, Disabled N/A.
- a11y: previews described without note content §1.1; Add labeled per kind §1.1.
- Entry/Exit: from FS-024/021; Add → system sheet; return refreshes badges; preview → WF-002.

**Screen value budget, grouping & overload (per-WF, recorded 2026-10-05):**

| WF | Value contract (what the budget protects) | Grouping / containers | Open-space role | Empty / overload strategy |
|----|-------------------------------------------|----------------------|-----------------|---------------------------|
| WF-020 | Control-first: switch + time outrank tone options | B actionable form; D save footer | Section dividers keep quiet-day options subordinate | Form scrolls under sticky save; denied permission shows manual path, never blocks |
| WF-021 | Counter-first: streak count outranks shelf | A counter hero; B shelf; D note/share | Shelf whitespace keeps milestones quiet, never loud | Shelf scrolls; share secondary; miss note replaces celebration on broken streaks |
| WF-022 | Previews-first: widget faces outrank guide text | A previews; B guide + CTA | Guide whitespace separates install help from faces | Guide sits below fold; Add sticky per kind; privacy note always visible |

**Component consistency note**: Form rows reuse [List Row §7.1]; switches [Switch §9.1] single pattern; badges [Badge §8.6] shared with domain 01 streak elements.
