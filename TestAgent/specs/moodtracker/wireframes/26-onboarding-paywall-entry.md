**Design System**: VD-001 (derive) — Archetype: Action — Density: Light

# WF-026 — Onboarding Paywall Entry (OB-8)

**Screen**: `WF-026`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-026 | FS-033 | UC-015 | EI-005 | F-031 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** the paywall appears only after a value moment, framed as continuation. The trial proposition — the reader's own setup (saved entry, chosen hour, tasted theme) gathered as the foundation Premium deepens — wins the first second; prices are read only after continuity evidence lands. Trial terms (7 days, billing after, cancel path) sit in body copy, never footnoted away.
- **Scan Trace mapping:** setup-recap proposition → plan rows with per-row trial math → Start trial in the lower-middle thumb zone → restore line → Skip/Close held as a first-class equal citizen. Declining is a decision the screen respects, never a corner it hides; no urgency copy anywhere.
- **Screen Value Contract restate:** the funnel's only money moment — compare, start trial, restore, or decline; Start trial opens the OS sheet (cancel stays silent with selection kept); Skip lands on Done with free tier intact and the offer resumable later; restore checks the receipt and routes to Success when history exists.

## §B. Divergent Composition Concepts

Core screen — 3 concepts, each with structural precedent cited, described neutrally.

**Concept B1 — Continuation recap with plan comparison.** Setup-recap hero on top (entry + hour + theme gathered), plan rows (monthly/annual/lifetime) with trial math beneath, Start trial pinned bottom, restore line + Skip/Close as quiet text actions. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_07 paywall-as-last-step-with-skip). differs-by: proposition subject (the reader's own funnel artifacts as the foundation vs generic feature list — continuity evidence precedes price). Structural axes: composition = evidence-over-offer stack; disclosure = total (proposition, plans, trial facts, restore, Skip all visible); hierarchy = recap outranks plans outranks trial CTA outranks Skip; navigation = decide-on-surface linear.

**Concept B2 — Plan-first comparison.** Plan rows lead the surface with trial math dominant; the proposition condenses to a two-line header; Start trial + restore + Skip pinned bottom in the same order as B1. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_07 paywall-as-last-step-with-skip). differs-by: ordering axis (price-led comparison vs evidence-led continuation — math first, story second). Structural axes: composition = comparison table with condensed header; disclosure = total; hierarchy = plan math outranks proposition; navigation = decide-on-surface linear.

**Concept B3 — Staged commitment via sheet.** Proposition alone on the surface with plan choice opening in a bottom sheet; Start trial lives inside the sheet beside restore; Skip stays on the surface. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_04 value-before-ask ordering). differs-by: disclosure axis (plan math gated in a sheet vs co-visible — commitment staged across two surfaces). Structural axes: composition = surface-plus-sheet; disclosure = staged (price hidden until sheet opens); hierarchy = proposition outranks a hidden offer; navigation = open-sheet-then-decide (two steps).

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by continuity evidence — a reader who sees their setup continued understands exactly what money extends, which makes skipping safe and starting confident; neutrality holds (no tokens beyond the closed alias set); EI-005/EI-007 fidelity: value proof precedes the ask and the offer reads as continuation; UC-015 fidelity: skippable trial after all value proof per the accepted override, trial terms in body copy, restore always present.
- **Substance check B2:** distinct by math-first ordering — fastest for price-led comparers; neutrality holds; UC-015 fields identical while EI-007 fidelity is thinner (price precedes the continuity story that justifies it).
- **Substance check B3:** distinct by staged disclosure — calmest surface; neutrality holds; UC-015 fidelity holds on elements while the sheet hides the plan math the comparison decision needs, adding a step to the funnel's most scrutinized moment.
- **Hero slot: AST-008 (role evidence, aspect 4:3, see wireframes/_asset-registry.md)** — saved entry, bell, and theme swatch gathered as the Premium foundation; the value-proof element for the trial decision.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-033 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Trial proposition (their setup, deepened) | IMMEDIATE | Zone A hero in B1/B3; condensed header in B2 |
| Plan rows + trial math | CONTEXTUAL | co-visible (B1/B2) / sheet-gated (B3) |
| Start trial | CONTEXTUAL | pinned bottom (B1/B2) / inside sheet (B3) |
| Restore | SECONDARY | quiet line in all concepts |
| Skip | SECONDARY | equal-citizen text action in all concepts |

**State sequence:** P0 resting (annual default selected, trial math shown) → P1 plan row tapped (selection + math update) → P2 Start trial → OS sheet → success WF-014 / silent cancel stays with selection kept → P3 Skip/Close → WF-027 free intact → P4 Restore → receipt check shimmer → WF-014 or honest note → P5 offline (proposition from cache, prices last-known, trial/purchase disabled with store-unreachable reason). All controls are taps with touch target ≥44pt (rows, Start trial 52pt, restore/Skip 44pt); the OS sheet is system-owned; no swipe, hold, or drag exists, so no single-pointer equivalent is owed beyond the tap itself per WCAG SC 2.5.1 (mobile-ux-fundamentals §8).

**Task path (B1):** tap annual → trial math updates → tap Start trial → OS sheet → WF-014. Recovery: sheet cancel stays silent with selection kept; restore failure shows inline Retry with funnel unaffected; restore-none-found shows honest note with trial still armed. **Task path (B3):** tap plan → sheet → Start trial → OS sheet (one extra step).

**Risks:** B3 risks hiding plan math behind a sheet at the exact moment scrutiny peaks; B2 risks price-first reading tripping the tollbooth reflex the override exists to avoid; B1 risks vertical length at AX sizes (mitigation: recap compresses to three checklist rows, trial terms wrap, actions pinned).

**Navigation targets named here:** WF-027 (Done via Skip/trial-complete routing), WF-014 (Success via trial/restore), WF-013 (full paywall for the resumable offer), WF-025 (Theme Teaser via Back). No other WF id is referenced.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** continuity evidence converts the convinced and retains the declined — the recap makes both starting confident and skipping safe. Cost: tallest surface of the three.
- **B2 critique:** fastest comparison for price-led readers. Cost: math before story weakens the continuation framing the value-moment rule requires.
- **B3 critique:** calmest first viewport. Cost: gating plan math behind a sheet taxes the comparison the screen exists to host, and sheet-plus-OS-sheet stacks two overlays (mobile-ux-fundamentals §5: no stacked sheets).
- **Remove 30% result:** cutting the recap hero (plans only) removes the value proof for the trial decision — the hero stays; the cut lands on per-row decorative markers, keeping trial math per row.
- **Power User result:** returning payers tap Restore in one tap under all concepts; trial starters decide in plan-tap + Start-trial under B1/B2 versus three steps under B3.
- **Comparison + recommendation:** B1 is recommended — evidence-led continuation with co-visible math satisfies the accepted UC-015 override without stacking surfaces. B2/B3 are archived as the math-first and staged alternatives.

**7-state table:**

| State | WF-026 reading |
|-------|----------------|
| First Visit | arrival from Theme Teaser: recap reflects the reader's own funnel artifacts |
| Returning | re-entry (e.g., after sheet cancel) restores plan selection; Skip path unchanged |
| Loading | receipt-check shimmer on restore only; trial uses the OS sheet |
| Empty | N/A — offer surface, never data-dependent |
| Error | restore failure → inline note + Retry; sheet cancel is silent, never an error; offline disables purchase with honest reason |
| Success | resting content: proposition + plans + Start trial + restore + Skip, no urgency copy |
| Disabled | offline: trial/purchase disabled with store-unreachable reason; Restore always enabled |

**touch target audit (touch-target row):** plan rows ≥44pt, Start trial 52pt, restore/Skip ≥44pt, term links ≥44pt; proposition non-interactive; 44–48 ladder floor met per _app-wide-patterns.md §1.8 (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; positional thresholds per §4; bottom CTA sized up per the 12mm lower threshold).

**Layout variant (≥1):** AX5 / SE 375pt — recap compresses to three rows, plan rows full-width, trial math wraps, Start trial + Skip pinned above home indicator; Dynamic Type to 200% per _app-wide-patterns.md §1.2.

## §F. UX Direction Gate

- **Approve B1 (continuation recap with co-visible plan comparison, pinned trial + equal Skip).** Key choices and their laws: (1) reader's-own-setup recap as the dominant carrier — Gestalt similarity/proximity (law: Gestalt), money extends a setup already owned; (2) plan math co-visible, never sheet-gated — Hick (law: Hick), comparison completes on one surface without stacking sheets; (3) Start trial pinned lower-middle with silent-cancel recovery — Fitts + Doherty (laws: Fitts, Doherty), commitment in thumb reach with zero penalty for backing out; (4) Skip as equal citizen, restore always present — WCAG understandable + EI-009 proportionality (law: WCAG), declining stays dignified and money moves only through the OS sheet; (5) trial facts in body copy at 4.5:1 — WCAG contrast (law: WCAG), terms never footnoted away. "Judgment" alone decided nothing.
- **Archive §B:** three concepts tested (continuation recap vs plan-first vs sheet-staged); B1 approved.
- **Archive §C:** B1's continuity evidence makes starting confident and skipping safe; B2/B3 archived for price-first reading and stacked sheets.
- **Archive §D:** IMMEDIATE proposition / CONTEXTUAL plans+trial / SECONDARY restore+Skip verified with silent-cancel and inline-retry recovery.
- **Archive §E:** B1 wins on the override contract; recap kept over row markers under remove-30%.

## §G. Approved Wireframe

Screen value sentence: Continue the setup you just built — see exactly what Premium deepens — then start a trial, restore, or decline with equal dignity.

Primary meaning and action: the continuation decision is the screen; Start trial, Restore, and Skip are its three coequal outcomes.

Minimum evidence visible now: setup-recap hero, plan rows with per-row trial math, trial terms in body copy, Start trial, restore line, Skip/Close.

Supporting and deferred information: full subscription management (cancel, renew, receipts) is deferred to system settings and the later paywall (WF-013 path); feature-deep detail waits behind Premium, never sold twice here.

Dominant information carrier: the setup-recap proposition on ${surface.section} with plan rows on ${surface.card} in ${text.primary} and ${text.secondary} math — Hero slot AST-008, role evidence, aspect 4:3.

Grouping map and relationship type: recap groups entry + hour + theme (proximity + similarity — one owned setup); each plan row groups price with its trial math (proximity — quantified offer); actions separated by open space (continuation — commitment after comparison).

Container inventory with justification: recap hero illustration [Component: Image §10.2]; plan rows [Component: List Row §7.1]; Start trial [Component: Primary Button §3.1]; restore + Skip text actions [Component: Secondary Button §3.2]; term links (44pt text actions); receipt-check shimmer [Component: Skeleton §12.4]; chain progress [Component: Page Indicator §11.2].

Open-space role: open space between plans and Start trial marks the comparison/commitment boundary — the eye finishes math before finding the money tap.

Overload / long-content strategy: recap compresses to checklist rows first, then trial terms wrap; plans never paginate (three rows maximum); actions stay pinned at every size.

Empty-state value and next action: no Empty state (offer surface, never data-dependent); the nearest analog is restore-none-found, whose next action is the still-armed trial path.

Visual Hierarchy #1 → #4 (eye-priority order): #1 setup recap, #2 plan rows + trial math, #3 Start trial, #4 restore + Skip.

Content Zones Map (A/B/C/D): Action archetype — Zone A recap hero, Zone B plans + trial engagement, Zone C trial-terms spillover allowed in body copy, Zone D restore/Skip utility.

ASCII layout with component references:

```text
+----------------------------------+
| X Close  (OB-8)     [PageIndicator|
| +------------------------------+ |
| | [AST-008 setup foundation]   | |
| | entry + hour + theme gathered| |
| +------------------------------+ |
| Premium deepens what you built   |
| (o) Annual — 7d free, then/yr    |
| ( ) Monthly — 7d free, then/mo   |
| ( ) Lifetime — pay once   [44pt] |
| Trial facts in body copy here    |
| [ Start free trial ]  (52pt, pin)|
|  Restore               (44pt)    |
|  Continue with free    (44pt)    |
+----------------------------------+
```

Component list citing _common-components.md §X.Y: [Component: Image §10.2]; [Component: List Row §7.1]; [Component: Primary Button §3.1]; [Component: Secondary Button §3.2]; [Component: Skeleton §12.4]; [Component: Page Indicator §11.2].

Layout variants (≥1 for Medium/Dense): Light density ships one variant — SE 375pt / AX5: recap three rows, plans full-width, math wraps, actions pinned; Dynamic Type to 200% with no clipping per _app-wide-patterns.md §1.2.

Meaning-group cap note: 4 meaning groups (recap, plans, trial CTA, restore/Skip) — at the ≤4 cap, none added.

Thumb-zone note: Start trial pinned lower-middle at 52pt in the green zone per mobile-ux-fundamentals §4; Close stays reachable one-handed throughout; no top-placed money commit.

Link-color note: single app-wide action color only on Start trial, restore, Skip, and term links; recap and math never borrow it per _common-components.md §16.

Visible CTA copy (verb + result, realizing the FS-033 actions with identical trigger/enabled/success): Start trial renders as "Start free trial"; Skip/Close renders as "Continue with free"; Restore renders as "Restore purchases". Per apple-design-iphone §5 and mobile-ux-fundamentals §5.1, no bare label ships without its result.

A11y notes: rows ≥44pt, Start trial 52pt, restore/Skip ≥44pt per _app-wide-patterns.md §1.8; trial terms in body copy at 4.5:1, large+UI 3:1 per _app-wide-patterns.md §1.3; Dynamic Type to 200% per _app-wide-patterns.md §1.2; VoiceOver order recap → plans → trial facts → Start trial → restore → Skip per _app-wide-patterns.md §1.1; selection pairs ring with math update, never color alone. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), layout reflow per §4, VoiceOver rules per §9.

Entry/exit: entry WF-025 Apply/Skip (value proof precedes by chain position); exit Start trial → OS sheet → WF-014 on success, Skip/Close → WF-027 with free tier intact and offer resumable, Restore → receipt check → WF-014 or honest note, Back → WF-025 with theme intact — matches FS-033 §2.

Source cites: Source UC-015, Source EI-005 (EI-007/EI-009 support continuation framing and proportional confirmation), Owner F-031 (Restore F-039 and Skip F-032 secondary).

touch target row: plan rows ≥44pt, Start trial 52pt, restore/Skip ≥44pt, term links ≥44pt — 44–48 ladder floor met on every tappable (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; positional thresholds per §4).
