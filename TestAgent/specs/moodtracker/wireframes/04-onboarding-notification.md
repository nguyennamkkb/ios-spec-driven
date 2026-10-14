**Design System**: VD-001 (derive) — Archetype: Action, Density: Light (Zone C as Proof allowed: the saved-entry evidence illustration).

# WF-004 — Onboarding Notification (OB-3)

**Screen**: `WF-004`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-004 | FS-004 | UC-010 | EI-005 | F-027 | Action |

First Glance restate: the reason plus its evidence must be co-visible before any system prompt exists — why reminders exist (protecting the entry just saved) alongside the chosen hour carried forward. Allow extends a proven habit rather than gambling on a stranger's ask; Not now stays frictionless so a later yes stays trustworthy. The OS prompt fires only from Allow, never on arrival.

Scan Trace mapping: saved-entry framing plus chosen time (reason) → bell-and-day-cell evidence band AST-003 (proof) → Allow in the thumb zone (commit) → Not now as quiet text (deferral).

Screen Value Contract restate: the just-saved entry citation names F-027 — framing the ask as protection for today's logged evidence shows reminders serve the reader's own continuity, not an app retention ledger; proof precedes permission and denial continues the chain to WF-025 with zero blame.

## §B. Divergent Composition Concepts

- Concept N1 — Evidence-framed ask: framing copy with the chosen hour, AST-003 band beside it, then the Allow plus Not-now pair docked below open space. Structural axes: composition editorial reason-then-decision; disclosure immediate framing with contextual commit; navigation forward-to-WF-025 on either verdict; mental model earned-ask conversation (reason lands, evidence nods, decision follows). informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_04 — permissions asked at moment of need, value-before-permission ordering). differs-by: proof strategy (saved-entry evidence vs illustrated value scene).
- Concept N2 — Compact decision card: framing and evidence compressed into one card with the chosen hour as a summary line, Allow full-width inside the card and Not now directly beneath it with equal dignity. Structural axes: composition single focal card over quiet context; disclosure same tiers in tighter grouping; navigation identical forward shape with a stronger card boundary; mental model decision-card transaction (one bounded card asks, answers, and releases). informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_03 — one choice per screen with explicit Skip, choice-cards as tappable grammar). differs-by: commitment pacing (card-contained decision vs editorial-then-dock decision).

## §C. Low-Fi Structural Evidence

Substance check: N1 vs N2 differ on grouping (editorial split vs card-contained) and commitment pacing, not reskin — both keep FS-004 §8 tiers (framing IMMEDIATE, Allow CONTEXTUAL, Not now SECONDARY) and both reject prompt-on-arrival neutrally (no OS prompt fires on arrival in either; the system sheet appears only from Allow). EI-UC fidelity: EI-005 holds in both (the saved entry precedes the ask in each layout); UC-010 plus UC-011 ordering holds (permission after first check-in, chain continues to WF-025 on grant or deferral alike).

Hero slot: AST-003 (role illustration, aspect 1:1, see wireframes/_asset-registry.md) — morning bell beside one painted day-cell holding the just-saved entry, sized identically in both concepts so the comparison tests grouping, not art.

## §D. Functional Prototype Sprint

Function Visibility Matrix (from FS-004 §8):

| Element | Visibility | Prototype expression |
|---------|------------|----------------------|
| Ask framing (why + chosen time) | IMMEDIATE | `${type.headline}` framing plus carried hour on `${surface.page}` |
| Allow | CONTEXTUAL | `${action.primary}` Allow 52pt, thumb zone, fires the OS prompt |
| Not now | SECONDARY | quiet text action, 44pt min, records deferral |

State sequence: P0 arrival from WF-003 with entry ID → framing plus evidence, no prompt fired; P1 Allow → exactly one OS prompt → granted schedules at chosen time → WF-025, denied records deferral → WF-025 with zero blame; P2 Not now → deferral recorded → WF-025, reminder stays settable later in WF-015; P3 prompt-undeliverable → silent deferral → WF-025, surfacing deferred to WF-015.

Task path: read framing (non-interactive) → view evidence band (non-interactive) → tap Allow (tap only; the OS sheet that follows is system chrome with its own tap targets — no custom swipe or long-press exists, so no single-pointer equivalent is owed) or tap Not now (tap) → WF-025. Recovery path: denial is not an error — deferral continues the chain; true OS-denial recovery lives in WF-015 on a later visit.

Risks: accidental Allow from a mis-tap (mitigated — Allow is a deliberate full-width commit below open space, never adjacent to Back); prompt firing twice (mitigated — exactly one prompt call, both verdicts converge to WF-025); blame copy after denial poisoning the chain (mitigated — denial path carries zero blame by contract).

§D navigation targets: WF-025 (Theme Teaser on Allow or Not now), WF-015 (Reminder Config for later recovery). No other WF id is named as a target.

## §E. Prototype Comparison + State Matrix

Per-candidate critique: N1 makes the reason-to-decision order unmistakable and gives the evidence band air, but stretches the screen on short phones. N2 keeps everything in one glance inside a single card and shortens the path to decision, at the cost of a card boundary that can read as heavier than a transient ask deserves.

Remove 30% result: removing the chosen-time line would leave the ask abstract and raise denial — the carried hour stays as the load-bearing 30%.

Power User result: power users tap Not now and move on — N2's adjacent deferral is marginally faster, so N2 wins the power-user read while N1 wins first-timer comprehension.

Comparison + recommendation: N1 recommended — earned-reason evidence converts the durable yes that prompt-on-arrival destroys, and the no-scroll acceptance still holds at reference size; N2's card grammar is recorded for the WF-015 recovery screen where settings density suits it.

7-state table:

| State | Expression on WF-004 |
|-------|----------------------|
| First Visit | framing plus evidence plus decision, no prompt yet (resting state) |
| Returning | Back-return from WF-025 restores the ask with the entry intact, no duplicate |
| Loading | N/A — static ask; the OS verdict arrives as callback, not fetch |
| Empty | N/A — no data surface |
| Success | grant scheduled or deferral recorded → WF-025 |
| Error | prompt-undeliverable → silent deferral path to WF-025 |
| Disabled | OS-denied recovery deferred to WF-015 (this screen is the pre-prompt, denial handled as deferral) |

touch target row: Allow 52pt height; Not now 44pt min; framing and evidence non-interactive. Touch-target ladder per _app-wide-patterns.md §1.8: every tappable ≥44pt with 8pt separation; system sheet overlaps freely as OS chrome.

Layout variant: Light density — single variant required: evidence-framed (N1) default; compact-card (N2) kept as fallback note. No Medium/Dense obligation.

## §F. UX Direction Gate

Decision: Approve Concept N1 (evidence-framed ask) — cite Gestalt proximity (reason, evidence, and commit grouped as one visual unit so the grant decision reads as protecting the entry just saved), Cowan (one reason plus one hour plus two actions stays inside working-memory capacity where a feature list would overflow it), and WCAG (Allow vs Not now differ by treatment and label, never by color alone, with 44pt floors). Prompt-on-arrival stays rejected per FS-004 §8: unframed prompts deny most and the OS remembers denial permanently.

Archive §B: two concepts — editorial reason-then-decision vs card-contained decision.
Archive §C: tiers and EI-005 ordering verified; hero AST-003 constant across concepts.
Archive §D: single-prompt discipline with deferral recovery prototyped.
Archive §E: N1 recommended; chosen-time line retained as load-bearing copy.

## §G. Approved Wireframe

Screen value sentence: Grant reminders as protection for the entry just saved — or defer freely and decide later.
Primary meaning and action: Meaning — reminders guard today's evidence at your chosen hour; action — Allow, or Not now.
Minimum evidence visible now: Ask framing with chosen hour, AST-003 evidence band, Allow, Not now — no scroll, no prompt fired.
Supporting and deferred information: Chosen hour supports the ask inline; schedule editing deferred to WF-015; theme and trial deferred to WF-025.
Dominant information carrier: Framing copy paired with its evidence band (reason and proof co-visible).
Grouping map and relationship type: Two groups — ask framing (why plus hour plus evidence) and decision dock (Allow plus Not now); relationship — earned ask (evidence lands, then the decision is offered).
Container inventory with justification: Bare `${surface.page}` with a `${surface.section}` evidence band keeps the transient ask light; or [Component: Primary Button §3.1] for Allow.
Open-space role: Open space between evidence and dock marks the moment the reader moves from understanding to deciding.
Overload / long-content strategy: No overload — Light screen, no scroll; OS sheet overlays freely when summoned.
Empty-state value and next action: No empty state — decision screen; next action is Allow or Not now.
Visual Hierarchy #1 → #4 (eye-priority order): #1 ask framing plus hour → #2 AST-003 evidence band → #3 Allow → #4 Not now.
Content Zones Map (A/B/C/D): Zone A framing; Zone B Allow dock; Zone C AST-003 evidence band; Zone D Not now (Action/Light with Zone C as Proof).
ASCII layout with component references:
```
+----------------------------------+
|  why-reminders framing           |
|  chosen hour ${text.secondary}   |
|  +----------------------------+  |
|  | AST-003 bell + cell (1:1)  |  |
|  | [Image §10.2]              |  |
|  +----------------------------+  |
|                                  |
|  [ Allow §3.1 52pt ]             |
|  [ Not now (text, 44pt min) ]    |
+----------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Primary Button §3.1], [Component: Image §10.2].
Layout variants (≥1 for Medium/Dense): N/A — Light screen; evidence-framed default recorded, compact-card kept as fallback note.
Meaning-group cap note: 2 groups (≤4 cap satisfied).
Thumb-zone note: Allow sits lower-middle in thumb reach; Not now as text fallback needs no reachability aid.
Link-color note: single app-wide action color `${action.primary}` used only for Allow; Not now is `${text.secondary}` text, never the action hue.
A11y notes: every tappable meets the 44pt touch target floor with 8pt spacing (_app-wide-patterns.md §1.8); framing announces the consequence before the action and VoiceOver order runs framing → evidence → Allow → Not now, with the bell-and-cell band carrying its registry alt text as informative rather than decorative (_app-wide-patterns.md §1.1); body text holds 4.5:1 with large framing at 3:1 (_app-wide-patterns.md §1.3); Dynamic Type scales to 200% with wrapping (_app-wide-patterns.md §1.2); Reduce Motion swaps transitions for cross-fade (_app-wide-patterns.md §1.4).
Entry/exit: entry — WF-003 post-save carrying the first-entry ID for copy personalization; exit — Allow (grant or deny verdict) to WF-025, Not now to WF-025 with reminder unset; back — pops to WF-003 with the saved entry intact, no duplicate.
Source cites: Source UC-010, Source EI-005, Owner F-027 (both decision actions advance the reminder-permission function).
Touch-target row: touch target ladder — Allow 52pt, Not now 44pt min, framing and evidence non-interactive; nothing below 44pt.
