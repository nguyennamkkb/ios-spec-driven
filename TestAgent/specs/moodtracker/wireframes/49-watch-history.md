# WF-049 — Watch History

**Screen**: `WF-049`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-049 | Watch History | FS-049 | UC-019 | EI-006 | F-037 | Management | Commodity | g6 |

## §A. Domain + Sources

- **Domain scope**: G6 trailing-7-day wrist review on watchOS. WF-049 lists one row per day with inline day summaries, a sync-state footer, and a log-again shortcut; reached from WF-048.
- **Source UC**: UC-019 (watch quick log). **Source EI**: EI-006 (empty states show the next action — a thin week points to logging, never a blank list). **Owner F**: F-037 (browse watch history).
- **Archetype**: Management. **Density**: Light. **Importance**: Commodity — native wrist list convention leaves no meaningful structural alternative (justification recorded in §B/§F).
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — calm single-level rows, glanceable week, outcome-first.
- **Wireframe structural interpretation**: The seven-day list owns the screen; day summaries expand inline so context never leaves the list; sync truth trails as a footer; log-again converts thin weeks.
- **EI-006 Scan Trace**: 1. Focal (7-day list) → 2. Supporting (selected day summary) → 3. Decision (which day) → 4. Primary action (row tap) → 5. Peripheral (sync footer).
- **Wireframe compositional mapping**: Zone B carries list + inline summaries + log-again; Zone D carries crown/swipe back; sync footer trails Zone B.
- **Screen Value Contract**: primary value — the wrist week at a glance; primary action — expand a day; minimum evidence — seven rows with mood marks and counts; supporting — sync time; deferred — phone-side detail; memorable carrier — 7-day list.
- **Entry**: WF-048 history control (trailing 7 days, no parameters). **Exit**: log-again returns to WF-048; back preserves scroll.

## §B. Divergent Composition Concepts

- **Concept A — Inline-expanding wrist list**: seven rows, summary expands under the tapped row, footer + log-again trailing. Single concept only: Commodity screens carry one concept with justification — native watchOS list-with-inline-expansion is the platform convention, and any second concept (cards, tabs, charts) would contradict wrist glanceability and the 7-row fixed scope. Axes: composition single-column list; interaction tap-to-expand; hierarchy single focal (week); disclosure progressive (one day at a time); navigation face ↔ app; mental model outcome-centric (how was my wrist week).
- **Justification for lack of divergence**: fixed 7-row scope plus platform list convention plus Light density — structural alternatives add novelty without user value, so the prototype is skipped with reason (see §F).

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinctness N/A (single concept by Commodity rule); neutral (structure only); EI fidelity strong (thin week emphasizes log-again); UC fidelity holds (7 days + inline summary + sync line + log-again). Pass.
- **Candidate selection input**: no prototype built — Commodity skip justification: simple ordered list, inline expansion is native convention, no progressive/gesture/state-heavy interaction warrants prototype cost.

## §D. Functional Prototype Sprint

- **Candidates**: none built (Commodity skip, justified in §C). Specified directly: F-037 day rows IMMEDIATE; summaries CONTEXTUAL (expand on tap); log-again SECONDARY (converts thin weeks); sync footer RARE (stale-only); retry RARE (failure-only).
- **Function Visibility Matrix**: seven-day list — IMMEDIATE; day summary — CONTEXTUAL; log-again — SECONDARY; sync-state footer — RARE; retry affordance — RARE.
- **State sequence**: P0 entry from WF-048 → P1 skeleton rows then week renders → P2 row tap expands summary inline ([Haptic §3.1 Light]) → P3 offline shows cached week with stale line → P4 log-again opens WF-048. Prototype skipped; sequence verified against FS-049 §6 by inspection.
- **Task path**: 1 decision (which day), 1 tap, 0 sheets; recovery is Retry inline. Single-pointer equivalents: row taps for expansion (no swipe-to-expand dependency); explicit collapse affordance plus crown back.
- **Function placement + disclosure**: list persistent; summary contextual; log-again persistent-secondary; footer trailing.
- **Risks**: discoverability — trivial; density — Light; power-user cost — none (weekly glance); accessibility — day rows need spoken labels; platform fit — native; implementation — trivial.

## §E. Prototype Comparison

- **Per-candidate critique**: single concept — strengths: native convention, zero learning, inline context; weaknesses: none structural at 7 rows.
- **Remove 30% result**: Commodity exemption with reason — at 7 fixed rows plus one footer plus one shortcut there is no 30% removal that preserves the week-at-a-glance job; the attempted cut (drop footer + collapse affordance) would strand stale-week users without recourse, so removal is declined with this rationale recorded.
- **Power User result**: Commodity exemption with reason — weekly glance costs 1 tap from WF-048 and summaries expand in place; no repeated action exists to bury, so no power-user regression is possible by construction.
- **Comparison table**: single concept, no alternatives. **Recommendation**: ship Concept A.

## §F. UX Direction Gate

- **Decision**: Approve Concept A inline-expanding wrist list for WF-049 (Commodity path: no prototype, justification accepted).
- **Evidence reviewed**: rationale + Commodity justification (§B) + Low-Fi check (§C) + specified matrix/sequence/path (§D) + Remove 30% / Power User exemptions (§E).
- **Research-law cites**: Jakob's law (native wrist list matches platform mental model); Cowan (7 rows chunked as one week scan, summaries one at a time); Apple HIG 44pt via _app-wide-patterns.md §1.8.
- **Fidelity floor**: UC-019 week review complete; EI-006 thin-week action kept; no behavior invented.

## §G. Approved Wireframe

- Screen value sentence: WF-049 shows the trailing wrist week and expands any day inline for its moods and context.
- Primary meaning and action: a 7-day review list; the primary action is expanding a day row.
- Minimum evidence visible now: seven day rows with mood marks and entry counts.
- Supporting and deferred information: supporting — sync time, log-again shortcut; deferred — phone-side detail.
- Dominant information carrier: ordered day list (Management Zone B grammar, wrist-adapted).
- Grouping map and relationship type: day list (similarity of day rows) + inline summary (common-region expansion) + footer (proximity background truth) + log-again (proximity conversion).
- Container inventory with justification: no containers — unboxed rows with dividers only (wrist-appropriate; avoids card-in-card and nesting entirely).
- Open-space role: row dividers plus footer gap encode day separation vs background-truth separation.
- Overload / long-content strategy: Light density; fixed 7 rows scroll vertically; expanded summary grows the list downward.
- Empty-state value and next action: thin week shows the week outline with log-again emphasized as the next action (EI-006).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 seven-day rows → #2 expanded day summary → #3 log-again shortcut → #4 sync footer.
- Content Zones Map (A/B/C/D): Management archetype wrist-adapted — Zone A none; Zone B day list + summaries + log-again; Zone C none; Zone D crown/swipe back.
- ASCII layout with component references:
```
+-- wrist view -------+
| This week (7 days) |
| Mon .. mark (3) >  |
| Tue .. mark (1) >  |
|  expanded: moods,  |
|  energy, tags      |
| Wed .. (0) ....... |
| ... 7 rows total   |
|  [Component:listRow §7.1] (48pt)   |
| Log again (48pt)   |
|  [Component:btnPrimary §3.1]       |
| Synced 08:15 · 0 due (footer)      |
+--------------------------------------+
```
- Component list citing _common-components.md: listRow 48pt day targets (_common-components.md §7.1); primary button log-again (_common-components.md §3.1); skeleton rows while reading (_common-components.md §12.4); badge mood marks (_common-components.md §8.6).
- Layout variants (≥1 for Medium/Dense): Commodity Light — single variant plus Dynamic Type largest (rows grow fluidly, dividers persist); always-on dimmed footer stays legible.
- State matrix (7 states): First Visit — week with log-again visible; Returning — scroll preserved, cached week; Loading — skeleton rows; Error — "History could not be read." with Retry; Empty — week outline with log-again emphasized (never blank); Success — rows with marks live; Disabled — rows for empty days inert but legible (labelled "no entries", never shade alone; large text keeps a 3:1 minimum).
- Accessibility notes: _app-wide-patterns.md §1.8 — rows 48pt, log-again 48pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — marks paired with counts at 4.5:1; §1.2 — Dynamic Type to 200% wrist-adapted; §1.1 — rows announced as "Monday, Good, 3 entries".
- Entry / Exit: entry — WF-048; exit — WF-048 via log-again, crown back.
- Touch-target row (touch target): day rows 48pt full-row targets (exceeds 44pt); log-again 48pt; collapse 44pt; nothing below 24px.
- Thumb-zone placement: wrist-adapted — list fills finger reach; log-again above the bottom edge; footer trails.
- Meaning-group cap: week list + summary + footer ≈ 3 chunks (Cowan); one summary at a time enforced.
- Link treatment discipline: single app-wide interactive treatment on rows and log-again; marks and footer never carry it.
- Cross-references: Source UC UC-019; Source EI EI-006; Owner F F-037; Owner FS FS-049.
- Reactions: expand [Haptic §3.1 Light]; refresh [Haptic §3.1 Light]; failure retry [Recovery §5.2 Retry button]; expand [Transition §4.2 Ease].
