# 04 — AI Guidance

> Part of: Wireframes (master: ../Wireframes.md)
> **Design System**: FUNCTIONAL_MINIMALISM
> Source UC: PRD.md §5 (UC-015..UC-018 + GF-004) | Source FR: `functional-requirements/04-ai-guidance.md` (FR-015..FR-018)
> Source FS: FS-016, FS-017, FS-018, FS-019 | Source EI: EI-006

## §A. Domain + Sources

**Domain scope**: Cited machine guidance — weekly insight, follow-up chat, dip alerts, impact-ordered tips.
**Source UC**: UC-015..UC-018. **Source FS**: FS-016..FS-019.
**Selected direction First Glance**: Guidance arrives as a companion voice beside the evidence it cites.
**Wireframe structural interpretation**: Copy leads every surface; citation chips sit directly under the claim they prove; thin-data notices replace invented content.
**EI Scan Trace**: 1. Focal (insight/answer/headline/top tip) → 2. Supporting (citations/evidence/list) → 3. Decision (expand/ask/dismiss/try) → 4. Primary action (follow-up/send/talk/mark) → 5. Peripheral (regenerate/stop/archive).
**Screen Value Contracts**:
- FS-016: the week means something sayable; minimum evidence = hero + 2 chips; supporting = shelf; deferred = chat (linked, not embedded).
- FS-017: any pattern question gets a cited answer; minimum evidence = thread + composer; supporting = prompts; deferred = settings.
- FS-018: a slump named kindly once; minimum evidence = headline + dismiss; supporting = evidence; deferred = repetition (forbidden).
- FS-019: one thing to try; minimum evidence = hero tip + link; supporting = list; deferred = endless feed (forbidden).
**Entry/exit**: Insights tab AI section; notification deep links to FS-016/018; citations → FS-009; follow-ups → FS-017.

---

## §B. Divergent Composition Concepts

### FS-016 / Concept-A / lowfi — Feed of insight cards (hero + shelf)
- composition: current-week hero card + collapsed past-week shelf
- interaction model: tap expand, tap chips
- hierarchy: single focal (this week)
- disclosure: progressive (expand per card)
- navigation: tab section
- mental model: object-centric (weeks as cards)

### FS-016 / Concept-B / lowfi — Story pages (horizontal week pager)
- composition: full-screen week pages swiped horizontally
- interaction model: swipe between weeks + tap chips
- hierarchy: single focal per page
- disclosure: immediate per page
- navigation: tab section with lateral paging
- mental model: spatial (time as lateral space)

### FS-016 / Concept-C / lowfi — Chat-first guidance (insight delivered as thread message)
- composition: thread where Monday's insight arrives as a message with chips
- interaction model: scroll + tap chips + reply inline
- hierarchy: guided sequence
- disclosure: progressive
- navigation: tab section merged with FS-017
- mental model: guided (companion talks first)

### FS-017 / Concept-A / lowfi — Thread + docked composer
- composition: message thread + sticky composer + stop control while streaming
- interaction model: type + tap chips
- hierarchy: single focal (answers)
- disclosure: progressive (suggested prompts only when empty)
- navigation: pushed chat, thread persists per week
- mental model: outcome-centric

### FS-017 / Concept-B / lowfi — Prompt-gallery chat (starter cards dominate)
- composition: 3 large prompt cards + compact thread below + composer
- interaction model: tap prompts first, type second
- hierarchy: comparison (prompts side by side)
- disclosure: immediate prompts
- navigation: pushed chat
- mental model: guided

### FS-018 — Commodity: skip with justification
One alert instance with headline + evidence + dismiss is fully determined by FR-017 (single-fire, 7-day silence); no structural alternative exists without adding repetition the product forbids.
### FS-019 — Commodity: skip with justification
Hero tip + ranked finite list + saved shelf is the FS-016 card pattern applied to tips; no independent structural question. Inherits FS-016 evidence.

---

## §C. Low-Fi Structural Evidence

| Concept | Distinctness | Neutrality | EI/UC fidelity | Result |
|---------|--------------|-------------|----------------|--------|
| FS-016 / Concept-A / lowfi | distinct feed | neutral | EI-006 voice beside evidence | complete |
| FS-016 / Concept-B / lowfi | distinct pager | neutral | EI-006 intact but citations paged away | complete |
| FS-016 / Concept-C / lowfi | distinct merged chat | neutral | EI-006 merged with FS-017: two jobs one surface, thread buries past weeks | complete |
| FS-017 / Concept-A / lowfi | distinct thread | neutral | EI-006 cited answers | complete |
| FS-017 / Concept-B / lowfi | distinct gallery | neutral | EI-006 prompts permanently dominate | complete |

---

## §D. Functional Prototype Sprint

### FS-016 / Prototype-A / P0 — Insight feed (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Current hero | `IMMEDIATE` | weekly | critical | always | what the week means |
| Citation chips | `CONTEXTUAL` | weekly | critical | always | proof beside voice |
| Ask follow-up | `CONTEXTUAL` | often | high | always | conversation entry |
| Past shelf | `SECONDARY` | rare | low | always | archive |
| Regenerate | `RARE` | rare | low | stale only | correction |
**State sequence**: P0 entry (hero + chips) → P1 expand (full text) → P2 chip tap → P3 FS-009 read-only-first / follow-up → FS-017 with context.
**Task path**: read = 0 taps; verify = 1 tap; discuss = 1 tap; no dead ends; shortfall replaces hero on thin weeks.
**Function placement/disclosure**: chips directly under claims; shelf collapsed; regenerate hidden unless stale.
**Risks**: citation resolution on deleted entries; cache staleness flags; implementation low.

### FS-016 / Prototype-B / P0 — Story pages (from Concept-B)
**Function Visibility Matrix**: page hero `IMMEDIATE`; chips `CONTEXTUAL`; dots `SECONDARY`; shelf N/A (pages are the shelf).
**State sequence**: P0 page → P1 swipe → P2 older page.
**Task path**: comparing two weeks costs swipes with no shared view; chips paged away from each other.
**Function placement/disclosure**: lateral paging hides the archive relationship.
**Risks**: comparison job suffers; motion sensitivity; no advantage over feed.

### FS-017 / Prototype-A / P0 — Thread + composer (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Thread answers | `IMMEDIATE` | often | critical | always | the asked-about patterns |
| Citation chips | `CONTEXTUAL` | often | critical | per answer | proof per claim |
| Composer | `CONTEXTUAL` | often | high | always | asking |
| Suggested prompts | `PROGRESSIVE` | occasional | medium | empty thread | starters only |
| Stop control | `PROGRESSIVE` | rare | medium | streaming | halts tokens |
| Save-as-tip | `SECONDARY` | occasional | medium | per answer | keeps what works |
**State sequence**: P0 thread (or prompts + thin notice) → P1 send (streaming + stop) → P2 cited answer → P3 chip/save/stop actions.
**Task path**: ask = type + send; verify = chip; keep = save; halt = stop; offline queues with flag.
**Function placement/disclosure**: prompts vanish after first question; stop only while streaming.
**Risks**: streaming cost controls; partial-answer flags; VO announcement of streamed text.

### FS-017 / Prototype-B / P0 — Prompt gallery (from Concept-B)
**Function Visibility Matrix**: prompt cards `IMMEDIATE`; thread `CONTEXTUAL` (below); composer `CONTEXTUAL`.
**State sequence**: P0 gallery → P1 prompt tap (question sends) → P2 answer below the fold.
**Task path**: answers render under the gallery — users scroll past prompts every visit.
**Function placement/disclosure**: prompts permanently consume the hero.
**Risks**: returning users taxed; gallery stale after first week.

---

## §E. Prototype Comparison

| Candidate | Strengths | Weaknesses | Placement/discoverability | Density/a11y/power-user risk |
|-----------|-----------|------------|---------------------------|------------------------------|
| FS-016 A | compare-friendly shelf; chips adjacent | none significant | all functions visible | low risk |
| FS-016 B | immersive pages | comparison costs swipes; motion | archive hidden laterally | comparison + motion cost |
| FS-017 A | prompts disappear; answers own surface | empty-state design needed | ask path obvious | low risk |
| FS-017 B | good first-run guidance | permanent scroll tax | prompts dominate | returning-user cost |

**Remove 30% result**: FS-016 A without regenerate + shelf still delivers the week (kept: stale correction and archive are trust features). FS-017 A without save-as-tip still answers (kept: keeping what works feeds FS-019).
**Power User result**: Weekly re-read is 0 taps; follow-up is 2 taps with context carried; gallery concept forces prompt scrolling weekly — rejected.
**Recommendation**: FS-016 A, FS-017 A; FS-018/FS-019 inherit patterns.

---

## §F. UX Direction Gate

**Decision: Approve**.
- concept rationale: Feed + thread keep guidance and conversation as separate jobs; merged-chat and pager concepts buried archive/comparison.
- Low-Fi evidence: 5 doc concepts checked complete (§C).
- Prototype evidence: 4 candidates with matrices + sequences (§D).
- Remove 30%: regenerate/shelf/save kept with cause.
- Power User: 0-tap re-read, 2-tap follow-up with carried context.
- Dimensions: GF-004 review→act intact; First Glance voice-beside-evidence; Scan focal→citations→decision→action→peripheral; efficiency (read 0 taps); disclosure (expand/prompts progressive); a11y (chip labels, streamed-text announcements per _app-wide-patterns §1.1); ethics (citations mandatory, thin-data honesty, no diagnostic claims).
- Mobile ergonomics: ≥44pt chips/controls; composer above keyboard; no 390pt overflow per _app-wide-patterns §2.1.
No USER OVERRIDE. WF allocation authorized.

---

## §G. Approved Wireframes

### WF-016 — AI Insight Feed (FS-016; Source EI: EI-006; Source UC: UC-015; Source FR: FR-015)
- Archetype: Discovery (feed variant). Density: Medium.
- Visual Hierarchy: #1 hero → #2 chips → #3 follow-up → #4 shelf.
- Content Zones: A hero; B feed; C shelf sections; D follow-up row.
- ASCII layout:
```
+[NavBar §1: Insights · AI]----------+
| This week: evenings dip with late  |
| work — 3 late nights, avg −0.7     |
| [(Oct 6)(Oct 8)(Oct 9)] [Ask ›]    |
| Past: W39 W38 W37 ...              |
+--[TabBar §2]-----------------------+
```
- Components: [NavBar §1], [Standard Card §4.1] hero, [Tag/Chip §10.3] chips, [List Row §7.1] shelf.
- Layout Variants: shortfall variant (notice + log CTA); stale variant (regenerate row).
- 7 States: First Visit (explainer line), Returning (hero), Error (generation retry), Default, Loading (shimmer hero), Empty (shortfall), Disabled (locked → paywall route).
- a11y: chips announce entry dates §1.1; hero is heading; §1.8 44pt chips.
- Entry/Exit: tab section/notification; chips → WF-009; follow-up → WF-017; shelf swaps weeks.

### WF-017 — Ask-AI Chat (FS-017; Source EI: EI-006; Source UC: UC-016; Source FR: FR-016)
- Archetype: Social. Density: Medium.
- Visual Hierarchy: #1 answers → #2 chips → #3 composer → #4 prompts/stop.
- Content Zones: B content/activity + compose; (A/C/D unused per archetype).
- ASCII layout:
```
+[NavBar §1: < back Ask AI]----------+
| Q: why sad Sundays? [basis: 31]    |
| A: ... [(Oct 5)(Oct 12)] [save]    |
| (suggested prompts when empty)     |
| [field ............] [send 44][■]  |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Text Field §5.1] composer, [Icon Button §3.4] send/stop, [Tag/Chip §10.3] chips.
- Layout Variants: streaming shows stop; offline shows queued flags.
- 7 States: First Visit (prompts + thin notice), Returning (thread), Error (bubble retry), Default, Loading (streaming shimmer), Empty (new-week prompts), Disabled (locked → paywall).
- a11y: streamed text announced on completion §1.1; composer labeled; §1.8 44pt controls.
- Entry/Exit: from WF-016/019/tab; chips → WF-009; save → WF-019; Back pops, thread persists.

### WF-018 — Pattern Alert Detail (FS-018; Source EI: EI-006; Source UC: UC-017; Source FR: FR-017)
- Archetype: Consumption. Density: Light.
- Visual Hierarchy: #1 headline → #2 suggestion → #3 evidence → #4 dismiss.
- Content Zones: A headline; B evidence + actions.
- ASCII layout:
```
+[NavBar §1: < back Heads-up]--------+
| 4-day dip: Calm → Sad since Tue    |
| basis: 8 entries                   |
| [mini trend →]  suggestion line    |
| [Talk it through] [Dismiss]        |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Standard Card §4.1] evidence, [Secondary Button §3.2], [Primary Button §3.1] dismiss-quiet ordering (dismiss secondary placement).
- Layout Variants: thin-basis flag variant; expired variant closes with notice.
- 7 States: First Visit = Returning (headline), Error (expired → close), Default, Loading (brief resolve), Empty N/A, Disabled N/A.
- a11y: headline is heading; dismiss reachable without scroll §1.1; no countdown pressure.
- Entry/Exit: notification/WF-016; evidence → WF-011 span; talk → WF-017 prefilled; dismiss closes + 7-day silence.

### WF-019 — Tips Library (FS-019; Source EI: EI-006; Source UC: UC-018; Source FR: FR-018)
- Archetype: Discovery (feed variant). Density: Medium.
- Visual Hierarchy: #1 hero tip → #2 list → #3 tried controls → #4 shelf.
- Content Zones: A hero; B feed; C shelf; D tried controls inline.
- ASCII layout:
```
+[NavBar §1: Tips]-------------------+
| TOP: cap coffee at 2pm (late       |
| coffee −0.8) [see chart →] [tried] |
| tip rows 64 with tried boxes        |
| Saved from chats: ...              |
+--[TabBar §2]-----------------------+
```
- Components: [NavBar §1], [Standard Card §4.1] hero, [List Row §7.1] rows, [Checkbox §9.2] tried.
- Layout Variants: thin-data variant (log-more CTA); tried-week variant (checked states).
- 7 States: First Visit/Returning, Error (order retry + fallback), Default, Loading (shimmer), Empty (thin-data CTA / no-saved hint), Disabled N/A.
- a11y: tried states announced §1.1; rows 64pt §1.8.
- Entry/Exit: tab/report/chat entry; rows expand inline; chart links → WF-014; tried marks weekly.

**Screen value budget, grouping & overload (per-WF, recorded 2026-10-05):**

| WF | Value contract (what the budget protects) | Grouping / containers | Open-space role | Empty / overload strategy |
|----|-------------------------------------------|----------------------|-----------------|---------------------------|
| WF-016 | Hero-first: insight copy outranks citations | A hero; B feed; C shelf; D follow-up | Citation chips stay visually subordinate to guidance | Shelf swaps weeks inline; feed scrolls; shortfall states replace invention |
| WF-017 | Answers-first: cited answers outrank prompts | B content + compose; A/C/D unused | Composer whitespace separates asking from reading | History scrolls under sticky composer; stop control replaces send while streaming |
| WF-018 | Headline-first: alert + suggestion dominate | A headline; B evidence + actions | Evidence whitespace keeps the suggestion actionable | Single viewport; evidence collapses; dismiss always reachable without scroll |
| WF-019 | Hero-first: top tip outranks the list | A hero; B feed; C shelf; D tried controls | Tried-state whitespace marks weekly progress | List scrolls; tried controls inline; chart links never leave the domain |

**Component consistency note**: Citation chips [Tag/Chip §10.3] identical across WF-016/017; hero card [Standard Card §4.1] shared with domain 03; composer [Text Field §5.1] single pattern.
