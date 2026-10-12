# WF-042 — Privacy Lock

**Screen**: `WF-042`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-042 | Privacy Lock | FS-042 | UC-025 | EI-008 | F-045 | Management | Light | g8 |

## §A. Domain + Sources

- **Domain scope**: G8 device lock under privacy settings. WF-042 shows protection state, toggles biometric lock, offers immediate re-lock, and guides enrollment fallback; reached from WF-040.
- **Source UC**: UC-025 (Face ID lock). **Source EI**: EI-008 (headline-first: lock-status headline first, enablement path below). **Owner F**: F-045 (enable privacy lock).
- **Archetype**: Management. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — calm single-level cards, verdict-first, no alarm styling.
- **Wireframe structural interpretation**: State and control read as one unit: status card directly above the toggle row, momentary lock-now command separated below, enrollment guidance expanding only when needed.
- **EI-008 Scan Trace**: 1. Focal (protection verdict) → 2. Supporting (toggle + scope note) → 3. Decision (on/off) → 4. Primary action (toggle tap) → 5. Peripheral (system settings link).
- **Wireframe compositional mapping**: Zone B carries status + toggle + lock-now + guidance; Zone D carries navigation persistence.
- **Screen Value Contract**: primary value — certainty that entries are protected; primary action — toggle the lock; minimum evidence — protection verdict plus toggle position; supporting — lock-now, enrollment guidance; deferred — system Settings app content; memorable carrier — status card with verdict.
- **Entry**: WF-040 Privacy and data group. **Exit**: lock-now returns to launch gate; enrollment link opens system Settings; back to WF-040.

## §B. Divergent Composition Concepts

- **Concept A — State-control unit**: status card fused above the toggle row, lock-now as a separate full-width command, guidance progressive. Axes: composition vertical stack with fused unit; interaction tap toggle; hierarchy single focal (verdict); disclosure progressive (guidance expands only when enrollment missing); navigation drill page; mental model outcome-centric (am I protected).
- **Concept B — Command-led panel**: lock-now hero command on top, toggle below, status as a trailing line. Axes: composition command-first stack; interaction tap command; hierarchy single focal (action); disclosure immediate; navigation drill page; mental model object-centric (lock as device feature). Prototype when non-trivial: recorded with the reason that command-first ordering changes the primary-action hierarchy, and visit-frequency evidence decides (persistent setting beats momentary command).
- **Low-Fi substance note**: both neutral; Concept B contradicts visit frequency (most visits serve on/off, not lock-now).

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (state-led); neutral; EI fidelity strong (verdict first); UC fidelity holds (toggle + fallback + lock-now all reachable). Pass.
- **Concept B check**: distinct (command-led); neutral; EI fidelity weak (action precedes verdict); UC fidelity holds but misorders. Pass with reservation.
- **Candidate selection input**: prototype Concept A; Concept B rejected on hierarchy grounds with evidence recorded here.

## §D. Functional Prototype Sprint

- **Candidates**: P-A state-control unit (full prototype); P-B command-led (documented, not built — hierarchy evidence against).
- **Function Visibility Matrix**: F-045 biometric toggle — IMMEDIATE (states and changes the answer); lock status card — CONTEXTUAL (confirms at a glance); lock-now — SECONDARY (momentary, rare); enrollment guidance — PROGRESSIVE (full only when enrollment missing); system Settings link — RARE (leaves app).
- **State sequence**: P0 entry from WF-040 → P1 status + toggle render → P2 toggle tap ([Haptic §3.4 Success], [Toast §2.1]) → P3 lock-now tap gates app immediately ([Haptic §3.3 Heavy]) → P4 denied path shows guidance + fallback. Each transition names trigger, visibility change, progress preservation (toggle applies immediately), next state.
- **Task path**: 1 decision (on/off), 1 tap, 0 sheets; recovery is re-toggle or system Settings. Single-pointer equivalents: toggle row tap for the switch (no swipe-gesture dependency); lock-now button tap (no long-press path).
- **Function placement + disclosure**: toggle persistent; guidance progressive; lock-now separated as command; nothing in a sheet.
- **Risks**: discoverability — trivial; density — Light; power-user cost — none (set once); accessibility — toggle needs text label pairing (never state by shade alone); platform fit — system biometric convention; implementation — trivial.

## §E. Prototype Comparison

- **P-A strengths**: verdict-first, toggle adjacent to state, guidance hidden until needed. **Weaknesses**: lock-now less prominent (correctly — it is rare).
- **P-B strengths**: lock-now fastest. **Weaknesses**: buries the persistent decision; action-first contradicts EI-008.
- **Remove 30% result**: removed the lock-now command, the scope note, and the status indicator graphic (≈30% of elements). What improves: toggle owns the screen. What regresses: users testing the lock cannot verify immediately, and scope ambiguity grows. Decision: keep lock-now, drop the graphic, compress the scope note to one line — net ≈ 20%.
- **Power User result**: lock is set once; lock-now stays one tap (not buried); no disclosure cost on repeat visits. Verdict: no regression.
- **Comparison table**: P-A wins EI fit, visit-frequency fit, calm-thesis fit. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A state-control unit for WF-042.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Gestalt common-region (status + toggle fused as one unit); Hick's law (one persistent decision, no competing CTAs); Apple HIG 44pt minimum via _app-wide-patterns.md §1.8; WCAG (state paired with text, never shade alone).
- **Fidelity floor**: UC-025 toggle + fallback + immediate lock all reachable; EI-008 verdict-first kept.

## §G. Approved Wireframe

- Screen value sentence: WF-042 answers whether app protection is on and changes it with one toggle tap.
- Primary meaning and action: a protection-state unit; the primary action is toggling the biometric lock.
- Minimum evidence visible now: protection verdict plus toggle position and scope note.
- Supporting and deferred information: supporting — lock-now command, enrollment guidance; deferred — system Settings content.
- Dominant information carrier: status-plus-control unit (Management Zone B grammar).
- Grouping map and relationship type: status card + toggle row (common-region, one unit) + lock-now command (proximity gap, separate momentary action) + guidance block (progressive disclosure region).
- Container inventory with justification: status card (semantic boundary for the verdict) + toggle row container (interaction boundary for the persistent setting) + guidance block (semantic boundary shown only when needed); single level, no nesting.
- Open-space role: gap between toggle unit and lock-now encodes persistent-setting vs momentary-command separation.
- Overload / long-content strategy: Light density; guidance expands inline with scroll; nothing moves to a second screen.
- Empty-state value and next action: no Empty variant — the lock flag always has a value; unreadable store shows error with Retry.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 protection verdict → #2 toggle row → #3 lock-now command → #4 enrollment guidance link.
- Content Zones Map (A/B/C/D): Management archetype — Zone A none; Zone B status + toggle + lock-now + guidance; Zone C none; Zone D navigation persistence.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1]  Privacy Lock  |
| Status card: Protected / Off         |
|  [Component:card §4.1]               |
| Biometric toggle row .... [switch]   |
|  [Component:switch §9.1] (52pt row)  |
| Scope note (one line)                |
| Lock Now ......... (52pt full width) |
|  [Component:btnPrimary §3.1]         |
| Enrollment guidance (when needed)    |
| Open system Settings (44pt)          |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); card standard (_common-components.md §4.1); switch with 52pt row target (_common-components.md §9.1); primary button for lock-now (_common-components.md §3.1); skeleton over status while reading (_common-components.md §12.4); toast confirming state (_common-components.md §8.1).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — verdict wraps to two lines, toggle row stays one line; landscape — single column, lock-now clears the home indicator.
- State matrix (7 states): First Visit — verdict with scope note visible; Returning — toggle position remembered, guidance collapsed; Loading — skeleton over status card; Error — "Lock settings could not be read." with Retry; Empty — N/A by construction (flag always valued); Success — status + toggle live; Disabled — toggle inert with guidance when no biometrics enrolled (permission-denied maps here; state named in text, never shade alone).
- Accessibility notes: _app-wide-patterns.md §1.8 — toggle row 52pt, settings link 44pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — verdict text 4.5:1, headline 3:1, state paired with words; §1.2 — Dynamic Type to 200% with fluid card; §1.1 — toggle labelled "Privacy lock, on/off".
- Entry / Exit: entry — WF-040; exit — launch gate via lock-now, system Settings via guidance, back to WF-040.
- Touch-target row (touch target): toggle row 52pt unified target (exceeds 44pt; ideal ~9–10mm); lock-now 52pt full width; settings link 44pt; nothing below 24px.
- Thumb-zone placement: toggle row and lock-now sit in the lower-middle thumb reach; guidance link reachable by short scroll.
- Meaning-group cap: verdict + toggle + lock-now + guidance ≈ 4 chunks (Cowan); guidance progressive so resting state shows 3.
- Link treatment discipline: single app-wide interactive treatment on toggle, lock-now, and guidance link; verdict text never carries it.
- Cross-references: Source UC UC-025; Source EI EI-008; Owner F F-045; Owner FS FS-042.
- Reactions: toggle [Haptic §3.4 Success] + [Toast §2.1]; lock-now [Haptic §3.3 Heavy]; failure revert [Inline Error §2.3]; gate transition [Transition §4.4 Slide].
