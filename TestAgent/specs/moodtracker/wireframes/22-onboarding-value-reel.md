**Design System**: VD-001 (derive) — Archetype: Action — Density: Light

# WF-022 — Onboarding Value Reel (OB-4)

**Screen**: `WF-022`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-022 | FS-029 | UC-011 | EI-005 | F-025 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** first-run value lands before any permission or paywall is asked. The filled-week evidence band is this screen — a day-zero reader must pre-live the day-fourteen payoff in the first second, with the claim line captioning the proof and Continue offered only once belief lands.
- **Scan Trace mapping:** evidence band (7 painted days + streak tick + sample insight line) → one-line payoff claim → Continue in the lower-middle thumb zone → quiet Skip. No scrolling: all four elements co-visible at 390pt.
- **Screen Value Contract restate:** zero inputs, zero asks, pure proof — the argument the whole nine-step chain stands on; Continue advances to Goal Select, Skip exits to Today with defaults (F-032 path), and the band is a preview by design (user has no data yet; that is the point).

## §B. Divergent Composition Concepts

Supporting screen — 2 concepts, each with structural precedent cited.

**Concept B1 — Panorama proof with captioned claim.** Full-width 16:9 evidence band on top (week strip in rhythm + streak tick + one insight line), claim line directly beneath it, Continue pinned bottom, Skip as quiet text. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_04 value-before-ask ordering). differs-by: proof strategy (self-future continuity strip vs aggregate social proof — the reader's own future needs only eyes). Structural axes: composition = editorial proof-over-ask; disclosure = total (nothing hidden, nothing staged); hierarchy = band outranks claim outranks CTA; navigation = linear Continue/Skip, Back to Welcome.

**Concept B2 — Stepped reveal (band, then claim, then CTA).** Same elements but disclosed in vertical stages as the reader scrolls one short screen: band first viewport, claim + Continue second beat. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_09 single-focal card over quiet context). differs-by: attention law (staged single-focal beats vs simultaneous proof-caption-CTA — one question per beat instead of one glance for all). Structural axes: composition = sequential beats; disclosure = staged progressive; hierarchy = temporal (what is visible now outranks what follows); navigation = same linear exits.

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by simultaneity — proof, caption, and decision share one glance, so conviction and action coincide; neutrality holds (no tokens beyond the closed alias set, no styling); EI-005 fidelity is maximal (value before any ask, literally zero asks on screen); UC-011 fidelity: the no-scroll acceptance (band + claim + Continue + Skip co-visible) is structural.
- **Substance check B2:** distinct by pacing — each beat gets undivided attention, trading glance-coincidence for focus; neutrality holds; EI-005 fidelity holds but UC-011's no-scroll acceptance fails (Continue starts below the fold), which the funnel's impatience budget punishes.
- **Hero slot: AST-004 (role evidence, aspect 16:9, see wireframes/_asset-registry.md)** — seven painted day cells with streak tick and insight line; the value argument itself, placed as the Zone A band in both concepts.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-029 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Evidence band (filled week) | IMMEDIATE | Zone A panorama in both concepts; non-interactive evidence |
| Claim line | SECONDARY | captions the band, never competes |
| Continue | CONTEXTUAL | pinned bottom (B1) / second beat (B2) |
| Skip | SECONDARY | quiet text action, equal citizenship, never pitched |

**State sequence:** P0 resting (band + claim + Continue + Skip co-visible in B1) → P1 Continue tapped → WF-023 with chain position OB-5 → P2 Skip tapped → WF-005 empty-day with defaults. No Loading (static evidence renders on arrival), no input, no gesture beyond tap — every control already a tap with touch target ≥44pt (Continue 52pt, Skip 44pt min), so no single-pointer equivalent is owed.

**Task path (B1):** read band → tap Continue → WF-023. Recovery: none needed (no fallible operation; Skip is always available). **Task path (B2):** read band → short scroll → tap Continue → WF-023.

**Risks:** B2 risks Continue undiscovered below the fold (violates the no-scroll acceptance); B1 risks density at AX sizes (mitigation: band scales as one illustration unit, claim wraps, actions stay pinned).

**Navigation targets named here:** WF-023 (Goal Select), WF-005 (Today empty-day via Skip), WF-002 (Welcome via Back). No other WF id is referenced.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** proof and decision coincide — the reader acts while conviction is warm. Cost: demands a band legible at a glance, which the 7-cell rhythm delivers.
- **B2 critique:** paces the argument for slow readers. Cost: the scroll taxes the exact skepticism the proof must dissolve; Continue below the fold reads as a second screen smuggled into one.
- **Remove 30% result:** cutting the claim line (band only) leaves proof without payoff language — the claim stays; the cut lands on any decorative second illustration, of which there are none.
- **Power User result:** the already-convinced tap Skip in one tap under both concepts; B1's co-visible Skip is found faster.
- **Comparison + recommendation:** B1 is recommended — it alone satisfies the no-scroll acceptance and keeps value strictly before any ask. B2 is archived as the paced alternative.

**7-state table:**

| State | WF-022 reading |
|-------|----------------|
| First Visit | day-zero arrival from Welcome: band reads as the reader's own future |
| Returning | re-entry (e.g., relaunch mid-funnel) shows identical static proof |
| Loading | N/A — static evidence renders with arrival; nothing computes |
| Empty | N/A — the band is a preview by design; having no data is the point |
| Error | N/A — no fallible operation exists on this screen |
| Success | resting state: band + claim + Continue + Skip co-visible without scrolling |
| Disabled | N/A as control state — Continue and Skip are always enabled; Skip is the valid fast path, never a disabled fallback |

**touch target audit (touch-target row):** Continue 52pt, Skip ≥44pt; band non-interactive (evidence, no touch target owed); 44–48 ladder floor met per _app-wide-patterns.md §1.8.

**Layout variant (≥1):** AX5 / SE 375pt — band keeps 7-cell rhythm at 390pt and compresses as one unit below that, claim wraps, actions pinned above home indicator; Dynamic Type to 200% per _app-wide-patterns.md §1.2.

## §F. UX Direction Gate

- **Approve B1 (panorama proof, captioned claim, co-visible Continue/Skip).** Key choices and their laws: (1) filled-week band as the dominant carrier — Gestalt continuity (law: Gestalt), seven cells read as one life taking shape; (2) all four elements without scrolling — Doherty (law: Doherty), conviction and action share one unbroken beat; (3) Skip present but unpitched — Hick (law: Hick), the fast path stays choosable without bidding against proof; (4) band non-interactive evidence — WCAG operability honesty (law: WCAG), nothing looks tappable that is not. "Judgment" alone decided nothing.
- **Archive §B:** two concepts tested (simultaneous panorama vs stepped reveal); B1 approved.
- **Archive §C:** B1's glance-coincidence carries the value argument; B2 archived for hiding Continue below the fold.
- **Archive §D:** IMMEDIATE band / SECONDARY claim+Skip / CONTEXTUAL Continue verified on the no-scroll task path.
- **Archive §E:** B1 wins on the no-scroll acceptance; claim kept over decoration under remove-30%.

## §G. Approved Wireframe

Screen value sentence: Prove the habit pays — show a full painted week with streak and insight — before asking for anything.

Primary meaning and action: the evidence band is the screen; Continue is its single confirmation once belief lands.

Minimum evidence visible now: 7 painted days in rhythm, streak tick, one sample insight line, one-line payoff claim, Continue, Skip — all without scrolling.

Supporting and deferred information: aggregate stats and testimonials are deferred permanently (rejected by counter-hypothesis); personalization detail waits for WF-023.

Dominant information carrier: the evidence illustration on ${surface.section} with ${text.primary} claim — Hero slot AST-004, role evidence, aspect 16:9.

Grouping map and relationship type: band groups the seven cells + tick + insight line (proximity + similarity — one future); claim grouped directly beneath the band (proximity — caption of evidence); actions separated by open space (continuation — decision after proof).

Container inventory with justification: evidence band illustration [Component: Image §10.2]; claim text block (no component — body copy); Continue [Component: Primary Button §3.1]; Skip text action [Component: Secondary Button §3.2] rendered quiet; progress position within OB chain [Component: Page Indicator §11.2].

Open-space role: open space between claim and actions marks the proof/decision boundary — the eye finishes believing before it finds Continue.

Overload / long-content strategy: no-scroll contract — band compresses as one unit, claim wraps to two lines max at AX sizes, actions pinned; nothing scrolls.

Empty-state value and next action: no Empty state (preview by design); the nearest analog is a first-time reader with zero data, whose next action is Continue into personalization.

Visual Hierarchy #1 → #4 (eye-priority order): #1 filled-week band, #2 payoff claim, #3 Continue, #4 Skip.

Content Zones Map (A/B/C/D): Action archetype — Zone A evidence band (hero), Zone B claim + Continue engagement, Zone C proof spillover allowed for the insight line, Zone D Skip utility.

ASCII layout with component references:

```text
+----------------------------------+
| o . . . . . . . .  [PageIndicator]|
| +------------------------------+ |
| | [AST-004 16:9 week band]     | |
| | 7 cells + tick + insight line | |
| +------------------------------+ |
| your months, painted by seconds  |
| a day              [claim]       |
|                                  |
| [ Continue ]          (52pt, pin)|
|  Skip                  (44pt min)|
+----------------------------------+
```

Component list citing _common-components.md §X.Y: [Component: Image §10.2]; [Component: Primary Button §3.1]; [Component: Secondary Button §3.2]; [Component: Page Indicator §11.2].

Layout variants (≥1 for Medium/Dense): Light density ships one variant — SE 375pt / AX5: band compresses as one unit preserving 7-cell rhythm, claim wraps, actions pinned above home indicator; Dynamic Type to 200% with no clipping per _app-wide-patterns.md §1.2.

Meaning-group cap note: 3 meaning groups (band, claim, actions) — within the ≤4 cap.

Thumb-zone note: Continue pinned lower-middle in thumb reach at 52pt; Skip reachable beside it at 44pt min with no competing action.

Link-color note: single app-wide action color only on Continue and Skip; the band and claim never borrow it per _common-components.md §16.

A11y notes: touch targets Continue 52pt / Skip ≥44pt per _app-wide-patterns.md §1.8; text contrast 4.5:1 / large 3:1 per _app-wide-patterns.md §1.3; Dynamic Type to 200% reflow per _app-wide-patterns.md §1.2; VoiceOver order band description → claim → Continue → Skip per _app-wide-patterns.md §1.1; band alt text from the AST-004 registry row. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), layout reflow per §4, VoiceOver rules per §9.

Entry/exit: entry WF-002 Get Started; exit Continue → WF-023 (OB-5), Skip → WF-005 empty-day with defaults, Back → WF-002 — matches FS-029 §2.

Source cites: Source UC-011, Source EI-005, Owner F-025 (Skip path F-032 secondary).

Visible CTA copy (verb + result, realizing the FS-029 actions with identical trigger/enabled/success): Continue renders as "Choose my goal" (advances to goal select); Skip renders as "Skip to Today" (exits with defaults). Per apple-design-iphone §5 and mobile-ux-fundamentals §5.1, no bare "Continue" label ships without its result.

touch target row: Continue 52pt, Skip ≥44pt, band non-interactive — 44–48 ladder floor met on every tappable (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; positional thresholds per §4).
