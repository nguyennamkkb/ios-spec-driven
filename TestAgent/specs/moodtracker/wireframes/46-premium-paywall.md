# WF-046 — Premium Paywall

**Screen**: `WF-046`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-046 | Premium Paywall | FS-046 | UC-032 | EI-006 | F-057 | Action | Medium | g10 |

## §A. Domain + Sources

- **Domain scope**: G10 on-demand paywall. WF-046 compares monthly vs annual plans, confirms purchase, restores prior entitlement, and reassures free-tier continuity; entered from WF-040 or gated premium features.
- **Source UC**: UC-032 (paywall and restore). **Source EI**: EI-006 (empty states show the next action — cached plan copy with guidance when the store is unreachable, never a blank screen). **Owner F**: F-057 (view paywall and restore).
- **Archetype**: Action. **Density**: Medium. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — calm single-level cards, no pressure framing, on-demand paywall only.
- **Wireframe structural interpretation**: Plan comparison leads as the decision hero; selection flows into one full-width purchase command; restore and free-tier reassurance trail so leaving without buying stays dignified.
- **EI-006 Scan Trace**: 1. Focal (plan comparison) → 2. Supporting (savings framing) → 3. Decision (monthly/annual/leave) → 4. Primary action (purchase or restore) → 5. Peripheral (legal row).
- **Wireframe compositional mapping**: Action archetype — Zone A decision context (invoking feature named); Zone B plan options + purchase command; Zone D close/back navigation.
- **Screen Value Contract**: primary value — an honest plan decision; primary action — purchase or restore; minimum evidence — two plans with prices and savings; supporting — free-tier reminder, legal links; deferred — system purchase flow; memorable carrier — comparison card.
- **Entry**: WF-040 Premium row; gated premium features (context named). **Exit**: return to invoking screen unlocked; close returns unchanged; restore reports inline.

## §B. Divergent Composition Concepts

- **Concept A — Comparison-led sheet-page**: plan comparison card hero, purchase command directly under, restore + free-tier + legal trailing. Axes: composition decision stack; interaction select-then-confirm; hierarchy single focal (comparison); disclosure immediate for plans, secondary for restore; navigation modal/page with close; mental model outcome-centric (choose value, not pressure).
- **Concept B — Urgency-led hero**: countdown-style purchase hero with single plan emphasis and restore buried. Axes: composition pressure-first stack; interaction confirm-first; hierarchy single focal (CTA); disclosure immediate for CTA, rare for restore; navigation modal; mental model object-centric (subscription as product). Prototype when non-trivial: recorded with the reason that pressure framing contradicts the calm thesis and the on-demand-only principle — tested only as rejected rationale, never built.
- **Low-Fi substance note**: both neutral in structure; Concept B fails product-thesis fidelity (calm, no nagging).

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (comparison-led); neutral; EI fidelity strong (decision supported, exit dignified); UC fidelity holds (purchase + restore + free continuity). Pass.
- **Concept B check**: distinct (urgency-led); neutral in layout but unfaithful in framing; UC fidelity partial (restore buried). Fail — recorded, not revised.
- **Candidate selection input**: prototype Concept A; Medium density justified (comparison + command + restore + reassurance + legal in one decision).

## §D. Functional Prototype Sprint

- **Candidates**: P-A comparison-led (full prototype, both plan-selection states); P-B urgency-led (rejected at §C, not built).
- **Function Visibility Matrix**: F-057 plan comparison — IMMEDIATE (the decision); purchase command — CONTEXTUAL (reprices on selection); free-tier reminder — SECONDARY (honest exit); restore — SECONDARY (returning payers); legal row — RARE (required, never scanned).
- **State sequence**: P0 entry from WF-040 or from gated features WF-015, WF-016, WF-017, WF-051 → P1 skeleton then plans render → P2 select plan ([Haptic §3.0 Selection], command reprices) → P3 purchase → system flow → return unlocked ([Haptic §3.4 Success], [Toast §2.1]) → P4 restore path reports inline → P5 offline shows cached copy with banner, restore disabled. Each transition names trigger, visibility change, progress preservation (no partial purchase survives dismissal), next state.
- **Task path**: 2 decisions (plan, confirm), 2 taps + system flow, 0 dead ends; recovery is Retry or dignified close. Single-pointer equivalents: plan option taps (no swipe carousel); explicit close button plus system back (no gesture-only dismissal).
- **Function placement + disclosure**: comparison persistent; command contextual on selection; restore persistent-secondary; legal trailing.
- **Risks**: discoverability — trivial; density — Medium (5 blocks, one decision — acceptable); power-user cost — none (one-time); accessibility — prices need text pairing; platform fit — system purchase convention; implementation — store-dependent (skeleton + cached copy cover).

## §E. Prototype Comparison

- **P-A strengths**: honest comparison, restore visible, free-tier exit dignified, offline cached copy. **Weaknesses**: taller than urgency variant (justified by decision completeness).
- **P-B weaknesses (recorded)**: pressure framing churns; restore buried; contradicts calm thesis.
- **Remove 30% result**: removed the savings badge, the free-tier reminder, and one legal link (≈30% of chrome). What improves: comparison → command in two beats. What regresses: annual value less legible and leaving feels like failure, lifting short-term conversion but hurting trust. Decision: keep savings framing and free-tier reminder, compress legal to one line — net ≈ 15% removal; honesty outranks brevity here.
- **Power User result**: purchase is one-time; restore one tap; close immediate; no repeated sheets. Verdict: no regression.
- **Comparison table**: P-A sole viable candidate. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A comparison-led for WF-046.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Hick's law (2 plans bound the decision; recommended annual highlighted); Cowan (comparison + command + restore + reassurance ≈ 4 chunks); Fitts's law (56pt plan options, 52pt command in thumb reach); Doherty (skeleton reserves fast perceived load); WCAG via _app-wide-patterns.md §1.3.
- **Fidelity floor**: UC-032 purchase + restore + free continuity complete; calm on-demand thesis kept; no manipulative pattern drawn.

## §G. Approved Wireframe

- Screen value sentence: WF-046 helps the user compare two plans and purchase, restore, or leave with the free tier intact.
- Primary meaning and action: a plan decision; the primary action is purchasing the selected plan or restoring.
- Minimum evidence visible now: monthly and annual options with prices and annual savings framing.
- Supporting and deferred information: supporting — free-tier reminder, legal line; deferred — system purchase flow.
- Dominant information carrier: comparison card (Action Zone B grammar with Zone A context).
- Grouping map and relationship type: context line (proximity origin) + comparison card (common-region decision) + command (proximity commitment) + restore row (similarity returning-payer path) + reassurance + legal (trailing context).
- Container inventory with justification: comparison card (semantic boundary for the decision) + command block (interaction boundary for commitment); restore and legal are unboxed rows (avoids nesting); single level.
- Open-space role: gap between command and restore encodes new-buyer vs returning-payer separation.
- Overload / long-content strategy: Medium density — comparison first, legal last; offline cached copy with banner; long legal wraps, never steals decision order.
- Empty-state value and next action: no plan catalog emptiness — missing products are a store error with Retry; offline shows cached copy with purchase-needs-connectivity banner.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 plan comparison → #2 purchase command → #3 restore + free-tier reminder → #4 legal line.
- Content Zones Map (A/B/C/D): Action archetype — Zone A invoking-feature context; Zone B plan options + purchase command; Zone C none; Zone D close/back navigation.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1] Premium +Close |
| Context: from <feature> (one line)   |
| Plan card: Monthly | Annual (save..) |
|  [Component:card §4.2] (56pt options)|
| Purchase Monthly/Annual ... (52pt)   |
|  [Component:btnPrimary §3.1]         |
| Restore purchases (48pt)             |
| Free-tier reminder (one line)        |
| Terms · Privacy (one line, 44pt)     |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar modal with close (_common-components.md §1); card elevated for comparison (_common-components.md §4.2); primary button 52pt purchase (_common-components.md §3.1); radio-style plan selection (_common-components.md §9.3); skeleton while products load (_common-components.md §12.4); toast on unlock (_common-components.md §8.1); destructive confirm never used (no destructive action here).
- Layout variants (≥1 for Medium/Dense): Dynamic Type largest — plan options grow fluidly, command stays pinned above home indicator; offline — cached copy + banner, restore disabled with reason; landscape — single column scroll, decision order preserved.
- State matrix (7 states): First Visit — comparison with annual highlighted as recommended; Returning — prior selection remembered, restore visible; Loading — skeleton over plan card; Error — "Store products could not be loaded." with Retry; Empty — N/A by construction (fixed 2-plan catalog; absence is store error); Success — plans + command live, unlock returns to invoker; Disabled — purchase/restore inert offline with banner reason (labelled, never shade alone; large text keeps a 3:1 minimum).
- Accessibility notes: _app-wide-patterns.md §1.8 — plan options 56pt, command 52pt, legal links 44pt (quick-ref 44–48 dp/pt, floor 24px); §1.3 — prices 4.5:1, recommended marker paired with text; §1.2 — Dynamic Type to 200% with fluid options; §1.1 — plans announced as "Annual plan, price, saves 58 percent".
- Entry / Exit: entry — WF-040, WF-015, WF-016, WF-017, WF-051; exit — invoker unlocked, close unchanged, restore inline.
- Touch-target row (touch target): plan options 56pt (exceeds 44pt; ideal ~9–10mm); command 52pt; restore 48pt; legal 44pt; nothing below 24px.
- Thumb-zone placement: purchase command pins in the lower-middle thumb reach; comparison focal above; close reachable top with system-back fallback.
- Meaning-group cap: comparison + command + restore + reassurance ≈ 4 chunks (Cowan); legal is trailing context.
- Link treatment discipline: single app-wide interactive treatment on plans, command, restore, legal; savings badge never carries interactive treatment.
- Cross-references: Source UC UC-032; Source EI EI-006; Owner F F-057; Owner FS FS-046.
- Reactions: selection [Haptic §3.0 Selection]; unlock [Haptic §3.4 Success] + [Toast §2.1]; store failure retry [Recovery §5.2 Retry button]; present [Transition §4.4 Slide].
