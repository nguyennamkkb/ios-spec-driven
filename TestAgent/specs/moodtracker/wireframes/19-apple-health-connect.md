# WF-019 — Apple Health Connect

**Screen**: `WF-019`

**Design System**: VD-001 (derive) · Archetype: Action · Density: Medium

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-019 | FS-024 | UC-013 | EI-008 | F-035 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** The instrument wins Today by pairing every control with its visible effect. WF-019 transfers that to consent: the three read signals (sleep, steps, HRV), each with its payoff line naming the correlation card it feeds, dominate per EI-008 (every control exposes its options with the consequence visible — each signal shows what it feeds) — grants without stated use are dark patterns in health data.
- **Scan Trace mapping (direction attention law → this screen):** instrument + CTA > quiet strip > tab bar > gear maps to: read signals + payoffs (#1) > State of Mind write-back toggle (#2) > linkage status (#3) > per-signal revoke (#4). Pushed from Settings (or deep-linked from Insights/Correlation); the 3-tab root (PRD §7.2) is untouched; OS Health authorization is terminal per signal.
- **Screen Value Contract restate:** Grant sleep, steps, and HRV signal by signal with the payoff co-visible, allow mood write-back only with consent, revoke any grant inline — granular consent converts the cautious one signal at a time (PRD §8 position 24; Integrations & Widgets group, Premium-gated).

## §B. Divergent Composition Concepts

Supporting screen (FS-024 counter-hypothesis rejects all-or-nothing bundle grants; health-data trust is per-signal) → 3 structurally distinct concepts.

**Concept 1 — Signal ledger with inline revoke.**
Structural axes: composition = single-scroll ledger (three signal rows → write-back toggle → status strip); interaction = tap grant per row (OS authorization), tap revoke with inline confirm; hierarchy = signals first, outbound flow second, withdrawal third; disclosure = all-at-once (three signals always listed); navigation = pushed screen, Back keeps granted/denied as decided (no staging); mental-model = consent ledger.

**Concept 2 — Inbound / outbound feed map.**
Structural axes: composition = two grouped cards (inbound reads card vs outbound State of Mind write card) plus a linkage status strip; interaction = grant inside the reads card, flip the write toggle in its own card, revoke inside row detail; hierarchy = direction-of-flow grouping (in vs out); disclosure = grouped (revoke tucked into row detail); navigation = pushed screen with the same no-staging Back rule; mental-model = data-flow map.

**Concept 3 — Payoff-first rows.**
Structural axes: composition = each signal row leads with the payoff headline (the correlation card it feeds) and trails the grant affordance; interaction = read the payoff, then grant beside it; hierarchy = use-before-permission in every row; disclosure = attached (payoff and grant co-visible per row); navigation = pushed screen, Back keeps decisions; mental-model = "this is what sleep buys you" per row.

## §C. Low-Fi Structural Evidence

- **Concept 1 substance:** distinct in composition (flat ledger) and interaction (inline revoke with confirm); neutrally described — payoff lines, grant states, revocation effects stated plainly, no bundling copy; faithful to EI-008 (payoff co-visible per signal) and UC-013 (granular consent, Premium-gated). No imagery hero on this screen.
- **Concept 2 substance:** distinct in composition (flow-direction grouping) and disclosure (revoke in row detail); neutral — the same three signals, write toggle, and revoke behavior, regrouped, no behavior added; faithful to FS-024 §3 section split (reads / write-back / revoke + status) and §5 OS-mediated actions. No imagery hero on this screen.
- **Concept 3 substance:** distinct in hierarchy (payoff headlines lead) and mental-model (use-before-permission per row); neutral — payoffs name only correlation cards that exist (sleep → sleep cards), denials degrade to "would feed X" honestly; faithful to FS-024 §7 limited-state rows with persistent re-grant paths. No imagery hero on this screen.
- **Shared fidelity:** all three keep per-signal OS authorization (never bundled), Premium gating on write-back stated before any export, revocation effects stated (dependent cards degrade honestly), and the app never walls on denial.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-024 §8):**

| Element | Visibility | Rationale carried into prototype |
|---------|-----------|---------------------------------|
| Read signals + payoffs | IMMEDIATE | consent needs its payoff co-visible |
| Write-back toggle | CONTEXTUAL | outbound flow appears after inbound grants are understood |
| Revoke rows | SECONDARY | withdrawal persists quietly without taxing the granting read |
| Linkage status | SECONDARY | overall state evidence answering "what flows" at a glance |

**Prototyped candidates:** Concept 1 (ledger) and Concept 3 (payoff-first). Concept 2 carried as paper reference; its flow-grouping is covered by Concept 1's section order with the status strip.

**State sequence:** P0 resting content (reads + write-back + revoke rendered synchronously from cached authorization — no skeleton: sub-second render shows nothing) → P1 OS authorization flow per signal (OS-owned; row shows granted after) → P2 signal-level denial → limited row with payoff preserved as "would feed X" + persistent re-grant path → P3 transport failure inline Retry on the row, states unchanged meanwhile.

**Task path (Concept 1, tappable path):**

1. Arrive from WF-011 Settings health row (or WF-009 Correlation missing-signal grant path with signal highlight, or WF-008 Insights correlation upsell) — all three signals show grant state plus the correlation card each feeds.
2. Tap grant on an ungranted signal row ≥44pt (tap; single-pointer native) → OS Health authorization (OS-owned, terminal per signal) → signal feeds correlations, row shows granted.
3. Denied in the OS prompt → row degrades to limited state with "would feed X" payoff preserved + persistent re-grant path (tap); correlations degrade, app never walls.
4. Flip State of Mind write toggle ≥44pt with state label (tap; Premium + authorization required) → OS authorization if needed → mood exports to Health on save; refusal leaves the toggle off with re-grant path.
5. Tap revoke → confirm inline (tap; granted signals only) → signal stops feeding; dependent cards degrade honestly with their limited copy.
6. Read linkage status strip (read-only) → answers "what flows" at a glance.
7. Tap Back (tap) → origin with grants applied as decided (no staging).

**Gesture / single-pointer equivalence:** no swipe, pinch, long-press, or drag exists — grant, toggle, revoke-confirm, and Back are all taps, so pointer equivalence is native. OS authorization sheets are OS-owned.

**Risks:** payoff lines overpromising cards that need Premium (mitigation: payoff names the card; Premium gating stated on the write row and at grant time); revoke surprise when cards degrade (mitigation: revocation effect stated inline before confirming); transport failure stranding the row (mitigation: inline Retry, states unchanged meanwhile).

## §E. Prototype Comparison + State Matrix

- **Concept 1 critique:** strongest ledger clarity; grant state + revoke co-visible per row; payoff lines may be skimmed as secondary text.
- **Concept 3 critique:** strongest use-before-permission framing (payoff headlines lead); repeating payoff headlines costs space and risks visual noise across three rows.
- **Remove 30% result:** removing the linkage status strip keeps both prototypes completable (grant → revoke → Back) but costs the at-a-glance "what flows" answer for the privacy-minded; removing write-back instead breaks the reciprocal beat — status compresses to one line before write-back is cut.
- **Power User result:** a cautious power user granting sleep-only completes one grant with two rows honestly limited on either prototype; a VoiceOver power user hears signal + payoff + grant state per row before write/revoke — both pass.
- **Comparison + recommendation:** recommend Concept 1 ledger with Concept 3's payoff headlines grafted (payoff as the row headline, grant trailing). Ledger wins on per-signal trust clarity; headline payoffs buy the use-first framing without a third layout.

**7-state table:**

| State | WF-019 rendering |
|-------|------------------|
| First Visit | three signals ungranted with payoffs, write toggle off, status showing no linkage |
| Returning | current grant states per signal; status answering "what flows" |
| Error | authorization transport failure → inline Retry on the row, states unchanged |
| Loading | none persisted (synchronous cached authorization; OS flows are OS-owned) |
| Empty | not applicable as data-Empty — three signals always listed regardless of state |
| Success | granted signals feeding correlations; write exporting on save with consent |
| Disabled | signal-level denial → limited row ("would feed X") + persistent re-grant path; never a wall |

**touch target audit (44–48 ladder, traced to the platform ladder):** signal rows ≥44pt; grant affordances ≥44pt; write toggle ≥44pt with state label; revoke rows ≥44pt with inline confirm; Back ≥44pt. Build target 44pt throughout; absolute floor 24px honored — smaller visuals (grant-state glyphs, chevrons) live inside ≥44pt rows, never as standalone targets. 8pt minimum spacing.

**Layout variant (Medium required):** Variant A — reference 390pt ledger with payoff lines under each signal. Variant B — compact 375pt: payoff lines wrap to two lines, status strip compresses to one line, revoke confirms stay clear of the home indicator; no horizontal overflow; 200% text stacks rows with grant affordances still ≥44pt.

## §F. UX Direction Gate

**Decision: Approve Concept 1 ledger + payoff-headline graft.** Key choices with research laws: (1) signals-with-payoffs IMMEDIATE — informed consent, the use must be co-visible with the grant or the grant is a dark pattern; (2) per-signal grants, never bundled — Hick's law applied to trust, one decision per signal converts the cautious where a bundle converts nobody; (3) ≤4 meaning groups (reads / write / revoke / status) — Cowan's chunk limit for a consent screen; (4) ≥44pt targets, 4.5:1 body / 3:1 large+UI contrast — Apple HIG + WCAG AA via `_app-wide-patterns.md §1.8` and `§1.3`; (5) denial degrades to limited rows, never walls — error-tolerance over coercion, the app stays useful ungrafted. No choice rests on bare judgment.
Archive: §B — three concepts compared, ledger approved with payoff graft. §C — substance checks passed, no imagery hero. §D — two candidates prototyped, tap-only path with OS-flow recovery intact. §E — ledger recommended after Remove-30% and Power-User passes.

## §G. Approved Wireframe

**Screen value sentence:** The user grants sleep, steps, and HRV one signal at a time seeing what each feeds, allows mood write-back with consent, and revokes anything inline.
**Primary meaning and action:** The meaning is granular health-data consent; the actions are Grant signal read (per row, verb-labeled), Toggle State of Mind write, and Revoke signal (inline confirm).
**Minimum evidence visible now:** Three signal rows (sleep, steps, HRV) each with payoff line + grant state, write-back toggle with plain explanation (Premium-gated), per-signal revoke, linkage status strip.
**Supporting and deferred information:** Re-grant paths (denial only); transport-failure retry (failure only); OS authorization sheets (OS-owned terminals); correlation detail lives on WF-009 Correlation, not here.
**Dominant information carrier:** Signal rows with payoff headlines using ${type.headline} for the payoff and ${type.body} for grant-state and explanation lines on ${surface.card} over ${surface.page}.
**Grouping map and relationship type:** Four meaning groups (≤4 cap held): reads cluster + write-back cluster + revoke cluster + status cluster; relationship is consent-with-withdrawal — grant freely, revoke as freely.
**Container inventory with justification:** Pushed consent screen over the 3-tab root: [Component: Nav Bar §1] standard with Back; [Component: Standard Card §4.1] reads and write sections on ${surface.section}; [Component: List Row §7.1] signal rows, revoke rows, status rows; [Component: Switch §9.1] write toggle with state label; [Component: Inline Error §8.3] transport-failure retry + refusal notes.
**Open-space role:** Open space separates inbound reads (decision) from the write-back toggle (reciprocal beat) so outbound flow never precedes the grants it reciprocates.
**Overload / long-content strategy:** Single scroll with three fixed signals; status compresses to one line before write-back is cut (Remove-30% rule); payoff lines wrap at 200% sizes.
**Empty-state value and next action:** No data-Empty exists (three signals always listed); the nearest edge is all-denied → three limited rows each with a persistent re-grant path as the next action, app never walled.
**Visual Hierarchy #1 → #4 (eye-priority order):** #1 read signals + payoffs → #2 write-back toggle → #3 linkage status → #4 revoke rows.
**Content Zones Map (A/B/C/D):** Action archetype — Zone A consent decision (signal rows), Zone B reciprocal engagement (write-back), Zone C status discovery (linkage strip), Zone D utility (revoke + Back).
**ASCII layout with component references:**
```
+--------------------------------------+
| Nav Bar: Back | Health connect       |  [Nav Bar]
| Signal: Sleep — feeds sleep card     |
|   [Grant] / Granted state            |  [List Row]
| Signal: Steps — feeds activity card  |
|   [Grant] / Granted state            |  [List Row]
| Signal: HRV — feeds recovery card    |
|   [Grant] / Granted state            |  [List Row]
+--------------------------------------+
| State of Mind write toggle + expl.   |  [Switch]
| Linkage status strip (what flows)    |  [List Row]
| Revoke rows (granted only, confirm)  |  [List Row]
+--------------------------------------+
```
**Component list citing _common-components.md §X.Y:** [Component: Nav Bar §1], [Component: Standard Card §4.1], [Component: List Row §7.1], [Component: Switch §9.1], [Component: Inline Error §8.3].
**Layout variants (≥1 for Medium/Dense):** Variant A reference 390pt as drawn; Variant B compact 375pt with wrapped payoffs, one-line status, and home-indicator-clear confirms; both hold 200% text by stacking.
Meaning-group cap note: four groups maximum held (reads / write / revoke / status).
Thumb-zone note: grant affordances ride inside their rows through the reading flow; fallback is Back (grants applied as decided, no staging) — no top-only action.
Link-color note: a single app-wide action color marks only grant affordances, the write toggle-on, and re-grant paths; payoff headlines and status text never borrow it.
A11y notes: touch target floor 44pt per `_app-wide-patterns.md §1.8` (24px absolute floor honored; state glyphs inside rows only); body 4.5:1 and large/UI 3:1 per `_app-wide-patterns.md §1.3`; VoiceOver signal + payoff + grant state per row per `_app-wide-patterns.md §1.1`; Dynamic Type to 200% with wrapping per `_app-wide-patterns.md §1.2`; no app animation (OS sheets only), static under Reduce Motion per `_app-wide-patterns.md §1.4`.
Entry: WF-011 Settings health row, WF-009 Correlation missing-signal grant path (signal highlight), WF-008 Insights correlation upsell (signal highlight) — matching FS-024 §2. Exit: grant flows → OS Health authorization terminal per signal; Back → origin with grants applied as decided — matching FS-024 §2.
Source cites: UC-013 (read sleep/steps/HRV + write State of Mind, Premium, granular consent) · EI-008 (every control exposes its options with the consequence visible — each signal shows what it feeds) · F-035 (grant + write toggle + revoke).
touch target row: signal rows ≥44pt; grant affordances ≥44pt; write toggle ≥44pt labeled; revoke rows ≥44pt with confirm; Back ≥44pt; 8pt spacing minimum.
