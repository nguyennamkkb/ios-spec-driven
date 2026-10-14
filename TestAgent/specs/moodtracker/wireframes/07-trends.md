**Design System**: VD-001 (derive) — Archetype: Consumption, Density: Medium.

# WF-007 — Trends

**Screen**: `WF-007`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-007 | FS-010 | UC-006 | EI-004 | F-012 | Consumption |

First Glance restate: the trajectory curve answers the heading question — where recent weeks are moving — with the average line plus volatility band first and numbers as caption beneath. The range switch lives beside the curves it re-cuts so re-framing never becomes its own errand; the streak summary returns motivational value without splitting the opening glance; share stays rare and never taxes the read.

Scan Trace mapping: trajectory charts (fixation) → range switch (re-frame) → weekday bars (shape detail) → streak plus distribution summary (caption) → share streak (celebration, rare).

Screen Value Contract restate: thirty entries render average plus band for the default week range; month re-cuts without losing scrub position; fewer than three entries show coaching plus a shortcut to WF-005 instead of bare axes.

## §B. Divergent Composition Concepts

- Concept R1 — Curve-first with beside-switch: average line plus volatility band dominant, week/month segmented switch riding beside the charts, per-weekday average bars beneath the curve as the weekday read, streak caption below. Structural axes: composition analytical canvas (curve above, bars beneath, caption last); disclosure immediate trajectory with contextual re-frame; navigation pushed-from-review with Back preserving range. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_18 — Week/Month toggle placement beside the read; row canvas_14 — average-by-day-of-week bars showing the shape behind the mean). differs-by: value pacing (curve-first vs stat-tiles-first).
- Concept R2 — Caption-composed trajectory: identical curve grammar but the streak plus per-anchor counts composed as a motivational caption card directly beneath the curves with the share affordance inside it, goal-ring accent marking the commitment object. Structural axes: composition curve-over-caption (evidence above, reward below); disclosure same tiers with stronger caption grouping; navigation identical push-plus-tab shape. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_17 — counts strip as the summary carrier above the read; row canvas_14 — goal ring as the commitment object). differs-by: attention order (curve-then-caption vs numbers-first) and grouping (reward-caption card vs bare summary rows).

## §C. Low-Fi Structural Evidence

Substance check: R1 vs R2 differ on grouping (bars-plus-rows vs caption card with ring) and attention order (shape-detail second vs reward-caption second), not reskin — both keep FS-010 §8 tiers (charts IMMEDIATE, switch CONTEXTUAL, streak SECONDARY, share RARE) and both reject stat-tiles-first neutrally (no big-number tiles lead in either; the curve leads in both). EI-UC fidelity: EI-004 holds in each (accumulation plus its supporting counts co-visible); UC-006 holds (average, volatility, streak, week/month ranges in each); single-direction five-level scale holds in both. No hero slot — the curve is the carrier, so no asset row is minted or cited here.

## §D. Functional Prototype Sprint

Function Visibility Matrix (from FS-010 §8):

| Element | Visibility | Prototype expression |
|---------|------------|----------------------|
| Trajectory charts | IMMEDIATE | average line plus volatility band on `${surface.page}`, scrub handle ≥44pt |
| Range switch | CONTEXTUAL | segmented week/month beside the curves, segments ≥44pt with selected announced |
| Streak summary | SECONDARY | `${surface.card}` caption beneath the curves, read-only rows |
| Share streak | RARE | single share affordance ≥44pt, enabled at streak ≥2 |

State sequence: P0 arrival with range preset from WF-006 or metric focus from WF-008 → cached render, recompute skeleton only on switch (skeleton after 200ms, identical layout); P1 switch range → charts repaint with scrub position kept; P2 scrub drag → readout follows finger (tap-to-position on the chart is the single-pointer equivalent of the drag); P3 share → system sheet, unavailable shows inline note with streak unaffected; P4 fewer than 3 entries → coaching plus shortcut to WF-005, never bare axes.

Task path: tap range segment (tap; segmented control announces selected) → drag scrub handle or tap-to-position (tap is the single-pointer equivalent) → tap share affordance (tap) → system sheet. No pinch-zoom owns any path; if zoom exists it duplicates the range switch. Recovery path: compute-failed inline Retry keeping the last good render meanwhile; share-unavailable inline note; empty-coaching shortcut recovers by logging.

Risks: naked-average misread hiding crash weeks (mitigated — volatility band plus weekday bars carry the shape the mean erases); scrub-handle miss on small phones (mitigated — handle ≥44pt with readout never under the Dynamic Island, 16pt chart margins); share tapped with no targets (mitigated — inline note, streak untouched).

§D navigation targets: WF-008 (Insights via metric tap), WF-005 (Today via tab and empty shortcut), WF-006 (History via tab). No other WF id is named as a target.

## §E. Prototype Comparison + State Matrix

Per-candidate critique: R1 shows the week's shape best — bars expose what the average hides — and keeps the reward caption quiet, but asks more vertical scan on short phones. R2 returns motivation fastest with the ring-plus-counts caption and houses share where celebration lives, at the cost of a card that can rival the curve for attention if over-weighted.

Remove 30% result: removing the weekday bars would leave crash weeks invisible inside calm means — the bars stay as the load-bearing 30%; the removable weight is instead extra summary adjectives, trimmed to counts plus ring.

Power User result: power users re-frame ranges and scrub trajectories — R1's beside-switch plus persistent scrub wins with the fewest taps per re-frame, so R1 leads the power-user read while R2's caption card is adopted as the summary grammar.

Comparison + recommendation: R1 recommended — curve first with bars beneath and caption last keeps evidence ahead of reward; R2's ring-plus-counts caption is composed into the summary; stat-tiles-first stays rejected per FS-010 §8.

7-state table:

| State | Expression on WF-007 |
|-------|----------------------|
| First Visit | cached charts or coaching on arrival with preset range |
| Returning | charts plus summary with kept range and scrub (resting state) |
| Loading | range-recompute skeleton after 200ms; initial render from cache |
| Empty | fewer than 3 entries: coaching plus shortcut to WF-005, never bare axes |
| Success | repainted trajectory with readout plus streak caption |
| Error | compute-failed → inline Retry; last good render kept meanwhile |
| Disabled | N/A — analysis requests nothing; no permission surface exists here |

touch target row: range segments ≥44pt; scrub handle ≥44pt; share affordance ≥44pt; summary rows read-only. Touch-target ladder per _app-wide-patterns.md §1.8 and the WCAG floor it encodes (absolute 24px floor, 44pt build target): every tappable ≥44pt with 8pt separation.

Layout variants (≥1 for Medium/Dense): Variant A — compact phone (390pt): curve, beside-switch wrapping to two segments without squeezing labels, bars beneath, caption card last. Variant B — large phone / landscape: switch rides beside the chart header on one line, identical group order, summary stacks below charts.

## §F. UX Direction Gate

Decision: Approve Concept R1 (curve-first with beside-switch, R2 caption composed into summary) — cite Gestalt common-region (curve plus band plus bars group as one trajectory object so the shape reads before any number), Hick (one range decision beside the curves it re-cuts keeps re-framing time at floor), WCAG (volatility and weekday shape never carried by hue alone — band plus bars plus labels triple-encode the trajectory), and Apple HIG (segmented control used for view mode with selected state announced; share presented in a sheet, never a blocking alert). Stat-tiles-first stays rejected per FS-010 §8: bare averages hide crash weeks inside calm means.

Archive §B: two concepts — curve-with-bars vs caption-composed trajectory, tiles-first rejected.
Archive §C: tiers and EI-004 fidelity verified in both; the curve is the carrier.
Archive §D: re-frame plus scrub plus share path with pointer equivalents prototyped.
Archive §E: R1 approved with R2 caption composed in; weekday bars kept as load-bearing.

## §G. Approved Wireframe

Screen value sentence: See where recent weeks are moving — curve first, numbers as its caption, streak as its reward.
Primary meaning and action: Meaning — your trajectory with its volatility and streak; action — re-frame range, scrub, optionally share.
Minimum evidence visible now: Average line plus volatility band, range switch, weekday bars, streak plus distribution summary, share affordance.
Supporting and deferred information: Weekday bars support the shape behind the mean; streak caption supports motivation; correlation depth deferred to WF-008, day audit to WF-006.
Dominant information carrier: The trajectory curve with its band (analytical evidence, not tiles).
Grouping map and relationship type: Three groups — trajectory (curve plus switch plus bars), caption (streak plus counts), celebration (share); relationship — evidence-then-reward (read first, celebrate rarely).
Container inventory with justification: Bare `${surface.page}` with a `${surface.card}` caption keeps the curve unboxed and the reward contained; or [Component: Standard Card §4.1] for the caption.
Open-space role: Open space between bars and caption separates analysis from reward so celebration never taxes the read.
Overload / long-content strategy: Summary stacks below charts with identical portrait/landscape order; recompute skeleton reserves the chart layout; scrub readout stays clear of the Dynamic Island.
Empty-state value and next action: Coaching plus shortcut to WF-005 for fewer than 3 entries — next action is logging, never staring at bare axes.
Visual Hierarchy #1 → #4 (eye-priority order): #1 trajectory charts → #2 range switch → #3 weekday bars → #4 streak caption plus share.
Content Zones Map (A/B/C/D): Zone A trajectory charts; Zone B range switch; Zone C streak-caption discovery; Zone D share plus tab bar (Consumption/Medium).
ASCII layout with component references:
```
+----------------------------------+
|  Trends header                   |
|  [week|month switch ≥44pt]       |
|  [curve + band ${mood.scale} ]   |
|  [scrub handle ≥44pt]            |
|  [weekday bars]                  |
|  [caption card §4.1: streak]     |
|  [share ≥44pt]                   |
|  [ tab bar §2: Today/Hist/Ins ]  |
+----------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Standard Card §4.1], [Component: Tab Bar §2], [Component: Skeleton §12.4].
Layout variants (≥1 for Medium/Dense): Variant A compact phone as drawn; Variant B large/landscape with switch beside the header and identical group order.
Meaning-group cap note: 3 groups (≤4 cap satisfied).
Thumb-zone note: switch and scrub sit mid-screen within comfortable reach; share rests lower-middle in thumb reach with the tab bar path as fallback.
Link-color note: single app-wide action color `${action.primary}` used only for the share affordance and the empty-shortcut CTA; trajectory uses `${mood.scale}` with band, bars, and labels, never the action hue.
A11y notes: every tappable meets the 44pt touch target floor with 8pt separation (_app-wide-patterns.md §1.8); charts expose VoiceOver summaries naming trend direction plus average plus streak, and the scrub handle is adjustable with tap-to-position (_app-wide-patterns.md §1.1); text holds 4.5:1 with large header at 3:1 and chart UI at 3:1 (_app-wide-patterns.md §1.3); Dynamic Type scales to 200% with the caption wrapping and rows growing (_app-wide-patterns.md §1.2); focus moves through switch, chart, caption, share in visual order (_app-wide-patterns.md §1.9); Reduce Motion swaps recompute transitions for cross-fade (_app-wide-patterns.md §1.4).
Entry/exit: entry — WF-006 Trends affordance with range preset, WF-008 drill-down with metric focus; exit — metric tap to WF-008 scoped (Premium) or locked teaser, tabs to WF-005 / WF-006 / WF-008; back — pushed arrival pops to origin with range intact, tab-root arrival backgrounds.
Source cites: Source UC-006, Source EI-004, Owner F-012 (range switch, scrub, share advance the companion trend functions alongside).
Touch-target row: touch target ladder — range segments ≥44pt, scrub handle ≥44pt, share ≥44pt, summary read-only; nothing below 44pt.
