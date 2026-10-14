**Design System**: VD-001 (derive) — Archetype: Action — Density: Light

# WF-024 — Onboarding Reminder Time (OB-6)

**Screen**: `WF-024`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-024 | FS-031 | UC-010 | EI-005 | F-029 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** first-run value lands before any ask — this ask follows proof and precedes the first check-in, the order that makes asking legitimate. The hour decision dominates the first second as day-rhythm anchors (morning / evening / night), never as clock abstractions; the next-fire line turns the abstract preference into a verifiable near-future event.
- **Scan Trace mapping:** time question → 3 preset chips + custom time row → weekday toggles + next-fire consequence line → Continue / Skip pinned bottom. Skip keeps the 21:00 daily default without enabling anything until the reader confirms later.
- **Screen Value Contract restate:** time-of-day plus days choice needs undivided focus — a mis-tapped default silently kills the habit; presets serve the satisficing many while the custom row serves the precise few; the OS permission ask lives later (WF-004 path), never here.

## §B. Divergent Composition Concepts

Supporting screen — 2 concepts, each with structural precedent cited.

**Concept B1 — Rhythm presets with consequence line.** Question on top, three preset chips in a wrap row plus a custom time row beneath, weekday toggles next, next-fire line ("first nudge tonight 21:00") directly under the toggles, Continue + Skip pinned. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_03 choice-cards). differs-by: disclosure axis (routine-anchored presets plus consequence evidence vs bare choice-per-screen — the next-fire line makes the hour verifiable before anything is enabled). Structural axes: composition = anchored-choice stack; disclosure = total (presets, custom, days, consequence all visible); hierarchy = hour outranks days outranks advance; navigation = pick-then-Continue linear.

**Concept B2 — Native picker sheet with staged days.** Question opens a native time wheel in a bottom sheet; days and next-fire appear only after the sheet confirms. informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_04 value-before-ask ordering). differs-by: interaction model (precision wheel set before days-and-consequence shown vs rhythm presets with consequence attached — exactness first, context second). Structural axes: composition = question-plus-sheet; disclosure = staged (hour set in sheet, consequence shown after confirm); hierarchy = sheet outranks everything while open; navigation = open-sheet-confirm-then-continue (two commits).

## §C. Low-Fi Structural Evidence

- **Substance check B1:** distinct by rhythm anchoring — presets read as existing daily moments, so the funnel respects the reader's time budget in one tap; neutrality holds (no tokens beyond the closed alias set); EI-005 fidelity: the ask stays legitimate because consequence evidence (next-fire) precedes any enablement; UC-010 fidelity: 21:00 evening-biased default with goal-adjusted suggestion, daily default, last-day-off refusal.
- **Substance check B2:** distinct by precision staging — exact to the minute, but wheels tax the satisficing many to serve the precise few, and the double commit (sheet confirm + Continue) doubles funnel friction; neutrality holds; UC-010 fidelity holds on fields while the time budget suffers.
- **Hero slot: AST-006 (role illustration, aspect 4:3, see wireframes/_asset-registry.md)** — bell resting on a day arc at the suggested hour; routine-anchor illustration beside the question, never the decision surface itself.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-031 §8):**

| Element | Visibility | Prototype treatment |
|---------|------------|---------------------|
| Time presets + custom row | IMMEDIATE | chips + custom row lead in B1; sheet trigger leads in B2 |
| Days + next-fire consequence | CONTEXTUAL | attached under the hour it modifies (B1) / revealed post-confirm (B2) |
| Continue | CONTEXTUAL | armed with pick or 21:00 default; valid time + ≥1 day |
| Skip | SECONDARY | keeps 21:00 daily default without enabling |

**State sequence:** P0 resting (goal-suggested preset highlighted, next-fire computed) → P1 preset tapped (time fills, next-fire recomputes) → P2 custom time set (clamp on invalid with hint) → P3 day toggled (refusal with keep-one-day hint when last day tapped) → P4 Continue → WF-003 carrying goal + time → P5 Skip → WF-003 with defaults, nothing enabled. All controls are taps with touch target ≥44pt (chips, custom row, toggles, Continue 52pt, Skip 44pt); the native wheel (B2 only) ships with chip equivalents, so every path keeps a single-pointer tap equivalent and no drag-only gesture exists.

**Task path (B1):** tap Evening chip → next-fire shows tonight 21:00 → tap Continue → WF-003. Recovery: invalid custom time clamps with hint, selection preserved; last-day-off refused with hint, days unchanged. **Task path (B2):** tap time field → wheel sheet → confirm → days → Continue → WF-003. The wheel always pairs with the preset chips as the tap-only single-pointer equivalent per WCAG SC 2.5.1 (mobile-ux-fundamentals §8), so no drag-only path exists in either concept.

**Risks:** B2 risks sheet friction plus hidden consequence (user confirms an hour whose next-fire they never saw); B1 risks chip-wrap length at AX sizes (mitigation: chips wrap within margins, consequence line wraps fully).

**Navigation targets named here:** WF-003 (First Check-In, Continue + Skip), WF-023 (Goal Select via Back). No other WF id is referenced.

## §E. Prototype Comparison + State Matrix

- **B1 critique:** rhythm presets answer in a tap and the next-fire line proves the nudge lands inside the reader's actual day. Cost: slightly taller surface than a single field.
- **B2 critique:** minute-exact and native-feeling. Cost: precision demanded before intent, consequence hidden until after confirm, two commits for one preference.
- **Remove 30% result:** cutting the weekday toggles (daily-only) would remove the keep-one-day refusal logic the habit needs — toggles stay; the cut lands on the custom row's helper copy, keeping the row itself.
- **Power User result:** preset tap + Continue = two taps under B1; B2 needs sheet open + wheel + confirm + Continue = four at minimum.
- **Comparison + recommendation:** B1 is recommended — presets plus custom row serve both the satisficing many and the precise few without taxing either, and consequence-before-confirm keeps the ask legitimate. B2 is archived as the precision alternative.

**7-state table:**

| State | WF-024 reading |
|-------|----------------|
| First Visit | goal-adjusted suggestion highlighted, 21:00 daily default, next-fire computed |
| Returning | back-navigation preserves the time draft for the session |
| Loading | N/A — presets and toggles render synchronously |
| Empty | N/A — defaults always present; unpicked is valid, not empty |
| Error | invalid custom time clamps with hint; last-day-off refused with hint (inline, never an error screen) |
| Success | resting content: presets + custom + days + next-fire + advance |
| Disabled | Continue gated only on valid time + ≥1 day (structurally always true via defaults/refusals); Skip always enabled |

**touch target audit (touch-target row):** preset chips ≥44pt, custom row ≥44pt, day toggles ≥44pt, Continue 52pt, Skip ≥44pt; consequence line non-interactive; 44–48 ladder floor met per _app-wide-patterns.md §1.8.

**Layout variant (≥1):** AX5 / SE 375pt — chips wrap to two rows within margins, toggles keep 16pt margins, next-fire wraps, advance pinned above home indicator; Dynamic Type to 200% per _app-wide-patterns.md §1.2.

## §F. UX Direction Gate

- **Approve B1 (rhythm presets + custom row with attached next-fire consequence).** Key choices and their laws: (1) presets over wheel-only — Hick (law: Hick), three anchors decide faster than infinite precision; (2) next-fire consequence attached under the hour — Gestalt proximity + EI-008 consequence visibility (law: Gestalt), the effect is read where the cause is chosen; (3) last-day-off refusal instead of an Empty schedule — Cowan working-memory guard (law: Cowan), the funnel never holds an invalid zero-day plan the reader must remember to fix; (4) Skip keeps defaults without enabling — Apple HIG permission honesty (law: Apple HIG), preference is not permission and the OS ask stays deferred. "Judgment" alone decided nothing.
- **Archive §B:** two concepts tested (rhythm presets vs picker-sheet staging); B1 approved.
- **Archive §C:** B1's one-tap rhythm answer with verifiable consequence wins; B2 archived for taxing the many.
- **Archive §D:** IMMEDIATE hour / CONTEXTUAL days+consequence+Continue / SECONDARY Skip verified with inline recovery.
- **Archive §E:** B1 wins on two-tap power path; toggles kept over helper copy under remove-30%.

## §G. Approved Wireframe

Screen value sentence: Promise the nudge inside the reader's existing rhythm — and prove it with the exact first-fire moment before anything is enabled.

Primary meaning and action: the hour-plus-days decision is the screen; Continue carries it to the first check-in.

Minimum evidence visible now: 3 preset chips, custom time row, weekday toggles, next-fire consequence line, Continue, Skip, day-arc illustration.

Supporting and deferred information: the OS notification permission is deferred to its own step (never asked here); quiet-hours detail lives in later reminder settings, not here.

Dominant information carrier: the preset chips plus next-fire line on ${surface.section} with ${text.primary} question in ${type.headline} — Hero slot AST-006, role illustration, aspect 4:3, bell on day arc.

Grouping map and relationship type: presets group with the custom row (similarity — alternative hour inputs); toggles group with the next-fire line (proximity — days bound to their consequence); advance separated by open space (continuation).

Container inventory with justification: question block [Component: Standard Card §4.1]; preset chips [Component: Tag / Chip §10.3] at 44pt touch targets; custom time row [Component: List Row §7.1]; weekday toggles [Component: Switch / Toggle §9.1] per-day or segmented equivalents; next-fire line (body copy, no component); Continue [Component: Primary Button §3.1]; Skip [Component: Secondary Button §3.2]; chain progress [Component: Page Indicator §11.2].

Open-space role: open space between the consequence line and advance marks the preference/confirmation boundary — the reader verifies the promise before committing.

Overload / long-content strategy: chips wrap, toggles hold margins, consequence wraps at AX sizes; at 375pt nothing scrolls except under AX5, where vertical scroll keeps advance pinned.

Empty-state value and next action: no Empty state (defaults always present); the nearest analog is all-days-off attempt, refused inline with the keep-one-day hint and days unchanged.

Visual Hierarchy #1 → #4 (eye-priority order): #1 time question + presets, #2 days + next-fire consequence, #3 Continue, #4 Skip.

Content Zones Map (A/B/C/D): Action archetype — Zone A hour question, Zone B days + consequence engagement, Zone C day-arc illustration spillover allowed, Zone D Skip utility.

ASCII layout with component references:

```text
+----------------------------------+
| < Back   (OB-6)     [PageIndicator|
| When should we nudge you?        |
| +------------------------------+ |
| | [AST-006 bell on day arc]    | |
| +------------------------------+ |
| (Morning) (Evening*) (Night)     |
|  Custom: 21:00            [44pt] |
|  M T W T F S S  [toggles 44pt]   |
|  first nudge tonight 21:00       |
| [ Continue ]          (52pt, pin)|
|  Skip                  (44pt min)|
+----------------------------------+
```

Component list citing _common-components.md §X.Y: [Component: Standard Card §4.1]; [Component: Tag / Chip §10.3]; [Component: List Row §7.1]; [Component: Switch / Toggle §9.1]; [Component: Primary Button §3.1]; [Component: Secondary Button §3.2]; [Component: Page Indicator §11.2].

Layout variants (≥1 for Medium/Dense): Light density ships one variant — SE 375pt / AX5: chips two-row wrap, toggles keep margins, next-fire wraps fully, advance pinned; Dynamic Type to 200% with no clipping per _app-wide-patterns.md §1.2.

Meaning-group cap note: 4 meaning groups (hour, days+consequence, illustration, advance) — at the ≤4 cap, none added.

Thumb-zone note: chips, toggles, and Continue all sit in the natural thumb sweep with 44pt-plus touch targets; Continue pinned lower-middle at 52pt.

Link-color note: single app-wide action color only on Continue, Skip, and the active chip state (paired with label weight, never color alone) per _common-components.md §16.

A11y notes: all touch targets ≥44pt per _app-wide-patterns.md §1.8; text contrast 4.5:1 / large+UI 3:1 per _app-wide-patterns.md §1.3; Dynamic Type to 200% reflow per _app-wide-patterns.md §1.2; VoiceOver order question → presets → custom → days → consequence → Continue → Skip per _app-wide-patterns.md §1.1; selected preset pairs color with text state, never color alone. Number trace: mobile-ux-fundamentals §5.1 (text 4.5:1, large/UI 3:1; 44pt Apple / 48dp Material build target; 24px WCAG 2.5.8 floor), layout reflow per §4, VoiceOver and gesture-equivalent rules per §9/§8.

Entry/exit: entry WF-023 Continue/Skip carrying goal (suggests default time); exit Continue → WF-003 carrying goal + time, Skip → WF-003 with 21:00 daily default and nothing enabled, Back → WF-023 with draft preserved — matches FS-031 §2.

Source cites: Source UC-010 (schedule feed) with UC-018 preference secondary, Source EI-005, Owner F-029 (Skip path F-032 secondary).

Visible CTA copy (verb + result, realizing the FS-031 actions with identical trigger/enabled/success): Continue renders as "Log my first check-in" (advances carrying goal + time); Skip renders as "Skip to Today" (defaults forward, nothing enabled). Per apple-design-iphone §5 and mobile-ux-fundamentals §5.1, no bare "Continue" label ships without its result.

touch target row: chips ≥44pt, custom row ≥44pt, toggles ≥44pt, Continue 52pt, Skip ≥44pt — 44–48 ladder floor met on every tappable (trace: mobile-ux-fundamentals §5.1 — 44pt Apple build target, 48dp Material, 24px WCAG 2.5.8 floor; positional thresholds per §4; bottom-placed controls sized up per the 12mm lower threshold).
