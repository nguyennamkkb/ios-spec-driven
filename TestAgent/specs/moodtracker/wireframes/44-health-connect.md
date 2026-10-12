# WF-044 — Health Connect

**Screen**: `WF-044`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-044 | Health Connect | FS-044 | UC-027 | EI-008 | F-047 | Management | Light | g8 |

## §A. Domain + Sources

- **Domain scope**: G8 HealthKit link under privacy settings. WF-044 shows authorization state, previews recent merge evidence, offers the authorization command, and guides revoked-state recovery; reached from WF-040.
- **Source UC**: UC-027 (HealthKit two-way sync). **Source EI**: EI-008 (headline-first: authorization-status headline first, re-auth path below). **Owner F**: F-047 (authorize HealthKit sync).
- **Archetype**: Management. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — calm ambient badges, never blocking gates, verdict-first cards.
- **Wireframe structural interpretation**: Authorization verdict leads; the single command sits directly beneath; merge evidence and revoked guidance stay subordinate so unauthenticated users meet the control before the numbers.
- **EI-008 Scan Trace**: 1. Focal (authorization verdict) → 2. Supporting (merge evidence) → 3. Decision (authorize or re-auth) → 4. Primary action (command tap) → 5. Peripheral (system Settings link).
- **Wireframe compositional mapping**: Zone B carries status + command + evidence + guidance; Zone D carries navigation persistence.
- **Screen Value Contract**: primary value — certainty the Health link is alive; primary action — authorize or re-check; minimum evidence — authorization verdict plus last-merge line; supporting — revoked guidance; deferred — system Health app content; memorable carrier — status card with verdict.
- **Entry**: WF-040 Privacy and data group. **Exit**: system Health app for approval (returns here); system Settings for re-auth; back to WF-040.

## §B. Divergent Composition Concepts

- **Concept A — Verdict-led stack**: status card hero, command directly under, merge preview as evidence, guidance progressive. Axes: composition vertical stack; interaction tap command; hierarchy single focal (verdict); disclosure progressive (guidance expands only when missing); navigation drill page with system round-trip; mental model outcome-centric (is the link alive).
- **Concept B — Evidence-led console**: merge counts and charts lead, authorization as a trailing row. Axes: composition evidence-first stack; interaction browse then authorize; hierarchy single focal (numbers); disclosure immediate; navigation drill page; mental model object-centric (sync as data pipe). Prototype when non-trivial: recorded with the reason that evidence-first ordering strands unauthenticated users past numbers to find the unblocking control.
- **Low-Fi substance note**: both neutral; Concept B fails the gate-first logic of UC-027 (authorization precedes merge).

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (verdict-led); neutral; EI fidelity strong; UC fidelity holds (auth → merge → recovery order). Pass.
- **Concept B check**: distinct (evidence-led); neutral; EI fidelity weak; UC fidelity misordered. Pass with reservation (evidence useful once authorized).
- **Candidate selection input**: prototype Concept A; merge preview kept as subordinate evidence inside P-A.

## §D. Functional Prototype Sprint

- **Candidates**: P-A verdict-led stack (full prototype); P-B evidence-led (documented, not built).
- **Function Visibility Matrix**: F-047 status card — IMMEDIATE (the gate question); F-047 authorization command — CONTEXTUAL (the answer when inactive); merge preview — SECONDARY (proof of life); revoked guidance — PROGRESSIVE (full only when missing); system Settings link — RARE (leaves app).
- **State sequence**: P0 entry from WF-040 → P1 skeleton then verdict renders → P2 command tap → system Health flow ([Haptic §3.4 Success] on active return, [Toast §2.1]) → P3 denied path shows guidance + re-auth → P4 re-check refreshes preview ([Haptic §3.1 Light]). Each transition names trigger, visibility change, progress preservation (prior state kept), next state.
- **Task path**: 1 decision (authorize), 1 tap + system flow, 0 dead ends; recovery is guidance + Settings link. Single-pointer equivalents: command button tap (no gesture path); re-check tap (no pull-only dependency).
- **Function placement + disclosure**: status persistent; command adjacent; evidence inline; guidance progressive.
- **Risks**: discoverability — trivial; density — Light; power-user cost — none (one-time setup); accessibility — verdict needs text + indicator pairing; platform fit — system authorization convention; implementation — trivial.

## §E. Prototype Comparison

- **P-A strengths**: gate-first order, command adjacent to verdict, guidance hidden until needed. **Weaknesses**: merge evidence less prominent (correctly subordinate).
- **P-B strengths**: rich proof for connected users. **Weaknesses**: strands unauthenticated users; numbers without verdict.
- **Remove 30% result**: removed the merge preview, the re-check affordance, and the revoked detail list (≈30%). What improves: verdict → command in two beats. What regresses: connected users lose alive-proof and denied users lose the paused-behavior list. Decision: keep merge preview to one line, keep paused-behavior list collapsed to summary, drop standalone re-check (return-from-system re-reads automatically) — net ≈ 25%.
- **Power User result**: authorization is one-time; re-check automatic on return; nothing buried behind disclosure. Verdict: no regression.
- **Comparison table**: P-A wins gate order, EI fit, UC order. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A verdict-led stack for WF-044.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Hick's law (one command, no competing CTAs); Gestalt proximity (command adjacent to verdict reads as remedy); Fitts's law (52pt full-width command in thumb reach); Apple HIG 44pt via _app-wide-patterns.md §1.8.
- **Fidelity floor**: UC-027 auth → evidence → recovery order kept; EI-008 verdict-first kept; ambient-not-blocking thesis kept.

## §G. Approved Wireframe

- Screen value sentence: WF-044 tells the user whether the Health link is active and authorizes or repairs it in one command.
- Primary meaning and action: an authorization verdict; the primary action is requesting or re-checking access.
- Minimum evidence visible now: authorization verdict plus last-merge line.
- Supporting and deferred information: supporting — revoked guidance, paused-behavior summary; deferred — system Health app content.
- Dominant information carrier: status card with verdict (Management Zone B grammar).
- Grouping map and relationship type: status card (common-region verdict) + command (proximity remedy) + merge line (similarity evidence) + guidance block (progressive region).
- Container inventory with justification: status card (semantic boundary for the verdict) + command block (interaction boundary for the single action) + guidance block (semantic boundary shown only when missing); single level, no nesting.
- Open-space role: gap between command and evidence encodes action vs proof separation.
- Overload / long-content strategy: Light density; guidance expands inline with scroll; nothing moves to a second screen.
- Empty-state value and next action: no Empty variant — authorization always has a value; the no-samples case is a merge-preview line, and inactive state emphasizes the command.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 authorization verdict → #2 command → #3 merge evidence line → #4 revoked guidance link.
- Content Zones Map (A/B/C/D): Management archetype — Zone A none; Zone B status + command + evidence + guidance; Zone C none; Zone D navigation persistence.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] Health Connect |
| Status card: Link active / Inactive  |
|  [Component:card §4.1]               |
|  [Component:badge §8.6] state marker |
| Authorize Health Access (52pt)       |
|  [Component:btnPrimary §3.1]         |
| Recent merge: 42 samples · 07:58     |
| Revoked guidance (when missing)      |
| Open system Settings (44pt)          |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); card standard (_common-components.md §4.1); primary button 52pt command (_common-components.md §3.1); badge state marker (_common-components.md §8.6); skeleton while reading (_common-components.md §12.4); toast on activation (_common-components.md §8.1); banner never used for ambient state (_common-components.md §8.5 noted as absent).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — verdict wraps, command stays full width; landscape — single column, guidance scrolls into reach.
- State matrix (7 states): First Visit — inactive verdict with command emphasized; Returning — active verdict with one-line merge evidence; Loading — skeleton over status card; Error — "Health status could not be read." with Retry; Empty — N/A by construction (verdict always valued; no-samples is a line, not a state); Success — verdict + evidence live; Disabled — command area shows revoked guidance with re-auth path (permission-denied maps here; labelled in text).
- Accessibility notes: _app-wide-patterns.md §1.8 — command 52pt, settings link 44pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — verdict 4.5:1 body, headline 3:1, state paired with words and marker; §1.2 — Dynamic Type to 200% with fluid card; §1.1 — status announced as "Health link: active/inactive".
- Entry / Exit: entry — WF-040; exit — system Health app, system Settings, back to WF-040.
- Touch-target row (touch target): command 52pt full width (exceeds 44pt; ideal ~9–10mm); settings link 44pt; merge line non-tappable; nothing below 24px.
- Thumb-zone placement: command pins in the lower-middle thumb reach above the home indicator; verdict occupies the upper focal area.
- Meaning-group cap: verdict + command + evidence + guidance ≈ 4 chunks (Cowan); guidance progressive so resting state shows 3.
- Link treatment discipline: single app-wide interactive treatment on command and guidance link only; verdict and evidence never carry it.
- Cross-references: Source UC UC-027; Source EI EI-008; Owner F F-047; Owner FS FS-044.
- Reactions: activation [Haptic §3.4 Success] + [Toast §2.1]; re-check [Haptic §3.1 Light]; denied guidance inline (no modal); merge failure inline retry [Recovery §5.2 Retry button].
