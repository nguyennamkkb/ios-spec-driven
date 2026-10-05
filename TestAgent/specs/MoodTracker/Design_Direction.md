# MoodTracker — Design Direction

> **Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

**Stage**: 3 — Phase A (concept collection). Phase B (VD production) has not run.
**Mode**: `full` (pipeline mode carried from Stage 1; PRD §14 Delivery Summary records "Mode: Full").
**Project size**: `medium` (confirmed 2026-10-04).

---

## §1. Concept Directions (stage 3 concept collection)

### Binding structural constraint inherited from upstream

PRD §7.2 has **already fixed** the navigation model: *"Single-window stack navigation rooted in a 3-tab shell (Today, Insights, History) plus modal check-in flow — tab shell chosen because daily logging, review, and history are three peer jobs; rationale recorded here so Stage 3 must not silently replace it."*

Per `project-docs-contract` §Authority by Concern, PRD §7 owns the navigation model. The anti-default-pattern rule may reject a tab-bar *default*; it may never overrule a model the PRD has already fixed. **No `PDR-` is filed** — there is no conflict, only a constraint, and the reverse obligation also holds: PRD §7.2 fixes *one* model rather than leaving the choice open to this stage.

Consequence for the sprint: divergence is drawn from the four axes the PRD leaves open — **mental model · interaction metaphor · composition archetype · information pacing** (plus motion personality). Every direction below answers the user's question in a different way, inside one navigation shell.

### Competitor baseline for every Identity Statement

The top-3 competitors by declared scale in PRD §3 are **Daylio** (20M+ users, fastest no-writing log), **Reflectly** (10M+ users, AI-guided journaling) and **Finch** (738K ratings, self-care pet companion). **Bearable** is named separately as the correlation depth benchmark (1M+ users) because PRD §3 records it as the only competitor with "deepest factor correlation" — the bar any Insights direction must clear. Every Identity Statement below is written against these four.

---

### Concept-A: The Analyst's Ledger

- **Interaction metaphor**: *Consult a record you own.* Every surface is the same object — a dated entry — seen through a different lens. Timeline, calendar and all seven charts are lenses over one ledger, not seven features.
- **Navigation model**: inherited 3-tab shell (Today / Insights / History) + modal check-in, per PRD §7.2. The shell is treated as three *lens slots* over one ledger: History = raw, Insights = computed, Today = today's open slot.
- **Mental model**: **object-centric.** The entry is the atom. Derived numbers are annotations on the record, never replacements for it.
- **Motion personality**: utilitarian. Motion only marks navigation and state change; data never animates for flourish.
- **Dominant information carrier** (`mobile-ui-master` §12): the ledger run — one continuous newest-first sequence of days, expressed with type rhythm and alignment rather than containers.
- **Gesture vocabulary** — every custom gesture has a visible alternate path (`mobile-ui-master` §04 MUST NOT: a custom gesture may not be the only path to a critical action):

  | Gesture | Role | Alternate path (required) |
  |---------|------|---------------------------|
  | tap | open entry | — (primary) |
  | swipe | reveal per-row actions | trailing row action button |
  | long-press | multi-select a date range | Edit → Select dates in nav bar |
  | drag | move a lens boundary | visible range handles with tappable stops |
  | **signature 1 — press-and-hold a chart point** | pin the source entry into the lens bar | tap the readout's cited-entry list |
  | **signature 2 — drag the range handle across the timeline** | re-scope the lens without leaving the record | visible 7/30/90 range control (PRD §5 AC-010.1 already requires it) |

  Signature 2 is deliberately **single-finger and interior-only**: the trailing screen edge is reserved for the iOS interactive-pop gesture (`mobile-ui-master` §05 MUST NOT: conflict with system gestures), so the drag handle never enters the edge zone.
- **Adaptive stance**: PRD §7.1 declares iPad compatible and landscape supported on charts. On regular-width and landscape, the ledger stays a single column (type rhythm scales, not column count) and the lens readout moves beside it, so the record is never squeezed by a side-by-side split that halves its width.
- **First Glance** (`mobile-ui-master` §00 Step 1):
  - wins first: the *run of days* — a single continuous, newest-first ledger
  - immediate understanding: "this is my record, and it is continuous"
  - inferred state: how long the user has been logging, and where they are in their own history
  - **must not win attention yet**: any derived claim, badge, or streak counter
  - why: at first sight the user asks "what has my life been"; only a continuous run answers that, and a grid of disconnected stat cards does not
- **Scan Trace** (`mobile-ui-master` §00 Step 2): 1. focal — today's row at the top of the run → 2. supporting — day group headers and the gap where today is unwritten → 3. decision/control — the lens bar showing current scope and entry count → 4. confirmation/action — press-and-hold on a day to open the entry → 5. peripheral — range control, tag summary, sync status.
- **Counter Hypothesis**: *the top tag-impact badge dominates* (what moved me most this month). Impact: would convert a record into a verdict before the user has evidence. **Rejected** — PRD §5 AC-013.1 requires only 3 tags before the ranking is legal, so the badge can be legible while statistically empty; leading with it would breach the empty-state rule in `mobile-ui-master` §12 (under-filled screen must express value, and a premature claim is not value).
- **Research anchors + coverage**:
  - PRD §3 — Daylio "correlations shallow"; Bearable "deepest factor correlation" but "clinical density overwhelms casual users". The ledger bet is that owning the raw record is what makes a correlation trustworthy without the medical register.
  - PRD §3 Key Insights — *"Charts that display data without explaining it"* is a named common complaint. Signature 1 is the structural answer: every claim is pressable back to its entries.
  - best: GF-002 / `UC-006`, `UC-007`, `UC-008`, `UC-009`
  - worst: GF-004 / `UC-016` (Ask-AI chat — a dialogue contradicts possession) and GF-006 / `UC-023` (an owned ledger makes a paywall feel like a lock on the user's own property, against PRD §3's complaint that competitors "lock previously free history")
- **Structural bet**: assumes users want *possession* of their record more than they want *answers*. **Sacrifices**: answer immediacy (Insights is a computed layer over History, so it reads as secondary) and cold-start legibility — a blank ledger is a real risk against PRD §4's D7 ≥ 25%.
- **Identity Statement**: *A user who sees one MoodTracker screen with the logo hidden should recognise a record they are reading, not a product measuring them.* Where Daylio's screen is a grid of quick-taps that accumulate into nothing you can read back, and Finch's is a companion you keep alive, this screen is one continuous run of days that the user can point at in a therapy session and say "this is what the fortnight looked like". The chrome recedes to hairlines and type scale so the record is the only thing with weight.
  - **signature 1 (visual)**: the *ledger rule* — a single hairline that runs the full height of the record with each day as a notch on it, so continuity is visible as one gesture rather than as a stack of separate rows.
  - **signature 2 (interaction)**: *press-and-hold any derived mark to pin its source entry* — every number in the app is one press away from the day it came from.
  - **signature 3 (structural)**: the *lens bar* — a persistent strip carrying scope and entry count ("Last 30 days · 22 entries"), so the user always knows how much of their record any view is actually showing.

---

### Concept-B: The Readout

- **Interaction metaphor**: *Run an instrument and read the result.* Logging takes a *sample*; each Insights surface is a *readout* — a claim with a confidence stamp, a sample size, and cited entries. Nothing in Insights is allowed to appear as bare fact.
- **Navigation model**: inherited 3-tab shell + modal check-in, per PRD §7.2. Today is the instrument panel (today's state plus the app's current best claim), Insights is the readout stack, History is the raw sample log.
- **Mental model**: **outcome-centric.** The answer is the unit of value; the entry is the evidence attached to it.
- **Motion personality**: data-change motion — values settle to their new number, ranks re-sort, low-confidence marks recede rather than pop in.
- **Dominant information carrier**: the ranked claim + its confidence stamp, as a comparison surface on aligned attributes.
- **Gesture vocabulary** — alternate paths required for every critical action:

  | Gesture | Role | Alternate path (required) |
  |---------|------|---------------------------|
  | tap | open a readout | — (primary) |
  | swipe | cycle to the next readout | visible readout list / dot indicator |
  | long-press | reveal sample composition | "How this was calculated" disclosure row |
  | drag | change the range along the axis | visible 7/30/90 range control (AC-010.1) |
  | **signature 1 — pull the confidence stamp down** | expose sample size, confidence and exclusions before a claim can be read | the stamp's disclosure chevron; stamp is always semantically present to VoiceOver, never motion-only |
  | **signature 2 — tap the sample line** | jump from a claim to the entries that produced it | the readout's cited-entry list |

  Signature 1 is a **disclosure enhancement, not the only access path**: the confidence values are always reachable via the chevron and always exposed as an accessibility element, because a motion-gated disclosure fails VoiceOver and reduced-motion (`mobile-ui-master` §04).
- **Adaptive stance**: on regular width and landscape the comparison surface widens into side-by-side attributes (AC-013.1 ranks tags by average mood delta with entry counts — the counts need a column to exist), rather than stretching a single rank list across the viewport.
- **First Glance**:
  - wins first: the *single strongest readout claim, with its confidence stamp attached*
  - immediate understanding: "here is what I can currently claim, and how sure the app is"
  - inferred state: whether the current sample is even large enough to support a claim
  - **must not win attention yet**: raw entry counts, navigation, or the upgrade prompt
  - why: PRD §3 Differentiation is literally "correlation-first charts that rank causes, not just plot scores" — one ranked, defensible claim is the thesis made visible
- **Scan Trace**: 1. focal — the top-ranked claim → 2. supporting — its confidence stamp and sample size, and the runner-up claims beneath it → 3. decision/control — tap a claim to open it, or change the range → 4. confirmation/action — tap the sample line to reach the underlying entries → 5. peripheral — remaining claims, low-confidence markers, insight-generation state.
- **Counter Hypothesis**: *the sample count dominates* ("184 entries" as the hero number). Impact: rewards volume over insight. **Rejected** — it makes confidence legible but not meaningful, and it re-creates exactly the "plots data without explaining it" complaint PRD §3 names as common. It also inverts AC-013.1's own logic, where 3 entries is a legal but weak sample: the hero number would be largest precisely when the claim is weakest.
- **Research anchors + coverage**:
  - PRD §3 Key Insights — named missing features *"tag-impact ranking ('late coffee costs you 0.8 mood points on average')"* and *"plain-language AI explanations of correlations"*. This direction exists to make that number defensible.
  - PRD §5 — `UC-013` already requires tags under 3 entries to be marked low-confidence, and `UC-015` requires an insight to cite ≥2 entries or state the shortfall. This direction promotes two existing ACs from compliance detail into its central device.
  - PRD §2 Persona Tom — *"Distrusts cloud storage of mental-health data"*, wants *"clinical usefulness"*. Readouts deliver both without Bearable's medical register.
  - best: GF-003 / `UC-010`, `UC-011`, `UC-012`, `UC-013`, `UC-014`; GF-004 / `UC-015`, `UC-017`
  - worst: GF-001 / `UC-001`–`UC-003` (a confidence stamp is the wrong instrument for a 3-second decision, against AC-001.2's <10s median) and GF-002 / `UC-008` (search is exploration, not reading an answer)
- **Structural bet**: assumes users are *sceptical consumers of claims* who trust a number more once it shows its working. **Sacrifices**: warmth — an instrument panel is a cold front door for a self-care product, and Finch's 4.9 / 738K ratings is direct evidence that warmth drives retention in this category.
- **Identity Statement**: *A user who sees one MoodTracker screen with the logo hidden should recognise evidence being weighed, not a score being reported.* Every other competitor in this category prints a number and asks for trust; this screen prints a number and shows its receipts — sample size, confidence, what was excluded, and the exact entries underneath. It reads as a lab note, not a diary, and it is the only one of the four directions where the *sample size* is treated as first-class content rather than a footnote.
  - **signature 1 (visual)**: the *confidence stamp* — a typographic mark whose weight encodes confidence and which is rendered differently in light and dark mode (never by colour alone, per `mobile-ui-master` §04), so "how sure is this" is legible before the claim itself is read.
  - **signature 2 (interaction)**: *every claim is one tap from its source entries* — the sample line is the bridge from derived to raw, and tapping it is the app's core gesture of accountability.
  - **signature 3 (structural)**: the *insufficient-data state as a designed feature* — below a sample threshold the readout renders a named shortfall ("4 entries logged · not enough to rank tags") instead of an empty chart, per `UC-015`'s existing requirement to state the shortfall rather than invent.

---

### Concept-C: The One Question

- **Interaction metaphor**: *A coach asks one thing, then the next.* Every surface opens on exactly one live question, and the whole composition serves making the answer the shortest available path. Check-in is answering "how is your energy right now?"; Ask-AI continues the same conversation.
- **Navigation model**: inherited 3-tab shell + modal check-in, per PRD §7.2. This direction leans on the modal check-in hardest — the check-in *is* the product's signature interaction, and the tabs are where questions accumulate rather than where they are asked.
- **Mental model**: **guided.** The app holds the decision about what matters next; the user supplies the answer.
- **Motion personality**: fluid and attentive — an answered question settles and the next resolves out of it; nothing snaps.
- **Dominant information carrier**: the question itself, as an editorial opening followed by a quiet task path.
- **Gesture vocabulary** — alternate paths required, and note PRD §5 `UC-022` already requires "skip always visible" on onboarding, so a skip convention is native to this product:

  | Gesture | Role | Alternate path (required) |
  |---------|------|---------------------------|
  | tap | answer the current question | — (primary) |
  | swipe | defer the current question | visible "Not now" control (never swipe-only) |
  | long-press | "why am I being asked this?" | visible info affordance beside the question |
  | drag | reorder question priority | question list with move controls |
  | **signature 1 — continuous energy slide** | energy 1–5 chosen by dragging along an axis, committing on settle | **all five stops are visible tappable targets**; the slide is direct-manipulation enhancement over a visible scale, never the sole path (`mobile-ui-master` §04, §05) |
  | **signature 2 — the pinned thread** | the last unanswered question stays pinned across tabs; answering one collapses the next into it | the Today tab always lists all open questions |

- **Adaptive stance**: on regular width the question stays centred and bounded rather than stretched full-width (`mobile-ui-master` §05: "controls placed at visually convenient but ergonomically poor positions"), and the pinned thread moves to a persistent side rail instead of the bottom thumb zone.
- **First Glance**:
  - wins first: *one question and one obvious next action*
  - immediate understanding: "the app wants one thing from me right now, and it is small"
  - inferred state: whether the user is behind on anything, without being told
  - **must not win attention yet**: streak counts, upgrade prompts, or the full history
  - why: PRD §1 states users "quit within two weeks because logging feels like a chore". A single unavoidable-to-ignore question is the only composition that survives day 8
- **Scan Trace**: 1. focal — the question → 2. supporting — why it is being asked, and what has changed since last time → 3. decision/control — the answer affordance (scale or options) → 4. confirmation/action — commit on settle, with a one-line settled confirmation → 5. peripheral — remaining open questions, streak, weekly report status.
- **Counter Hypothesis**: *the streak counter dominates* (ambient progress as the hero). Impact: makes a thing the user can **lose** the primary object. **Rejected as a dark-pattern risk** — streak anxiety is a named competitor failure mode in PRD §3, and `UC-020` makes the streak a consequence of logging, never a substitute for it. Promoting it to First Glance would also invert AC-020.1, which only increments on days with ≥1 entry: the hero would be rewarding something the user has not done.
- **Research anchors + coverage**:
  - PRD §2 Persona Rita — *"Abandoned two mood apps — one asked too many questions"*. This direction inverts the failure mode of the products she already deleted.
  - PRD §3 Key Insights — complaint *"Logging fatigue after week two"*, praise *"Under-10-seconds logging"*. Signature 1 plus single-question pacing is the structural answer to AC-001.2 (median <10s) and AC-001.1 (≤3 taps).
  - PRD §3 Key Insights — missing feature *"plain-language AI explanations"*. The question thread gives that explanation a home instead of a separate AI tab.
  - best: GF-001 / `UC-001`, `UC-002`; GF-005 / `UC-019`, `UC-020`, `UC-021`; GF-004 / `UC-015`, `UC-016`, `UC-018`
  - worst: GF-002 / `UC-008` (search and filter is exploratory and needs a free-form entry point) and GF-003 / `UC-011`, `UC-013` (browsing a distribution is not a question anyone is asking)
- **Structural bet**: assumes users quit because apps ask too much, so the fix is asking **exactly one** well-chosen question. **Sacrifices**: agency for power users — searching notes, multi-selecting ranges and browsing distributions all need an escape hatch, and this direction creates the most pressure against them.
- **Identity Statement**: *A user who sees one MoodTracker screen with the logo hidden should recognise being asked something, not being shown something.* Every competitor opens on a record, a dashboard, or a companion to feed; this screen opens on a single sentence in the app's own voice, with one obvious way to answer it. It is the only one of the four directions whose signature is *absence* — the app is mostly empty space with one thing to do, so the user's attention has nowhere else to go.
  - **signature 1 (visual)**: *the question setting* — a single line of type at reading size with everything around it quiet, so the empty space around the question is doing the work of prioritisation rather than leaving the screen looking unfinished.
  - **signature 2 (interaction)**: *the physical energy answer* — energy is committed by dragging along a visible 1–5 axis and settling, so the answer has the quality of a dial rather than a form field; five tappable stops keep it fully accessible.
  - **signature 3 (structural)**: *the pinned thread* — a persistent, quiet indicator of what the app is still waiting on, carried across all three tabs, so the app can chase the habit without ever nagging from a modal.

---

### Concept-D: The Thread (synthesized direction)

Synthesized candidate — draws the **object model of Concept-A** (the ledger as primary object) with the **question pacing of Concept-C** (one question per surface). The object axis and the pacing axis are orthogonal, and combining them produces a behaviour neither yields alone, so this is a real direction and not a reskin.

- **Interaction metaphor**: *Keep one continuous line.* Days are not a list to be re-read; they are a single thread that accumulates, and every other surface is a way of looking along it — this week, this month, this tag.
- **Navigation model**: inherited 3-tab shell + modal check-in, per PRD §7.2. Each tab is a different *window onto the same line*, not three separate destinations.
- **Mental model**: **ambient-object.** The thread is always present and always growing; nothing in the app is a separate task to be completed.
- **Motion personality**: ambient — the thread extends as days are added, so growth is felt rather than announced.
- **Dominant information carrier**: the timeline / progression path, which `mobile-ui-master` §12 lists as a legitimate carrier when sequence *is* the meaning.
- **Gesture vocabulary** — alternate paths required:

  | Gesture | Role | Alternate path (required) |
  |---------|------|---------------------------|
  | tap | focus a day on the thread | — (primary) |
  | swipe | move the window along the thread | visible range control (AC-010.1) |
  | long-press | collapse the thread into a week at a glance | visible week/month granularity control |
  | drag | re-file an entry to a different day | **entry detail → Change day** (a visible menu); drag is the shortcut, never the only route to a correction (`mobile-ui-master` §04 anti-pattern: "drag/swipe-only delete, reorder, or confirm interaction without another path") |
  | **signature 1 — drag-to-refile** | correct a misdated entry by direct manipulation on the spine | Entry detail → Change day |
  | **signature 2 — thread-into-chart handoff** | dragging the window handle onto a readout re-scopes that readout | visible range control on each chart |

- **Adaptive stance**: on regular width the thread keeps its vertical identity (it is the carrier, so it must not become a grid) and the focused day opens in an adjacent column rather than pushing the thread off-screen.
- **First Glance**:
  - wins first: *the thread spine* — one continuous vertical line of days the user can see growing
  - immediate understanding: "this has been going on for a while, and it is unbroken"
  - inferred state: continuity and momentum without being told a streak number
  - **must not win attention yet**: derived claims, milestones, or upgrade prompts
  - why: it is the only composition that makes PRD §2 Rita's motivation — *"a 10-second daily habit that compounds into self-knowledge"* — visible at first sight
- **Scan Trace**: 1. focal — today's position on the spine → 2. supporting — the length of the unbroken run and the most recent days → 3. decision/control — drag the window handle, or tap a day to focus it → 4. confirmation/action — drop a window handle onto a readout to re-scope it → 5. peripheral — milestones, sync status, tag summary.
- **Counter Hypothesis**: *this week's AI insight card dominates* the thread. Impact: would let a derived claim outrank the record. **Rejected** — it inverts this direction's own object-centric premise and collapses it into Concept-B, destroying the structural bet that makes it a separate direction at all.
- **Research anchors + coverage**:
  - PRD §3 Key Insights — most-loved *"streaks"* together with complaint *"logging fatigue after week two"*. A continuous thread expresses streak as a property of the record rather than as a counter to protect, which is the ethical form of the same reward.
  - PRD §5 `UC-006` already groups entries by day, newest first — the thread is that existing grouping given a persistent structural identity, so it costs no new Product Truth.
  - best: GF-005 / `UC-020`, `UC-021`; GF-002 / `UC-006`, `UC-007`, `UC-009`
  - worst: GF-003 / `UC-010`, `UC-013` — the thread is longitudinal, the charts are comparative; signature 2 mitigates but does not remove the friction
- **Structural bet**: assumes continuity itself is motivating — seeing an unbroken line is the reward, so no streak-messaging system is required. **Sacrifices**: the empty cold start is worst here (an empty thread is ambiguous in a way an empty list is not, against `mobile-ui-master` §12's requirement that an empty state preview its value), and this is the most expensive of the four to specify per screen.
- **Identity Statement**: *A user who sees one MoodTracker screen with the logo hidden should recognise a line that has been going for a while, not a set of cards that reset.* Finch earns retention with a companion that must be tended; this earns it with a thread that exists whether or not it is looked at today. The line is the app's clock, its calendar and its streak in one device — and because it is unbroken rather than counted, missing a day is visible as a gap rather than announced as a failure.
  - **signature 1 (visual)**: *the spine* — a continuous vertical rule with each day as a notch and each gap drawn as an actual gap, so continuity and absence are read from the same stroke.
  - **signature 2 (interaction)**: *the window handle handoff* — the same physical handle that scopes the thread is dragged onto a chart to re-scope the chart, so range is one object understood once.
  - **signature 3 (structural)**: *gaps instead of zeros* — an unlogged day is rendered as an honest gap with no fill, extending PRD §5 `UC-007`'s existing "IF a day has no entry THEN it stays blank, never zero-filled" from the calendar into the whole product's visual language.

---

### Anti-Default-Pattern Checklist (per direction, `concept-sprint` §2)

**Consolidated rejected composition archetypes** — what the product front door could have been, and why every direction rejects it:

| Rejected archetype | Why it lost | Rejected by |
|---|---|---|
| Standard dashboard home (stat cards + generic grid) | Direct source of the complaint PRD §3 names — *"charts that display data without explaining it"*; leading with disconnected stats violates `mobile-ui-master` §12's value-legibility gate | A, B, C, D |
| Chart-first analytics home (Insights as the front door) | Contradicts PRD §7.2's peer-jobs rationale — review cannot be the front door for a user who has not logged yet; also strands GF-001 | A, B, C, D |
| Gamified companion home (pet or streak-first) | Finch is the counter-evidence in reverse: best retention in category (4.9, 738K ratings) but *"analytics thin; pet metaphor not for everyone"* (PRD §3). Concept-C rejects it explicitly as a streak-anxiety dark-pattern risk | A, B, C, D |
| Infinite feed home (reverse-chronological card stream) | A feed implies a consumable stream; PRD §2's Rita wants evidence she can *own* and bring to therapy, not an endless scroll | A, C, D |
| Card-stack chrome as the composition default | `mobile-ui-master` §12 gate: decorative card nesting as the main hierarchy mechanism fails outright | A, B, C, D |

**Per-direction alternatives considered and why they lost:**

- **Concept-A**: (1) *lens-per-tab* — each tab owns one immutable lens; rejected because it hard-codes scope into navigation and blocks the cross-lens comparison `UC-013` needs. (2) *filter-as-navigation* — filters become the nav model; rejected because it would replace the PRD-fixed 3-tab shell. Winner: tabs are slots over one ledger, scope is a movable lens.
- **Concept-B**: (1) *chart-native* — every chart a bespoke designed readout with bespoke annotation; rejected as unfundable across 7 charts plus 3 PRD feature sections, and an invitation to invent behavior. (2) *confidence-free* — claims shown plain; rejected because it recreates the exact complaint PRD §3 names. Winner: one readout archetype with a mandatory confidence stamp.
- **Concept-C**: (1) *chat-first* — Ask-AI becomes the front door; rejected because it makes a premium-only function (`UC-016`, per PRD §9's free tier) the entry point for free users. (2) *wizard-once* — a full onboarding-style question flow on every check-in; rejected as the literal "asked too many questions" failure PRD §2 documents. Winner: one question per surface, deferral always visible.
- **Concept-D**: (1) *thread with no question* — pure object-centric; rejected because it leaves GF-004's AI value without a landing place. (2) *question with no object* — pure guided; rejected because it becomes Concept-C and abandons GF-002's browse-and-search. Winner: both axes hold.

No direction is a restyled copy of another: A/B/C differ on mental model (object-centric / outcome-centric / guided), and D is recorded separately precisely because it synthesizes A's object with C's pacing. No screen inventory was copied from a competitor — all flows derive from PRD §5 `GF-001`…`GF-006`.

---

### Binding cross-cutting rules (apply to whichever direction is selected)

These are identical across directions **by definition**, not by omission — they are accessibility and platform invariants (`mobile-ui-master` §04 MUST, §05 MUST), so they are stated once rather than duplicated four times.

#### State-sensitive attention (`project-docs-design-direction` Non-Negotiable: error state must dominate to make recovery clear)

The focal anchor above is the *normal* state. Attention shifts by state, and no direction may hold its normal anchor through a state that needs different attention:

| State | What becomes focal | Rule |
|---|---|---|
| `loading` | progress or status | never a skeleton that preserves the previous focal's weight |
| `error` | cause + recovery action | **outranks all normal content**; the hero must not keep winning |
| `empty` | the safe next action | not a decorative illustration; must preview the value that is absent |
| `permission-denied` | explanation + the manual fallback | PRD §5 `UC-025` already requires the screen to explain that manual logging still works |
| `offline` | queued state + what still works | PRD §7.6 requires logging, history and charts to work fully offline |
| `success` | the outcome | confirmation replaces the action as focal, then yields |

#### Dynamic Type posture (PRD §7.6 requires up to 200%)

At 200% every direction's carrier must survive reflow, not clipping. Direction-specific risk:

| Direction | At-risk carrier | Required posture |
|---|---|---|
| A | the ledger rule as a continuous hairline | rule stays continuous; day labels reflow to a second line beneath rather than truncating |
| B | the confidence stamp + sample size as a compact column | stamp and count wrap to a second line; ranking order must survive without horizontal alignment |
| C | the question as a single line with quiet space around it | the question grows to multi-line and the surrounding whitespace absorbs it — the carrier must not become a truncated block |
| D | the spine as a vertical rule with day notches | notch density must reduce rather than overlap when labels scale |

#### Compact width posture (390 × 844 logical px baseline)

PRD §7.6 fixes a 1.5s cold launch and iPhone-primary portrait. No direction may introduce horizontal scroll at 390pt width: lens bars, confidence columns, question threads and window handles are relational, never fixed-width.

#### Design-discovered requirement candidate (recorded, then discarded)

`project-docs-contract` §15 forbids design introducing behavior that has no UC source. One candidate surfaced during concept collection and was **recorded here rather than implemented**:

> **Candidate**: a persistent cross-tab indicator of what the app is still waiting on ("the pinned thread", Concept-C signature 3).
> **Why it surfaced**: PRD §5 has `UC-019` (reminders) and `UC-020` (streaks) but no UC for an outstanding-item indicator that survives tab switches. Concept-C's guided mental model depends on it.
> **Status**: `DISCARDED`. The selected direction is Concept-D, not Concept-C, so the candidate is discarded rather than carried — §15 requires an explicit disposition, not silent retention. No cross-tab outstanding-item indicator is introduced by this design.
> **Would return only if**: a future direction needs an outstanding-item indicator **and** PRD §5 is updated first with a UC backing it.

---

**Selected direction**: **Concept-D — The Thread** (user decision, 2026-10-06). Recorded by the orchestrator as `design_direction.concept_direction = "Concept-D"` in `.project-docs-state.json`. Concept-D is the synthesized direction: it takes Concept-A's object model (the ledger as primary object) and Concept-C's question pacing (one question per surface); per §1 it is recorded as its own direction because that synthesis produces behaviour neither parent yields alone. §2 and §4–§5 follow from this choice.

---

## §2. Identity Statement + EI Annex

### Identity Statement — Concept-D, The Thread

*A user who sees one MoodTracker screen with the logo hidden should recognise a line that has been going for a while, not a set of cards that reset.* Finch earns retention with a companion that must be tended; this earns it with a thread that exists whether or not it is looked at today. The line is the app's clock, its calendar and its streak in one device — and because it is unbroken rather than counted, missing a day reads as a gap rather than being announced as a failure. Where Daylio's home is a grid of quick-taps that accumulate into nothing you can read back, and Reflectly's is a prompt you answer to keep the streak lit, this screen is a single continuous record you can point at in a therapy session and say *"this is what the fortnight looked like"*.

**3 signature elements:**

1. **Signature 1 (visual) — the spine.** A continuous vertical rule with each day as a notch and each gap drawn as an actual gap, so continuity and absence are read from the same stroke. Extends PRD §5 `UC-007`'s existing rule ("IF a day has no entry THEN it stays blank, never zero-filled") from the calendar into one visual language for the whole product — a design-consistency proposal to be re-derived as WF at Step 6, not an extension of Product Truth.
2. **Signature 2 (interaction) — the window-handle handoff.** The same physical handle that scopes the thread is dragged onto a readout to re-scope that readout, so range is one object understood once. Interior-only drag zone; the trailing screen edge is reserved for the iOS interactive-pop gesture.
3. **Signature 3 (structural) — gaps instead of zeros.** An unlogged day renders as an honest unfilled gap with no substitution, carrying PRD §5 `UC-002` (`energy` null → charts exclude it) and `UC-005` (soft-deleted entries excluded immediately) through the same visual rule as the calendar. The product never fabricates a value to fill a space.

### EI Annex — Experience Intents allocated at Stage 3

`EI-XXX` is the bridge from Product Truth to visual realization (`UC- → EI- → WF- → VD-`). **This annex is the only place `EI-XXX` is allocated** (`project-docs-contract` §ID Schemes). Each thesis below is a **screen-agnostic perceptual rule** — one that recurs across surfaces — not a description of one screen. IDs are sequential, frozen after allocation, and never renumbered.

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under |
|----|--------------------------------------------------------------|-----------|----------------|
| `EI-001` | **Continuity dominates.** On any surface showing a record, the unbroken run of days is the focal object; any derived claim, badge or counter stays subordinate to it. | `UC-001`, `UC-006`, `UC-007`, `UC-020` | Phase B §5 |
| `EI-002` | **Absence reads as a gap, never a substituted value.** Where data is missing, the empty position is itself the signal — never filled with a zero, an average, or a decorative placeholder. | `UC-002`, `UC-005`, `UC-007` | Phase B §5 |
| `EI-003` | **Scope is never re-learned.** The same physical object expresses "what range am I looking at" everywhere it appears, so the user recognises it without re-learning it per surface. | `UC-008`, `UC-010`, `UC-012`, `UC-013` | Phase B §5 |
| `EI-004` | **Focus never costs the user their place.** Narrowing attention to one day or one entry must never remove the surrounding thread from view, so the user cannot lose their position in the record. | `UC-004`, `UC-006`, `UC-009`, `UC-014` | Phase B §5 |

**Allocation rationale.** Concept-D's First Glance is the spine, so `EI-001` is the primary anchor. `EI-002` and `EI-003` exist because `UC-007` (blank not zero-filled) and `UC-010` (range selection) are existing Product Truth that this direction makes structurally central rather than incidental. `EI-004` exists because the direction's weakest point — an empty thread being ambiguous on cold start — is answered by continuity of place rather than by decoration, and that needs a perceptual rule of its own to survive into WF.

No EI names a screen. Stage 4 (Feature Screen) cites the `EI-XXX` it serves in its §1 trace; Step 6 cites `Source EI`. An EI with no downstream screen is legal — it may resolve to a sheet or an inline interaction — but it stays listed here so the chain `UC → EI → WF → VD` remains walkable.

**Realized under** is deliberately unresolved: `VD-XXX` IDs are allocated only in §5 after the UI Gate, and no other stage or section may write one.

---

## §3. Rejected-Directions Archive

Format per `project-docs-contract` §Sub-Spec Splitting: `Core idea | Reason rejected | Valuable insight | Revisit condition`. Core ideas only — no visual or mockup detail, which is Stage 3 UI territory.

| Core idea | Reason rejected | Valuable insight | Revisit condition |
|---|---|---|---|
| Standard dashboard home (stat cards + grid) | Reproduces the named complaint "charts that display data without explaining it" (PRD §3); fails `mobile-ui-master` §12 value-legibility gate | Users do read summary numbers — but only after evidence, never before | If D7 retention stays under PRD §4's 25% target in TestFlight, a summary layer may be added **above** a selected direction, never replacing it |
| Chart-first home (Insights as front door) | Strands GF-001; a user who has not logged has nothing to read, and review is not the same job as logging (PRD §7.2) | Insights is the strongest differentiated surface in the set (PRD §3 correlation-first thesis) | Never as the front door for a first-run user; revisit only if onboarding guarantees ≥3 entries before first tab |
| Gamified companion home (pet or streak-first) | Finch's own weakness is "analytics thin" (PRD §3); making streak the hero makes a *lossable* thing primary | Streak is the most-loved feature in the category (PRD §3 Key Insights) | Only as ambient progress subordinate to the record, per `UC-020` making streak a consequence of logging |
| Infinite feed home (card stream) | A feed implies consumption; PRD §2's Rita needs evidence she can own and export for therapy | Feeds are excellent at making a record browsable at volume | If history exceeds 12 months of entries (PRD §5 AC-006.1) and scrolling stalls, reconsider within the History tab only |
| Card-stack chrome as default | `mobile-ui-master` §12 gate failure: decorative nesting as the primary hierarchy mechanism | Containers are legitimate when they mark a real interaction or state boundary | Never as a default; only per `mobile-ui-master` §12 Container Justification Test |
| Concept-A *lens-per-tab* (immutable scope per tab) | Hard-codes scope into navigation; blocks the cross-lens comparison `UC-013` requires | Scope is genuinely a decision the user makes, not a fixed property | Concept-A wins and cross-tab comparison proves unnecessary |
| Concept-B *chart-native* (bespoke readout per chart) | Unfundable across 7 charts and 3 feature groups; invites invented behavior, which `project-docs-contract` §15 forbids | Each chart's question differs and deserves its own headline | Concept-B wins and phase-2 chart count grows beyond 7 |
| Concept-C *chat-first* (Ask-AI as front door) | Makes a premium-only function (`UC-016`, PRD §9) the entry point for free users | Conversation is the most natural surface for "why do I feel this way" | Premium stops gating `UC-016`, or a free tier of Ask-AI is added to PRD §9 |
| Concept-D *thread with no question* | Leaves GF-004's AI insight without a landing place | The object-centric spine works standalone as a retention device | Concept-D wins and GF-004 is descoped to post-MVP |
| Two-finger scrub as the only range control (Concept-A, as first drafted) | `mobile-ui-master` §05 MUST NOT conflict with system gestures; two-finger gestures are undiscoverable | Range scrubbing with live feedback is genuinely the fastest way to explore a record | Never as the sole path; revisit only for sighted users with Switch Control as the alternate |
| Motion-gated confidence disclosure (Concept-B, as first drafted) | Fails `mobile-ui-master` §04 — a motion-only disclosure is invisible to VoiceOver and reduced-motion users | The pull-to-reveal gesture is a good affordance for sighted touch users | Never; the chevron and accessibility element must remain |

*Unselected concept directions, archived in the same format now that the user has selected.*

### Concept-A — The Analyst's Ledger (rejected)

| | |
|---|---|
| **Core idea** | The dated entry is the only object; timeline, calendar and every chart are lenses over one ledger the user owns. |
| **Reason rejected** | Loses the user's place when they look away. Under this direction an unlogged day is a *missing object*, not a *fact about their run* — and PRD §2's Rita (abandoned two apps already) is exactly the user who quits at the absence of a reward. The ledger also inverts PRD §4's D7 ≥ 25% retention target at the worst possible moment: day one. |
| **Valuable insight** | The rule that every derived number must be pressable back to its source entry — this is now inherited by Concept-D as `EI-003`-adjacent scoping and as the "Entry detail → Change day" alternate path for Concept-D's drag-to-refile. |
| **Revisit condition** | If TestFlight shows users logging consistently but never opening History, the record needs to become the first-run object. Would return as Concept-D's Today tab, not as a separate direction. |

### Concept-B — The Readout (rejected)

| | |
|---|---|
| **Core idea** | The answer is the unit; every claim carries a confidence stamp, a sample size, and its cited entries, and below threshold it renders a named shortfall instead of an empty chart. |
| **Reason rejected** | PRD §2's Rita is at the *start* of a record, and this direction opens on a panel of unavailable claims. Finch's 4.9 across 738K ratings is direct evidence that warmth, not rigour, wins retention in this category — and Concept-B's front door is an instrument panel. |
| **Valuable insight** | Two ideas are carried forward into Concept-D rather than lost: (1) an insufficient-data state is a *designed feature* with a named shortfall, not an empty container; (2) scope and sample size must be stated, never implied — now `EI-003`. |
| **Revisit condition** | Once a user has 3+ months of entries, Concept-B becomes the strongest surface for the Insights tab. It is a Phase-2 candidate, and PRD §5 already gates it (`UC-011` minimum 5 entries, `UC-013` 3-entry low-confidence marking). |

### Concept-C — The One Question (rejected)

| | |
|---|---|
| **Core idea** | Every surface opens on exactly one live question, with deferral always visible and energy committed by dragging a visible 1–5 axis. |
| **Reason rejected** | Its two strongest ideas are the ones that cannot carry a product, and its strongest signature was unbacked. It creates the most pressure against power-user behaviour (`UC-008` search, `UC-011`/`UC-013` distribution browsing) while PRD §5 already assigns that behaviour to real use cases. Its third signature — the cross-tab pinned thread — had no UC and had to be discarded. |
| **Valuable insight** | Carried into Concept-D: its *pacing* survives as Concept-D's synthesis input, and its skip-always-visible convention is reinforced by PRD §5 `UC-022`, which already requires "skip always visible" on onboarding. |
| **Revisit condition** | If AC-001.2's median-under-10-seconds target is missed in TestFlight, guided pacing returns as a Check-In-surface variant — not as a whole-product direction. |

---

## §4. UI Direction (stage 3 UI direction)

*Written in Phase B.* Strategy: Adopt / Blend / Derive, recorded after UI-direction approval + explicit user approval.

- **Adopt**: preset + scope
- **Blend**: max 2 visual axes out of COLOR, TYPOGRAPHY, SPACING, SHAPE, SURFACE_DEPTH, IMAGERY, ICONOGRAPHY, MOTION, COMPONENT_STYLING. Must NOT alter COMPOSITION / NAVIGATION / IA / USER_FLOW / INTERACTION_MODEL / PRODUCT_BEHAVIOR.
- **Derive**: new thesis + why Adopt/Blend is insufficient

No design token preset is loaded until the strategy is chosen (`project-docs-design-direction` §P2) — the ten `.agents/shared/DESIGN_TOKEN_*.json` presets remain unloaded.

---

## §5. VD Annex

*Written in Phase B.* `VD-XXX` IDs are allocated here ONLY by `project-docs-design-direction`, after the UI Gate. Sequential, globally unique, never renumbered. This annex — not `UI_Design.md` — is their container of record, and it carries all 12 sections: typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation.

**Visual Status**: Not Render-Validated — no render pipeline exists at this stage; validation is user approval against the approved direction + VD annex.

---

## §6. Shared Conventions

*Written in Phase B.* Product-wide conventions only: accessibility baseline with numeric binding ratios (body/primary text ≥ 4.5:1, large text ≥ 3:1, non-text ≥ 3:1, dark-mode accent luminosity re-measured per surface), adaptive behaviour, empty/error copy and recovery conventions. Contract sections stay in §5.

---

## §7. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

### ✅ Concept Collection Checklist (Phase A)

- [x] **[REQUIRED]** ≥3 structurally distinct directions — A / B / C (D synthesized) diverge on mental model (object-centric / outcome-centric / guided / ambient-object), interaction metaphor, composition archetype, information pacing and motion personality; none is a restyled copy (§7)
- [x] **[REQUIRED]** Navigation model NOT re-decided at Stage 3 — PRD §7.2 owns it; inherited verbatim by all four directions and stated in §1 so no direction silently replaces it (§7)
- [x] **[REQUIRED]** Anti-Default-Pattern Checklist done for every direction — per-direction alternatives plus the consolidated rejected-archetype table, each with a reason (§7)
- [x] **[REQUIRED]** Gesture vocabulary named per direction — tap/swipe/hold/drag repertoire + 1–2 signature gestures each, **every custom gesture paired with a visible alternate path** (`mobile-ui-master` §04 MUST NOT: a custom gesture may not be the only route to a critical action) (§7)
- [x] **[REQUIRED]** Structural bet stated per direction — what it assumes users want, and what it sacrifices (§7)
- [x] **[REQUIRED]** First Glance hypothesis explicit per direction — what wins, immediate understanding, inferred state, **what must not win attention yet**, and why it fits the use case (`mobile-ui-master` §00 Step 1) (§7)
- [x] **[REQUIRED]** Scan Trace explicit per direction — focal anchor → supporting evidence → decision/control → confirmation/action → peripheral (`mobile-ui-master` §00 Step 2) (§7)
- [x] **[REQUIRED]** First Glance + Counter Hypothesis folded per direction, each Counter Hypothesis recording its perceptual impact and why the chosen thesis wins (§7)
- [x] **[REQUIRED]** Dominant information carrier named per direction (`mobile-ui-master` §12 §4, at most one carrier) (§7)
- [x] **[REQUIRED]** Identity Statement per direction — one paragraph vs the top-3 competitors + 3 signature elements (one visual, one interaction, one structural) (`concept-sprint` §4) (§7)
- [x] **[REQUIRED]** State-sensitive attention rules recorded — error / loading / empty / permission-denied / offline / success each name what becomes focal (`mobile-ui-master` §00 State-sensitive attention) (§7)
- [x] **[REQUIRED]** Dynamic Type (200%) and compact-width (390pt) posture recorded per direction (`mobile-ui-master` §04, §05; PRD §7.6) (§7)
- [x] **[REQUIRED]** Adaptive stance stated per direction against PRD §7.1 (iPad compatible, landscape supported on charts), recomposed rather than scaled (`mobile-ui-master` §05) (§7)
- [x] **[REQUIRED]** ≥1 sourced PRD research anchor per direction; coverage map names the GF/UC served best **and** worst — no fabricated anchors (§7)
- [x] **[REQUIRED]** Rejected archive recorded in contract format `Core idea | Reason rejected | Valuable insight | Revisit condition`, core ideas only, no visual detail (`project-docs-contract` §Sub-Spec Splitting) (§7)
- [x] **[REQUIRED]** `EI-XXX` annex allocated — 4 rows (`EI-001`…`EI-004`), one per First Glance anchor family of the selected Concept-D, each with a screen-agnostic perceptual thesis + Source UC list; Stage 3 is the only writer and no ID is minted before selection (§7)
- [x] **[REQUIRED]** `concept_direction` recorded by the orchestrator after explicit user choice — `Concept-D — The Thread`, user decision 2026-10-06, written to §1 and to state (§7)
- [x] **[REQUIRED]** Unselected concept directions archived in §3 with the reason the winner won — Concept-A, Concept-B, Concept-C each archived in the contract format with a carry-forward and a revisit condition (§7)
- [x] **[REQUIRED]** Every `EI` maps to ≥1 UC and every cited `UC` is UX-relevant; no orphan EI-label (§7)

### Concept Collection Review (`mobile-ui-master` `mode=review`, `review_target = concept`)

Run on the persisted §§1–3 + rejected archive. Inputs: approved PRD (research + competitors), PRD §5 UC Goal Flows, §§1–3. Did not load allocated WF/FR/UX Flow/UI/VD — none exist at Stage 3, as `review_target = concept` requires. References loaded: `mobile-ui-master` §00, §04, §05, §12.

| Sev | Finding | Resolution |
|---|---|---|
| HIGH | Concept-C "pinned thread" asserted as a signature element, but no UC in PRD §5 backs a cross-tab outstanding-item indicator — `project-docs-contract` §15 forbids design introducing behavior | Recorded as a candidate, then **explicitly `DISCARDED`** when Concept-D was selected, per §15's requirement for an explicit disposition rather than silent retention |
| HIGH | No direction carried a state-sensitive attention rule, though `project-docs-design-direction` lists it Non-Negotiable | Added the state table (error/loading/empty/permission-denied/offline/success) binding all directions; error explicitly outranks normal content |
| MEDIUM | Dynamic Type at 200% (PRD §7.6) unaddressed per carrier | Added per-direction reflow posture table |
| MEDIUM | Compact width 390pt unverified | Added compact-width posture rule |
| — | Concept-D "gaps instead of zeros" generalizes `UC-007`'s no-zero-fill rule from the calendar to the whole product | Recorded as a visual-direction consistency claim, not new behavior; it is a design proposal to be re-derived as WF at Stage 6, not an extension of Product Truth |
| — | Neutral foundation check | **Pass** — no VD tokens, brand colours, gradient/glass/final imagery anywhere in §§1–3 |
| — | No competitor screen inventory copied | **Pass** — all flows derive from PRD §5 `GF-001`…`GF-006` |
| — | No premature ID allocation | **Pass** — no `EI-`/`WF-`/`FR-`/`VD-`/`FS-` IDs exist in §§1–3; `EI-` is deferred to post-selection by rule |
| — | Reference citation format | **Pass** — cited by skill name + section throughout, no relative paths |
| — | Product behavior fidelity | **Pass** — no concept introduces required behavior, business rules, permissions or outcomes beyond PRD §5; the single candidate is quarantined above |

### ✅ VD-Annex Checklist (Phase B — not yet run)

- [ ] **[REQUIRED]** §4 strategy ∈ {Adopt, Blend, Derive}; Blend ≤ 2 axes and alters no forbidden scope (§7)
- [ ] **[REQUIRED]** No `DESIGN_TOKEN_*` preset loaded before the strategy is chosen (§7)
- [ ] **[REQUIRED]** Every `VD-XXX` in §5 allocated by `project-docs-design-direction` after UI Gate (no other writer) (§7)
- [ ] **[REQUIRED]** §5 carries all 12 sections — typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation (§7)
- [ ] **[REQUIRED]** §5 component registry uses canonical `COMP / Name` labels and each entry has a state matrix (§7)
- [ ] **[REQUIRED]** §5 First Glance Preservation has one verified row per `EI-XXX` in §2 (§7)
- [ ] **[REQUIRED]** §6 conventions concrete, with each contrast ratio measured against the surface it sits on (§7)
- [ ] **[REQUIRED]** Touch targets ≥44×44pt; every custom gesture has an alternate path; reduced-motion variants defined (`mobile-ui-master` §04) (§7)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere in §§1–7 (§7)
- [ ] **[REQUIRED]** User approval recorded for VD-XXX in §5 against the approved UI direction (§7)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** PRD §5 Product Truth unmodified — no UC, AC, GF, or recovery path altered at Stage 3 (§7)
- [x] **[REQUIRED]** PRD §7 architecture unmodified — navigation model inherited, not re-decided; no `PDR-` warranted (§7)
- [x] **[REQUIRED]** No design token or preset chosen at concept collection — selection is stage 3 UI direction only (`project-docs-contract` §13) (§7)
- [x] **[REQUIRED]** Wireframes (Step 6) will be constrained by the selected direction + Identity Statement (§7)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks — `DEFERRED: §4–§6 written in Phase B` (§7)