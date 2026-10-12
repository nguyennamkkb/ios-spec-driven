# WF-043 — Backup Status

**Screen**: `WF-043`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-043 | Backup Status | FS-043 | UC-026 | EI-006 | F-046 | Management | Light | g8 |

## §A. Domain + Sources

- **Domain scope**: G8 local-only backup status. WF-043 answers whether entries are safe on this device, offers manual export, reports watch-transfer time, and states the deferred cloud expectation; reached from WF-040.
- **Source UC**: UC-026 (local backup status). **Source EI**: EI-006 (empty states show the next action — fresh installs get an export path, never a blank card). **Owner F**: F-046 (review local backup status).
- **Archetype**: Management. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — verdict-first single-level cards, calm tone, outcome-first pacing.
- **Wireframe structural interpretation**: A status card leads with entry count and last-export time; the export row sits directly beneath so the remedy is one tap from the verdict; watch-sync and deferred notice trail as background truth.
- **EI-006 Scan Trace**: 1. Focal (safety verdict) → 2. Supporting (counts + timestamps) → 3. Decision (export now or not) → 4. Primary action (export row tap) → 5. Peripheral (deferred-sync notice).
- **Wireframe compositional mapping**: Zone B carries status card + export row + watch row + notice; Zone D carries navigation persistence.
- **Screen Value Contract**: primary value — certainty entries are safe locally; primary action — open export or refresh; minimum evidence — entry count plus last-export timestamp; supporting — watch-sync time, deferred notice; deferred — export file generation itself; memorable carrier — status card with verdict line.
- **Entry**: WF-040 Privacy and data group (row caption previews last export date). **Exit**: export center for file generation; back to WF-040.

## §B. Divergent Composition Concepts

- **Concept A — Verdict-led stack**: status card hero, export row directly under, watch-sync row and deferred notice trailing. Axes: composition vertical stack; interaction tap rows; hierarchy single focal (verdict); disclosure immediate for remedy, secondary for sync detail; navigation drill page; mental model outcome-centric (are my entries safe).
- **Concept B — Sync-console layout**: watch-transfer timeline and refresh controls share the hero with status, export demoted to a trailing row. Axes: composition console grid; interaction tap + manual refresh; hierarchy dual focal (status + sync); disclosure immediate for plumbing; navigation drill page; mental model object-centric (backup as mechanism). Prototype when non-trivial: recorded with the reason that plumbing-first ordering contradicts the local-only MVP (no sync mechanism exists to console-ify).
- **Low-Fi substance note**: both neutral; Concept B promises sync behavior the MVP lacks, contradicting UC-026 local-only scope.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (verdict-led); neutral; EI fidelity strong (next action adjacent); UC fidelity holds (local-only, no sync UI). Pass.
- **Concept B check**: distinct (console); neutral; EI fidelity weak (remedy demoted); UC fidelity fails (implies sync console). Fail — recorded, not revised (evidence against kept).
- **Candidate selection input**: prototype Concept A only; Concept B's failure is the documented rationale.

## §D. Functional Prototype Sprint

- **Candidates**: P-A verdict-led stack (full prototype); P-B console (rejected at §C, not built).
- **Function Visibility Matrix**: F-046 status card — IMMEDIATE (the screen's question); export row — CONTEXTUAL (the answer when status looks stale); watch-sync row — SECONDARY (watch owners only); refresh affordance — SECONDARY (values change rarely); deferred notice — RARE (read once).
- **State sequence**: P0 entry from WF-040 → P1 skeleton then counts render → P2 refresh tap ([Haptic §3.1 Light], [Toast §2.1] only when values changed) → P3 export row tap → export center → P4 return with updated timestamp. Each transition names trigger, visibility change, progress preservation (prior values kept on failure), next state.
- **Task path**: 1 decision (export or not), 1–2 taps, 0 sheets; recovery is Retry inline. Single-pointer equivalents: full-row taps for export and retry (no swipe, no long-press dependency).
- **Function placement + disclosure**: status persistent; export contextual-adjacent; sync secondary; notice trailing static text.
- **Risks**: discoverability — trivial; density — Light; power-user cost — none (visited rarely); accessibility — timestamps need text labels; platform fit — native drill rows; implementation — trivial.

## §E. Prototype Comparison

- **P-A strengths**: verdict-first, remedy adjacent, honest local-only framing. **Weaknesses**: none structural.
- **P-B weaknesses (recorded)**: sync-console framing misleads on a local-only MVP; remedy demoted.
- **Remove 30% result**: removed the watch-sync row, the refresh affordance, and the deferred notice (≈30% of rows). What improves: status → export reads in two beats. What regresses: watch owners lose transfer truth and first-time users may expect cloud backup. Decision: keep the watch row collapsed to one line, keep the notice to one line, drop the standalone refresh control (pull-adjacent re-read on return covers it) — net ≈ 25%.
- **Power User result**: backup checks are infrequent; export stays one tap from status; no sheet or mode buries it. Verdict: no regression.
- **Comparison table**: P-A sole viable candidate; P-B fails UC fidelity. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A verdict-led stack for WF-043.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Cowan (≈3 resting chunks: status, export, sync line); Doherty (skeleton reserves sub-400ms perceived response); Gestalt proximity (export row adjacent to verdict reads as remedy); WCAG via _app-wide-patterns.md §1.3.
- **Fidelity floor**: UC-026 local-only scope honored; EI-006 next-action rule kept; no cloud behavior drawn.

## §G. Approved Wireframe

- Screen value sentence: WF-043 tells the user entries are safe on this device and puts manual export one tap away.
- Primary meaning and action: a local-safety verdict; the primary action is opening export or refreshing status.
- Minimum evidence visible now: entry count plus last-export timestamp with safety verdict line.
- Supporting and deferred information: supporting — watch-sync time, deferred-sync notice; deferred — export file generation.
- Dominant information carrier: status card with verdict (Management Zone B grammar).
- Grouping map and relationship type: status card (common-region verdict) + export row (proximity remedy) + watch-sync row (similarity of background truth) + notice line (proximity trailing context).
- Container inventory with justification: status card (semantic boundary for the verdict) + export row (interaction boundary for the remedy); watch row and notice are unboxed lines (no container — avoids card-in-card); single level throughout.
- Open-space role: gap between remedy block and background-truth lines encodes action vs context separation.
- Overload / long-content strategy: Light density; long timestamps wrap to two lines; nothing paginates.
- Empty-state value and next action: fresh install shows the never-exported line with the export row emphasized as the next action (EI-006).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 safety verdict → #2 counts + timestamps → #3 export row → #4 watch-sync + deferred notice.
- Content Zones Map (A/B/C/D): Management archetype — Zone A none; Zone B status + export + sync + notice; Zone C none; Zone D navigation persistence.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] Backup Status  |
| Status card: Safe locally            |
|  128 entries · exported Tue 09:41    |
|  [Component:card §4.1] [refresh 44]  |
| Export options .............. >      |
|  [Component:listRow §7.1] (52pt)     |
| Watch transfer: today 08:15 · 0 due  |
| Deferred-sync notice (one line)      |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); card standard (_common-components.md §4.1); listRow 52pt export target (_common-components.md §7.1); icon button 44pt refresh (_common-components.md §3.4); skeleton while reading (_common-components.md §12.4); toast on changed values (_common-components.md §8.1); banner only for read failure (_common-components.md §8.5).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — timestamps wrap, card grows fluidly; landscape — single column, notice clears the home indicator.
- State matrix (7 states): First Visit — verdict with export emphasized; Returning — timestamps refreshed, prior values kept; Loading — skeleton over status card; Error — read-failure line with inline Retry; Empty — never-exported line with export row emphasized (EI-006 next action); Success — counts + timestamps live; Disabled — export row inert only while destination loads (brief, labelled), never a permission state here.
- Accessibility notes: _app-wide-patterns.md §1.8 — export row 52pt, refresh 44pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — body 4.5:1, headline 3:1, safety never carried by shade alone; §1.2 — Dynamic Type to 200% with wrapping timestamps; §1.1 — status announced as "Backup status: safe locally, 128 entries".
- Entry / Exit: entry — WF-040; exit — export center, back to WF-040.
- Touch-target row (touch target): export row 52pt full-row target (exceeds 44pt; ideal ~9–10mm); refresh 44pt; notice non-tappable; nothing below 24px.
- Thumb-zone placement: export row sits in the lower-middle thumb reach directly under the card; notice trails near the bottom edge.
- Meaning-group cap: status + remedy + background truth ≈ 3 chunks (Cowan); notice is trailing context, not a fourth task.
- Link treatment discipline: single app-wide interactive treatment on export row and refresh only; counts and notice never carry it.
- Cross-references: Source UC UC-026; Source EI EI-006; Owner F F-046; Owner FS FS-043.
- Reactions: refresh [Haptic §3.1 Light]; changed values [Toast §2.1]; read failure inline retry [Recovery §5.2 Retry button]; card swap [Transition §4.3 Fade].
