# WF-013 — Subscription Paywall

**Screen**: `WF-013`

**Design System**: VD-001 (derive) · Archetype: Action · Density: Medium

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-013 | FS-018 | UC-015 | EI-007 | F-038 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** On Today the mood instrument wins the first second and everything else stays quiet. WF-013 is a funnel screen, not the instrument, so the direction transfers as restraint: the plan comparison ledger dominates the first viewport per EI-007 (paywall framed as continuation after a value moment), the trial CTA answers it, and reassurance sits below the decision — never above the price. No countdown, no urgency theater, no chart competes.
- **Scan Trace mapping (direction attention law → this screen):** instrument + primary CTA > streak/teaser strip > tab bar > toolbar gear maps to: plan comparison + per-day math (#1) > trial terms + purchase CTA (#2) > trust reassurance rows (#3) > Close + restore persistence (#4). The 3-tab root (PRD §7.2: Today / History / Insights) is never replaced — this screen presents above it and returns to it.
- **Screen Value Contract restate:** Compare honestly once, commit money only inside the OS sheet, leave freely at any moment — a paywall that reads as the next step, not an ambush (PRD §8 position 18; Subscription & Paywall group).

## §B. Divergent Composition Concepts

Core screen (FS-018 counter-hypothesis rejects urgency theater; the money decision carries decision-complexity) → 3 structurally distinct concepts.

**Concept 1 — Comparison ledger + pinned decision bar.**
Structural axes: composition = single-scroll ledger (table rows for monthly / annual / lifetime with per-day math); interaction = select-row then pinned CTA; hierarchy = facts first, trial terms second, reassurance third; disclosure = all-at-once (nothing hides behind a default, EI-008 sibling framing); navigation = modal with persistent Close; mental-model = honest bill.
informed-by: FS-018 contract only (no visual precedent claimed).
differs-by: price-first ledger vs funnel (Concept 2) vs card-equal-weight (Concept 3); the decision bar never scrolls away.

**Concept 2 — Value-recap funnel ending in price.**
Structural axes: composition = short funnel (origin recap → free-vs-Premium lines → plans → trial CTA); interaction = read-down then decide; hierarchy = continuation first, price once at the end; disclosure = progressive (price appears after the recap); navigation = modal with Close on every beat; mental-model = continuation of the locked card that summoned it.
informed-by: `specs/moodtracker/references/visual-research/b3-guided-checkin/ANALYSIS.md` guided_07 paywall-as-last-step framing (personalization funnel terminating in a skippable paywall; plan-comparison row grammar).
differs-by: objection ordering adapted to an in-app paywall — the recap answers the origin (locked Insights card / gated Export PDF) instead of onboarding choices, trial fires only after value proof, and Close preserves lock states with no punishment.

**Concept 3 — Plan cards with inline math + trust accordion.**
Structural axes: composition = three equal selectable cards, each carrying its own per-day math and trial footnote inline; interaction = card-select with instant price-math update; hierarchy = plans equal weight, annual pre-selected; disclosure = layered (trust detail expands on demand, but the cancel-anytime row stays always visible — the exit path never hides behind a default); navigation = single-scroll modal; mental-model = picking a plan, not reading a bill.
informed-by: FS-018 contract only (no visual precedent claimed).
differs-by: equal-weight cards vs ledger-table (Concept 1) vs recap-funnel (Concept 2); trial terms live inside each card rather than in one shared block.

## §C. Low-Fi Structural Evidence

- **Concept 1 substance:** distinct in composition (ledger table) and navigation (pinned bar); neutrally described without urgency copy; faithful to EI-007 (continuation framing) and UC-015 (present / purchase / restore / manage) — restore persists quietly, Close always available. No imagery hero on this screen.
- **Concept 2 substance:** distinct in disclosure (progressive price-after-recap) and mental-model (continuation); neutral — the recap repeats only facts the origin already showed (locked card name, free-vs-Premium lines); faithful to UC-015 trial-after-value ordering and FS-018 §8 (comparison IMMEDIATE, trial CONTEXTUAL). No imagery hero on this screen.
- **Concept 3 substance:** distinct in hierarchy (equal cards) and interaction (select-with-inline-math); neutral — per-day math identical across cards, no discount theater; faithful to EI-007 and FS-018 §5 (select plan is local, charge happens only in the OS sheet). No imagery hero on this screen.
- **Fidelity note:** all three keep purchase disabled with an honest store-unreachable reason when offline, cached prices marked last-known, and silent stay-on-cancel — the FS-018 §7 behaviors no concept may drop.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-018 §8):**

| Element | Visibility | Rationale carried into prototype |
|---------|-----------|---------------------------------|
| Plan comparison + per-day math | IMMEDIATE | full facts first glance; hidden pricing is the refused dark pattern |
| Trial CTA | CONTEXTUAL | offered once a plan is understood, as the answer to comparison |
| Restore | SECONDARY | returning-payer recovery persists quietly |
| Trust reassurance | SECONDARY | cancel path + data promise calm after the facts, never before |
| Close | SECONDARY | exit dignity; a paywall you cannot leave is a trap |

**Prototyped candidates:** Concept 1 (ledger + pinned bar) and Concept 2 (recap funnel). Concept 3 carried as paper reference; its card-select interaction is covered by Concept 1's row-select path.

**State sequence:** P0 resting content (comparison + trial + reassurance per current entitlement) → P1 Loading on restore receipt-check only (skeleton over restore row appearing only past 200ms, capped ~5s → inline retry; purchase uses the OS sheet, no app spinner) → P2 Error inline note + retry on purchase/restore failure, origin content untouched → P3 offline cached-prices variant with purchase Disabled + honest reason.

**Task path (Concept 1, tappable path):**

1. Arrive from WF-008 Insights locked card (or WF-011 Settings subscription row, or WF-010 Export gated PDF row, or Settings restore path) — modal presents; comparison ledger visible; annual pre-selected.
2. Tap a plan row (tap; single-pointer native, no gesture) → row selected, per-day math updates inline.
3. Tap purchase CTA 52pt (tap; OS system sheet takes over) → confirm in sheet → WF-014 Success; cancel sheet → stay, selection kept, silence.
4. Tap restore line (tap) → receipt-check skeleton → found → WF-014 Success; none → honest none-found note + trial offer path.
5. Tap Close ≥44pt persistent (tap) → pop to origin, lock states unchanged.
6. Post-purchase manage row (tap) → OS subscription management terminal.

**Gesture / single-pointer equivalence:** no swipe, pinch, long-press, or drag is used on this screen — every action is a tap with a visible target, so pointer equivalence is native. Modal swipe-down dismiss maps to the same outcome as Close (pop to origin, locks unchanged). The OS sheet's own dismiss is OS-owned.

**Risks:** per-day math truncation at 200% text sizes (mitigation: wrapping rows, 16pt margins); purchase CTA confusion with restore (mitigation: restore as quiet text row, never a second button of equal weight); offline purchase attempts (mitigation: disabled CTA with stated reason, never silent).

## §E. Prototype Comparison + State Matrix

- **Concept 1 critique:** strongest facts-first fidelity; pinned CTA keeps the commit inside thumb reach on long scrolls; weakest on emotional continuity from the locked card.
- **Concept 2 critique:** strongest continuation framing (recap answers "why am I paying"); costs one extra scroll beat before price; recap must stay factual or it becomes persuasion theater.
- **Remove 30% result:** removing the trust reassurance block keeps both prototypes completable (compare → trial → buy → WF-014 Success) but raises abandonment risk for anxious readers; removing per-day math instead breaks the screen's reason to exist — math stays, reassurance compresses to two rows minimum.
- **Power User result:** a returning payer using restore completes in two taps on either prototype (restore → WF-014 Success); a VoiceOver power user lands on comparison first, CTA second, restore announced as persistent — both orders pass.
- **Comparison + recommendation:** recommend Concept 1 ledger as the approved base with Concept 2's origin-recap line grafted as a one-line header (locked-card name + free-vs-Premium pointer). Ledger wins on EI-007 honesty-per-glance; the recap line buys continuity without the funnel's extra beat.

**7-state table:**

| State | WF-013 rendering |
|-------|------------------|
| First Visit | comparison + trial terms + restore + Close, annual pre-selected, no urgency copy |
| Returning | same ledger; restore row carries returning-payer emphasis, selection remembered |
| Error | inline note + retry on purchase/restore failure; selection kept, origin untouched |
| Loading | receipt-check skeleton on restore row only; purchase uses OS sheet |
| Empty | not applicable as data-Empty (offer surface) — ledger always renders its plans |
| Success | purchase/restore success routes to WF-014 Success; this screen holds no success banner |
| Disabled | offline: cached prices marked last-known, purchase CTA disabled with honest reason |

**touch target audit (44–48 ladder):** plan rows ≥44pt; purchase CTA 52pt pinned above home indicator with verb + outcome label (names the trial it starts); restore ≥44pt; Close ≥44pt persistent; term links (privacy/terms) ≥44pt; manage-subscription ≥44pt; 8pt minimum spacing between tappables. Every tappable meets the 44pt floor (absolute 24px floor honored — chevrons and marker glyphs live inside ≥44pt rows, never as standalone targets); the money CTA exceeds it.

**Layout variant (Medium required):** Variant A — reference 390pt single-scroll ledger with pinned CTA. Variant B — compact 375pt: per-day math wraps to two lines, trust rows collapse into one progressive disclosure group, CTA still pinned; no horizontal overflow at either width.

## §F. UX Direction Gate

**Decision: Approve Concept 1 ledger + Concept 2 recap-line graft.** Key choices with research laws: (1) comparison-first hierarchy — Hick's law, three plans with per-day math keep decision time proportional to genuine options, never theater; (2) CTA pinned above home indicator in lower-middle reach — Fitts's law, the money commit travels the shortest thumb distance with a persistent Close fallback; (3) at most one IMMEDIATE block with ≤4 meaning groups — Cowan's 4-chunk limit, comparison / trial / reassurance / exit; (4) every tappable ≥44pt with 4.5:1 body text and 3:1 large-text/UI contrast — Apple HIG + WCAG AA via `_app-wide-patterns.md §1.8` and `§1.3`; (5) silent stay-on-cancel — Doherty threshold applied to trust, the sheet answers in its own time and the app never punishes backing out. "Judgment" alone was not used for any choice.
Archive: §B — three concepts compared, ledger approved with recap graft. §C — substance checks passed, no imagery hero. §D — two candidates prototyped, tap-only path with recovery intact. §E — ledger recommended after Remove-30% and Power-User passes.

## §G. Approved Wireframe

**Screen value sentence:** Arriving from a locked moment, the user compares three honest plans, starts a 7-day trial through the OS sheet, or leaves freely — nothing else happens here.
**Primary meaning and action:** The meaning is an honest bill; the action is start-trial-or-purchase for the selected plan (annual default), with restore as the quiet second path.
**Minimum evidence visible now:** Monthly / annual / lifetime rows with per-day math, 7-day trial terms (then billing, cancel path), restore line, persistent Close — the facts that decide money.
**Supporting and deferred information:** Cancel-anytime path, local-data promise recap, no-dark-pattern pledge, term links; OS subscription management lives outside the app (terminal, post-purchase state only).
**Dominant information carrier:** Text ledger rows (plan names, prices, per-day math) using ${type.headline} for plan names and ${type.body} for terms on ${surface.card} over ${surface.page}.
**Grouping map and relationship type:** Four meaning groups (≤4 cap held): comparison cluster + trial/purchase cluster + reassurance cluster + exit cluster; relationship is sequence-with-exit — read down, commit or leave at any point.
**Container inventory with justification:** Modal full-screen sheet over the 3-tab root (never replaces tabs; content clears the top safe area and Dynamic Island, CTA clears the home indicator): [Component: Nav Bar §1] modal variant with Close; [Component: Standard Card §4.1] comparison ledger; [Component: Primary Button §3.1] purchase CTA 52pt with verb + outcome label; [Component: List Row §7.1] plan rows, restore row, reassurance rows; [Component: Inline Error §8.3] purchase/restore notes; [Component: Skeleton §12.4] restore receipt-check (appears past 200ms, capped ~5s).
**Open-space role:** Breathing room isolates the per-day math as the focal value — the ledger sits alone in the first viewport while reassurance is pushed below the decision fold.
**Overload / long-content strategy:** Single scroll with the CTA pinned above the home indicator; reassurance compresses to two rows before any price fact is cut (Remove-30% rule).
**Empty-state value and next action:** No data-Empty exists (offer surface always renders); the nearest Empty-adjacent moment is restore-none-found → honest note plus trial offer path, never an error wall.
**Visual Hierarchy #1 → #4 (eye-priority order):** #1 plan comparison + per-day math → #2 trial terms + purchase CTA → #3 trust reassurance → #4 Close + restore persistence.
**Content Zones Map (A/B/C/D):** Action archetype — Zone A decision ledger (comparison), Zone B commitment (trial + CTA), Zone C reassurance discovery, Zone D utility exit (Close/restore/terms).
**ASCII layout with component references:**
```
+--------------------------------------+
| Modal Nav Bar: Close (left, >=44pt)  |  [Nav Bar modal]
| PAYWALL headline                     |
+--------------------------------------+
| Recap line (origin locked card)      |  Zone A header
| +----------------------------------+ |
| | Annual (selected) $/day math     | |  [List Row]
| | Monthly $/day math               | |  [List Row]
| | Lifetime one-time math           | |  [List Row]
| +----------------------------------+ |  [Standard Card]
| Trial terms body copy                |  Zone B
| [      Start trial CTA (52pt)     ]  |  [Primary Button pinned]
| Restore purchases (quiet text row)   |
+--------------------------------------+
| Cancel-anytime / data promise rows   |  Zone C [List Row]
| Privacy . Terms (text links)         |  Zone D
+--------------------------------------+
```
**Component list citing _common-components.md §X.Y:** [Component: Nav Bar §1], [Component: Standard Card §4.1], [Component: Primary Button §3.1], [Component: List Row §7.1], [Component: Inline Error §8.3], [Component: Skeleton §12.4].
**Layout variants (≥1 for Medium/Dense):** Variant A reference 390pt as drawn; Variant B compact 375pt with wrapped math and collapsed reassurance; both keep CTA pinned and touch targets ≥44pt.
Meaning-group cap note: four groups maximum held (comparison / trial-purchase / reassurance / exit).
Thumb-zone note: primary purchase CTA pinned lower-middle above the home indicator; fallback is the persistent Close plus origin return — no top-only action.
Link-color note: a single app-wide action color marks only interactive elements (plan selection, CTA, restore, term links); prices and body copy never borrow it.
A11y notes: touch target floor 44pt per `_app-wide-patterns.md §1.8`; body text contrast 4.5:1 and large-text/UI 3:1 per `_app-wide-patterns.md §1.3`; VoiceOver order question → control → evidence → chrome per `_app-wide-patterns.md §1.1`; Dynamic Type to 200% with wrapping rows per `_app-wide-patterns.md §1.2`; sheet motion crossfades under Reduce Motion per `_app-wide-patterns.md §1.4`.
Entry: WF-008 Insights locked card, WF-011 Settings subscription row, WF-010 Export gated PDF row, Settings restore path — matching FS-018 §2. Exit: purchase/restore success → WF-014 Success; Close → origin with locks unchanged; manage-subscription → OS terminal — matching FS-018 §2.
Source cites: UC-015 (present, purchase, restore, manage Premium; trial after value) · EI-007 (paywall after a value moment, framed as continuation) · F-038 (plan select + trial purchase + management).
touch target row: plan rows ≥44pt; purchase 52pt; restore ≥44pt; Close ≥44pt; term links ≥44pt; manage ≥44pt; 8pt spacing minimum.
