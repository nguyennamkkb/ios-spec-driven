# WF-050 — Widget Gallery Help

**Screen**: `WF-050`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-050 | Widget Gallery Help | FS-050 | UC-016 | EI-006 | F-038 | Management | Commodity | g5 |

## §A. Domain + Sources

- **Domain scope**: G5 widget installation guidance. WF-050 previews Home/Lock/StandBy layout families, shows one family's add steps at a time, offers a tap-through test, and notes refresh behavior; reached from WF-040.
- **Source UC**: UC-016 (widgets). **Source EI**: EI-006 (empty states show the next action — no-widget-installed is the normal start with previews leading, never a blank screen). **Owner F**: F-038 (open widget gallery help).
- **Archetype**: Management. **Density**: Light. **Importance**: Commodity — bundled guidance content with platform-fixed installation (justification in §B/§F).
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — calm single-level cards, outcome-first, tap-through parity.
- **Wireframe structural interpretation**: Layout previews lead so users pick a surface first; one family's steps show at a time so instructions never mix; test control verifies the tap-through on-device.
- **EI-006 Scan Trace**: 1. Focal (layout previews) → 2. Supporting (add steps) → 3. Decision (which surface) → 4. Primary action (preview tap / test tap) → 5. Peripheral (refresh note).
- **Wireframe compositional mapping**: Zone B carries previews + steps + test + note; Zone D carries navigation persistence.
- **Screen Value Contract**: primary value — the right widget installed on the right surface; primary action — pick a layout, follow steps; minimum evidence — family previews with tap-through behavior; supporting — steps, test, refresh note; deferred — system gallery itself; memorable carrier — layout preview cards.
- **Entry**: WF-040 Companion group. **Exit**: test opens the check-in view; back to WF-040 (reading leaves no state).

## §B. Divergent Composition Concepts

- **Concept A — Preview-led guidance stack**: family previews hero, one family's steps beneath, test control then refresh note trailing. Single concept only: Commodity screens carry one concept with justification — installation happens in the system gallery (outside the app), content is bundled and read-only, and platform guidance convention (preview → steps → test) leaves no meaningful structural alternative. Axes: composition vertical stack; interaction tap preview/test; hierarchy single focal (previews); disclosure progressive (one family's steps at a time); navigation drill page; mental model outcome-centric (get the widget on the surface).
- **Justification for lack of divergence**: read-only bundled content plus system-owned installation flow — structural alternatives would re-skin platform convention without user value, so the prototype is skipped with reason (see §F).

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinctness N/A (single concept by Commodity rule); neutral; EI fidelity strong (previews first, steps follow); UC fidelity holds (families + steps + tap-through + refresh note). Pass.
- **Candidate selection input**: no prototype built — Commodity skip justification: no input, no state-heavy interaction, no gesture path; tap preview/test is trivially native.

## §D. Functional Prototype Sprint

- **Candidates**: none built (Commodity skip, justified in §C). Specified directly: F-038 previews IMMEDIATE; steps CONTEXTUAL (follow the chosen family); test SECONDARY (verification for installed users); refresh note RARE (stale-only consult).
- **Function Visibility Matrix**: layout previews — IMMEDIATE; add steps — CONTEXTUAL; deep-link test — SECONDARY; refresh note — RARE.
- **State sequence**: P0 entry from WF-040 → P1 previews + Home steps render → P2 family tap swaps steps ([Haptic §3.0 Selection]) → P3 test tap opens check-in view ([Haptic §3.1 Light]) → P4 back returns with family choice kept. Prototype skipped; sequence verified against FS-050 §6 by inspection.
- **Task path**: 1 decision (which surface), 1–2 taps, 0 sheets; recovery is Retry on bundled-read failure. Single-pointer equivalents: preview card taps (no swipe carousel required); explicit test button (no gesture-only path).
- **Function placement + disclosure**: previews persistent; steps contextual per family; test persistent-secondary; note trailing.
- **Risks**: discoverability — trivial; density — Light; power-user cost — none (read rarely); accessibility — previews need text descriptions; platform fit — native guidance; implementation — trivial.

## §E. Prototype Comparison

- **Per-candidate critique**: single concept — strengths: surface-first ordering prevents mixed instructions, test proves installation; weaknesses: none structural.
- **Remove 30% result**: Commodity exemption with reason — previews + one step set + test + note is the minimum guidance that installs a widget; cutting 30% (drop test + note + one family) would strand Lock/StandBy users and remove verification, so removal is declined with this rationale recorded.
- **Power User result**: Commodity exemption with reason — guidance is read once per surface; family choice persists per visit; no repeated action exists to bury, so no power-user regression is possible by construction.
- **Comparison table**: single concept, no alternatives. **Recommendation**: ship Concept A.

## §F. UX Direction Gate

- **Decision**: Approve Concept A preview-led guidance for WF-050 (Commodity path: no prototype, justification accepted).
- **Evidence reviewed**: rationale + Commodity justification (§B) + Low-Fi check (§C) + specified matrix/sequence/path (§D) + Remove 30% / Power User exemptions (§E).
- **Research-law cites**: Jakob's law (preview → steps → test matches platform guidance convention); Hick's law (3 families bound the surface choice); Cowan (previews + steps + test ≈ 3 chunks); Apple HIG 44pt via _app-wide-patterns.md §1.8.
- **Fidelity floor**: UC-016 families + steps + tap-through complete; EI-006 normal-start rule kept; no installation behavior invented (system gallery owns install).

## §G. Approved Wireframe

- Screen value sentence: WF-050 helps the user pick a widget surface, follow its add steps, and verify the tap-through works.
- Primary meaning and action: installation guidance; the primary action is picking a layout family and testing the tap-through.
- Minimum evidence visible now: three family previews with tap-through behavior described.
- Supporting and deferred information: supporting — add steps, refresh note; deferred — system gallery itself.
- Dominant information carrier: preview cards (Management Zone B grammar).
- Grouping map and relationship type: preview set (similarity of surfaces) + step block (proximity to chosen preview) + test control (proximity verification) + note line (trailing context).
- Container inventory with justification: preview cards (semantic boundary per surface); steps unboxed numbered lines (avoids card-in-card); single level.
- Open-space role: gap between previews and steps encodes choose → follow order.
- Overload / long-content strategy: Light density; one family's steps at a time; steps scroll; previews stay pinned in short scroll.
- Empty-state value and next action: no-widget-installed is the normal start — previews lead with Home steps shown (never blank); bundled-read failure shows Retry.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 family previews → #2 add steps → #3 test control → #4 refresh note.
- Content Zones Map (A/B/C/D): Management archetype — Zone A none; Zone B previews + steps + test + note; Zone C none; Zone D navigation persistence.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] Widget Help    |
| [Home] [Lock] [StandBy] (44pt segs)  |
|  [Component:segmented §9.3 family]   |
| Preview cards (52pt, tappable)       |
|  [Component:card §4.3] per family    |
| Add steps (numbered lines)           |
| Test tap-through ......... (52pt)    |
|  [Component:btnPrimary §3.1]         |
| Refresh note (one line)              |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); segmented-style family switcher (_common-components.md §9.3); outlined cards per preview (_common-components.md §4.3); primary button test (_common-components.md §3.1); skeleton while reading bundled content (_common-components.md §12.4); toast on test open (_common-components.md §8.1).
- Layout variants (≥1 for Medium/Dense): Commodity Light — single variant plus Dynamic Type largest (preview lines wrap, switcher stays one line); landscape single column scroll.
- State matrix (7 states): First Visit — all families with Home steps; Returning — last family kept; Loading — skeleton over preview cards; Error — "Widget help could not be loaded." with Retry; Empty — N/A by construction (bundled content always renders; no-widget-installed is start state); Success — previews + steps + test live; Disabled — N/A for permissions here (reading guidance needs none; maps to no-op visit state).
- Accessibility notes: _app-wide-patterns.md §1.8 — segments 44pt, preview cards 52pt, test 52pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — steps 4.5:1, family names paired with text (large text 3:1 minimum); §1.2 — Dynamic Type to 200% with wrapping lines; §1.1 — previews announced as "Home widget, small and medium, opens check-in".
- Entry / Exit: entry — WF-040; exit — check-in view via test, back to WF-040.
- Touch-target row (touch target): segments 44pt; preview cards 52pt full-card targets (exceeds 44pt; ideal ~9–10mm); test 52pt; note non-tappable; nothing below 24px.
- Thumb-zone placement: family switcher in upper reach, test control in lower-middle thumb reach; previews fill the middle.
- Meaning-group cap: previews + steps + test ≈ 3 chunks (Cowan); note is trailing context.
- Link treatment discipline: single app-wide interactive treatment on previews, switcher, test; steps and note never carry it.
- Cross-references: Source UC UC-016; Source EI EI-006; Owner F F-038; Owner FS FS-050.
- Reactions: family swap [Haptic §3.0 Selection]; test open [Haptic §3.1 Light]; read failure retry [Recovery §5.2 Retry button]; step swap [Transition §4.3 Fade].
