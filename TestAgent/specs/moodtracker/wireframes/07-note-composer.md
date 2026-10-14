# WF-007 Note Composer — wireframe (mirrors `feature-screens/FS-007-note-composer.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Logging Core · **Owner FS**: `FS-007` · **Source UC**: `UC-004` · **Source EI**: `EI-001` · **Owner F**: `F-013`, `F-014`
- **Archetype**: Action · **Density**: Light (2 zones used)
- **First Glance (structural)**: the note input dominates; entry context and save support. Wireframe interpretation: keyboard-first surface — input fills the canvas, save docks above the keyboard.
- **Scan Trace**: 1. Focal (input) → 2. Supporting (entry reminder) → 3. Decision (save vs discard) → 4. Primary action (save) → 5. Peripheral (voice toggle).
- **Screen Value Contract**: primary value = the one optional memory attached to the right day; minimum evidence = entry reminder (mood + date); supporting = voice alternative; deferred = everything else; carrier = text input.
- **Entry/Exit**: `WF-006` post-seal / `WF-009` add-note in (param: entry id); back to host on save/discard.

## §B. Divergent Composition Concepts

- **Concept-A / docked-save editor (chosen)**: reminder line top, input fills middle, save bar docks above keyboard. Axes: composition keyboard-adaptive; hierarchy input-first; interaction type-or-dictate; mental model memo-slip.
- **Concept-B / voice-first capture**: large voice control hero with transcript below and type as fallback. Axes: interaction voice-led; hierarchy hands-free-first; carrier transcript.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on interaction axis · neutral · EI fidelity (`EI-001`: capture moment owns the surface) · UC fidelity (`UC-004`: optional text/voice both served, typing never required).
- Concept-B checked; fidelity risk: voice-hero pressures users into dictation in public contexts (weaker optionality than `UC-004` promises).
- Candidate selection input: Concept-A advances (winner, non-trivial keyboard state justifies a single prototype); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, state-heavy keyboard/dictation interaction).
- Function Visibility Matrix: `F-013` compose/save = `IMMEDIATE` (input + save); `F-014` discard = `SECONDARY`; voice toggle = `SECONDARY` (alternative path).
- State sequence: P0 blank draft (reminder set) → P1 composing (keyboard/dictation live) → P2 save → host with note attached, or discard → keep-or-discard choice → host unchanged.
- Task path: type → save (2 actions); dictate → confirm transcript → save (3). No path gestures (keyboard/dictation are OS-owned; no single-pointer gap). Dead ends: none (draft preserved across interruptions).
- Function placement: input always visible; save docked; voice contextual beside input.
- Risks: keyboard covering save (mitigated: docked avoider); dictation denial (mitigated: typed path primary).
- Navigation targets: `WF-006`, `WF-009` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = keyboard contract correct, optionality preserved; weakness = none structural.
- Remove 30%: removing the reminder line regresses wrong-day safety — kept; removing voice toggle regresses low-typing access — kept.
- Power User: occasional surface (notes are optional); no burial risk.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner, state-heavy) + matrices + stress tests. Laws: Jakob's law (platform keyboard contract, no custom input) + WCAG SC 2.5.1 (voice has typed equivalent and vice versa) + Doherty Threshold (draft autosaves locally, never lost). No user override.

## §G. Approved Wireframes

- Screen value sentence: The one memory, attached to the right day.
- Primary meaning and action: Write (or say) what this day should keep.
- Minimum evidence visible now: entry reminder (mood + date).
- Supporting and deferred information: voice alternative supports; all other entry editing deferred to its surfaces.
- Dominant information carrier: text input.
- Grouping map and relationship type: column — reminder (context) above input (task) above docked save (commitment); commitment-qualifies-task relationship.
- Container inventory with justification: no cards (input surface needs maximum width; containers would steal columns from text).
- Open-space role: input width maximized; reminder compact so composition starts immediately.
- Overload / long-content strategy: input scrolls internally past 2000-char cap with live counter; AX5 keeps save docked visible.
- Empty-state value and next action: blank draft framed as invitation ("What should this day keep?") with the input focused.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 input → #2 reminder → #3 save → #4 voice toggle.
- Content Zones Map (A/B/C/D): A Context (reminder) · B Input + CTA (input/save) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | mood + date      |  [Component:Text Block]
  | input area       |  [Component:Text Field §5.1]
  | (keyboard)       |
  | [ Save         ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Text Field §5.1 · Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Light ships one layout (keyboard-avoider active in all orientations).
- 7 States: First Visit shows blank draft with invitation copy and focused input; Returning shows existing note loaded for editing; Error shows save-failed retry with draft kept + dictation-failed fallback; Loading shows transcription working state (bounded, cancellable); Empty = blank draft (normal start, not a failure); Success = note attached → host; Disabled = save enabled whenever entry id present (effectively never disabled; empty draft saves as no-note removal).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: input labeled with hint, errors announced (§1.1); Dynamic Type to 200% with internal scroll (§1.2); contrast 4.5:1 (§1.3); save 52pt docked above keyboard, voice toggle 44pt (§1.8).
- Entry / Exit points: `WF-006`/`WF-009` in; host out (matches FS §2).
- Cross-references: Source UC `UC-004` · Source EI `EI-001` · Owner F `F-013`, `F-014` (FR cite back-filled at Stage 6).
- Touch-target row: input full-width; voice 44pt; save 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: save docked in thumb reach above keyboard; voice toggle adjacent to input.
- Meaning-group cap: 3 groups (context, task, commitment), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on save only (commitment behavior); reminder/voice never use it.
