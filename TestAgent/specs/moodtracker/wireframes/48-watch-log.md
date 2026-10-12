# WF-048 — Watch Log

**Screen**: `WF-048`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-048 | Watch Log | FS-048 | UC-019 UC-020 UC-021 | EI-002 | F-034 | Action | Light | g6 |

## §A. Domain + Sources

- **Domain scope**: G6 wrist logging on watchOS. WF-048 puts the four-mood picker first, then energy, optional tags, save, and background queue/complication truth; entered by wrist raise or complication tap.
- **Source UC**: UC-019 (watch quick log) + UC-020 (complications) + UC-021 (offline queue sync). **Source EI**: EI-002 (the one-tap check-in entry wins over all navigation chrome — the mood picker dominates). **Owner F**: F-034 (log mood on watch; primary) with F-035 complication state and F-036 queue transfer (secondary).
- **Archetype**: Action. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — one-tap check-in, sub-10s logging, phone minimalism mirrored on the wrist.
- **Wireframe structural interpretation**: The picker owns the opening view; save activates on selection; energy and tags trail as optional context; queue truth hides in the footer for stale-only checks.
- **EI-002 Scan Trace**: 1. Focal (mood picker) → 2. Supporting (energy + tags) → 3. Decision (which mood) → 4. Primary action (save) → 5. Peripheral (queue count).
- **Wireframe compositional mapping**: Action archetype, wrist-adapted — Zone A today-state context line; Zone B picker + save command; Zone D crown/swipe back only (no tab bar on wrist).
- **Screen Value Contract**: primary value — a mood logged in seconds; primary action — pick mood, save; minimum evidence — four moods plus save readiness; supporting — energy, tags, queue count; deferred — phone-side detail; memorable carrier — mood picker.
- **Entry**: wrist raise into watch app; complication tap. **Exit**: save returns to face with refreshed today state; history control opens WF-049.

## §B. Divergent Composition Concepts

- **Concept A — Picker-dominant wrist stack**: four moods fill the opening view, save directly under, energy + tags below, queue footer last. Axes: composition single-column wrist stack; interaction tap pick then save; hierarchy single focal (picker); disclosure immediate for picker/save, secondary for context; navigation face ↔ app (no tabs); mental model outcome-centric (log in seconds).
- **Concept B — Plumbing-first wrist console**: queue count and complication state lead, picker below. Axes: composition console stack; interaction review-then-log; hierarchy single focal (sync truth); disclosure immediate for plumbing; navigation face ↔ app; mental model object-centric (sync as mechanism). Prototype when non-trivial: recorded with the reason that plumbing-first breaks the seconds-long logging budget that justifies the watch app — tested as rejected rationale only.
- **Low-Fi substance note**: both neutral; Concept B taxes every commuter log with transfer counts before the picker.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (picker-dominant); neutral; EI fidelity strong (picker wins over chrome); UC fidelity holds (4 moods + energy + tags + 50-queue). Pass.
- **Concept B check**: distinct (plumbing-first); neutral; EI fidelity fails (chrome beats entry); UC fidelity partial. Fail — recorded, not revised.
- **Candidate selection input**: prototype Concept A; save inert until a mood is picked.

## §D. Functional Prototype Sprint

- **Candidates**: P-A picker-dominant (full prototype incl. offline queue path); P-B plumbing-first (rejected at §C, not built).
- **Function Visibility Matrix**: F-034 mood picker — IMMEDIATE (must win every pixel); save — CONTEXTUAL (answers the pick, inert before); F-034 energy + tags — SECONDARY (optional, never delay save); F-035/F-036 queue + complication footer — RARE (stale-only checks).
- **State sequence**: P0 wrist raise → P1 picker renders (save inert) → P2 mood tap ([Haptic §3.4 Success] on save) → P3 save queues locally offline or syncs on reach ([Toast §2.1] naming count on transfer) → P4 face shows refreshed today state → P5 history control opens WF-049. Each transition names trigger, visibility change, progress preservation (draft kept for the day), next state.
- **Task path**: 1 decision (mood), 2 taps (pick + save), 0 sheets; recovery is Retry with draft kept; queue-full directs phone-nearby without discarding. Single-pointer equivalents: crown/swipe back plus explicit save button (no force-press or multipoint gesture anywhere).
- **Function placement + disclosure**: picker persistent; save contextual; context secondary; plumbing rare.
- **Risks**: discoverability — trivial; density — Light (wrist-small but 4 options only); power-user cost — none (2 taps); accessibility — 48pt options on small display, labels spoken; platform fit — native wrist list; implementation — queue-dependent (50-entry cap + latest-wins covered).

## §E. Prototype Comparison

- **P-A strengths**: seconds-long logging, save gating prevents empty saves, offline queue invisible until needed. **Weaknesses**: tags require scroll on narrow viewports (acceptable — optional).
- **P-B weaknesses (recorded)**: transfer counts before picker; breaks logging budget.
- **Remove 30% result**: removed the tags row, the energy control, and the queue footer (≈30%+ of elements). What improves: pick → save in two beats. What regresses: context richness drops and stale-queue confusion has no on-screen answer. Decision: keep energy (one line, 5 steps), keep queue to one footer line, compress tags to recent-3 chips — net ≈ 20% with context preserved.
- **Power User result**: daily wrist logging stays 2 taps; energy/tags optional and never modal; manual sync one tap from footer. Verdict: no burial.
- **Comparison table**: P-A sole viable candidate. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A picker-dominant wrist stack for WF-048.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Fitts's law (48pt options for fingertip input on small display); Hick's law (4 moods bound the wrist decision); Doherty (instant local save perception, queue silently); Apple HIG 44pt via _app-wide-patterns.md §1.8; Cowan (picker + save + context ≈ 3 chunks).
- **Fidelity floor**: UC-019/UC-020/UC-021 pick → queue → complication order kept; EI-002 picker dominance kept.

## §G. Approved Wireframe

- Screen value sentence: WF-048 logs a wrist mood in two taps and queues silently when the phone is out of reach.
- Primary meaning and action: a wrist check-in entry; the primary action is picking a mood and saving.
- Minimum evidence visible now: four moods with save readiness state.
- Supporting and deferred information: supporting — energy steps, recent tags, queue count; deferred — phone-side entry detail.
- Dominant information carrier: mood picker (Action Zone B grammar, wrist-adapted).
- Grouping map and relationship type: picker (common-region focal) + save (proximity commitment) + energy/tags (similarity optional context) + footer (proximity background truth).
- Container inventory with justification: picker cluster (interaction boundary for the focal choice); save unboxed full-width; context rows unboxed (no containers on wrist — avoids nesting on small display); zero decorative containers.
- Open-space role: minimal gaps separate pick → save → context so the two-tap path reads instantly.
- Overload / long-content strategy: Light density; tags wrap vertically; footer stays one line; nothing paginates.
- Empty-state value and next action: no-entry-yet is the normal start (picker full, save inert) — not an empty screen; queue-full shows guidance with the draft kept.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 mood picker → #2 save command → #3 energy + tags → #4 queue/complication footer.
- Content Zones Map (A/B/C/D): Action archetype wrist-adapted — Zone A today-state line; Zone B picker + save; Zone C none; Zone D crown/swipe back (no tab bar).
- ASCII layout with component references:
```
+-- wrist view -------+
| Today: not logged  |
| ( ) Great  (48pt)  |
| ( ) Good   (48pt)  |
| ( ) Low    (48pt)  |
| ( ) Down   (48pt)  |
| [Component:chip §10.3 mood options]|
| Save ......... (full width)        |
|  [Component:btnPrimary §3.1]       |
| Energy 1-5 ....... (44pt steps)    |
| Tags: recent 3 (one line)          |
| Queue 0 due · face fresh (footer)  |
+--------------------------------------+
```
- Component list citing _common-components.md: chips for mood options (_common-components.md §10.3); primary button save (_common-components.md §3.1); stepper-style energy steps (_common-components.md §9.4); badge queue marker (_common-components.md §8.6); skeleton over picker while reading (_common-components.md §12.4); toast naming transfer count (_common-components.md §8.1).
- Layout variants (≥1 for Medium/Dense): small display — picker scrolls one direction, save reachable after pick; always-on dimmed — footer stays legible; largest text — options wrap without clipping rounded corners.
- State matrix (7 states): First Visit — picker with today-state line unexplained; Returning — today state shown, draft kept for the day; Loading — skeleton over picker; Error — "The entry could not be saved." with Retry; Empty — N/A by construction (four moods always render; no-entry-yet is start state); Success — face refreshed with confirmation; Disabled — save inert until a mood is picked (labelled, never shade alone; large text keeps a 3:1 minimum).
- Accessibility notes: _app-wide-patterns.md §1.8 — moods 48pt, energy steps 44pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — selection paired with marker + label at 4.5:1; §1.2 — Dynamic Type to 200% adapted for wrist sizes; §1.1 — moods announced as "Mood: Good, 2 of 4".
- Entry / Exit: entry — wrist raise, complication tap; exit — watch face refreshed, WF-049 history.
- Touch-target row (touch target): moods 48pt (exceeds 44pt; fingertip-sized for wrist); save full width 48pt+; energy steps 44pt; footer sync 44pt; nothing below 24px.
- Thumb-zone placement: wrist-adapted — picker fills the finger-reach opening view; save directly under the pick; footer trails at the bottom edge.
- Meaning-group cap: picker + save + context ≈ 3 chunks (Cowan); footer is background, not a task.
- Link treatment discipline: single app-wide interactive treatment on moods, save, history; counts never carry it.
- Cross-references: Source UC UC-019 + UC-020 + UC-021; Source EI EI-002; Owner F F-034 (primary) + F-035 + F-036; Owner FS FS-048.
- Reactions: save [Haptic §3.4 Success]; footer refresh [Haptic §3.1 Light]; transfer [Toast §2.1]; save failure retry [Recovery §5.2 Retry button].
