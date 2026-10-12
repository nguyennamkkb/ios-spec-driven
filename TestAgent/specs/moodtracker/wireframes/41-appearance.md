# WF-041 — Appearance

**Screen**: `WF-041`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-041 | Appearance | FS-041 | UC-033 | EI-008 | F-059 | Management | Light | g10 |

## §A. Domain + Sources

- **Domain scope**: G10 text-size personalization under settings. WF-041 previews the single fixed light theme and offers a size-step stepper plus reset; reached from WF-040.
- **Source UC**: UC-033 (settings and appearance). **Source EI**: EI-008 (headline-first: live preview first, option rows follow). **Owner F**: F-059 (adjust appearance).
- **Archetype**: Management. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — outcome-first pacing, single-level cards, glanceable verdicts.
- **Wireframe structural interpretation**: Cause and effect share one card stack: sample lines render at the live step directly above the stepper, so each tap shows its consequence without navigation.
- **EI-008 Scan Trace**: 1. Focal (preview sample lines) → 2. Supporting (theme-lock statement) → 3. Decision (step up/down) → 4. Primary action (stepper tap) → 5. Peripheral (readability note).
- **Wireframe compositional mapping**: Zone B carries preview card + stepper + reset; Zone D carries tab/navigation persistence only.
- **Screen Value Contract**: primary value — readable text at the user's size; primary action — step size up/down; minimum evidence — headline/body/caption samples at the live step; supporting — theme-lock statement, readability note; deferred — nothing (applies app-wide immediately); memorable carrier — live preview card.
- **Entry**: WF-040 Personalization group. **Exit**: back to WF-040 with size applied; no onward screen.

## §B. Divergent Composition Concepts

- **Concept A — Preview-over-stepper stack**: preview card on top, decrease/increase stepper plus reset directly beneath. Axes: composition vertical stack; interaction tap stepper; hierarchy single focal (preview); disclosure immediate (all controls visible); navigation drill-in sheet-less page; mental model outcome-centric (see the result first).
- **Concept B — Inline settings rows**: size control as a settings row with a compact stepper accessory, preview collapsed to one sample line. Axes: composition list rows; interaction tap accessory; hierarchy multi-focal (rows compete); disclosure progressive (preview expands on demand); navigation drill page; mental model object-centric (appearance as one preference among many). Prototype when non-trivial: documented as alternative with the reason that stepper adjacency changes cause-effect adjacency, and preview legibility decides the winner.
- **Low-Fi substance note**: both neutral; both keep EI-008 preview-first order; Concept B risks demoting the preview below the fold at large sizes.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (cause-effect adjacency); neutral; EI fidelity strong (preview dominates); UC fidelity holds (F-059 adjustable in ≤2 taps). Pass.
- **Concept B check**: distinct (row-native); neutral; EI fidelity weak (preview competes with rows); UC fidelity holds but slower. Pass with reservation.
- **Candidate selection input**: prototype Concept A; Concept B retained only as fallback if preview card overflows small displays.

## §D. Functional Prototype Sprint

- **Candidates**: P-A preview-over-stepper (full prototype); P-B row-native (recorded alternative, not built).
- **Function Visibility Matrix**: F-059 text-size preview — IMMEDIATE (the screen's question); F-059 stepper — CONTEXTUAL (matters once preview looks wrong); theme-lock statement — CONTEXTUAL (read once); reset — SECONDARY (undoes experimentation); readability note — RARE (reassurance only).
- **State sequence**: P0 entry from WF-040 → P1 preview renders at stored step → P2 stepper tap ([Haptic §3.0 Selection], preview re-renders, [Toast §2.1] naming step) → P3 limit reached disables direction → P4 back to WF-040 with size applied. Each transition names trigger, visibility change (none — all persistent), progress preservation (size applies live), next state.
- **Task path**: 1 decision (bigger/smaller), 1–3 taps (steps), 0 sheets, 0 dead ends; recovery is reset. Single-pointer equivalents: stepper buttons for every adjustment (no slider drag required, no gesture-only path).
- **Function placement + disclosure**: everything IMMEDIATE or CONTEXTUAL on one screen; nothing defers to a sheet.
- **Risks**: discoverability — trivial; density — Light; power-user cost — none (one visit per preference change); accessibility — largest step must not clip (layout variant covers); platform fit — native stepper convention; implementation — trivial.

## §E. Prototype Comparison

- **P-A strengths**: instant cause-effect, preview dominates, reset adjacent. **Weaknesses**: none structural at Light density.
- **P-B strengths**: matches plain settings-row convention. **Weaknesses**: preview demoted; cause-effect split across rows.
- **Remove 30% result**: removed the readability note, the reset control, and the theme-lock explainer link (≈30% of chrome). What improves: preview + stepper own the whole screen. What regresses: users who overshoot have no one-tap undo, and first-time readers never learn why no theme switcher exists. Decision: keep reset, drop the explainer link to one line, keep the note as one line — net ≈ 20% removal.
- **Power User result**: size changes are rare (set once); stepper reaches any step in ≤3 taps from default; no sheet, no mode switch. Verdict: no burial, no regression.
- **Comparison table**: P-A wins preview dominance, cause-effect adjacency, EI fit. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A preview-over-stepper for WF-041.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Gestalt similarity (sample lines share one card, read as one preview); Fitts's law (48pt stepper controls in thumb reach); WCAG via _app-wide-patterns.md §1.3; Cowan (preview + stepper + note ≈ 3 chunks).
- **Fidelity floor**: UC-033 appearance adjustable; EI-008 preview-first kept; no new behavior.

## §G. Approved Wireframe

- Screen value sentence: WF-041 shows text at the live size step and applies stepper changes across the app immediately.
- Primary meaning and action: a live readability preview; the primary action is stepping size up or down.
- Minimum evidence visible now: headline, body, and caption sample lines at the current step plus the step position.
- Supporting and deferred information: supporting — theme-lock statement and readability note; deferred — nothing (no onward content).
- Dominant information carrier: live preview card (Management Zone B grammar).
- Grouping map and relationship type: preview card (common-region, cause) + stepper cluster (proximity to preview, effect) + lock/note lines (proximity, contextual reading).
- Container inventory with justification: preview card (semantic boundary for the live sample) + stepper cluster container (interaction boundary grouping decrease/increase/reset as one control); single level, no nesting.
- Open-space role: gap between preview and stepper encodes cause → effect order.
- Overload / long-content strategy: Light density; largest size step grows the preview card downward with scroll (never sideways past margins).
- Empty-state value and next action: no Empty variant — built-in sample lines always render; unreadable store falls back to the default step with Retry.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 preview sample lines → #2 stepper controls → #3 theme-lock statement → #4 readability note.
- Content Zones Map (A/B/C/D): Management archetype — Zone A none; Zone B preview card + stepper + reset; Zone C none; Zone D navigation persistence.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1]  Appearance    |
| Preview card                         |
|  Headline sample line                |
|  Body sample line                    |
|  Caption sample line                 |
|  [Component:card §4.1]               |
| [-] Step 3 of 5 [+]  (48pt each)    |
| [Component:stepper §9.4]             |
| Reset to default (44pt)              |
| Theme-lock statement (one line)      |
| Readability note (one line)          |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); card standard (_common-components.md §4.1); stepper 48pt controls (_common-components.md §9.4); skeleton over preview while reading (_common-components.md §12.4); toast naming the step (_common-components.md §8.1); inline error under stepper on save failure (_common-components.md §8.3).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — preview card grows fluidly downward, stepper row stays one line; landscape — single column, stepper clears the home indicator.
- State matrix (7 states): First Visit — preview at default step with lock statement visible; Returning — stored step rendered, statement de-emphasized; Loading — skeleton over preview card; Error — "Appearance settings could not be read." with Retry; Empty — N/A by construction (built-in samples always render); Success — preview + stepper live at current step; Disabled — stepper direction disabled at min/max step (visible but inert, paired with position label, never shade alone).
- Accessibility notes: _app-wide-patterns.md §1.8 — stepper controls 48pt, reset 44pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — sample text 4.5:1, headline 3:1 minimum, step position labelled in text; §1.2 — Dynamic Type to 200% covered by fluid card growth; §1.1 — stepper labelled "Text size increase/decrease".
- Entry / Exit: entry — WF-040; exit — back to WF-040; no onward screen.
- Touch-target row (touch target): stepper controls 48pt square (exceeds 44pt; ideal ~9–10mm); reset 44pt; nothing below the 24px floor.
- Thumb-zone placement: stepper sits in the lower-middle thumb reach; preview occupies the upper focal area; reset directly under the stepper.
- Meaning-group cap: preview + stepper + lock/note ≈ 3 chunks (Cowan); no split needed.
- Link treatment discipline: single app-wide interactive treatment on stepper and reset only; sample lines and notes never carry it.
- Cross-references: Source UC UC-033; Source EI EI-008; Owner F F-059; Owner FS FS-041.
- Reactions: step change [Haptic §3.0 Selection]; apply [Toast §2.1]; save failure [Inline Error §2.3]; preview re-render [Transition §4.3 Fade].
