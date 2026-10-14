# WF-014 — Premium Unlocked Success

**Screen**: `WF-014`

**Design System**: VD-001 (derive) · Archetype: Consumption · Density: Light

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-014 | FS-019 | UC-015 | EI-007 | F-040 | Consumption |

- **First Glance restate (Concept-A Thumb Instrument):** The instrument wins the first second on Today by being the single action. WF-014 borrows that single-mindedness for a terminal moment: the confirmation facts (plan, trial/billing date, receipt reference) dominate the first viewport per EI-007 — this screen is the continuation arriving, not a celebration. No confetti, no fanfare; gravity, not theater.
- **Scan Trace mapping (direction attention law → this screen):** instrument + primary CTA > quiet strip > tab bar > gear maps to: confirmation facts (#1) > unlock list rows (#2) > Continue + Explore actions (#3). The 3-tab root (PRD §7.2: Today / History / Insights) waits underneath; Continue returns to origin or Today, Explore routes to Insights.
- **Screen Value Contract restate:** After money moves, answer "did it work and what changed" once, calmly, with tappable next steps — the receipt that prevents support tickets (PRD §8 position 19; Subscription & Paywall group).

## §B. Divergent Composition Concepts

Supporting screen (FS-019 counter-hypothesis rejects confetti celebration; acknowledgement needs gravity) → 2 structurally distinct concepts.

**Concept 1 — Receipt-first ledger.**
Structural axes: composition = confirmation block top, unlock list mid, actions pinned bottom; interaction = read-then-leave (Continue) or read-then-tour (Explore); hierarchy = facts dominate, capabilities attach; disclosure = all-at-once (seven unlock rows visible, no pagination); navigation = terminal, no Back into the paywall (system back backgrounds); mental-model = respectful stewardship of a money event.

**Concept 2 — Unlock-first discovery.**
Structural axes: composition = unlock list dominates with deep-link rows, confirmation compressed to a compact receipt strip with plan + date always visible (expansion, if any, covers only the reference number); interaction = tap-any-unlock to tour the new capability; hierarchy = capabilities first, facts as anchor strip; disclosure = layered (reference detail only); navigation = terminal with the same no-back rule; mental-model = guided tour of what the money unlocked.

## §C. Low-Fi Structural Evidence

- **Concept 1 substance:** distinct in hierarchy (facts-first ledger) and mental-model (stewardship); neutrally described — plan name, date, and receipt stated once without celebratory copy; faithful to EI-007 (continuation arriving) and UC-015 (purchase confirmation + unlock list). No imagery hero on this screen.
- **Concept 2 substance:** distinct in composition (discovery list) and interaction (tour-each-unlock); neutral — the same seven unlock facts, reordered, none added; faithful to FS-019 §5 (Continue / Explore both leave, neither sells) and §6 (brief entitlement-refresh shimmer, optimistic content). No imagery hero on this screen.
- **Shared fidelity:** both keep system-back-backgrounds behavior, silent proceed-unlocked on stale cache, and a maximum of seven unlock rows with no pagination.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-019 §8):**

| Element | Visibility | Rationale carried into prototype |
|---------|-----------|---------------------------------|
| Confirmation facts | IMMEDIATE | after money moves, certainty is the central question |
| Unlock list | CONTEXTUAL | new capabilities attach to the confirmation they result from |
| Continue | CONTEXTUAL | leaving is offered once certainty lands, not as the headline |
| Explore features | SECONDARY | guided discovery persists without taxing the user who wants Today |

**Prototyped candidates:** Concept 1 and Concept 2 (both prototyped; Light density keeps the cost low).

**State sequence:** P0 resting content (confirmation + unlock list + actions) → P1 Loading as brief entitlement-refresh shimmer on arrival with optimistic content (shimmer appears only past 200ms, capped ~5s → silent proceed-unlocked stands) → P2 silent proceed-unlocked path when the cache is stale (refresh retries in background; receipt is truth) → P3 offline-identical content (store receipt verified before arrival).

**Task path (Concept 1, tappable path):**

1. Arrive from WF-013 Paywall purchase/restore success (params: plan, trial end date) or WF-026 Paywall Entry trial-start — confirmation facts render with Continue + Explore visible.
2. Read plan, trial/billing date, receipt reference (read-only; no tappables in the confirmation block).
3. Tap an unlock row ≥44pt (tap; single-pointer native) → routes to its feature screen with unlocked state (correlations → WF-008 Insights; export → WF-010 Export; Health → WF-019 Health; others to their destinations).
4. Tap Continue 52pt (tap) → origin or WF-005 Today with unlocked state; entitlement refresh rides along briefly.
5. Or tap Explore ≥44pt (tap) → WF-008 Insights with unlocked highlight.
6. System back (OS gesture) → app backgrounds; never back into WF-013 Paywall.

**Gesture / single-pointer equivalence:** no swipe, pinch, long-press, or drag appears — all actions are taps, so pointer equivalence is native. System-back behavior is OS-owned.

**Risks:** receipt reference truncation at 200% text (mitigation: wrapping confirmation rows, clears Dynamic Island); stale entitlement cache blocking the user (mitigation: proceed-unlocked silently, never a blocking error); Explore confusing users who only want Today (mitigation: Continue primary weight, Explore secondary).

## §E. Prototype Comparison + State Matrix

- **Concept 1 critique:** strongest money-gravity; facts answer the support-ticket question in one glance; weakest on discoverability of the seven unlocks for curious users.
- **Concept 2 critique:** strongest discovery of Premium value; risks reading as a sales tour right after a charge — tone must stay factual.
- **Remove 30% result:** removing Explore keeps the screen completable (Continue → WF-005 Today) and costs only the guided tour; removing any confirmation fact breaks the screen — facts are the load-bearing 70%.
- **Power User result:** a power user tapping unlock rows tours all seven destinations without re-entering paywalls; a VoiceOver power user hears confirmation first, then rows as links, then actions — both orders pass on either prototype.
- **Comparison + recommendation:** recommend Concept 1 receipt-first with Concept 2's deep-linked rows retained (all seven rows tappable). Gravity wins the money moment; tappable rows preserve discovery without tour theater.

**7-state table:**

| State | WF-014 rendering |
|-------|------------------|
| First Visit | full confirmation + seven unlock rows + Continue + Explore after a trial start |
| Returning | identical facts (acknowledgement always has its facts); rows show current unlocked state |
| Error | refresh-failed → silent proceed-unlocked; never a blocking error visual |
| Loading | brief entitlement-refresh shimmer; content optimistic |
| Empty | not applicable as data-Empty — acknowledgement always carries plan, date, receipt |
| Success | this screen is the Success state: confirmation + unlock list + leave actions |
| Disabled | permission-Disabled has no rendering here by contract (acknowledgement requests nothing) — there is no blocked variant, only the honest no-block row |

**touch target audit (44–48 ladder):** confirmation rows read-only (no targets); unlock rows ≥44pt to destinations; Continue 52pt with verb label; Explore ≥44pt; actions pinned above home indicator; 8pt spacing minimum. Absolute 24px floor honored — chevrons and marker glyphs live inside ≥44pt rows, never as standalone targets.

**Layout note (Light):** single-column ledger; no variant required beyond the AX stacking hold — confirmation wraps, seven rows scroll within margins, actions stay pinned.

## §F. UX Direction Gate

**Decision: Approve Concept 1 receipt-first with deep-linked unlock rows.** Key choices with research laws: (1) confirmation-first hierarchy — Gestalt proximity, plan/date/receipt grouped as one fact block so certainty reads instantly; (2) Continue 52pt pinned lower-middle — Fitts's law, the leave action travels least with Explore as secondary fallback; (3) seven unlock rows maximum, no pagination — Cowan's chunking via tappable grouping rather than raw recall; (4) silent proceed-unlocked on stale cache — Doherty threshold, the screen answers immediately and retries in background; (5) ≥44pt targets, 4.5:1 body / 3:1 large+UI contrast — Apple HIG + WCAG AA via `_app-wide-patterns.md §1.8` and `§1.3`. No choice rests on bare judgment.
Archive: §B — two concepts compared, receipt-first approved. §C — substance checks passed, no imagery hero. §D — both candidates prototyped, tap-only path with silent recovery. §E — receipt-first recommended after Remove-30% and Power-User passes.

## §G. Approved Wireframe

**Screen value sentence:** The user sees proof the purchase worked — plan, date, receipt — plus what changed, then leaves for Today or tours the unlocks.
**Primary meaning and action:** The meaning is calm certainty after money moves; the actions are Continue (leave) and Explore features (tour), both exits, neither a sale.
**Minimum evidence visible now:** Plan name, trial/billing date, receipt reference, seven unlock rows (correlations, narrative, Health sync, exports, sync, widgets, themes), Continue + Explore.
**Supporting and deferred information:** Background entitlement-refresh state (silent); per-feature detail lives on destination screens, not here.
**Dominant information carrier:** Text fact block (plan, date, receipt) using ${type.headline} for the plan and ${type.body} for dates and reference on ${surface.card} over ${surface.page}.
**Grouping map and relationship type:** Three meaning groups (≤4 cap held): confirmation cluster + unlock cluster + leave cluster; relationship is terminal acknowledgement — read, then exit anywhere.
**Container inventory with justification:** Terminal acknowledgement surface above the 3-tab root: [Component: Standard Card §4.1] confirmation block; [Component: List Row §7.1] seven unlock rows; [Component: Primary Button §3.1] Continue 52pt; [Component: Secondary Button §3.2] Explore; [Component: Skeleton §12.4] brief refresh shimmer.
**Open-space role:** Open space separates the fact block from the unlock list so the receipt reads as settled before discovery begins.
**Overload / long-content strategy:** Seven rows maximum scroll within margins with actions pinned; nothing paginates; Explore compresses before any fact is cut.
**Empty-state value and next action:** No data-Empty exists — facts always present; the nearest edge is stale-cache arrival → proceed unlocked silently with background retry, next action unchanged (Continue).
**Visual Hierarchy #1 → #4 (eye-priority order):** #1 confirmation facts → #2 unlock list rows → #3 Continue → #4 Explore features.
**Content Zones Map (A/B/C/D):** Consumption archetype — Zone A confirmation hero (facts), Zone B unlock engagement rows, Zone C Explore discovery, Zone D utility leave (Continue pinned).
**ASCII layout with component references:**
```
+--------------------------------------+
| Confirmation block (plan/date/receipt|  [Standard Card]
+--------------------------------------+
| Unlock row: correlations        >    |  [List Row x7]
| Unlock row: narrative           >    |
| Unlock row: Health sync         >    |
| Unlock row: exports             >    |
| Unlock row: sync                >    |
| Unlock row: widgets             >    |
| Unlock row: themes              >    |
+--------------------------------------+
| [        Continue (52pt)          ]   |  [Primary Button pinned]
| [        Explore features         ]  |  [Secondary Button]
+--------------------------------------+
```
**Component list citing _common-components.md §X.Y:** [Component: Standard Card §4.1], [Component: List Row §7.1], [Component: Primary Button §3.1], [Component: Secondary Button §3.2], [Component: Skeleton §12.4].
**Layout variants (≥1 for Medium/Dense):** Single-column holds at all widths; AX variant stacks confirmation facts vertically with zero truncation and keeps actions pinned (documented though Light density requires none).
Meaning-group cap note: three groups maximum held (confirmation / unlocks / leave).
Thumb-zone note: Continue pinned lower-middle above the home indicator; fallback is Explore plus system-back-backgrounds — no top-only action.
Link-color note: a single app-wide action color marks only interactive rows and buttons; plan facts and dates never borrow it.
A11y notes: touch target floor 44pt per `_app-wide-patterns.md §1.8`; body 4.5:1 and large/UI 3:1 per `_app-wide-patterns.md §1.3`; VoiceOver confirmation → rows → actions per `_app-wide-patterns.md §1.1`; Dynamic Type to 200% with wrapping per `_app-wide-patterns.md §1.2`; no animation beyond shimmer, static under Reduce Motion per `_app-wide-patterns.md §1.4`.
Entry: WF-013 Paywall purchase/restore success and WF-026 Paywall Entry trial-start — matching FS-019 §2. Exit: Continue → origin or WF-005 Today; Explore → WF-008 Insights; system back backgrounds, never into the paywall — matching FS-019 §2.
Source cites: UC-015 (purchase confirmation + feature unlock list) · EI-007 (paywall framed as continuation — this screen is the continuation arriving) · F-040 (Continue + Explore routing).
touch target row: confirmation read-only; unlock rows ≥44pt; Continue 52pt; Explore ≥44pt; 8pt spacing minimum.
