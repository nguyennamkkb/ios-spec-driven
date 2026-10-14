**Design System**: VD-001 (derive) — Archetype Consumption, Density Medium

# WF-009 Correlation Detail

**Screen**: `WF-009`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-009 | FS-012 | UC-008 (mood correlations with sleep, steps, HRV, weather, tags — Premium) | EI-004 | F-016 | Consumption |

**First Glance restate (Concept-A Thumb Instrument):** The instrument stays on Today; this drill-down is a Consumption surface, so its first glance is the plain-language signal claim with its strength qualifier and sample-size counts ("on 23 comparable days" shape) — one decision-grade sentence. The scatter evidence sits beside the claim at equal reach but second glance; provenance and grant paths stay below the evidence, never above the claim.

**Scan Trace mapping:** signal claim + strength → sample-size counts → evidence chart with per-signal legend key → provenance rows with grant states in text → grant path to WF-019 when data is missing → Back to WF-008 with shelf position retained.

**Screen Value Contract restate:** One signal-correlation entity — its chart, plain explanation, strength, and sample size — with honest uncertainty in words: weak correlations read weak, thin samples show an honest empty with a logging shortcut instead of a fabricated chart, and denied signals show a limited mood-only card with a persistent grant path, never a wall.

## §B. Divergent Composition Concepts

**Concept B1 — Claim-chart pair scroll.** Claim header (statement + strength + counts) fixed at top of the scroll; overlay chart directly beneath with legend key riding beside it; provenance block below; grant path as a full-width row when needed. Structural axes: composition single-column claim-over-evidence; disclosure immediate (all visible, scroll for provenance); hierarchy claim > chart > plumbing; mental model lab report. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_14: mood-and-factors overlay as the disciplining model) + (row canvas_23: summary-with-stats band for the counts shape). differs-by: mental model (single-signal report vs month canvas).

**Concept B2 — Evidence-led canvas with anchored claim.** Chart occupies the hero position; the claim renders as a caption band pinned beneath the chart so claim and evidence are never separated by scroll; strength qualifier and counts ride inside the caption; provenance collapses into a disclosure row. Structural axes: composition evidence-first hero; disclosure caption-anchored (claim travels with chart); hierarchy chart = claim > provenance; mental model annotated exhibit. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_01: per-dimension legend keys beside each grid, here the key rides beside the hero chart). differs-by: attention order (evidence leads, words caption) while keeping pairing intact.

## §C. Low-Fi Structural Evidence

**B1 substance check:** Distinct in composition (claim-over-chart column) and hierarchy (words first). Neutrally described: placement and order only. EI-004 fidelity: claim and chart co-visible at the top by construction; the honest-weak wording rule is a copy constraint both concepts share. UC-008 fidelity: per-signal content (sleep/steps/HRV/weather/tags) with provenance and grant path present.

**B2 substance check:** Distinct in attention order (chart hero, claim as pinned caption) and disclosure (provenance collapsed). Neutrally described. EI-004 fidelity holds because the caption is pinned — the claim can never scroll away from its evidence. UC-008 risk: a chart-led glance can invite over-trust in strong-looking scatter, so the strength qualifier must sit inside the caption in words, not in a footnote.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-012 §8):**

| Element | Visibility | Prototype treatment |
|---------|-----------|---------------------|
| Signal claim + strength | IMMEDIATE | Top statement with qualifier and sample counts |
| Evidence chart | CONTEXTUAL | Scatter/overlay directly beside/below the claim with legend key |
| Provenance + grant path | SECONDARY | Below evidence; grant row full-width when signal missing |
| Signal switcher | SECONDARY | Lateral switcher, quiet, never bidding against the current answer |

**State sequence:** P0 resting content (claim + chart + provenance). P1 Loading recompute skeleton on signal switch. P2 Error inline retry on compute failure; thin-sample honest empty with WF-005 shortcut; denied-signal limited mood-only card with persistent grant path; offline identical local content.

**Task path (taps + single-pointer equivalents):** WF-008 shelf card tap → WF-009 renders claim + chart co-visibly → tap chart point (≥44pt touch slop) shows day readout overlay; tap signal switcher (≥44pt) repaints claim + chart; tap grant path (≥44pt) → WF-019 Health flow, returns with data and repaints; Back pops to WF-008 with position intact. All interactions are taps; point inspection uses enlarged touch slop instead of a pinch or drag, so the single-pointer equivalent is the tap itself.

**Risks:** Thin samples must never render a fake weak chart. Denied signals must name the missing signal in text with a working grant path. Back must restore shelf scroll and expansion exactly.

## §E. Prototype Comparison + State Matrix

**Per-candidate critique:** B1 matches the FS-012 chosen anchor (signal claim + chart pair) most directly and is the simplest build; its weakness is a taller top block on narrow phones. B2 gives the chart room to breathe and keeps pairing via the pinned caption, but the collapsed provenance row risks hiding the grant path from denied-signal readers.

**Remove 30% result:** Dropping the signal switcher and collapsing provenance leaves claim + chart + grant row; single-signal review survives fully, lateral comparison waits — acceptable slice for prototype, since the switcher is SECONDARY.

**Power User result:** A reader comparing sleep vs steps wants fast lateral movement with repaint under 400 ms; B1 with an inline switcher row serves this without leaving the claim context, while B2's hero chart repaints more dramatically but equally fast.

**Comparison + recommendation:** B1 recommended — words-first keeps weak correlations honest by default, and the layout maps 1:1 onto the FS-012 section order (claim → chart → provenance). B2 archived as the visual alternative if chart-legibility testing favors a larger hero plot.

**7-state table:**

| State | WF-009 treatment |
|-------|------------------|
| First Visit | Claim + chart + provenance fully laid out; switcher visible but quiet |
| Returning | Restores switched signal and scroll; cached claim renders instantly |
| Loading | Recompute skeleton over chart region on signal switch |
| Empty | Honest thin-sample variant ("not enough overlapping days") + logging shortcut to WF-005, no chart |
| Error | Inline retry on compute failure; shelf card keeps last good claim |
| Success | Claim, strength, sample size, and chart co-visible (resting state) |
| Disabled | Denied-signal limited mood-only card naming the missing signal + persistent grant path to WF-019 |

**touch target row:** switcher ≥ 44pt; chart point inspection ≥ 44pt slop; grant path ≥ 44pt; Back ≥ 44pt; legend non-interactive; all tappables on the 44–48 ladder with ≥ 8pt spacing. Number trace: 24px WCAG 2.5.8 floor, 44pt Apple HIG build target, 48dp Material headroom, spacing ≥ 8pt per _app-wide-patterns.md §1.8.

**Layout variant (≥1 for Medium):** V1 default 390pt single column. V2 AX5 reflow: strength qualifier and counts wrap under the claim, axes labels reflow without clipping, provenance rows stack. V3 landscape/iPad: claim column left, chart right, provenance full-width below — pairing preserved across the axis change.

## §F. UX Direction Gate

**Approve: Concept B1 (claim-chart pair scroll).** Key choices with research law cites: (1) Claim before chart, co-visible — Gestalt proximity (paired claim + scatter read as one evidenced statement) and the FS-012 counter-hypothesis (bare coefficients invite over-trust; visible scatter disciplines them). (2) Strength qualifier in words beside the claim — WCAG/Cowan plain-language honesty: weak must read weak without decoding a number, and ≤4 meaning groups bound the drill-down. (3) Provenance below evidence with text-labeled grant states — Apple HIG + WCAG (never icon-only status; 44pt grant row). (4) Point inspection via 44pt touch slop instead of pinch — Fitts's Law + WCAG pointer-accessibility (tap equivalent beside any precise gesture).

**Archive (one line each, full content lives in §G):** §B archive: two divergent compositions logged (claim-first report vs evidence-led exhibit) with precedent rows and differs-by axes. §C archive: per-concept substance checks passed on distinctness, neutrality, and EI-004/UC-008 fidelity. §D archive: prototype sprint ran the FS-012 visibility matrix with tap-only paths to WF-008, WF-005, and WF-019. §E archive: comparison recommends B1; 7-state table, touch-target row, and three layout variants recorded.

## §G. Approved Wireframe

Screen value sentence: One signal's effect on mood, stated plainly with its strength and sample size, proved by the chart beside it — including honest weakness.
Primary meaning and action: Read how far this signal moves mood; tap chart points to inspect days, switch signals to compare, follow the grant path when data is missing.
Minimum evidence visible now: Correlation statement, strength qualifier in words, sample-size counts, overlay chart with legend key, provenance rows with grant states.
Supporting and deferred information: Cross-signal comparison defers behind the switcher; Health grant flow defers to WF-019; nothing structural hides — thin or denied data shows honest variants, not walls.
Dominant information carrier: Plain-language claim text; chart as the co-visible justifying carrier.
Grouping map and relationship type: Claim header (statement + strength + counts, proximity group) → chart with riding legend key (similarity group) → provenance block (enclosed utility group); grant row attaches to the provenance it repairs (containment).
Container inventory with justification: Claim header card [Component: Standard Card §4.1] because statement plus counts must read as one answer; chart panel [Component: LineChart §15] with legend [Component: Tag §10.3] keys; provenance rows [Component: List Row §7.1]; grant path [Component: Secondary Button §3.2]; honest empty panel [Component: Banner §8.5]; retry [Component: Inline Error §8.3]; recompute skeleton [Component: Skeleton §12.4].
Open-space role: Space between claim and chart is narrow (pairing must survive scroll) while space above provenance is wide (plumbing must not visually join the analytical pair).
Overload / long-content strategy: Single scroll; chart fixed to a bounded panel that keeps 16pt margins; day readout as overlay, never a pushed screen; provenance grows vertically without fixed heights.
Empty-state value and next action: Thin-sample honest empty with a logging shortcut to WF-005; denied-signal limited card with grant path to WF-019; compute failure keeps last good claim with inline retry.
Visual Hierarchy #1 → #4 (eye-priority order): #1 signal claim + strength; #2 sample counts + chart; #3 legend key + provenance states; #4 switcher and grant path.
Content Zones Map (A/B/C/D): Consumption archetype — A claim header (hero), B chart + legend (engagement), C switcher (discovery), D provenance + grant utilities.
ASCII layout with component references:
```
+--------------------------------------+
| Nav: Back + signal name    [§1]      |
+--------------------------------------+
| CLAIM CARD ${surface.card} [§4.1]    |
| ${type.headline} plain statement     |
| strength qualifier + sample counts   |
| ${text.secondary} "on N comp. days"  |
+--------------------------------------+
| CHART PANEL ${surface.section} [§15] |
| overlay mood-vs-signal + legend keys |
| [point inspect ≥44pt slop]           |
+--------------------------------------+
| SWITCHER ROW (quiet) [§9.3/§10.3]    |
| sleep | steps | HRV | weather | tags |
+--------------------------------------+
| PROVENANCE ROWS [§7.1]               |
| Health signal + grant state (text)   |
| [Grant path §3.2 ≥44pt] → WF-019     |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Nav Bar §1]; [Component: Standard Card §4.1]; [Component: LineChart §15]; [Component: Tag §10.3]; [Component: List Row §7.1]; [Component: Secondary Button §3.2]; [Component: Radio §9.3]; [Component: Banner §8.5]; [Component: Inline Error §8.3]; [Component: Skeleton §12.4].
Layout variants (≥1 for Medium/Dense): V1 390pt single column; V2 AX5 reflow with wrapped qualifier and stacked provenance; V3 landscape/iPad claim-left/chart-right with full-width provenance.
Meaning groups: 4 (claim, chart, switcher, provenance) within the ≤4 cap.
Thumb-zone note: switcher and Back sit in comfortable reach; chart inspection uses slop so no precise aiming is needed; grant path is full-width lower-third with a scroll fallback for small phones.
Link-color note: the single app-wide action color marks only interactive elements (switcher selection, grant path, shortcuts, retry) — never the claim, strength words, or chart fills (mood fills come from ${mood.scale} semantics with text labels, never color-alone meaning).
A11y notes (_app-wide-patterns.md §1.8 touch targets ≥ 44pt with 44pt chart slop; §1.3 contrast 4.5:1 body text, 3:1 large text and UI components; §1.2 Dynamic Type to 200% with reflowing axes and untruncated qualifier; §1.1 VoiceOver: claim read as one announcement, chart summarized with data table equivalent, grant states in text; Reduce Motion repaints the chart instantly with no transition per _app-wide-patterns.md §1.4).
Entry/exit matching FS §2: entry from WF-008 shelf card tap with signal param; exit Back → WF-008 with shelf position and expansion retained, Health branch → WF-019 returning with repaint; drill-down destination, pushed and popped, never a root.
Source UC/EI/F cites: Source UC-008 (sleep, steps, HRV, weather, tags — Premium); Source EI-004 (evidence beside every pattern); Owner F-016 covering switch, inspect, grant, and return per FS-012 §5.
touch target row: switcher ≥ 44pt; point inspect ≥ 44pt slop; grant path ≥ 44pt; Back ≥ 44pt; all on the 44–48 ladder, spacing ≥ 8pt; 24px floor under the 44pt build target with 48dp headroom.
