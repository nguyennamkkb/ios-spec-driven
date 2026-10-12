# WF-052 — AI Insight Sheet

**Screen**: `WF-052`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-052 | AI Insight Sheet | FS-052 | UC-035 | EI-004 | F-021 | Discovery | Medium | g3 |

## §A. Domain + Sources

- **Domain scope**: G3 on-device analysis summary. WF-052 leads with a plain-language verdict sentence, supports with driver callouts, states the on-device privacy guarantee beside the evidence, and offers regenerate; entered from the Stats dashboard.
- **Source UC**: UC-035 (AI analysis on a local model). **Source EI**: EI-004 (insight cards read verdict-first — summary leads, driver evidence below). **Owner F**: F-021 (generate AI summary).
- **Archetype**: Discovery. **Density**: Medium. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — verdict-first insight cards, single celebratory surface, opt-in analysis (never chat).
- **Wireframe structural interpretation**: Summary sentence owns first glance; driver tiles sit beneath as evidence; privacy footnote hugs the evidence it covers; regenerate trails because re-running follows reading.
- **EI-004 Scan Trace**: 1. Focal (summary sentence) → 2. Supporting (driver deltas) → 3. Decision (what to protect/fix) → 4. Primary action (regenerate / log more) → 5. Peripheral (privacy footnote).
- **Wireframe compositional mapping**: Discovery archetype — Zone A summary hero; Zone B driver callouts; Zone C privacy discovery note; Zone D close + regenerate utility.
- **Screen Value Contract**: primary value — what the data means in plain language; primary action — read summary, regenerate after new entries; minimum evidence — summary sentence plus top drivers; supporting — privacy footnote; deferred — nothing on-device (no network, no chat); memorable carrier — summary verdict card.
- **Entry**: Stats dashboard analysis control (range parameter; current result re-opens instead of recomputing). **Exit**: close returns to Stats; drivers inline; running analysis cancels silently on back.

## §B. Divergent Composition Concepts

- **Concept A — Summary-over-drivers sheet**: summary hero sentence, driver tiles beneath, privacy footnote beside evidence, regenerate trailing. Axes: composition hero-then-evidence sheet; interaction read then regenerate; hierarchy single focal (sentence); disclosure immediate for summary, contextual for drivers; navigation sheet over Stats with close; mental model outcome-centric (what does it mean).
- **Concept B — Driver-dashboard sheet**: factor tiles and deltas lead, summary as trailing caption. Axes: composition evidence-first sheet; interaction scan factors then read takeaway; hierarchy single focal (tiles); disclosure immediate for factors; navigation sheet; mental model object-centric (factors as data objects). Prototype when non-trivial: built as second candidate with the reason that sentence-first vs factor-first changes the discovery hierarchy for generated prose.
- **Low-Fi substance note**: both neutral; Concept B forces users to assemble the story from deltas before the takeaway.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (summary-led); neutral; EI fidelity strong (sentence first); UC fidelity holds (summary + drivers + on-device guarantee + retry). Pass.
- **Concept B check**: distinct (factor-led); neutral; EI fidelity weak (takeaway last); UC fidelity holds but slower. Pass with reservation.
- **Candidate selection input**: prototype both — generated-prose hierarchy is genuinely non-trivial for a Discovery sheet.

## §D. Functional Prototype Sprint

- **Candidates**: P-A summary-over-drivers (full prototype); P-B driver-dashboard (full prototype, factor path + trailing summary).
- **Function Visibility Matrix**: F-021 summary card — IMMEDIATE (the payoff); driver callouts — CONTEXTUAL (read when summary surprises); privacy footnote — SECONDARY (trust beside evidence); regenerate — SECONDARY (matters after new entries); retry — RARE (failure-only).
- **State sequence**: P0 entry from WF-015 Stats area → P1 skeleton with cancellable progress → P2 summary + drivers render ([Haptic §3.4 Success], [Toast §2.1] on first completion) → P3 regenerate re-runs over current aggregates → P4 thin range shows shortfall guidance with log path → P5 failure shows Retry (rules fallback guarantees a summary where the model is absent). Each transition names trigger, visibility change, progress preservation (no partial summary kept), next state. Only WF links in range appear here: WF-015, WF-052.
- **Task path**: 1 decision (what the data means), 1–2 taps (regenerate/retry), 0 sheets beyond this one; recovery is Retry inline. Single-pointer equivalents: regenerate button tap (no pull-only dependency); explicit close plus system back (no gesture-only dismissal).
- **Function placement + disclosure**: summary persistent; drivers contextual; footnote persistent-secondary; regenerate trailing.
- **Risks**: discoverability — trivial; density — Medium (sentence + tiles + footnote + regenerate — one takeaway, acceptable); power-user cost — low (rereads need no recompute); accessibility — sentence needs full VoiceOver text; platform fit — native sheet; implementation — model-dependent (skeleton + rules fallback cover).

## §E. Prototype Comparison

- **P-A strengths**: takeaway first, drivers as proof, privacy beside evidence, thin-range guidance clean. **Weaknesses**: factor scanners scroll past the sentence (one beat, acceptable).
- **P-B strengths**: dense factor scanning. **Weaknesses**: deltas without verdict force story assembly; summary demoted.
- **Remove 30% result**: removed driver deltas, the privacy footnote, and the regenerate control (≈30%). What improves: sentence owns the sheet. What regresses: trust drops (no on-device guarantee beside data) and stale summaries have no refresh. Decision: keep footnote to one line, keep regenerate trailing, compress drivers to top-2 tiles — net ≈ 25%.
- **Power User result**: rereads cost zero taps (current result re-opens); regenerate only after new entries; nothing buried. Verdict: no regression.
- **Comparison table**: P-A wins takeaway speed, EI fit, trust adjacency; P-B wins dense scanning only. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A summary-over-drivers for WF-052.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + two prototype candidates with matrix/sequence/path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Gestalt proximity (footnote beside evidence reads as covering it); Hick's law (top-2 drivers bound the factor set); Cowan (sentence + drivers + footnote ≈ 3 chunks); Doherty (skeleton + cancellable progress reserve fast perception); WCAG via _app-wide-patterns.md §1.3.
- **Fidelity floor**: UC-035 on-device summary + drivers + privacy + fallback complete; EI-004 summary-first kept; no chat behavior drawn.

## §G. Approved Wireframe

- Screen value sentence: WF-052 turns recent aggregates into one plain-language takeaway with driver evidence and an on-device guarantee.
- Primary meaning and action: a generated summary; the primary action is reading the sentence then regenerating after new entries.
- Minimum evidence visible now: summary sentence plus top contributing drivers with directional deltas.
- Supporting and deferred information: supporting — on-device footnote; deferred — nothing (analysis stays on-device).
- Dominant information carrier: summary hero card (Discovery Zone A grammar).
- Grouping map and relationship type: summary hero (common-region focal) + driver tiles (similarity evidence set) + footnote (proximity trust cover) + regenerate (proximity utility).
- Container inventory with justification: summary hero card (semantic boundary for the takeaway) + driver tile pair (interaction boundary, non-tappable evidence); footnote and regenerate unboxed (avoids nesting); single level.
- Open-space role: gap between drivers and footnote encodes evidence → guarantee adjacency without merging.
- Overload / long-content strategy: Medium density — top-2 drivers only; long sentences wrap; thin ranges replace summary with guidance.
- Empty-state value and next action: thin range shows shortfall guidance with a logging path and no summary (never blank, never partial).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 summary sentence → #2 driver tiles → #3 privacy footnote → #4 regenerate control.
- Content Zones Map (A/B/C/D): Discovery archetype — Zone A summary hero; Zone B driver callouts; Zone C privacy discovery note; Zone D close + regenerate utility.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] AI Insight +X  |
| Summary hero: one plain sentence     |
|  [Component:card §4.2] [Regen 44]    |
| Driver tiles: Sleep -0.6 · Walk +0.8 |
|  [Component:tile §10.3 paired]       |
| On-device footnote (one line)        |
| Regenerate ................ (52pt)   |
|  [Component:btnPrimary §3.1]         |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar modal with close (_common-components.md §1); elevated hero card (_common-components.md §4.2); paired driver tiles (_common-components.md §10.3); primary button regenerate (_common-components.md §3.1); skeleton with progress while analyzing (_common-components.md §12.4); toast on first completion (_common-components.md §8.1); progress inline in regenerate (_common-components.md §8.7).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — sentence wraps, tiles grow fluidly; thin range — guidance replaces hero; landscape — single column scroll, regenerate clears the home indicator.
- State matrix (7 states): First Visit — analysis runs on open with progress; Returning — current result re-opens without recompute; Loading — skeleton with cancellable progress; Error — "The analysis could not complete." with Retry; Empty — shortfall guidance with log path (never blank); Success — sentence + drivers live; Disabled — regenerate inert while a run is active (labelled with progress, never shade alone).
- Accessibility notes: _app-wide-patterns.md §1.8 — tiles 44pt+, regenerate 52pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — sentence 4.5:1, deltas paired with words at 3:1+ for large; §1.2 — Dynamic Type to 200% with wrapping sentence; §1.1 — summary read in full by VoiceOver before drivers.
- Entry / Exit: entry — Stats dashboard analysis control; exit — close to Stats, back cancels run silently.
- Touch-target row (touch target): regenerate 52pt (exceeds 44pt; ideal ~9–10mm); driver tiles non-tappable evidence (no target needed); close 44pt; nothing below 24px.
- Thumb-zone placement: summary focal above; regenerate in lower-middle thumb reach; footnote hugs evidence mid-screen.
- Meaning-group cap: sentence + drivers + footnote ≈ 3 chunks (Cowan); regenerate is trailing utility.
- Link treatment discipline: single app-wide interactive treatment on regenerate, close, log path; sentence, drivers, footnote never carry it.
- Cross-references: Source UC UC-035; Source EI EI-004; Owner F F-021; Owner FS FS-052.
- Reactions: completion [Haptic §3.4 Success] + [Toast §2.1]; regenerate progress [Progress Inline §2.7]; failure retry [Recovery §5.2 Retry button]; sheet present [Transition §4.4 Slide].
