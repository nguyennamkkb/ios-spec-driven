# WF-045 — Notifications Settings

**Screen**: `WF-045`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-045 | Notifications Settings | FS-045 | UC-017 | EI-008 | F-031 | Management | Light | g5 |

## §A. Domain + Sources

- **Domain scope**: G5 reminder and quiet-hours control. WF-045 shows the nightly silence window first, then three reminder slots, a conditional evening nudge, and the system-permission row; reached from WF-040.
- **Source UC**: UC-017 (reminders and quiet hours). **Source EI**: EI-008 (headline-first: quiet-hours status first, setting rows below). **Owner F**: F-031 (observe quiet hours; primary) with F-032 manage notification settings (secondary).
- **Archetype**: Management. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — calm single-level cards, outcome-first, no alarm styling for missed routines.
- **Wireframe structural interpretation**: The silence window constrains every reminder, so its card leads; slots read as one budgeted list; the conditional nudge and permission plumbing trail.
- **EI-008 Scan Trace**: 1. Focal (quiet-hours window) → 2. Supporting (slot rows + times) → 3. Decision (which slot to arm) → 4. Primary action (toggle tap) → 5. Peripheral (permission row).
- **Wireframe compositional mapping**: Zone B carries quiet card + slot list + nudge + permission row; Zone D carries navigation persistence.
- **Screen Value Contract**: primary value — reminders fire on schedule and stay silent at night; primary action — adjust window or toggle a slot; minimum evidence — window summary plus three slot states; supporting — nudge note, permission line; deferred — time/text editing detail; memorable carrier — quiet-hours card.
- **Entry**: WF-040 Personalization group; in-app reminder shortcut for tuning. **Exit**: time/text editing detail; system Settings when permission missing; back to WF-040.

## §B. Divergent Composition Concepts

- **Concept A — Constraint-first stack**: quiet-hours card hero, slot list beneath, nudge toggle then permission row trailing. Axes: composition vertical stack; interaction tap toggles + adjust control; hierarchy single focal (window); disclosure progressive (permission expands only when missing); navigation drill page; mental model outcome-centric (silence constrains nudges).
- **Concept B — Slots-first panel**: three reminder slots lead, quiet window as a trailing row. Axes: composition slots-first stack; interaction tap toggles; hierarchy single focal (slots); disclosure immediate; navigation drill page; mental model object-centric (reminders as independent alarms). Prototype when non-trivial: recorded with the reason that slots-first ordering lets users arm reminders the window then mutes — the exact confusion this screen must prevent.
- **Low-Fi substance note**: both neutral; Concept B contradicts the constraint-first logic both UC-017 and FS-045 require.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (constraint-first); neutral; EI fidelity strong (window first); UC fidelity holds (window constrains slots). Pass.
- **Concept B check**: distinct (slots-first); neutral; EI fidelity weak; UC fidelity misordered. Fail — recorded as rejected evidence.
- **Candidate selection input**: prototype Concept A; Concept B retained only as rejected rationale.

## §D. Functional Prototype Sprint

- **Candidates**: P-A constraint-first stack (full prototype); P-B slots-first (rejected at §C, not built).
- **Function Visibility Matrix**: F-031 quiet-hours card — IMMEDIATE (constrains everything); slot list — CONTEXTUAL (read once window is understood); nudge toggle — SECONDARY (conditional, streak keepers); F-032 permission row — PROGRESSIVE (full only when missing); time/text editing — RARE (occasional setup).
- **State sequence**: P0 entry from WF-040 → P1 skeleton then window + slots render → P2 adjust window ([Toast §2.1], [Haptic §3.1 Light]) → P3 toggle slot (animates, persists, reverts + Retry on failure) → P4 denied path shows permission row with Settings path. Each transition names trigger, visibility change, progress preservation (prior window kept on invalid), next state.
- **Task path**: 1–2 decisions (window, slots), 1–3 taps, 0 sheets; recovery is revert + Retry or Settings path. Single-pointer equivalents: row-tap toggles (no swipe-to-toggle dependency); adjust control tap with stepper-style time choice (no drag-only path).
- **Function placement + disclosure**: window persistent; slots contextual; nudge secondary; permission progressive.
- **Risks**: discoverability — trivial; density — Light; power-user cost — low (tuning is occasional); accessibility — toggles need text state pairing; platform fit — native settings rows; implementation — trivial.

## §E. Prototype Comparison

- **P-A strengths**: constraint-first prevents mute-confusion, slots share one budget visibly, permission hidden until needed. **Weaknesses**: slot toggles sit one beat lower (correctly subordinate).
- **P-B weaknesses (recorded)**: arms-then-mutes confusion; window demoted to trailing row.
- **Remove 30% result**: removed the nudge toggle, the permission row, and per-slot time labels (≈30%). What improves: window → slots in two beats. What regresses: streak keepers lose the conditional nudge and denied users lose the repair path. Decision: keep nudge to one line, compress permission to one quiet line, keep time labels (they disambiguate slots) — net ≈ 20%.
- **Power User result**: tuning visits are rare; slots toggle in one tap each; editing detail stays one tap from the slot row. Verdict: no burial, no regression.
- **Comparison table**: P-A sole viable candidate. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A constraint-first stack for WF-045.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Hick's law (3 slots + 1 window bound the decision set); Cowan (window + slots + nudge + permission ≈ 4 chunks); Fitts's law (52pt rows in thumb reach); WCAG toggle-state pairing via _app-wide-patterns.md §1.3.
- **Fidelity floor**: UC-017 window + slots + nudge + permission all reachable; EI-008 window-first kept.

## §G. Approved Wireframe

- Screen value sentence: WF-045 keeps nights silent and arms up to three reminders with one tap each.
- Primary meaning and action: a constraint-first settings stack; the primary action is adjusting the window or toggling a slot.
- Minimum evidence visible now: quiet-hours window summary plus three slot rows with times and toggle positions.
- Supporting and deferred information: supporting — nudge note, permission line; deferred — time/text editing detail.
- Dominant information carrier: quiet-hours card plus slot list (Management Zone B grammar).
- Grouping map and relationship type: quiet card (common-region constraint) + slot list (similarity of budgeted slots) + nudge row (proximity conditional) + permission line (progressive region).
- Container inventory with justification: quiet card (semantic boundary for the constraint) + slot list container (interaction boundary for the shared 3-slot budget); nudge and permission are unboxed rows (no container — avoids nesting); single level.
- Open-space role: gap between window card and slots encodes constraint → plan order.
- Overload / long-content strategy: Light density; long custom slot text wraps to two lines; list scrolls if all three slots carry long text.
- Empty-state value and next action: no Empty variant — three slots always render (off is content, not emptiness); unreadable store shows error with Retry.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 quiet-hours window → #2 slot rows → #3 nudge toggle → #4 permission line.
- Content Zones Map (A/B/C/D): Management archetype — Zone A none; Zone B quiet card + slots + nudge + permission; Zone C none; Zone D navigation persistence.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] Notifications  |
| Quiet hours card: 22:00 – 07:00      |
|  [Component:card §4.1] [Adjust 48]   |
| Reminder 1 ... 08:30 .... [switch]   |
| Reminder 2 ... 13:00 .... [switch]   |
| Reminder 3 ... 20:00 .... [switch]   |
|  [Component:switch §9.1] (52pt rows) |
| Evening nudge row ........ [switch]  |
| Permission: allowed (one line, 48pt) |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); card standard (_common-components.md §4.1); switch rows 52pt unified targets (_common-components.md §9.1); skeleton over quiet card while reading (_common-components.md §12.4); toast on apply (_common-components.md §8.1); inline error under card on invalid window (_common-components.md §8.3).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — slot text wraps, switches stay right-aligned; landscape — single column scroll, permission line clears the home indicator.
- State matrix (7 states): First Visit — window card with defaults explained; Returning — stored window + slot states; Loading — skeleton over quiet card; Error — "Notification settings could not be read." with Retry; Empty — N/A by construction (slots always render); Success — window + slots live; Disabled — slots inert with permission path when system permission missing (permission-denied maps here; labelled in text).
- Accessibility notes: _app-wide-patterns.md §1.8 — rows 52pt, adjust 48pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — toggle states 4.5:1 text pairing, never shade alone; large text keeps a 3:1 minimum; §1.2 — Dynamic Type to 200% with wrapping rows; §1.1 — slots announced as "Reminder 1, on, 8:30 AM".
- Entry / Exit: entry — WF-040, in-app reminder shortcut; exit — editing detail, system Settings, back to WF-040.
- Touch-target row (touch target): slot rows 52pt unified targets (exceeds 44pt; ideal ~9–10mm); adjust 48pt; permission row 48pt; nothing below 24px.
- Thumb-zone placement: slot toggles sit in the lower-middle thumb reach; quiet card focal above; permission line trails at the bottom.
- Meaning-group cap: window + slots + nudge + permission ≈ 4 chunks (Cowan); permission progressive so resting state shows 3.
- Link treatment discipline: single app-wide interactive treatment on adjust, toggles, and editing links; times and notes never carry it.
- Cross-references: Source UC UC-017; Source EI EI-008; Owner F F-031 (primary) + F-032 (secondary); Owner FS FS-045.
- Reactions: toggle/adjust [Haptic §3.1 Light] + [Toast §2.1]; invalid window [Inline Error §2.3]; denied permission inline path (no hard block); schedule failure revert + [Recovery §5.2 Retry button].
