**Design System**: VD-001 (derive) — Archetype: Consumption, Density: Light (system gate; single transient section, no decision surface).

# WF-001 — Splash

**Screen**: `WF-001`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-001 | FS-001 | — (system) | — (system) | — (system) | Consumption |

First Glance restate: the gate is calm presence, not a pitch — a centered brand mark with a quiet activity indicator, resolving before it can be read as content. Concept-A spends the 1.5 s launch budget on the interactive surface that follows, so this screen owns no attention beyond proving the app is alive.

Scan Trace mapping: brand mark (fixation) → activity indicator (progress proof) → automatic route (no user scan continues here; attention hands off to WF-002 first-run or WF-005 returning).

Screen Value Contract restate: route correctly within budget — first-run to WF-002, returning unlocked to WF-005, locked to the biometric gate then WF-005, terminated-notification tap to WF-021 with payload inside 2 s. Silent retry once on unreadable state, then default to WF-005.

## §B. Divergent Composition Concepts

Commodity screen — one concept with justification (a sub-second gate carries no attention decision; alternatives would spend the time budget before first value).

- Concept S1 — Centered gate: brand mark optically centered on `${surface.page}`, activity indicator beneath it, nothing else. Structural axes: composition centered-state; disclosure zero (no choice); navigation none (system dismiss). informed-by: visual-research/b1-thumb-instrument/ANALYSIS.md (row instrument_09 — state-as-screen, attention architecture for transient states). differs-by: attention order (presence-only vs post-action acknowledgment; here the state precedes content rather than confirming it).

Justification: FS-001 §8 records no competing anchor with reason — brand-then-content order is platform convention and any value copy or CTA would consume the 1.5 s budget before first value. One concept is the honest count.

## §C. Low-Fi Structural Evidence

Substance check for Concept S1: distinctness holds vacuously (no rival anchor exists on a sub-second gate); neutrality holds (no persuasion copy, no competing CTA, no decorative illustration); route fidelity holds (the gate resolves per FS-001 §2 route table and never rests on content). No hero slot on this screen — FS-001 §3 carries no imagery sub-line, so no asset row is minted or cited here.

## §D. Functional Prototype Sprint

Function Visibility Matrix (from FS-001 §8):

| Element | Visibility | Prototype expression |
|---------|------------|----------------------|
| Brand mark | SECONDARY | centered mark on `${surface.page}`, present without demanding attention |
| Activity indicator | SECONDARY | small indicator under the mark while the route resolves |

State sequence: P0 cold start → gate renders → route resolves → WF-002 / WF-005 / lock gate; P1 terminated-notification launch → gate → WF-021 with entry payload ≤2 s; P2 state-unreadable → one silent retry → default WF-005 with no user-facing blame.

Task path: no user task exists — the gate is system-dismissed. touch target: none; there are no tappables and no gesture, including no swipe or long-press, so no single-pointer equivalent is owed. Recovery path: silent retry then default route; nothing for the user to tap or undo.

Risks: slow-device freeze perception (mitigated by the always-visible indicator); lock-gate flash ambiguity (gate appears within 0.5 s of art per FS-001 §2); notification payload loss (payload carried through the gate to WF-021, verified by acceptance).

§D navigation targets: WF-002 (first-run), WF-005 (returning default), WF-021 (notification landing). No other WF id is named as a target.

## §E. Prototype Comparison + State Matrix

Per-candidate critique: S1 keeps the gate under one glance with zero decisions; its weakness is brand-only silence on very slow devices, covered by the indicator rather than added copy.

Remove 30% result: removing the activity indicator would leave slow launches looking frozen — the indicator stays as the load-bearing 30%.

Power User result: power users never see this screen at rest; the gate resolves identically for first and two-hundredth launch, so no shortcut variant is owed.

Comparison + recommendation: single concept approved — S1 proceeds to §G unchanged.

State matrix (gate-transient mappings):

| State | Expression on WF-001 |
|-------|----------------------|
| First Visit | gate → WF-002 (first-run route) |
| Returning | gate → WF-005 (returning route) |
| Loading | the gate IS the loading state (brand + indicator, ≤1.5 s) |
| Empty | N/A — no data surface; gate never rests |
| Success | successful route resolution to WF-002 / WF-005 / WF-021 |
| Error | state-unreadable → one silent retry → default WF-005 |
| Disabled | N/A — gate requests nothing; lock is a separate system gate |

touch target row: no tappable elements exist; minimum touch target discipline (44pt per _app-wide-patterns.md §1.8) applies to the destination screens, not to this gate.

Layout variant: Light density — no variant required; portrait and landscape share one centered stack with wider margins (per FS-001 §3 safe-area notes).

## §F. UX Direction Gate

Decision: Approve Concept S1 as the launch gate — cite Doherty Threshold (system response within sub-second budgets keeps the interaction feeling instantaneous; the ≤1.5 s route budget with a progress indicator honors it) and Apple HIG launch-screen guidance (launch art is transient presence, never a decision surface). No competing anchor survives the budget, so no further law arbitration is needed.

Archive §B: one centered-gate concept, no rival anchor per the time budget.
Archive §C: gate verified neutral with zero disclosure and no hero slot.
Archive §D: system-dismissed path with silent-retry recovery prototyped.
Archive §E: single concept retained; indicator kept as load-bearing element.

## §G. Approved Wireframe

Screen value sentence: Cold start resolves to the right destination within 1.5 s without asking anything.
Primary meaning and action: Meaning — the app is launching; action — none (system routes automatically).
Minimum evidence visible now: Brand mark plus activity indicator on `${surface.page}`.
Supporting and deferred information: All value, chrome, and decisions deferred to WF-002 / WF-005; nothing supporting is shown.
Dominant information carrier: Brand presence (mark + indicator), not copy or control.
Grouping map and relationship type: Single group (gate); relationship — none internal, handoff outward to the route target.
Container inventory with justification: No card or section container — bare `${surface.page}` keeps the gate weightless; or [Component: Activity Indicator §12.1] as the sole progress element.
Open-space role: Open space isolates the mark so the gate reads as calm rather than empty.
Overload / long-content strategy: No overload possible — two elements, no scroll, no reflow.
Empty-state value and next action: No empty state — the gate never rests; next action is the automatic route.
Visual Hierarchy #1 → #4 (eye-priority order): #1 brand mark → #2 activity indicator → #3 (none) → #4 (none).
Content Zones Map (A/B/C/D): Zone A holds the centered gate; Zones B/C/D unused (Consumption/Light gate).
ASCII layout with component references:
```
+----------------------------------+
|                                  |
|         (safe area top)          |
|                                  |
|           [ brand mark ]         |
|         [ activity ○ §12.1 ]     |
|                                  |
|        (home indicator)          |
+----------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Activity Indicator §12.1].
Layout variants (≥1 for Medium/Dense): N/A — Light system gate; identical portrait/landscape centered stack.
Meaning-group cap note: 1 group (≤4 cap satisfied trivially).
Thumb-zone note: no primary CTA exists on the gate; destination screens place their primary CTA lower-middle with a reachability fallback for top-placed actions.
Link-color note: no links on this screen; the single app-wide action color `${action.primary}` appears only on destination screens.
A11y notes: no interactive elements so no touch target audit applies here (_app-wide-patterns.md §1.8 — destinations hold every tappable to 44pt with 8pt spacing); decorative brand art hidden from VoiceOver (_app-wide-patterns.md §1.1); text contrast discipline 4.5:1 body / 3:1 large and UI holds on destination screens (_app-wide-patterns.md §1.3); Dynamic Type to 200% without clipping holds on destination screens (_app-wide-patterns.md §1.2); Reduce Motion replaces transitions with cross-fade (_app-wide-patterns.md §1.4).
Entry/exit: entry — OS cold start, or terminated-notification tap routing through; exit — first-run to WF-002, returning unlocked to WF-005, locked to biometric gate then WF-005, notification tap to WF-021; back — none (system back exits the app).
Source cites: none — system gate (route contract from FS-001 §2; no Source UC/EI/F cited per allocation).
Touch-target row: touch target — none; zero tappables; 44pt ladder applies to WF-002 / WF-005 destinations.
