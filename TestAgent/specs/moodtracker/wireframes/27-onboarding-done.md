**Design System**: VD-001 (derive) — Archetype: Action — Density: Light

# WF-027 — Onboarding Done (OB-9)

**Screen**: `WF-027`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-027 | FS-034 | UC-011 | EI-005 | F-032 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** the chain kept its promise — the instrument receives the user it was built for. The shelf recap (entry saved, reminder state, theme, trial/free state echoed line by line) wins the first second; the personal-Today preview proves the destination is ready; Start Tracking is the funnel's single door with no secondary offers, no upsell, and no survey competing against it.
- **Scan Trace mapping:** recap shelf → miniature Today preview holding the reader's choices → Start Tracking pinned lower-middle. One action because the decision is already made across the nine steps behind it; system back backgrounds, never re-enters the funnel (completion flag set on arrival).
- **Screen Value Contract restate:** funnel-exit route root — trial, skip, and restore paths converge here before the single handoff; Start Tracking writes the completion flag (instant) then opens Today in its day-0 coaching variant; a flag-write failure retries once, then advances anyway with re-entry guarded downstream.

## §B. Divergent Composition Concepts

Supporting screen — 2 concepts, each with structural precedent cited, described neutrally.

**Concept B1 — Recap shelf with preview beneath.** Recap rows lead (each funnel choice returned as acknowledgment), miniature Today preview beneath proving the destination holds those choices, Start Tracking pinned bottom. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_09 single-focal card over quiet context). differs-by: content role (acknowledgment recap as the focal card vs a question — nine answered steps echoed, not asked). Structural axes: composition = acknowledgment stack with attached destination proof; disclosure = total (recap + preview + action co-visible); hierarchy = recap outranks preview outranks handoff; navigation = single-door exit linear.

**Concept B2 — Preview-first with condensed recap.** Miniature Today preview leads the surface; recap condenses to a three-line checklist beneath it; Start Tracking pinned bottom identically. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_04 illustration-as-proof band). differs-by: proof subject (destination readiness vs accumulation payoff — the door shown before the receipt). Structural axes: composition = destination-proof over condensed receipt; disclosure = total; hierarchy = preview outranks recap outranks handoff; navigation = single-door exit linear.

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by acknowledgment-first — unacknowledged effort feels like interrogation survived, while one echoed recap beat converts setup cost into ownership; neutrality holds (no tokens beyond the closed alias set); EI-005 fidelity: the chain's kept promise is visible before the handoff; UC-011 fidelity: shelf handoff ending the guided path in Today, completion flag on arrival, no Back into the funnel.
- **Substance check B2:** distinct by destination-first — fastest reassurance that Today is personal and ready; neutrality holds; UC-011/EI-005 fidelity holds on elements while the recap (the ownership converter) reads second, in smaller measure.
- **Hero slot: AST-009 (role evidence, aspect 4:3, see wireframes/_asset-registry.md)** — recap shelf opening onto a miniature Today frame; the handoff-decision evidence in both concepts, leading in B2 and following in B1.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-034 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Shelf recap | IMMEDIATE | Zone A rows in B1; condensed checklist in B2 |
| Start Tracking | CONTEXTUAL | pinned bottom, sole action, both concepts |

**State sequence:** P0 resting (recap + preview + Start Tracking co-visible) → P1 Start Tracking → flag write (instant) → WF-005 day-0 coaching variant → P2 flag-unwritten (one retry, then advance anyway; silent, no wall). No Loading surface (instant write), no input; the single control is a tap with touch target 52pt full-width — no swipe, hold, or drag exists, so no single-pointer equivalent is owed beyond the tap itself per WCAG SC 2.5.1 (mobile-ux-fundamentals §8).

**Task path (B1/B2 identical):** read recap → tap Start Tracking → WF-005 with day-0 coaching and flag set. Recovery: flag-write failure retries once silently, then advances with re-entry guarded by the entry-existence check on WF-005; system back backgrounds instead of funneling.

**Risks:** B1 risks recap length for trial-path readers (four artifact lines + preview); mitigation: rows are read-only single lines, preview compresses first. B2 risks the condensed recap under-selling nine steps of effort to skip-path readers who need the acknowledgment most.

**Navigation targets named here:** WF-005 (Today day-0 handoff). No other WF id is referenced; there is deliberately no Back target — system back backgrounds per FS-034 §2.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** acknowledgment converts setup cost into starting confidence — the readers who paid most (full path) and least (skip path) both see their choices honored. Cost: taller surface.
- **B2 critique:** destination proof reassures fastest. Cost: condensing the recap shortchanges exactly the acknowledgment the Done screen exists to give.
- **Remove 30% result:** cutting the miniature preview (recap only) removes the evidence that Today is personal and ready — the preview stays; the cut lands on any per-row iconography, keeping rows text-only.
- **Power User result:** the fast-path skipper taps Start Tracking in one tap under both concepts; B1's recap confirms defaults were applied sanely.
- **Comparison + recommendation:** B1 is recommended — the recap-plus-preview pair turns nine steps of effort into owned value at the exact moment of entry. B2 is archived as the destination-first alternative.

**7-state table:**

| State | WF-027 reading |
|-------|----------------|
| First Visit | arrival by trial, skip, or restore route; recap reflects the entitlement state carried in |
| Returning | N/A in practice — completion flag set on arrival; re-entry guarded downstream |
| Loading | N/A — recap renders from session state synchronously; flag write is instant |
| Empty | N/A — recap always holds the chain's artifacts (minimum: the default path) |
| Error | flag-unwritten → one silent retry, then advance anyway; handoff never blocks on bookkeeping |
| Success | resting content: recap + preview + Start Tracking co-visible without scrolling |
| Disabled | N/A as control state — Start Tracking always enabled; no secondary action exists to disable |

**touch target audit (touch-target row):** Start Tracking 52pt full-width; recap rows read-only (no touch target owed); no other tappables exist; 44–48 ladder floor met per _app-wide-patterns.md §1.8 (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; bottom CTA sized up per the 12mm lower threshold in §4).

**Layout variant (≥1):** AX5 / SE 375pt — recap rows single-line truncated gracefully with full text available to VoiceOver, preview compresses before text, Start Tracking pinned above home indicator; Dynamic Type to 200% per _app-wide-patterns.md §1.2.

## §F. UX Direction Gate

- **Approve B1 (recap shelf with attached Today preview, single pinned handoff).** Key choices and their laws: (1) recap-first ordering — Gestalt proximity/acknowledgment (law: Gestalt), each choice echoed where it was made, converting effort into ownership; (2) one action only, no competing offers — Hick (law: Hick), the starting decision was made across nine steps and pays no further decision tax; (3) Start Tracking pinned lower-middle full-width 52pt — Fitts (law: Fitts), the funnel's single door in the green zone per mobile-ux-fundamentals §4; (4) no Back into the funnel, system back backgrounds — Apple HIG linear-funnel discipline (law: Apple HIG), completion is a state, not a step to revisit; (5) silent retry-then-advance on flag failure — WCAG non-blocking recovery (law: WCAG), bookkeeping never blocks the handoff. "Judgment" alone decided nothing.
- **Archive §B:** two concepts tested (recap-first vs preview-first); B1 approved.
- **Archive §C:** B1's acknowledgment beat converts setup cost into ownership; B2 archived for condensing the receipt.
- **Archive §D:** IMMEDIATE recap / CONTEXTUAL single handoff verified with silent-retry recovery and no back target.
- **Archive §E:** B1 wins on ownership conversion; preview kept over row iconography under remove-30%.

## §G. Approved Wireframe

Screen value sentence: Close the funnel with proof it delivered — every choice echoed back — and open the one door into your personal Today.

Primary meaning and action: the shelf recap is the screen; Start Tracking is its single door into the habit.

Minimum evidence visible now: recap rows (entry, reminder state, theme, trial/free state), miniature Today preview holding those choices, Start Tracking.

Supporting and deferred information: streak counts and insight depth are deferred to Today and later tabs (no rank pressure here); subscription management lives in system settings, not here.

Dominant information carrier: the recap shelf with attached instrument preview on ${surface.section} in ${text.primary} — Hero slot AST-009, role evidence, aspect 4:3.

Grouping map and relationship type: recap rows group as one acknowledgment set (similarity — four returned choices); preview grouped directly beneath the shelf (proximity — destination holding the receipt); Start Tracking separated by open space (continuation — handoff after acknowledgment).

Container inventory with justification: recap shelf rows [Component: List Row §7.1] read-only; Today preview illustration [Component: Image §10.2]; Start Tracking [Component: Primary Button §3.1]; chain-completion mark [Component: Page Indicator §11.2] showing OB-9 complete.

Open-space role: open space between preview and Start Tracking marks the acknowledgment/handoff boundary — ownership first, entry second.

Overload / long-content strategy: rows stay single-line; preview compresses first at AX sizes; nothing scrolls at reference sizes; under AX5 vertical scroll keeps Start Tracking pinned.

Empty-state value and next action: no Empty state (recap always holds at least the default path); the nearest analog is skip-path arrival, whose recap shows applied defaults and whose next action is identical — Start Tracking.

Visual Hierarchy #1 → #4 (eye-priority order): #1 recap shelf, #2 Today preview, #3 Start Tracking, #4 (none — no fourth element competes by design).

Content Zones Map (A/B/C/D): Action archetype — Zone A recap shelf, Zone B preview + handoff engagement, Zone C preview spillover allowed, Zone D intentionally empty (no utility competes with the single door).

ASCII layout with component references:

```text
+----------------------------------+
|          (OB-9)  [Complete ●●●●●]|
| You're set up                      |
| +------------------------------+ |
| | entry saved        ✓         | |
| | reminder 21:00 daily  ✓      | |
| | theme: Dark           ✓      | |
| | plan: Free (trial open) ✓    | |
| +------------------------------+ |
| +------------------------------+ |
| | [AST-009 Today preview]      | |
| +------------------------------+ |
| [ Start Tracking ]  (52pt, pin)  |
+----------------------------------+
```

Component list citing _common-components.md §X.Y: [Component: List Row §7.1]; [Component: Image §10.2]; [Component: Primary Button §3.1]; [Component: Page Indicator §11.2].

Layout variants (≥1 for Medium/Dense): Light density ships one variant — SE 375pt / AX5: rows single-line (full text to VoiceOver), preview compresses first, Start Tracking pinned; Dynamic Type to 200% with no clipping per _app-wide-patterns.md §1.2.

Meaning-group cap note: 3 meaning groups (recap, preview, handoff) — within the ≤4 cap.

Thumb-zone note: Start Tracking is the sole action, full-width 52pt pinned lower-middle in the green zone per mobile-ux-fundamentals §4; nothing else competes for the thumb.

Link-color note: single app-wide action color only on Start Tracking; recap rows and preview never borrow it per _common-components.md §16.

Visible CTA copy (verb + result, realizing the FS-034 Start Tracking action with identical trigger/enabled/success): "Start Tracking" already pairs verb with result (entry into Today); no secondary label exists. Per apple-design-iphone §5 and mobile-ux-fundamentals §5.1.

A11y notes: Start Tracking 52pt per _app-wide-patterns.md §1.8; recap read-only rows expose full text to VoiceOver in visual order per _app-wide-patterns.md §1.1; text contrast 4.5:1 / large+UI 3:1 per _app-wide-patterns.md §1.3; Dynamic Type to 200% per _app-wide-patterns.md §1.2. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), layout reflow per §4, VoiceOver rules per §9.

Entry/exit: entry WF-026 trial-start / Skip / restore routes carrying entitlement state; exit Start Tracking → WF-005 day-0 coaching variant with flag set; no Back into the funnel (system back backgrounds) — matches FS-034 §2 and its ≤1s handoff budget.

Source cites: Source UC-011, Source EI-005 (EI-001 supports the instrument handoff), Owner F-032.

touch target row: Start Tracking 52pt full-width, recap read-only, no other tappables — 44–48 ladder floor met (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor).
