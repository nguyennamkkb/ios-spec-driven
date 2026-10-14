**Design System**: VD-001 (derive) — Archetype: Action — Density: Light

# WF-021 — Notification Landing

**Screen**: `WF-021`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-021 | FS-026 | UC-010 | EI-010 | F-023 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** transitional moments resolve fast and always name what comes next. This screen owns no surface of its own — its First Glance IS Today with the entry sheet already open and focused, the reminder's time context ("your evening check-in") naming what the tap was for within the arrival budget.
- **Scan Trace mapping:** notification tap → arrival resolution (invisible) → Today with entry sheet open and time context → entry control. The trace is temporal, not spatial: ≤2s from terminated, ≤1s from background, zero navigation when foreground.
- **Screen Value Contract restate:** the pending check-in is the entire reason for the tap, so arrival must answer it inside the budget; routing correctness is felt as speed, never seen as UI; a stale payload degrades silently to plain Today and the day's check-in proceeds normally.

## §B. Divergent Composition Concepts

Supporting screen — 2 concepts (invisible routing vs explicit confirmation; not reskins).

**Concept B1 — Invisible routing (no landing surface).** Tap resolves app state and drops straight into WF-005 with the entry sheet open and the reminder-time line visible; terminated arrivals pass through WF-001 with a shimmer capped at the 2s budget. Structural axes: composition = zero-surface (routing only); disclosure = none (nothing to disclose); hierarchy = the entry sheet is immediately topmost; navigation = tap-to-instrument with no intermediate node; mental model = the notification is a door, not a destination.

**Concept B2 — Explicit arrival confirm.** Tap lands on a minimal interstitial that names the reminder ("Time for your evening check-in") with a single Begin button that then opens the entry sheet. Structural axes: composition = branded interstitial node between tap and instrument; disclosure = staged (arrival named, then action offered); hierarchy = the interstitial outranks Today for one beat; navigation = tap-to-landing-to-instrument; mental model = the notification is a summons that asks acknowledgment first.

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by absence — the landing screen the user never sees; neutrality holds (no surface, no tokens, no touch target owned here beyond the sheet control it triggers); EI-010 fidelity is maximal (fastest named-next-step: the sheet itself); UC-010 fidelity: arrival budgets (≤2s terminated, ≤1s background) are structural properties of this concept.
- **Substance check B2:** distinct by explicit naming — arrival is announced before action; neutrality holds; EI-010 fidelity is weaker (an extra beat delays the named action); UC-010 fidelity fails softly: every millisecond between tap and instrument taxes the habit the reminder exists to serve.
- **No hero slot on this screen:** FS-026 §3 carries no `imagery` sub-line (arrival resolution is routing, the sheet preview belongs to WF-005), so no AST row is cited here.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-026 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Entry sheet trigger | IMMEDIATE | B1: sheet opens focused with time context; B2: Begin button opens it |
| Arrival resolution | SECONDARY | felt as speed only; passthrough shimmer on terminated arrival ≤2s |
| Foreground banner | SECONDARY | banner only, zero navigation, current task undisturbed |

**State sequence:** P0 terminated tap → WF-001 passthrough (shimmer ≤2s) → WF-005 with sheet open; P1 background tap → foreground ≤1s → sheet open with state intact; P2 foreground fire → banner only; P3 stale payload → plain Today silently. All controls are taps with touch target ≥44pt (sheet control owned by the WF-005 contract); no swipe or hold exists here, so no single-pointer equivalent is owed.

**Task path (B1):** tap notification → sheet focused with "your evening check-in" context → complete entry on WF-005. Recovery: stale payload or evicted state → plain Today, drafts persist, check-in proceeds. **Task path (B2):** tap notification → interstitial → tap Begin → sheet. Recovery identical plus interstitial dismiss.

**Risks:** B2's interstitial risks habit tax on every arrival (the core UC-010 risk); B1's risk is disorientation on terminated cold start (mitigated by the time-context line proving the tap landed correctly).

**Navigation targets named here:** WF-001 (terminated passthrough), WF-005 (Today + entry sheet). No other WF id is referenced.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** converts best — the best landing screen is the one never seen; speed is the feature. Cost: no branded moment, which is a cost the habit budget is glad to pay.
- **B2 critique:** names arrival explicitly, which reassures first-time tappers. Cost: permanent per-arrival tax for a one-time reassurance need better served by the time-context line inside the sheet.
- **Remove 30% result:** cutting the foreground banner (always route) would yank users out of their current task — the banner stays; the cut lands on B2's interstitial, i.e., B2 itself.
- **Power User result:** a user tapping nightly arrives at the entry control in one tap under B1 versus two under B2, every night, forever.
- **Comparison + recommendation:** B1 is recommended — invisible routing meets both time budgets and preserves the reminder habit; B2 is archived as the explicit-confirm alternative the counter-hypothesis already rejects.

**7-state table:**

| State | WF-021 reading |
|-------|----------------|
| First Visit | first-ever tap: terminated path, passthrough shimmer, sheet open with time context |
| Returning | nightly taps resolve in background path ≤1s with state intact |
| Loading | terminated passthrough shimmer only, capped at the 2s budget |
| Empty | N/A — routing, not data; nothing can be empty here |
| Error | stale payload or evicted state → plain Today silently, reminder never lost |
| Success | entry sheet open and focused on WF-005 with the day's check-in completable |
| Disabled | N/A — arrival implies past grant; revocation surfaces on the reminders screen, not here |

**touch target audit (touch-target row):** no tappables owned here (routing only); the triggered sheet entry control carries a touch target ≥44pt under the WF-005 contract; banner is non-interactive; 44–48 ladder floor holds vacuously.

**Layout variant (≥1):** terminated cold start on SE 375pt — passthrough shimmer full-surface, then standard WF-005 layout; no WF-021 surface of its own exists at any size.

## §F. UX Direction Gate

- **Approve B1 (invisible routing, sheet-first arrival).** Key choices and their laws: (1) zero-surface landing — Doherty (law: Doherty), response within the arrival budget keeps the habit loop unbroken; (2) time-context line inside the sheet instead of an interstitial — Gestalt proximity (law: Gestalt), proof-of-arrival sits where the action is; (3) foreground fires stay banners with zero navigation — Apple HIG interruption discipline (law: Apple HIG), the current task is never hijacked; (4) silent degradation to plain Today — WCAG understandable-recovery posture (law: WCAG), no error wall for a shortcut that failed while the goal stays reachable. "Judgment" alone decided nothing.
- **Archive §B:** two concepts tested (invisible routing vs interstitial confirm); B1 approved.
- **Archive §C:** B1's absence is the evidence — speed converts, interstitials tax; B2 archived.
- **Archive §D:** IMMEDIATE sheet trigger with SECONDARY routing verified across terminated/background/foreground paths.
- **Archive §E:** B1 wins on habit tax; foreground banner kept, interstitial cut.

## §G. Approved Wireframe

Screen value sentence: Turn a notification tap into an open, focused entry sheet faster than the user can doubt the tap worked.

Primary meaning and action: arrival itself is the action — there is no second decision between tap and instrument.

Minimum evidence visible now: on WF-005, the entry sheet open and focused with the reminder-time context line; on terminated arrival only, a passthrough shimmer capped at 2s.

Supporting and deferred information: full Today content renders beneath the sheet as usual (owned by WF-005); nothing about scheduling or permission lives here.

Dominant information carrier: the triggered entry sheet on ${surface.card} with ${text.primary} time context — this screen's "carrier" is borrowed from WF-005 by design.

Grouping map and relationship type: time-context line grouped with the sheet entry control (proximity — proof beside action); banner grouped with the current screen it overlays, never with navigation (containment without routing).

Container inventory with justification: entry sheet trigger [Component: Bottom Sheet §6.1]; foreground banner [Component: Banner §8.5]; terminated passthrough shimmer [Component: Skeleton §12.4]; sheet entry control [Component: List Row §7.1] (contract owned by WF-005).

Open-space role: there is no WF-021 surface, so open space is inherited from WF-005 — the sheet's scrim dims Today exactly as a normal sheet opening.

Overload / long-content strategy: no content of its own can overload; the passthrough never queues, never stacks, never retries visibly.

Empty-state value and next action: no Empty state (routing, not data); the nearest analog is the stale payload, whose next action is simply the day's check-in on plain Today.

Visual Hierarchy #1 → #4 (eye-priority order): #1 open entry sheet, #2 time-context line, #3 Today beneath, #4 (terminated only) passthrough shimmer while present.

Content Zones Map (A/B/C/D): Action archetype — Zone A is the sheet trigger outcome (borrowed from WF-005), Zone B the time context, Zone D the banner/shimmer utility traces; no Zone C discovery content.

ASCII layout with component references:

```text
 (no WF-021 surface — temporal trace)

 [notification tap]
       |
       +-- terminated --> [WF-001 shimmer ≤2s] --> [WF-005 + sheet open]
       +-- background --> [foreground ≤1s] -------> [WF-005 + sheet open]
       +-- foreground -> [Banner only, zero nav]
       +-- stale -------> [plain WF-005 Today, silent]

 [WF-005 with sheet]
 +----------------------------------+
 | Today (dimmed under scrim)       |
 | +------------------------------+ |
 | | [Bottom Sheet]               | |
 | | your evening check-in        | |
 | | [entry control ≥44pt]        | |
 | +------------------------------+ |
 +----------------------------------+
```

Component list citing _common-components.md §X.Y: [Component: Bottom Sheet §6.1]; [Component: Banner §8.5]; [Component: Skeleton §12.4]; [Component: List Row §7.1].

Layout variants (≥1 for Medium/Dense): Light density ships one variant — terminated SE 375pt cold start keeps the shimmer full-surface within budget, then resolves to the standard WF-005 layout; Dynamic Type to 200% inherits WF-005 reflow per _app-wide-patterns.md §1.2.

Meaning-group cap note: 2 meaning groups (sheet + context; banner-or-shimmer conditionally) — within the ≤4 cap.

Thumb-zone note: the sheet entry control lands in the lower-middle thumb reach via the WF-005 sheet contract; this screen adds no control outside it.

Link-color note: no link color is used by WF-021 itself (single app-wide action color lives on WF-005 controls); the banner carries no action color per _common-components.md §16.

A11y notes: no touch target owned here; triggered control ≥44pt per _app-wide-patterns.md §1.8; arrival announced via sheet focus order per _app-wide-patterns.md §1.1; text contrast 4.5:1 / UI 3:1 per _app-wide-patterns.md §1.3; Dynamic Type to 200% inherited per _app-wide-patterns.md §1.2. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), banner state rules per §5, VoiceOver rules per §9.

Entry/exit: entry local-notification tap in terminated / background / foreground states; exit terminated → WF-001 passthrough → WF-005 with sheet open, background → WF-005 with sheet open, foreground → stay with banner — matches FS-026 §2 and its ≤2s / ≤1s budgets.

Source cites: Source UC-010, Source EI-010, Owner F-023.

Visible CTA copy (verb + result): this screen owns no CTA — the entry control label is owned by the WF-005 contract (verb + time context naming the pending check-in); the foreground banner carries no action per mobile-ux-fundamentals §5 (a banner holds state, never the sole action) and per apple-design-iphone §5.

touch target row: routing owns no tappables; sheet entry control ≥44pt (WF-005 contract); banner non-interactive — 44–48 ladder holds (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor).
