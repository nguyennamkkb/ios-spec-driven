**Design System**: VD-001 (derive) — Archetype: Management — Density: Light

# WF-020 — Widget Config

**Screen**: `WF-020`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-020 | FS-025 | UC-014 | EI-001 | F-036 | Management |

- **First Glance restate (Concept-A Thumb Instrument):** the single daily action dominates its surface and nothing shares the first viewport with it. On this management screen the "action" is the widget-shape decision itself: the two honest size options win the first second, lock labels stay quiet, and the Done handoff sits below the decision, never above it.
- **Scan Trace mapping:** headline question → option card A (small, with miniature preview + binding line) → option card B (large, with miniature preview + binding line, or honest lock) → Done pinned in the lower-middle thumb zone → nav chrome.
- **Screen Value Contract restate:** choose the widget's shape and check-in binding in at most two taps (pick, Done), with tap behavior stated inline where the size is chosen; free tier honestly locks larger sizes without hiding them; preview tap routes to Today for streak verification (F-037 path is preview-only, owned by FS-005).

## §B. Divergent Composition Concepts

Supporting screen — 2 concepts (comparison grammar vs stepped disclosure; not reskins).

**Concept B1 — Comparison cards, inline binding.** One scrolling column: headline, then two full-width option cards stacked vertically, each card carrying its own live miniature preview plus its binding sentence inside the same card border. Done pinned above the home indicator. Structural axes: composition = side-by-side-comparison collapsed to a single column; disclosure = everything visible at once (no progressive reveal); hierarchy = the two cards are peers, decision by juxtaposition; navigation = single surface, no steps.

**Concept B2 — Size-first stepped disclosure.** Top segmented size switch (Small / Medium / Large, locked ones present but de-emphasized), then a single detail panel below that swaps preview + binding text per the active size, then Done in the nav bar as a text commit. Structural axes: composition = selector-plus-detail (master/detail on one screen); disclosure = progressive (binding revealed per selection); hierarchy = size choice outranks content preview; navigation = select-then-confirm within one surface, commit owned by chrome rather than content.

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by simultaneous comparison — both shapes and both behaviors are judgeable without any selection act; neutrality holds (no token, no imagery, no size value beyond the 44pt touch target floor and 16pt margins already fixed upstream); EI-001 fidelity: the shape decision dominates the viewport, lock text never bids for attention; UC-014 fidelity: the 2-tap budget (pick + Done) is visible in the structure.
- **Substance check B2:** distinct by progressive disclosure — only the active size's binding is stated, trading juxtaposition for focus; neutrality holds (same floors, no styling); EI-001 fidelity is weaker (the segmented switch shares glance weight with the detail panel) but UC-014 fidelity holds because selection applies on tap with no staging.
- **No hero slot on this screen:** FS-025 §3 carries no `imagery` sub-line (miniature previews are live in-app renders, not produced assets), so no AST row is cited here.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-025 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Size + content choice | IMMEDIATE | top of surface in both concepts; never below the fold at 390pt |
| Check-in binding | CONTEXTUAL | B1: inside each card; B2: inside the detail panel only |
| Done | CONTEXTUAL | B1: pinned bottom row; B2: nav-bar commit |

**State sequence:** P0 resting (small selected by default for free tier, binding stated) → P1 alternate selected (large preview swaps, lock note appears when tier-locked) → P2 Done tapped (OS gallery intent fires) → P3 preview tapped (Today opens with today state). No Loading state exists (synchronous tier read); no gesture beyond tap exists, so no single-pointer equivalent is owed — every control is already a tap with a touch target ≥44pt.

**Task path (B1):** tap large card (selection applies immediately, binding line updates) → tap Done (gallery intent). Recovery: locked-size tap → honest Premium note + paywall path, small option intact, no dead end. **Task path (B2):** tap Medium segment → detail panel swaps → tap Done in nav bar. Recovery identical.

**Risks:** B2 risks the nav-bar Done being missed one-handed — prototype carries a reachability fallback: one logical commit (same gallery intent, same enabled condition) with two access points, nav-bar Done plus a bottom Done rendered for one-handed reach, so the primary commit still lands lower-middle per mobile-ux-fundamentals §4 green zone; B1 risks vertical length at AX sizes (mitigation: previews are non-interactive miniatures that compress before text wraps).

**Navigation targets named here:** WF-011 (Settings, entry + Done return), WF-005 (Today, preview route). No other WF id is referenced.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** juxtaposition serves the glance job — installers compare shapes the way they will compare placements. Cost: longer surface; lock text must stay inside the losing card so it never reads as a third option.
- **B2 critique:** focus serves low-energy choosers — one binding sentence at a time. Cost: the hidden binding of the unselected size can surprise after install; the nav-bar commit strains the thumb zone.
- **Remove 30% result:** cutting the miniature previews (text-only option rows) destroys the shape-plus-job judgment the screen exists for — previews stay; the cut lands instead on any explanatory prose above the headline.
- **Power User result:** a returning Premium user re-picks size in two taps under both concepts; B1 is faster because no segment-then-read cycle intervenes.
- **Comparison + recommendation:** B1 is recommended — it keeps binding where the size is chosen (FS §3 contract) with zero hidden state, and its pinned Done honors the commit-after-choice discipline. B2 is archived as the focus alternative.

**7-state table:**

| State | WF-020 reading |
|-------|----------------|
| First Visit | free-tier default: small selected, binding stated, large honestly locked |
| Returning | Premium returner sees prior size preselected, both choosable |
| Loading | N/A — synchronous tier read; no shimmer is drawn |
| Empty | N/A — options always exist; locks are states, not absence |
| Error | locked-size tap → honest Premium note + paywall path (FS §7), small intact |
| Success | Done fires the OS gallery intent for the chosen configuration |
| Disabled | locked sizes de-emphasized with text labels, never bidding as options |

**touch target audit (touch-target row):** option rows ≥44pt, binding rows ≥44pt, Done row ≥44pt; previews non-interactive (no touch target owed); 44–48 ladder applied with 44pt as the floor per _app-wide-patterns.md §1.8.

**Layout variant (≥1):** AX5 / 375pt SE — cards stack full-width, previews shrink before text, Done stays pinned above the home indicator; Dynamic Type to 200% reflows vertically with no clipping per _app-wide-patterns.md §1.2.

## §F. UX Direction Gate

- **Approve B1 (comparison cards, inline binding, pinned Done).** Key choices and their laws: (1) binding stated inside each card — Gestalt proximity (law: Gestalt), behavior read where shape is judged; (2) pinned Done after the choice set, never before — Fitts (law: Fitts), the commit sits in the lower-middle thumb reach; (3) locked sizes visible but de-emphasized — WCAG non-color distinction with text labels (law: WCAG), never color-alone; (4) two options only, no settings maze — Hick (law: Hick), decision time stays inside the 2-tap installation budget. "Judgment" alone decided nothing.
- **Archive §B:** two concepts tested (comparison cards vs stepped selector-detail); B1 approved.
- **Archive §C:** B1 keeps simultaneous shape-plus-job judgment with zero hidden binding; B2 archived for hiding the unselected binding.
- **Archive §D:** visibility IMMEDIATE choice / CONTEXTUAL binding+Done verified on the B1 task path with locked-size recovery.
- **Archive §E:** B1 wins juxtaposition over focus; remove-30% keeps previews; power-user path stays two taps.

## §G. Approved Wireframe

Screen value sentence: Pick the widget shape whose glance job matches its placement, knowing exactly what each tap will do, then hand off to the OS gallery.

Primary meaning and action: the size-plus-content decision is the screen; Done is its only commit.

Minimum evidence visible now: two option cards each with live miniature preview, binding sentence, lock state where tier-locked; pinned Done.

Supporting and deferred information: Premium upsell detail is deferred to the paywall path (only a note + path here); streak data itself lives on WF-005, not here.

Dominant information carrier: the option cards (comparison pair), carried on ${surface.card} with ${text.primary} headlines and ${text.secondary} binding lines.

Grouping map and relationship type: headline groups the pair (proximity); each card groups its preview with its binding (proximity + similarity); Done separated by open space as commit-after-choice (continuation).

Container inventory with justification: nav bar with Back to Settings [Component: Nav Bar §1]; two option cards [Component: Standard Card §4.1]; Done primary action [Component: Primary Button §3.1]; honest lock note inline [Component: Inline Success §8.4] used as a neutral note pattern, never as celebration.

Open-space role: open space between the card pair and Done marks the decision/commit boundary — the eye finishes judging before it finds the handoff.

Overload / long-content strategy: no overload path — two cards plus one commit fit 390pt; at AX sizes previews compress first, then text wraps, never clips.

Empty-state value and next action: no Empty state exists (options always ship); the nearest analog is all-locked-except-small, whose next action is Done on the small widget.

Visual Hierarchy #1 → #4 (eye-priority order): #1 option-card pair (shape + preview), #2 binding sentences, #3 locked-size honest note, #4 Done commit.

Content Zones Map (A/B/C/D): Management archetype — Zone A choice pair, Zone B binding evidence per card, Zone D Done commit; no Zone C discovery content (nothing to discover on a two-option config).

ASCII layout with component references:

```text
+----------------------------------+
| < Back      Widget          [Nav]|
| Choose your widget               |
| +--------------+                 |
| | [Preview S]  | Small — check in|
| | streak glance| from home.      |
| | (*) SELECTED | [touch target 44]|
| +--------------+                 |
| +--------------+                 |
| | [Preview L]  | Large — full    |
| | shortcut     | Premium note    |
| | (locked lbl) | [touch target 44]|
| +--------------+                 |
|                                  |
| [ Done — Add Widget ]  (pinned)  |
+----------------------------------+
```

Component list citing _common-components.md §X.Y: [Component: Nav Bar §1]; [Component: Standard Card §4.1]; [Component: Primary Button §3.1]; [Component: List Row §7.1] for option rows; [Component: Inline Success §8.4] for the honest lock note pattern.

Layout variants (≥1 for Medium/Dense): Light density ships one variant — 375pt SE / AX5: cards full-width stacked, previews compress before text wraps, Done pinned above home indicator; Dynamic Type to 200% with no truncation per _app-wide-patterns.md §1.2.

Meaning-group cap note: 3 meaning groups (headline, card pair, Done) — within the ≤4 cap.

Thumb-zone note: primary CTA Done sits lower-middle in thumb reach with full-width 44pt-plus touch target; the B2 nav-bar commit was rejected for violating this.

Link-color note: single app-wide action color only on Done and the paywall-path text action; lock labels never use it (per _common-components.md §16).

A11y notes: every touch target ≥44pt per _app-wide-patterns.md §1.8; body text contrast 4.5:1 and large/UI 3:1 per _app-wide-patterns.md §1.3; Dynamic Type to 200% reflow per _app-wide-patterns.md §1.2; VoiceOver order headline → option cards → lock note → Done per _app-wide-patterns.md §1.1; lock state pairs de-emphasis with a text label, never color alone. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), layout reflow per §4, VoiceOver and gesture-equivalent rules per §9/§8.

Entry/exit: entry WF-011 widget row (plus OS deeplink with size hint); exit Done → WF-011, preview tap → WF-005 with today state; Back pops to Settings with choices applied on selection — matches FS-025 §2.

Source cites: Source UC-014, Source EI-001, Owner F-036 (Source EI-006 supports the no-typing discipline).

Visible CTA copy (verb + result, realizing the FS-025 Confirm widget action with identical trigger/enabled/success): Done renders as "Add Widget"; the locked-size note path renders as a text action naming the paywall destination. Per apple-design-iphone §5 and mobile-ux-fundamentals §5.1, no bare "OK/Done" label ships without its result.

touch target row: option rows ≥44pt, binding rows ≥44pt, Done ≥44pt — 44–48 ladder floor met on every tappable (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; positional thresholds per §4).
