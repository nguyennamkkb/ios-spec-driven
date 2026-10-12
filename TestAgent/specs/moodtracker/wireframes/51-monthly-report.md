# WF-051 — Monthly Report

**Screen**: `WF-051`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-051 | Monthly Report | FS-051 | UC-034 | EI-004 | F-020 | Discovery | Medium | g3 |

## §A. Domain + Sources

- **Domain scope**: G3 monthly insight. WF-051 leads with best/worst-week verdict and top driver, supports with weekly averages and deltas, notes the entry threshold, and offers share; entered from the Stats dashboard with a month parameter.
- **Source UC**: UC-034 (monthly insight). **Source EI**: EI-004 (insight cards read verdict-first — headline verdict, evidence below). **Owner F**: F-020 (view monthly insight report).
- **Archetype**: Discovery. **Density**: Medium. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — verdict-first insight cards, headline numeral then evidence, charts as proof.
- **Wireframe structural interpretation**: Verdict card owns first glance; paired week tiles carry evidence beneath; threshold guidance replaces the verdict only for thin months; share trails after understanding.
- **EI-004 Scan Trace**: 1. Focal (verdict headline) → 2. Supporting (weekly figures) → 3. Decision (protect what worked) → 4. Primary action (share / log more) → 5. Peripheral (threshold line).
- **Wireframe compositional mapping**: Discovery archetype — Zone A verdict hero; Zone B weekly evidence tiles; Zone C driver discovery note; Zone D back + share utility.
- **Screen Value Contract**: primary value — what the month means in one headline; primary action — read verdict, share or log; minimum evidence — best week, worst week, top driver; supporting — weekly averages, deltas; deferred — export file generation; memorable carrier — verdict card.
- **Entry**: Stats dashboard monthly card (month parameter); month-turn notification shortcut. **Exit**: share opens export center; drill values inline; back to Stats.

## §B. Divergent Composition Concepts

- **Concept A — Verdict-over-evidence stack**: verdict hero card, paired week tiles beneath, threshold line then share row trailing. Axes: composition hero-then-evidence stack; interaction read then share; hierarchy single focal (verdict); disclosure immediate for verdict, contextual for figures; navigation dashboard drill-in; mental model outcome-centric (how did the month go).
- **Concept B — Calendar-grid report**: month grid heatmap leads, verdict as a trailing caption. Axes: composition spatial grid; interaction scan cells then read verdict; hierarchy single focal (grid); disclosure immediate for cells, progressive for verdict; navigation dashboard drill-in; mental model object-centric (month as data object). Prototype when non-trivial: built as second candidate with the reason that grid-first vs verdict-first changes the discovery hierarchy — the core structural question EI-004 answers.
- **Low-Fi substance note**: both neutral; both keep share trailing; Concept B risks forcing mental averaging before the takeaway.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (verdict-led); neutral; EI fidelity strong (headline first); UC fidelity holds (verdict + evidence + threshold + share). Pass.
- **Concept B check**: distinct (grid-led); neutral; EI fidelity weak (evidence precedes verdict); UC fidelity holds but slower to takeaway. Pass with reservation.
- **Candidate selection input**: prototype both — the verdict-vs-grid hierarchy is genuinely non-trivial for a Discovery screen.

## §D. Functional Prototype Sprint

- **Candidates**: P-A verdict-over-evidence (full prototype); P-B calendar-grid (full prototype, evidence path + verdict caption).
- **Function Visibility Matrix**: F-020 verdict card — IMMEDIATE (the month's meaning); evidence figures — CONTEXTUAL (read when verdict surprises); share row — SECONDARY (follows understanding); regenerate — RARE (figures change only via new entries); threshold note — RARE (one line when met, full guidance when thin).
- **State sequence**: P0 entry from WF-015 monthly chart area → P1 skeleton then verdict renders → P2 evidence tiles render ([Transition §4.6 Cross-dissolve]) → P3 regenerate tap refreshes ([Haptic §3.1 Light], [Toast §2.1] only when changed) → P4 share tap opens export center → P5 thin month shows shortfall guidance with log path. Each transition names trigger, visibility change, progress preservation (prior report kept until new one succeeds), next state. Only WF links in range appear here: WF-015, WF-051.
- **Task path**: 1 decision (what worked), 1–2 taps (regenerate/share), 0 sheets; recovery is Retry inline. Single-pointer equivalents: share row tap (no swipe-to-share dependency); regenerate tap (no pull-only dependency).
- **Function placement + disclosure**: verdict persistent; evidence contextual; share secondary; threshold progressive.
- **Risks**: discoverability — trivial; density — Medium (verdict + tiles + driver + share — one decision, acceptable); power-user cost — low (monthly glance); accessibility — tiles need text labels; platform fit — native drill; implementation — compute-dependent (skeleton + prior-report cover).

## §E. Prototype Comparison

- **P-A strengths**: takeaway in one glance, evidence supports without demanding averaging, threshold guidance clean. **Weaknesses**: grid lovers scroll for the heatmap feel (available one level up).
- **P-B strengths**: spatial month feel, cell scanning. **Weaknesses**: verdict demoted; users average weeks mentally before the takeaway.
- **Remove 30% result**: removed driver deltas, the regenerate affordance, and the threshold line (≈30%). What improves: verdict → share in two beats. What regresses: thin months mislead and stale figures have no refresh. Decision: keep deltas to one line, keep threshold to one line, drop standalone regenerate (recompute on entry covers it) — net ≈ 25%.
- **Power User result**: monthly review is infrequent; share stays one tap; no sheet buries evidence. Verdict: no regression.
- **Comparison table**: P-A wins takeaway speed, EI fit, thin-month honesty; P-B wins spatial feel only. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A verdict-over-evidence for WF-051.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + two prototype candidates with matrix/sequence/path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Gestalt similarity (paired week tiles read as one evidence set); Hick's law (one verdict, one share — bounded decisions); Cowan (verdict + evidence + share ≈ 3 chunks); Doherty (skeleton reserves fast perceived compute); WCAG via _app-wide-patterns.md §1.3.
- **Fidelity floor**: UC-034 verdict + evidence + threshold + share complete; EI-004 verdict-first kept; no insight behavior invented.

## §G. Approved Wireframe

- Screen value sentence: WF-051 tells the user how the month went in one headline and proves it with weekly evidence.
- Primary meaning and action: a monthly verdict; the primary action is reading the headline then sharing or logging.
- Minimum evidence visible now: best week, worst week, and top driver above weekly figures.
- Supporting and deferred information: supporting — weekly averages, deltas, threshold line; deferred — export file generation.
- Dominant information carrier: verdict hero card (Discovery Zone A grammar).
- Grouping map and relationship type: verdict hero (common-region focal) + week tiles (similarity evidence set) + driver line (proximity discovery) + share row (proximity utility).
- Container inventory with justification: verdict hero card (semantic boundary for the takeaway) + evidence tile pair (interaction boundary for week selection); driver and share unboxed lines (avoids nesting); single level.
- Open-space role: gap between verdict and tiles encodes takeaway → proof order.
- Overload / long-content strategy: Medium density — tiles scroll horizontally if needed; thin months replace verdict with guidance (never both).
- Empty-state value and next action: thin month shows shortfall guidance with a log path and no verdict (EI-006-compatible next action).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 verdict headline → #2 week tiles → #3 driver line → #4 share row.
- Content Zones Map (A/B/C/D): Discovery archetype — Zone A verdict hero; Zone B weekly evidence tiles; Zone C driver discovery; Zone D back + share utility.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] October Report |
| Verdict hero: Best wk 3 · Worst wk 1 |
|  Driver: Walks lift +0.8             |
|  [Component:card §4.2] [Regen 44]    |
| Week tiles: W1 W2 W3 W4 (44pt each)  |
|  [Component:tile §10.3 paired]       |
| Driver evidence line (deltas)        |
| Threshold line (one line)            |
| Share report ................ > (52) |
|  [Component:listRow §7.1]            |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); elevated hero card (_common-components.md §4.2); paired tiles (_common-components.md §10.3); listRow 52pt share (_common-components.md §7.1); skeleton while computing (_common-components.md §12.4); toast on changed values (_common-components.md §8.1); line chart evidence where applicable (_common-components.md §15).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — hero wraps to three lines, tiles grow fluidly; thin month — guidance replaces hero; landscape — single column, share clears the home indicator.
- State matrix (7 states): First Visit — verdict with evidence below; Returning — prior report until recompute succeeds; Loading — skeleton over hero; Error — "The report could not be generated." with Retry; Empty — shortfall guidance with log path (never blank); Success — verdict + figures live; Disabled — share inert until a verdict computes (labelled, never shade alone).
- Accessibility notes: _app-wide-patterns.md §1.8 — tiles 44pt, share 52pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — verdict 4.5:1 body, hero headline 3:1, deltas paired with words; §1.2 — Dynamic Type to 200% with fluid hero; §1.1 — hero announced as "October: best week 3, worst week 1".
- Entry / Exit: entry — Stats dashboard, month-turn shortcut; exit — export center, back to Stats.
- Touch-target row (touch target): share 52pt (exceeds 44pt; ideal ~9–10mm); tiles 44pt; regenerate 44pt; nothing below 24px.
- Thumb-zone placement: verdict focal above; share row in lower-middle thumb reach; tiles fill the middle scroll.
- Meaning-group cap: verdict + evidence + driver + share ≈ 4 chunks (Cowan); threshold is trailing context.
- Link treatment discipline: single app-wide interactive treatment on tiles, share, log path; verdict and deltas never carry it.
- Cross-references: Source UC UC-034; Source EI EI-004; Owner F F-020; Owner FS FS-051.
- Reactions: regenerate [Haptic §3.1 Light]; changed values [Toast §2.1]; compute failure retry [Recovery §5.2 Retry button]; tile swap [Transition §4.6 Cross-dissolve].
