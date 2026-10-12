# WF-047 — Watch Onboarding

**Screen**: `WF-047`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-047 | Watch Onboarding | FS-047 | UC-019 UC-020 | EI-006 | F-033 | Action | Light | g6 |

## §A. Domain + Sources

- **Domain scope**: G6 watch pairing and complication guide on the phone. WF-047 verifies reachability, then unlocks ordered complication placements with inline troubleshooting; reached from WF-040.
- **Source UC**: UC-019 (watch quick log) + UC-020 (watch complications). **Source EI**: EI-006 (empty states show the next action — unreachable state shows verification, never a blank guide). **Owner F**: F-033 (pair watch and guide complications).
- **Archetype**: Action. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — calm single-level cards, outcome-first, one-tap entry wherever logging lives.
- **Wireframe structural interpretation**: Reachability verdict gates everything: status card first, single verification command beneath, numbered steps unlocking only after reach, troubleshooting trailing for failures.
- **EI-006 Scan Trace**: 1. Focal (pairing verdict) → 2. Supporting (verification command) → 3. Decision (verify now) → 4. Primary action (placement confirmations) → 5. Peripheral (troubleshooting).
- **Wireframe compositional mapping**: Action archetype — Zone A pairing context; Zone B status + command + steps; Zone D back navigation.
- **Screen Value Contract**: primary value — a verified watch with working complications; primary action — verify pairing, confirm placements; minimum evidence — reachability verdict plus step order; supporting — troubleshooting; deferred — watch-face editing itself; memorable carrier — status card with verdict.
- **Entry**: WF-040 Companion group; watch-side first pairing routes here. **Exit**: stays here on success (guide unlocked); troubleshooting inline; back to WF-040.

## §B. Divergent Composition Concepts

- **Concept A — Gate-then-guide stack**: status card hero, verification command under it, numbered steps progressive, troubleshooting trailing. Axes: composition gated vertical stack; interaction verify-then-confirm; hierarchy single focal (verdict); disclosure progressive (steps unlock on reach); navigation drill page; mental model outcome-centric (is the watch ready).
- **Concept B — Gallery-first guide**: complication placements lead as a visual gallery, pairing status as a trailing check. Axes: composition gallery-first stack; interaction browse-then-verify; hierarchy single focal (placements); disclosure immediate; navigation drill page; mental model object-centric (complications as objects). Prototype when non-trivial: recorded with the reason that gallery-first invites placements that silently fail on an unreachable watch.
- **Low-Fi substance note**: both neutral; Concept B contradicts the reachability-gates-all logic of UC-019/UC-020.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (gated); neutral; EI fidelity strong (unreachable shows verification action); UC fidelity holds (pair → guide order). Pass.
- **Concept B check**: distinct (gallery-first); neutral; EI fidelity weak; UC fidelity misordered. Fail — recorded as rejected evidence.
- **Candidate selection input**: prototype Concept A; steps stay collapsed until reachability returns.

## §D. Functional Prototype Sprint

- **Candidates**: P-A gate-then-guide (full prototype); P-B gallery-first (rejected at §C, not built).
- **Function Visibility Matrix**: F-033 pairing status — IMMEDIATE (gates all); verification command — CONTEXTUAL (the answer when unreachable); guide steps — PROGRESSIVE (unlock in order after reach); troubleshooting — SECONDARY (failures only); placement checkmarks — RARE (glanced once per step).
- **State sequence**: P0 entry from WF-040 → P1 skeleton then verdict renders → P2 verify tap (inline progress, [Haptic §3.4 Success] + [Toast §2.1] on reach) → P3 steps unlock in order (checkmark + next-step emphasis, [Haptic §3.1 Light]) → P4 unreachable path shows troubleshooting, guide collapsed. Each transition names trigger, visibility change, progress preservation (re-readable on every visit), next state.
- **Task path**: 2 decisions (verify, per-step confirm), 2–4 taps, 0 sheets; recovery is Retry or inline fixes. Single-pointer equivalents: verification button tap and step-confirm taps (no watch-gesture dependency on the phone screen).
- **Function placement + disclosure**: status persistent; command contextual; steps progressive; troubleshooting secondary.
- **Risks**: discoverability — trivial; density — Light; power-user cost — none (one-time setup); accessibility — step order needs numbered text; platform fit — system pairing convention; implementation — reachability-dependent (skeleton + retry cover).

## §E. Prototype Comparison

- **P-A strengths**: gate-first prevents silent failures, steps ordered, troubleshooting hidden until needed. **Weaknesses**: successful users scroll past status (one beat, acceptable).
- **P-B weaknesses (recorded)**: placements without reachability fail silently; gallery taxes setup with infra detail.
- **Remove 30% result**: removed placement checkmarks, the troubleshooting block, and the model-surface line (≈30%). What improves: verify → steps in two beats. What regresses: step progress illegible and unreachable users get no fixes. Decision: keep checkmarks, compress troubleshooting to one expanding row, drop the model-surface line — net ≈ 20%.
- **Power User result**: pairing setup is one-time; verification one tap; steps confirm in place. Verdict: no regression.
- **Comparison table**: P-A sole viable candidate. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A gate-then-guide for WF-047.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Hick's law (ordered steps beat gallery choice for setup); Cowan (status + command + current step ≈ 3 resting chunks); Fitts's law (52pt command in thumb reach); Apple HIG 44pt via _app-wide-patterns.md §1.8.
- **Fidelity floor**: UC-019/UC-020 pair → guide order kept; EI-006 unreachable-action rule kept; no watch behavior invented.

## §G. Approved Wireframe

- Screen value sentence: WF-047 verifies the watch link and walks the user through complication placements in order.
- Primary meaning and action: a pairing gate with a guide; the primary action is verifying reachability then confirming placements.
- Minimum evidence visible now: reachability verdict plus verification command and step order.
- Supporting and deferred information: supporting — troubleshooting fixes; deferred — watch-face editing itself.
- Dominant information carrier: status card plus numbered steps (Action Zone B grammar with Zone A context).
- Grouping map and relationship type: status card (common-region gate) + command (proximity remedy) + step list (similarity of ordered tasks) + troubleshooting row (progressive region).
- Container inventory with justification: status card (semantic boundary for the verdict) + step list container (interaction boundary for ordered confirmations); command unboxed full-width (no container — avoids nesting); single level.
- Open-space role: gap between command and steps encodes gate → guide order.
- Overload / long-content strategy: Light density; steps scroll vertically; guide stays collapsed while unreachable.
- Empty-state value and next action: no Empty variant — verdict always renders; unreachable state emphasizes verification with troubleshooting as the next action.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 pairing verdict → #2 verification command → #3 current guide step → #4 troubleshooting row.
- Content Zones Map (A/B/C/D): Action archetype — Zone A pairing context; Zone B status + command + steps; Zone C none; Zone D back navigation.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] Watch Setup    |
| Status card: Reachable / Unreachable |
|  [Component:card §4.1] [Recheck 44]  |
| Verify Pairing ............ (52pt)   |
|  [Component:btnPrimary §3.1]         |
| Step 1 Circular surface .... [done]  |
| Step 2 Corner surface ...... [todo]  |
|  [Component:listRow §7.1] (48pt)     |
| Troubleshooting (one expanding row)  |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); card standard (_common-components.md §4.1); primary button 52pt verify (_common-components.md §3.1); listRow 48pt steps (_common-components.md §7.1); skeleton while probing (_common-components.md §12.4); toast on verified (_common-components.md §8.1); badge checkmarks per step (_common-components.md §8.6).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — step text wraps, command stays full width; landscape — single column scroll, troubleshooting clears the home indicator.
- State matrix (7 states): First Visit — unreachable verdict with verification emphasized; Returning — reachable verdict with step progress; Loading — skeleton over status card; Error — "Pairing could not be verified." with Retry; Empty — N/A by construction (verdict always renders); Success — steps unlocked with checkmarks; Disabled — steps collapsed and inert while unreachable (labelled, never shade alone; large text keeps a 3:1 minimum).
- Accessibility notes: _app-wide-patterns.md §1.8 — command 52pt, steps 48pt, recheck 44pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — verdict 4.5:1, step numbers paired with text; §1.2 — Dynamic Type to 200% with wrapping steps; §1.1 — steps announced as "Step 1 of 2, Circular surface, done".
- Entry / Exit: entry — WF-040, watch-side first pairing; exit — stays here unlocked, troubleshooting inline, back to WF-040.
- Touch-target row (touch target): command 52pt (exceeds 44pt; ideal ~9–10mm); steps 48pt; recheck 44pt; nothing below 24px.
- Thumb-zone placement: verification command in the lower-middle thumb reach; verdict focal above; steps fill the scroll below.
- Meaning-group cap: status + command + current step + troubleshooting ≈ 4 chunks (Cowan); steps progressive so resting state shows fewer.
- Link treatment discipline: single app-wide interactive treatment on command, steps, troubleshooting; verdict text never carries it.
- Cross-references: Source UC UC-019 + UC-020; Source EI EI-006; Owner F F-033; Owner FS FS-047.
- Reactions: verify [Haptic §3.4 Success] + [Toast §2.1]; step confirm [Haptic §3.1 Light]; unreachable inline fixes (no modal); probe [Transition §4.3 Fade].
