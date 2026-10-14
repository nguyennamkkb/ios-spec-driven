**Design System**: VD-001 (derive) — Archetype: Action — Density: Light

# WF-025 — Onboarding Theme Teaser (OB-7)

**Screen**: `WF-025`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-025 | FS-032 | UC-018 | EI-005 | F-030 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** a taste of ownership this late in the funnel rewards persistence before the paywall ask. The live wash is the decision surface — the reader's own chrome changes under the finger, so tasting and choosing are one gesture, and the System default stays a genuine preference for the indifferent.
- **Scan Trace mapping:** taste question → 3 swatch cards (System / Light / Dark, goal-hint preselected where applicable) with the wash playing live across the screen chrome → Apply/Keep + Skip pinned bottom. Skip keeps System and never asks again in-funnel; the full registry waits on the Theme screen.
- **Screen Value Contract restate:** 3 swatches maximum, preview-and-keep with instant reversible effect — distinct from the full Theme Picker's registry; apply failure reverts silently and advances anyway because taste must never block the funnel.

## §B. Divergent Composition Concepts

Supporting screen — 2 concepts, each with structural precedent cited.

**Concept B1 — Live-wash tasting surface.** Swatch choice plays the wash across this very screen's chrome instantly; Apply confirms the tasted wash in place; Skip keeps System. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_03 choice-cards). differs-by: effect coupling (effect visible at decision time on the same surface vs choice-then-effect — tasting and deciding share one gesture). Structural axes: composition = decision-surface-as-preview; disclosure = total (wash visible with every tap); hierarchy = effect outranks cards outranks Apply; navigation = taste-then-Apply linear.

**Concept B2 — Static name list with delayed effect.** Three named rows (no live wash); the effect applies only after Apply and is seen on the next screen. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_09 single-focal card over quiet context). differs-by: feedback timing (effect shown after Apply on the next screen vs effect shown per tap on this screen). Structural axes: composition = option list; disclosure = staged (effect not shown until committed); hierarchy = names outrank an unseen effect; navigation = choose-then-verify.

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by reversibility demonstrated, not promised — each tap is risk-free play the indifferent can enjoy, which converts readers who arrived not caring about appearance; neutrality holds (no tokens beyond the closed alias set); EI-005 fidelity: the ownership reward lands before the paywall ask without asking anything irreversible; UC-018 fidelity: system/light/dark enum with system default, Skip keeps system, full registry deferred.
- **Substance check B2:** distinct by compactness — smallest surface, fastest to build; but names without a live effect double exploration cost (every tap a blind gamble), and the indifferent reader — the majority — has no reason to tap at all; neutrality holds; UC-018 fields identical, motivation weaker.
- **Hero slot: AST-007 (role illustration, aspect 1:1, see wireframes/_asset-registry.md)** — one question card in three theme washes; ownership-as-one-reversible-tap illustration above the swatches.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-032 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Live wash | IMMEDIATE | B1: plays across chrome per tap; B2: absent (names only) |
| Apply | CONTEXTUAL | confirms the tasted wash (System default when untouched) |
| Skip | SECONDARY | optional by design; keeps System as valid preference |

**State sequence:** P0 resting (goal-hint preselected where applicable, wash showing) → P1 swatch tapped (chrome washes live, Apply armed) → P2 Apply → WF-026 with theme persisted → P3 Skip → WF-026 with System kept → P4 apply-failed (silent revert to System, advance anyway). All controls are taps with touch target ≥44pt (swatches, Apply 52pt, Skip 44pt); no swipe, hold, or drag exists, so no single-pointer equivalent is owed.

**Task path (B1):** tap Dark → chrome washes → tap Apply → WF-026. Recovery: wash-bundle failure reverts silently and advances; Back preserves grant/deferral state from the notification step. **Task path (B2):** tap Dark name → tap Apply → see effect on WF-026.

**Risks:** B1 risks wash legibility of the question text mid-transition (mitigation: text tokens hold contrast in every wash — verified per state, never carried over); B2 risks blind-tap regret (mitigation: none structural — hence rejection).

**Navigation targets named here:** WF-026 (Paywall Entry, Apply + Skip), WF-004 (Notification step via Back). No other WF id is referenced.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** demonstrated reversibility converts the indifferent where promised reversibility only reassures the convinced. Cost: the screen must render three live washes — bounded, bundled, offline-safe.
- **B2 critique:** cheapest surface with identical fields. Cost: punishes curiosity exactly where the funnel needs play; the taste step becomes a chore before the paywall ask, souring the moment it should sweeten.
- **Remove 30% result:** cutting the third swatch (two only) would collapse the System-follows-device story the indifferent need — three stay; the cut lands on helper copy under the swatches.
- **Power User result:** one swatch tap + Apply under B1; the theme-committed Skip in one tap under both.
- **Comparison + recommendation:** B1 is recommended — the wash makes each tap risk-free play and Apply follows evidence instead of preceding it. B2 is archived as the static-list alternative the counter-hypothesis already rejects.

**7-state table:**

| State | WF-025 reading |
|-------|----------------|
| First Visit | goal-hint preselected where applicable, wash showing, Apply armed on System default |
| Returning | back-navigation restores tasted swatch; grant/deferral state untouched |
| Loading | N/A — three swatches render synchronously; apply is instant |
| Empty | N/A — swatches always ship |
| Error | apply-failed → silent revert to System + advance anyway; funnel never blocks on taste |
| Success | resting content: wash + 3 swatches + Apply + Skip |
| Disabled | N/A as control state — Apply always armed (System default when untouched); Skip always enabled |

**touch target audit (touch-target row):** swatch rows ≥44pt; Apply 52pt; Skip ≥44pt; wash itself non-interactive; 44–48 ladder floor met per _app-wide-patterns.md §1.8.

**Layout variant (≥1):** AX5 / SE 375pt — swatches stack full-width, wash respects all insets (it demonstrates them), actions pinned above home indicator; Dynamic Type to 200% per _app-wide-patterns.md §1.2.

## §F. UX Direction Gate

- **Approve B1 (live-wash tasting surface with Apply-after-evidence).** Key choices and their laws: (1) live wash instead of static names — Gestalt common-fate/effect coupling (law: Gestalt), cause and effect perceived as one event; (2) Apply armed on the tasted wash, System default when untouched — Doherty (law: Doherty), commitment stays instant with zero waiting state; (3) silent revert-and-advance on failure — WCAG non-blocking recovery (law: WCAG), bookkeeping never blocks the funnel; (4) three swatches maximum — Hick (law: Hick), ownership tasted without a registry maze (the registry lives where it belongs). "Judgment" alone decided nothing.
- **Archive §B:** two concepts tested (live-wash tasting vs static delayed-effect list); B1 approved.
- **Archive §C:** B1's risk-free play converts the indifferent; B2 archived for blind-tap punishment.
- **Archive §D:** IMMEDIATE wash / CONTEXTUAL Apply / SECONDARY Skip verified with silent-failure advance.
- **Archive §E:** B1 wins on demonstrated reversibility; third swatch kept over helper copy under remove-30%.

## §G. Approved Wireframe

Screen value sentence: Taste ownership in one reversible tap — feel the theme change under your finger — before the funnel asks for anything monetary.

Primary meaning and action: the live wash is the screen; Apply keeps the tasted wash, Skip keeps System — both valid.

Minimum evidence visible now: wash playing across chrome, 3 swatch cards, Apply, Skip, triple-wash illustration.

Supporting and deferred information: the full theme registry is deferred to the Theme screen (WF-016 path); theme consequences downstream need no explanation here because the effect is self-evident.

Dominant information carrier: the live wash over ${surface.page} with swatch cards on ${surface.card} in ${text.primary} — Hero slot AST-007, role illustration, aspect 1:1.

Grouping map and relationship type: swatches group as one choice set (similarity — three peer tastes); wash groups with the whole screen (containment — the screen is the preview); Apply/Skip separated by open space (continuation — commitment after evidence).

Container inventory with justification: taste question card [Component: Standard Card §4.1]; three swatch cards [Component: Outlined Card §4.3] with selected state; triple-wash illustration [Component: Image §10.2]; Apply [Component: Primary Button §3.1]; Skip [Component: Secondary Button §3.2]; chain progress [Component: Page Indicator §11.2].

Open-space role: open space between swatches and Apply marks the taste/keep boundary — play first, commitment second.

Overload / long-content strategy: three-swatch maximum is the contract — no registry, no scrolling at reference sizes; at AX5 swatches stack and the wash demonstrates the insets.

Empty-state value and next action: no Empty state (swatches always ship); the nearest analog is untouched (System default), whose next action is Apply or Skip interchangeably.

Visual Hierarchy #1 → #4 (eye-priority order): #1 live wash effect, #2 swatch cards, #3 Apply, #4 Skip.

Content Zones Map (A/B/C/D): Action archetype — Zone A wash + swatches, Zone B Apply engagement, Zone C triple-wash illustration spillover allowed, Zone D Skip utility.

ASCII layout with component references:

```text
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
| < Back   (OB-7)     [PageIndicator|  <- washed chrome
| Make it yours                      |
| +------------------------------+ |
| | [AST-007 1:1 triple wash]    | |
| +------------------------------+ |
| | (*) System — follows device  | |
| | ( ) Light                    | |
| | ( ) Dark             [44pt+] | |
| +------------------------------+ |
| [ Apply ]             (52pt, pin)|
|  Skip                  (44pt min)|
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
```

Component list citing _common-components.md §X.Y: [Component: Standard Card §4.1]; [Component: Outlined Card §4.3]; [Component: Image §10.2]; [Component: Primary Button §3.1]; [Component: Secondary Button §3.2]; [Component: Page Indicator §11.2].

Layout variants (≥1 for Medium/Dense): Light density ships one variant — SE 375pt / AX5: swatches full-width stacked, wash respects insets at every size, actions pinned; Dynamic Type to 200% with no clipping per _app-wide-patterns.md §1.2.

Meaning-group cap note: 3 meaning groups (wash+question, swatches, actions) — within the ≤4 cap.

Thumb-zone note: swatches fill the thumb sweep at 44pt-plus rows; Apply pinned lower-middle at 52pt; Skip beside it — no top-placed commit.

Link-color note: single app-wide action color only on Apply, Skip, and the selected swatch ring (paired with label state, never color alone) per _common-components.md §16.

A11y notes: swatch rows ≥44pt, Apply 52pt, Skip ≥44pt per _app-wide-patterns.md §1.8; text contrast 4.5:1 / large+UI 3:1 re-verified inside every wash per _app-wide-patterns.md §1.3; Dynamic Type to 200% per _app-wide-patterns.md §1.2; VoiceOver order question → swatches → Apply → Skip per _app-wide-patterns.md §1.1; selection pairs ring with label, never color alone. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), layout reflow per §4, VoiceOver rules per §9.

Entry/exit: entry WF-004 Allow/Not-now (theme hint may reflect goal); exit Apply/Keep → WF-026, Skip → WF-026 with System kept, Back → WF-004 with grant state intact — matches FS-032 §2.

Source cites: Source UC-018 (theme hint) with UC-016 control secondary, Source EI-005, Owner F-030 (Skip path F-032 secondary).

Visible CTA copy (verb + result, realizing the FS-032 actions with identical trigger/enabled/success): Apply renders as "Keep this theme" (persists the tasted wash); Skip renders as "Skip for now" (keeps System, never re-asks in-funnel). Per apple-design-iphone §5 and mobile-ux-fundamentals §5.1, no bare "Apply" label ships without its result.

touch target row: swatches ≥44pt, Apply 52pt, Skip ≥44pt, wash non-interactive — 44–48 ladder floor met on every tappable (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; positional thresholds per §4).
