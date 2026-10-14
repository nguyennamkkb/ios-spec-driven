**Design System**: VD-001 (derive) — Archetype: Action — Density: Light

# WF-023 — Onboarding Goal Select (OB-5)

**Screen**: `WF-023`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-023 | FS-030 | UC-018 | EI-005 | F-028 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** first-run value lands before any ask — and this ask purchases the relevance of everything after it. The four goal cards dominate the first second; the per-goal insight preview proves the single answer reshapes insight copy, reminder defaults, and theme hints downstream.
- **Scan Trace mapping:** goal question → four answer cards (sleep / stress / therapy-prep / curiosity) → per-goal insight preview → Continue (armed with pick or curiosity default) → quiet Skip. Curiosity is a legitimate answer, never a dodge.
- **Screen Value Contract restate:** one question, one tap, zero keyboards — the tap-only rule keeps the funnel keyboard-free (free text belongs to the optional note branch); Continue is always enabled because the default fills when unpicked; Skip carries curiosity forward and never asks twice.

## §B. Divergent Composition Concepts

Supporting screen — 2 concepts, each with structural precedent cited.

**Concept B1 — Four choice-cards with live relevance preview.** Question on top, four large full-card-tappable cards stacked, miniature insight-sentence preview beside/beneath the hero showing the weekly sentence reshaping per goal, Continue + Skip pinned bottom. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_03 choice-cards). differs-by: commitment pacing (one-question-per-screen with an evidence preview attached vs bare choice-per-screen — the preview proves relevance before the tap). Structural axes: composition = card stack with attached evidence; disclosure = total (all four answers + preview visible); hierarchy = cards outrank preview outrank advance; navigation = pick-then-Continue linear.

**Concept B2 — Radio list with delayed preview.** Same question but answers as compact radio rows, insight preview revealed only after a pick (below the list), Continue in the nav bar. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_09 single-focal card over quiet context). differs-by: disclosure axis (preview-after-choice vs preview-with-choice — evidence as reward rather than as purchase argument). Structural axes: composition = form list; disclosure = progressive (preview gated on selection); hierarchy = list outranks hidden preview; navigation = select-to-reveal-then-confirm.

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by attached evidence — the relevance payoff is judgeable before answering, so personalizing feels like tending a planted garden; neutrality holds (no tokens beyond the closed alias set); EI-005 fidelity: the ask visibly purchases downstream relevance, which legitimizes asking this deep in the funnel; UC-018 fidelity: four listed values with curiosity default, goal typed as enum, Skip never re-asks.
- **Substance check B2:** distinct by gated evidence — compact and scannable, but the preview arrives after commitment, so it cannot motivate the undecided; neutrality holds; UC-018 fidelity holds structurally (same field, same default) while EI-005 fidelity weakens (proof follows the ask instead of preceding it).
- **Hero slot: AST-005 (role evidence, aspect 4:3, see wireframes/_asset-registry.md)** — four goal cards beside a reshaping insight preview strip; the value-proof element for the answering decision.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-030 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Goal cards | IMMEDIATE | four full-card tappables, Zone A in both concepts |
| Continue | CONTEXTUAL | armed with pick or curiosity default; pinned (B1) / nav bar (B2) |
| Skip | SECONDARY | quiet, valid, never interrogates |

**State sequence:** P0 resting (none selected, Continue armed with curiosity default) → P1 card tapped (selected ring, Continue armed with choice, preview reshapes in B1) → P2 Continue → WF-024 carrying goal → P3 Skip → WF-024 with curiosity default. No Loading, no failure (local selection state cannot fail); all taps carry touch target ≥44pt height, full-card tappable — no swipe or hold exists, so no single-pointer equivalent is owed.

**Task path (B1):** tap stress card → preview sentence reshapes → tap Continue → WF-024. Recovery: none needed; unpicked Continue still advances with default. **Task path (B2):** tap radio row → preview reveals → tap nav-bar Continue → WF-024.

**Risks:** B2 risks the curiosity answer reading as a dodge when rendered as a small last radio row (mitigation in B1: equal-weight cards); B1 risks vertical length at AX sizes (mitigation: cards compress to min 64pt, preview strip collapses beneath).

**Navigation targets named here:** WF-024 (Reminder Time), WF-022 (Value Reel via Back). No other WF id is referenced.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** evidence-before-answer converts the indifferent — the reader sees relevance purchased before personalization is spent. Cost: taller surface.
- **B2 critique:** compact and familiar as a form. Cost: radio rows shrink the tap targets toward the floor and gate the motivating evidence behind the very decision it should motivate.
- **Remove 30% result:** cutting the insight preview (cards only) removes the value proof for the answering decision — the preview stays; the cut lands on any per-card iconography, which carries no meaning here.
- **Power User result:** one tap on a card plus Continue under both concepts; B1's full-card targets are faster to hit one-handed than B2's rows.
- **Comparison + recommendation:** B1 is recommended — large tappable cards keep the funnel keyboard-free per the tap-only rule and the attached preview legitimizes the ask. B2 is archived as the compact-form alternative.

**7-state table:**

| State | WF-023 reading |
|-------|----------------|
| First Visit | none selected, preview shows neutral framing, Continue armed with curiosity default |
| Returning | back-navigation restores the prior pick (nothing preserved before this screen on first pass) |
| Loading | N/A — four static cards render synchronously |
| Empty | N/A — options always ship; unpicked is valid, not emptiness |
| Error | N/A — selection cannot fail; defaults cover every path |
| Success | resting content: question + 4 cards + preview + advance row |
| Disabled | N/A as control state — Continue never disabled (default fills); no option is ever disabled |

**touch target audit (touch-target row):** answer cards ≥44pt height full-card tappable; Continue 52pt; Skip ≥44pt; preview non-interactive; 44–48 ladder floor met per _app-wide-patterns.md §1.8.

**Layout variant (≥1):** AX5 / SE 375pt — cards stack full-width at min height, preview strip moves beneath the hero, advance row pinned above home indicator; Dynamic Type to 200% per _app-wide-patterns.md §1.2.

## §F. UX Direction Gate

- **Approve B1 (choice-cards with attached relevance preview, pinned advance).** Key choices and their laws: (1) four large cards instead of radio rows — Fitts (law: Fitts), full-card targets serve one-handed day-zero thumbs; (2) preview attached before choice, not gated after — Gestalt proximity (law: Gestalt), payoff read beside the question it justifies; (3) Continue always enabled with curiosity default — Hick (law: Hick), momentum never pays a decision tax; (4) curiosity as equal-weight card — WCAG + Apple HIG operability (law: Apple HIG), a legitimate answer is tappable at the same 44pt floor as the others. "Judgment" alone decided nothing.
- **Archive §B:** two concepts tested (evidence-attached cards vs gated-preview radio list); B1 approved.
- **Archive §C:** B1's pre-choice preview legitimizes the ask; B2 archived for motivating after commitment.
- **Archive §D:** IMMEDIATE cards / CONTEXTUAL Continue / SECONDARY Skip verified with default-fill advance.
- **Archive §E:** B1 wins on tap-only funnel speed; preview kept over iconography under remove-30%.

## §G. Approved Wireframe

Screen value sentence: Answer one question in one tap — and see exactly what that answer buys you everywhere downstream.

Primary meaning and action: the goal question is the screen; picking a card (or accepting the default) is its only decision.

Minimum evidence visible now: question, four answer cards, per-goal insight preview strip, Continue, Skip.

Supporting and deferred information: reminder-time and theme consequences of the goal are deferred to WF-024/WF-025 (the preview hints, never specifies); free-text goals live in the note branch, never here.

Dominant information carrier: the four choice cards on ${surface.card} with ${text.primary} labels — Hero slot AST-005, role evidence, aspect 4:3, preview strip attached.

Grouping map and relationship type: question groups the four cards (proximity — one question, four answers); preview grouped beside the hero (proximity — evidence of relevance); advance row separated by open space (continuation — confirmation after choice).

Container inventory with justification: question card [Component: Standard Card §4.1]; four answer cards [Component: Outlined Card §4.3] with selected ring state; preview strip [Component: Image §10.2]; Continue [Component: Primary Button §3.1]; Skip [Component: Secondary Button §3.2]; chain progress [Component: Page Indicator §11.2].

Open-space role: open space between preview and advance row marks the choice/confirmation boundary — the reader finishes judging relevance before finding Continue.

Overload / long-content strategy: four-card maximum is the contract — no fifth card, no scrolling at reference sizes; at AX sizes cards hold min height and the preview collapses beneath.

Empty-state value and next action: no Empty state (options always ship); the nearest analog is unpicked, whose next action is Continue with the curiosity default.

Visual Hierarchy #1 → #4 (eye-priority order): #1 goal question + cards, #2 insight preview, #3 Continue, #4 Skip.

Content Zones Map (A/B/C/D): Action archetype — Zone A question + cards, Zone B preview engagement, Zone C downstream-hint spillover allowed, Zone D Skip utility.

ASCII layout with component references:

```text
+----------------------------------+
| < Back   (OB-5)     [PageIndicator|
| What brings you here?            |
| +------------------------------+ |
| | [AST-005 preview strip]      | |
| +------------------------------+ |
| | (*) Sleep better      [44pt] | |
| | ( ) Stress less       [44pt] | |
| | ( ) Therapy prep      [44pt] | |
| | ( ) Just curious      [44pt] | |
| +------------------------------+ |
| [ Continue ]          (52pt, pin)|
|  Skip                  (44pt min)|
+----------------------------------+
```

Component list citing _common-components.md §X.Y: [Component: Standard Card §4.1]; [Component: Outlined Card §4.3]; [Component: Image §10.2]; [Component: Primary Button §3.1]; [Component: Secondary Button §3.2]; [Component: Page Indicator §11.2].

Layout variants (≥1 for Medium/Dense): Light density ships one variant — SE 375pt / AX5: cards full-width stacked at min height, preview strip beneath hero, advance pinned; Dynamic Type to 200% with no clipping per _app-wide-patterns.md §1.2.

Meaning-group cap note: 4 meaning groups (question, cards, preview, advance) — at the ≤4 cap, none added.

Thumb-zone note: cards fill the natural thumb sweep with full-card touch targets; Continue pinned lower-middle at 52pt; the B2 nav-bar Continue was rejected for leaving the thumb zone.

Link-color note: single app-wide action color only on Continue, Skip, and selected-ring accent; unselected cards never borrow it per _common-components.md §16.

A11y notes: card touch targets ≥44pt height per _app-wide-patterns.md §1.8; text contrast 4.5:1 / large+UI 3:1 per _app-wide-patterns.md §1.3; Dynamic Type to 200% per _app-wide-patterns.md §1.2; VoiceOver order question → cards → preview → Continue → Skip per _app-wide-patterns.md §1.1; selection pairs ring with label change, never color alone. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), layout reflow per §4, VoiceOver rules per §9.

Entry/exit: entry WF-022 Continue; exit Continue → WF-024 carrying goal, Skip → WF-024 with curiosity default, Back → WF-022 — matches FS-030 §2.

Source cites: Source UC-018, Source EI-005, Owner F-028 (Skip path F-032 secondary).

Visible CTA copy (verb + result, realizing the FS-030 actions with identical trigger/enabled/success): Continue renders as "Set reminder time" (advances carrying the goal); Skip renders as "Skip to Today" (carries the curiosity default). Per apple-design-iphone §5 and mobile-ux-fundamentals §5.1, no bare "Continue" label ships without its result.

touch target row: cards ≥44pt height full-card tappable, Continue 52pt, Skip ≥44pt — 44–48 ladder floor met on every tappable (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; positional thresholds per §4).
