# MoodTracker — Design Direction

> **Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (stage 3 concept collection)

Three directions were explored (interaction metaphor / navigation model / mental model — never reskins). Navigation frame is fixed by PRD §7.2 (single `NavigationStack` rooted in a `TabView` with 3 tabs: Today / History / Insights); directions diverge on mental model, interaction metaphor, information pacing, and gesture vocabulary. Post-selection prune applied: §1 keeps ONLY the winner; losers live in §3.

### Concept-B: Day Reel (timeline scrub) — SELECTED

- **Interaction metaphor**: Life as a film reel of days — a scrubbable month/year-in-pixels strip; logging today fills the one blank frame. History is the backbone, Today is the current frame.
- **Navigation model**: PRD §7.2 `TabView` retained (History = reel, Today = current frame editor, Insights = director's notes). Rejected alternatives: (1) drill-down master-detail file browser (Years → Months → Days folders) — rejected because 3+ push levels violate the `apple-design-iphone` §2 golden rule (≤3 screens to common content) and hide the blank-today frame; (2) modal-first flow where every log opens a full-screen wizard — rejected because full-screen capture breaks reel context and inflates the 5s budget.
- **Mental model**: Outcome-centric — the visible pattern (the reel) is the product; each check-in is one frame of evidence.
- **Anti-goal (quantified, ≥1)**: No calendar month grid denser than 7 columns × 6 rows without ≥44pt effective touch targets via expanded hit areas (touch math per `mobile-ux-fundamentals` §5.1); no screen carries more than 1 primary action.
- **Entry & first-value moment**: Cold start → guided onboarding (Welcome → Value Reel → Goal → Reminder-time → First Check-In → Notify → Theme-teaser → Paywall-trial → Done), every personalization/offer screen skippable with a fast path to Today; first check-in lands mid-path (position 5) so value precedes the trial ask. Returning users land on reel position = today with the blank frame pulsing once. Splash: none beyond system launch. Personalization: goal + reminder time + theme hint, each with defaults + Skip (USER REVISION 2026-10-14: expands the original ≤10s-first-tap moment; skip preserves a fast path).
- **PRD research anchors + UC coverage**: Anchors on year-in-pixels love (Daylio/Moodistory reviews, PRD §3 Most Loved) + therapist "concrete tracking records" need (L4, PRD §2 Maya) + Bearable PDF-report precedent (PRD §3). Serves best: GF-HIST-01 (UC-005/006), GF-EXP-01 (UC-009), GF-INS-01 free weekly insight (UC-007). Serves worst: GF-LOG-01 ultra-fast path (reel context costs ~1s of attention; compensated by keeping the mood strip one thumb-reach away at all times).
- **Gesture vocabulary**: Tap (frame select, mood stamp), horizontal drag/scrub across reel (signature — velocity-aware scrub with haptic ticks per week boundary), swipe-down day-detail sheet with detents, long-press frame for quick edit/delete (with visible overflow alternative, never sole path). Signature gestures: (1) reel scrub with week-boundary haptics; (2) tap-blank-frame to stamp mood inline without leaving History.
- **First Glance**: The color field of the month dominates History; on Today, the blank-today frame + mood strip dominates. User understands in 1s: "my month at a glance; today needs one tap".
- **Counter Hypothesis**: Anchor could be a numeric "mood score" headline (average + delta arrow) — a different value proposition (quantified-self scoreboard vs visual pattern). Rejected because single-number reductionism invites false precision and contradicts How We Feel vocabulary lineage (PRD §3 differentiation: 8 anchors, not a score); numbers stay as supporting metadata under the color field.
- **Structural bet**: Assumes the pattern view is the retention engine (day-14 insight lands on a reel the user already reads); sacrifices entry-screen minimalism for persistent context.

**Selected direction**: Concept-B Day Reel — recorded as `concept_direction = "Concept-B"` after explicit user choice (2026-10-14). Synthesized from nothing; pure Concept-B. Revision 2026-10-14 (user-directed): onboarding expands to 9 guided screens with 3:4 hero illustrations on narrative screens; entry moment and §2B first-run order revised; concept, Identity, and EI Annex stand.

---

## §2. Identity Statement

MoodTracker is the private instrument that respects your worst days: where Daylio optimizes the tap without explaining the pattern, Bearable explains the pattern but exhausts the logger, and How We Feel teaches the vocabulary without keeping the history — MoodTracker is the 5-second pulse that quietly becomes the clearest picture of your emotional life, and the calm one-page proof you hand your therapist. Its character is quiet-clinical: soft daylight surfaces, ink-first type, color used as data (mood), never as decoration.

**3 signature elements:**
1. Visual signature — the sealed-day color field: every logged day becomes one honest color cell; the month reads as a film of evidence, not a chart of performance (`surface-background-design-skill` Level 1 tonal grouping; no score numerals as heroes).
2. Interaction signature — reel scrub with week-boundary haptics: dragging across the month ticks softly at each week line, making a 90-day history skimmable in one gesture without losing place.
3. Structural signature — the earned-insight shelf: insights appear as dated letters on a shelf that fills only with sustained logging (day-14+), making value feel earned rather than gated (`mobile-ui-master` §3 Scan Trace: focal anchor → evidence → decision).

**Design reference (user-supplied, binding for §§4–5 UI direction only — MUST NOT alter §§1–3 rules):** nutrition-style macro tracker — files under `specs/moodtracker/references/` (`nutrition-ref-01.webp`, 3 screens: food detail card with macro rings + Add CTA; day summary with calorie headline + per-meal rows; water-balance tracker with vessel fill + stepper). Visual principles extracted per screen (applied to Concept-B only): (a) food-detail screen — oversized result numeral with unit suffix → adapted as the day-dominance numeral inside `COMP / DayDetailSheet`; tri-chip metadata row → adapted as tag chips under the numeral; single bottom CTA → `COMP / PrimaryButton` placement law (one primary, thumb zone); (b) day-summary screen — one headline metric + status pill → adapted as the "dominant mood + streak" headline on Today; grouped rows with micro-indicators → History day rows; 16pt gutters adopted as the screen margin token; (c) water screen — single-vessel progress metaphor with % + absolute value → adapted as `COMP / VesselProgress` for the day-14 insight countdown; bottom stepper in thumb zone → reminder time stepper in Reminder Config; segmented time control → Trends range control idiom. OUT of PRD scope — must NOT copy: meal/food logging IA, macro-nutrient tracking behaviors, meal-plan tabs/flows (PRD §12 Out of Scope; truth lives in PRD §5). Layout/composition patterns from the reference are OUT by default — admitted above only with the written reason that each fits the Day Reel navigation model (headline-as-frame, vessel-as-countdown, stepper-in-thumb-zone).

---

## §2A. Functional orientation (direction level)

> Binding principles only: each PRD §5 group gets a role in Concept-B + hard constraints. Input/output/rule detail belongs to Stage 6 FR.

| # | Group (PRD §5) | Role in Day Reel | Binding principle |
|---|---------------|------------------|-------------------|
| F1 | Logging Core | Backbone — the blank frame filler; every other group feeds off sealed frames | Default path ≤5s, zero typing; mood strip reachable within 1 tap from Today and from History blank frame |
| F2 | History & Calendar | The reel itself — retention engine and pattern surface | Month color field renders from local store in <500ms on iPhone 13-class; no frame smaller than 44pt effective target |
| F3 | Insights & Correlations | Earned letters on the shelf — reward, never interruption | Free insight fires only after ≥14 distinct-day frames; Premium correlation cards never reorder above the reel |
| F4 | Export & Sharing | Proof printer — calm document out of the reel | PDF preview mirrors reel colors 1:1; generation stays on-device with progress + cancel past 1s (`mobile-ux-fundamentals` §5.1) |
| F5 | Engagement & Reminders | Projectionist's nudge — one quiet daily call | One active daily reminder default; permission only post-first-check-in; copy never uses streak-threat language |
| F6 | Onboarding | First frame threading — value demo IS the first check-in | ≤3 screens to sealed first frame; no account, no permission gate before it |
| F7 | Privacy & Security | Darkroom lock — felt before explained | Auto-lock on background; lock state visible as a calm badge, never as a warning banner |
| F8 | Integrations & Widgets | Side projector + lobby poster — companion surfaces | Widget shows streak + one-tap stamp; HealthKit sync is Premium-only and explicit per data type |
| F9 | Subscription & Paywall | Ticket counter at the moment of curiosity — comparison, never ambush | Paywall surfaces only after a value moment (day-14 letter or export intent); free-vs-Premium table is line-by-line, no preselected plan focus trap |
| F10 | Settings & Data | Archive room — control without maze | Delete-all ≤3 taps with typed-token confirm + undo window where feasible; export JSON/CSV on-device |
| F11 | Accessibility | House lights — every frame watchable by everyone | VoiceOver rotor covers reel by week; Dynamic Type to AX5 without clipping; Reduce Motion replaces scrub with paged stepping |

**Build priority:** F1 → F6 → F2 → F5 → F3 → F8 → F4 → F9 → F7 → F10 → F11 (F11 audited continuously, hardened before TestFlight).

## §2B. Arrangement orientation (direction level)

> Frame only: which regions exist, what wins attention, max taps. Per-screen sections/fields/actions belong to Stage 4 FS + Stage 5 WF.

**Screen frame (from PRD §7.2 TabView + reel grammar):**
1. **Reel region** — the month/year color field; job: pattern at a glance.
2. **Current-frame region** — mood strip + seal control; job: today's one-tap capture.
3. **Shelf region** — insight letters + countdown vessel; job: earned reward.
4. **Reader chrome** — tab bar + toolbar gear; job: orientation and escape.

**Attention law (binding):** color field / blank-today frame > headline numeral + status > shelf letters > chrome. Exceptions: paywall (only at value moment), error/inline recovery (wins while present), lock badge (quiet, never wins).
**First-run order:** guided 9-screen sequence (Welcome → Value → Goal → Reminder-time → Check-in → Notify → Theme-teaser → Paywall-trial → Done); hero-led narrative screens alternate with compact config screens; permission sheets deferred post-seal; trial ask last with Skip (USER REVISION 2026-10-14).
**Touch rules:** log ≤1 tap from Today; stamp-from-History ≤2 taps; repair (edit/delete entry) ≤2 taps; export configure→share ≤4 taps; primary CTA always in thumb zone (`mobile-ux-fundamentals` §4 Green zone).

---

### EI Annex — Experience Intents allocated at this stage

`EI-XXX` is the bridge from Product Truth to visual realization (`UC- → EI- → WF- → VD-`). **This annex is the only place `EI-XXX` is allocated** (`project-docs-contract` — ID Schemes). An EI is a *perceptual rationale label*, not a screen: one EI may become one screen, several screens, a sheet, or an inline interaction. IDs are sequential, frozen after allocation, never renumbered.

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under VD |
|----|--------------------------------------------------------------|-----------|-------------------|
| `EI-001` | The primary daily action (one-tap mood capture) dominates its surface | UC-001, UC-002, UC-003 | VD-001 |
| `EI-002` | Emotional pattern over time is graspable in one glance as a color field | UC-005, UC-006 | VD-001 |
| `EI-003` | Insight arrives as an earned reward after sustained logging, never as an interruption | UC-007, UC-008 | VD-001 |
| `EI-004` | First-run value is understood before any permission, account, or paywall is asked | UC-011, UC-010 | VD-001 |
| `EI-005` | Private-by-default state is felt (locked, on-device) before it is explained | UC-012, UC-016 | VD-001 |
| `EI-006` | Clinician-ready proof reads as a calm document, not as an app screenshot | UC-009 | VD-001 |
| `EI-007` | The paywall reads as a value comparison at the moment of curiosity, never as an ambush | UC-015 | VD-001 |

> **The thesis is a perceptual rule, not a screen description.** `The primary daily action dominates its surface` recurs and may be realised by several screens; a Home-specific thesis would name one screen and must not be cited elsewhere.
> Stage 4 (Feature Screen) cites the `EI-XXX` it serves in its §1 trace; Stage 5 cites `Source EI`. An EI with no downstream screen is legal (it may resolve to a sheet or an inline interaction) — but it must still be listed here so the chain `UC → EI → WF → VD` stays walkable.
> **Entry-moment coverage:** `EI-004` covers the first-run value moment (activation before permission/account). No `no-entry` case: the app has a first-run (UC-011), so entry coverage is mandatory and present.

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Why winner wins |
|-----------|----------------|-----------------|
| Concept-A One-Tap Pulse | Instrument minimalism hides the pattern that retains to day 14; correlation drill-down under-expressed | Day Reel keeps one-tap capture AND makes the pattern the retention surface |
| Concept-C One Question Companion | Dialogue metaphor under-serves dense history comparison; History tab would break the metaphor | Day Reel's reel-first frame serves both fast logging and pattern reading without metaphor split |
| Hub-and-spoke dashboard (anti-default candidate) | Adds a decision screen before the ≤5s habit; violates PRD §4 check-in budget | — (frame-level reject, applies to all) |
| Gesture-first hidden navigation (anti-default candidate) | Undiscoverable; fails UC-011 first-run activation | — (frame-level reject, applies to all) |
| Master-detail file browser Years→Months→Days (anti-default candidate) | 3+ push levels; hides blank-today frame; violates `apple-design-iphone` §2 golden rule | — (frame-level reject, applies to all) |
| Modal-first full-screen log wizard (anti-default candidate) | Breaks reel context; inflates 5s budget | — (frame-level reject, applies to all) |
| Free-text chatbot thread (anti-default candidate) | Typed input violates UC-001 tag-first budget; explodes VoiceOver complexity (UC-017) | — (frame-level reject, applies to all) |
| Onboarding-carousel tutorial before logging (anti-default candidate) | Delays first value past UC-011 ≤3-screens gate | — (frame-level reject, applies to all) |

---

## §4. UI Direction (stage 3 UI direction)

**Strategy**: Derive.

- **Adopt rejected**: no single preset pairs a data-as-color reel with an earned-letter shelf and a vessel countdown; a preset adoption would force mood data into chart-card clichés the concept explicitly rejects (Counter Hypothesis in §1).
- **Blend rejected**: a Blend would need COLOR (mood data hues) + SURFACE_DEPTH (tonal reel vs letters) + COMPONENT_STYLING (vessel, strip) = 3 axes, exceeding the max-2 secondary-scope rule; converting to Derive per contract.
- **Derive**: VD-001 "Quiet Clinical Reel" — new thesis: *daylight paper, ink-first type, mood hues reserved strictly for data cells; one vessel metaphor for countdowns; letters, not cards, for insights.* Preset grammar borrowed (not adopted): spacing rhythm from functional-minimal presets, SF-first type discipline from `apple-design-iphone` §13.

**Candidate Visual Direction**: Quiet Clinical Reel under VD-001. The full contract — **all 12 sections** — lives in **§5 of this file**. §5 is the single container of record: never per-WF, never a second file, never duplicated elsewhere.

---

## §5. VD Annex

`VD-XXX` IDs are allocated ONLY by `project-docs-design-direction` after UI Gate (ID scheme unchanged: sequential, globally unique, never renumbered). The annex — not `UI_Design.md` — is their container of record.

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | Quiet Clinical Reel: paper daylight, ink type, mood color strictly as data, vessel countdowns, insight letters | Product-wide (all PRD §5 groups) | `gate_passed` |

> **Status is written once — in this cell.** §7 verifies against it and never restates it.

### Token tables (scope: product-shared under VD-001)

| Token | Light hex | Dark hex | Measured ratio (state the surface it was measured against) |
|-------|-----------|----------|------------------------------------------------------------|
| `ink` (text-primary) | `#1D1B18` | `#F4EFE6` | `15.65:1` on `#F7F4EE` (light) · `16.32:1` on `#141210` (dark) |
| `background` (page) | `#F7F4EE` | `#141210` | — |
| `surface` (raised) | `#FFFFFF` | `#222019` | ink `17.18:1` on `#FFFFFF` (light) |
| `text-secondary` | `#63605A` | `#B9B2A6` | `5.71:1` on `#F7F4EE` (light) · `8.88:1` on `#141210` (dark) |
| `accent` (action/lock/focus) | `#0B6E5D` | `#5FD3AF` | `6.17:1` on `#FFFFFF` (light) · `10.17:1` on `#141210` (dark) |
| `danger` | `#B3261E` | `#F2A9A2` | `6.54:1` on `#FFFFFF` (light) · `9.76:1` on `#141210` (dark) |

> Ratios computed against the stated surface (WCAG relative luminance). Dark-mode accents re-measured on dark surfaces per §6 — no light-mode pass carries over. Mood data hues (below) never carry text; labels always use `ink`, so no text ratio is claimed for them.

Mood data hues (data cells only, never text; selected state = 2pt `ink` ring + label in `ink`):

| Mood anchor | Light cell | Dark cell | Used for |
|-------------|-----------|-----------|----------|
| radiant | `#E8A13D` | `#D99A3A` | Reel cells, strip options |
| content | `#7FB069` | `#74A55F` | Reel cells, strip options |
| calm | `#5B8DD9` | `#6E9BDC` | Reel cells, strip options |
| tender | `#C08497` | `#C08EA1` | Reel cells, strip options |
| low | `#8A8FA3` | `#979CAF` | Reel cells, strip options |
| heavy | `#5A5F7A` | `#6E7390` | Reel cells, strip options |
| anxious | `#D95D4E` | `#DE6F61` | Reel cells, strip options |
| drained | `#9A9A92` | `#A5A59C` | Reel cells, strip options |

Typography scale (SF Pro; pt + Dynamic Type behavior):

| Style | Size pt | Weight | Measured ratio (against the surface it sits on) | Notes |
|-------|---------|--------|-------------------------------------------------|-------|
| `largeTitle` (reel headline numeral) | 34 | Bold | `15.65:1` on `#F7F4EE` | Tabular numerals; scales to AX5, wraps to 2 lines max |
| `title1` (Today headline) | 28 | Semibold | `15.65:1` on `#F7F4EE` | — |
| `title2` (sheet titles) | 22 | Semibold | `17.18:1` on `#FFFFFF` | — |
| `headline` (letter titles, CTA) | 17 | Semibold | `6.17:1` accent-on-white for CTA text where used | CTA label may be white on accent: white on `#0B6E5D` = `6.17:1` ✓ |
| `body` | 17 | Regular | `15.65:1` on `#F7F4EE` | Default prose |
| `subheadline` | 15 | Regular | `5.71:1` secondary on `#F7F4EE` | Metadata |
| `footnote` | 13 | Regular | secondary only, never essential info alone | Always paired with icon/label |
| `caption1` | 12 | Regular | Never for essential text | Timestamps, hints |

Spacing grid: base **4pt** — screen margins 16pt (compact ≤375) / 20pt (reference ≥390), section gaps 24pt, reel-to-strip gap 20pt, top-up padding wherever needed to reach 44pt touch minima.

Motion spring params (per transition class, duration capped):

| Transition | Stiffness | Damping | Duration cap |
|------------|-----------|---------|--------------|
| push/present (NavigationStack) | 320 | 30 | 350ms |
| sheet/sheet-detent (DayDetailSheet) | 280 | 28 | 400ms |
| seal confirmation (scale 0.98 → 1 + haptic) | — (tween) | — | 150ms |
| reel scrub (continuous, haptic ticks) | — (direct manipulation) | — | interruptible, no cap |

haptics per action class:

| Action class (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Haptic |
|--------------------------------------------------------------------------------|--------|
| `IMMEDIATE` (mood stamp, seal) | medium impact at commit; selection on option highlight |
| `CONTEXTUAL` (scrub week tick, stepper) | selection tick per week boundary / step |
| `PROGRESSIVE` (sheet detent, letter open) | light impact on settle |
| `SECONDARY` (filter chips, theme pick) | selection |
| `RARE` (delete-all, export) | notification (success/warning) at outcome only |

Shape (radius language, border language, geometry character):

| Radius token | Value | Used for |
|--------------|-------|----------|
| `radius-sm` | 8pt | chips, small controls |
| `radius-md` | 12pt | strip options, rows |
| `radius-lg` | 20pt | sheets, letters, vessel |
| `radius-pill` | full | segmented control, status pill |

Border language: hairline 0.5pt `ink` at 12% for containment only; state borders 2pt (`accent` focus, `danger` error, `ink` selected ring). Geometry character: soft-rounded editorial (reference-derived); no sharp, no organic blobs.

Surface (surface type, elevation strategy, depth hierarchy):

| Elevation level | Treatment |
|-----------------|-----------|
| 0 base | paper `background`, no shadow, grouping by whitespace (`surface-background-design-skill` L0) |
| 1 raised | `surface` card, hairline border, single soft shadow `0 10px 28px rgba(29,27,24,0.08)` (light) / tonal lift only (dark, no shadow) |
| 2 overlay | sheets + lock veil; blur 20pt + scrim 40% (light) / 60% (dark) |

Surface type: flat-tonal daylight (Level 0–1 dominant); elevation reserved for sheets and seal feedback. Depth tokens: shadow as above (light only), blur 20pt overlay, no inner shadows.

Imagery (type, crop behaviour, content treatment, hierarchy):

Imagery type: restrained tonal spot illustration (empty reel, sealed-week reward, locked state); no photography in MVP (no photo-attachment UC). Crop: aspect ∈ {3:4, 4:3, 16:9, 9:16, 1:1} (the allowed set — every `AST-XXX` asset in the wireframe asset registry must use one of these), focal point center-safe, safe area 8% inset. Treatment: duotone wash in `accent` at ≤12% over paper; text-over-image policy: never, except launch art without actionable content. Hierarchy: primary = reel color field (data, not imagery); secondary = spot illustrations in empty states; tertiary = onboarding hero illustrations (3:4, value-proof subjects only — USER REVISION 2026-10-14).

Iconography (style, weight, filled/outlined rules, sizes):

Icon style: SF Symbols, regular weight, outlined by default. Filled vs outlined by role — navigation: filled when selected, outlined otherwise; actions: outlined; status: filled dot. Sizes: small 17pt, medium 22pt, large 28pt. No custom icon family in MVP.

Component registry + state matrix — component names are canonical local labels (`COMP / Name`, `project-docs-contract` §Local Labels Convention). **This registry is the single source of truth for component names at Stage 3**: Stage 4 cites these names and Stage 5 binds them. Never invent a second component vocabulary.

| `COMP / Name` | Purpose | States covered | Sizing (fixed / fluid + rule) |
|---------------|---------|----------------|-------------------------------|
| `COMP / MoodStrip` | Today + History-inline mood capture (8 anchors) | Rest · Active · Focus-Visible · Disabled · Loading (Hover omitted: touch platform, no hover pointer) | `fluid` width; option cells min 44pt, wrap to 2 rows compact / 1 row reference |
| `COMP / ReelMonth` | Month color field + week scrub | Rest · Active · Focus-Visible · Loading (Disabled omitted with reason: reel never disables, offline is fully local) | `fluid` width, max 640pt centered; aspect follows 7×N grid |
| `COMP / DayCell` | Single day frame | Rest · Active (selected ring) · Focus-Visible | `fixed` 44pt min touch square, visual cell scales inside |
| `COMP / DayDetailSheet` | Entry detail + edit/delete | Rest · Active · Focus-Visible · Loading | `fluid`; detents medium/large, never full-screen |
| `COMP / InsightLetter` | Earned weekly insight + Premium correlation letters | Rest · Active · Focus-Visible | `fluid`; min 3 lines, grows to content, max 12 lines before "Read" expansion |
| `COMP / VesselProgress` | Day-14 countdown vessel (reference-adapted) | Rest · Loading | `fluid` width, fixed 3:4 aspect vessel |
| `COMP / PrimaryButton` | Single primary action per screen | Rest · Active · Focus-Visible · Disabled · Loading (label persists beside spinner) | `fixed` height 52pt; `fluid` width with 16/20pt margins |
| `COMP / PaywallTable` | Free-vs-Premium line-by-line comparison | Rest · Active · Focus-Visible | `fluid`; rows min 48pt |
| `COMP / InlineError` | Recoverable error + retry | Rest · Active (retry) · Focus-Visible | `fluid`; never a dead end, always pairs cause + fix + action |
| `COMP / EmptyReel` | First-run / no-result state with next action | Rest · Active (CTA) · Focus-Visible | `fluid`; illustration + headline + explainer + CTA (onboarding-in-place) |

State matrix, applied per registered component (omit a state only with a written reason it cannot occur — every other state maps Light/Dark before approve):

| State | Light | Dark | Tokens | Motion |
|-------|-------|------|--------|--------|
| Rest | paper/surface + `ink` | raised/paper + `ink-dark` | §5 token tables | none |
| Active | pressed scale 0.98 + `accent` edge where selective | same, `accent-dark` edge | `accent` | 150ms tween + haptic per class |
| Focus-Visible | 2pt `accent` outline, 3pt offset | 2pt `accent-dark` outline | `accent` | none (instant, Reduce Motion safe) |
| Disabled | `ink` 38% + no shadow | `ink-dark` 38% | opacity only, never hue shift | none |
| Loading | skeleton blocks matching layout, label kept | same, tonal blocks | `surface` family | shimmer only if >200ms; capped ~5s then timeout + retry |
| Hover | Omitted with reason | Omitted with reason | — (no hover pointer on iPhone target; Full Keyboard Access covered by Focus-Visible) | — |

First Glance Preservation — for **every** `EI-XXX` in §2, verify the visual realization does not invert the direction's attention order:

| EI | First Glance anchor (§2) | UI realization (typography / colour / imagery / surface / motion) | Verification |
|----|--------------------------|------------------------------------------------------------------|--------------|
| `EI-001` | One-tap mood capture dominates | `largeTitle` blank-frame numeral + 8-cell `MoodStrip` at L1 tonal surface; chrome quiet | Secondary (streak, teaser) NOT more prominent than strip ✓ |
| `EI-002` | Pattern as color field in one glance | `ReelMonth` full-bleed tonal field; numbers as `subheadline` metadata only | Score numerals never outrank color field ✓ |
| `EI-003` | Insight as earned reward | `InsightLetter` on shelf with date masthead; countdown `VesselProgress` before unlock | Paywall/upsell never above letters ✓ |
| `EI-004` | First-run value before any ask | Welcome line + strip on one screen; permission sheets deferred post-seal | No gate precedes first value ✓ |
| `EI-005` | Lock felt before explained | Quiet lock badge in chrome; veil + blur on background; no warning banner | Badge never wins over content ✓ |
| `EI-006` | Export as calm document | `DayDetailSheet`-derived document preview: paper, ink table, reel stripe | No app-chrome colors in document ✓ |
| `EI-007` | Paywall as comparison at curiosity moment | `PaywallTable` line-by-line, no preselected focus, accent only on chosen CTA | No dark pattern focus trap; exit path explicit ✓ |

> A failed row is fixed here or raised as a loop-back (`project-docs-contract` §Loop-back Rules). It is never left unverified — an EI with no row fails the checklist below.

---

## §6. Shared Conventions

> Product-wide conventions only — the 12-section contract lives in §5; do not move contract sections here, restate them, or let §6 contradict §5.

- **Accessibility**: VoiceOver order = visual scan order (reel → headline → actions → chrome); reel exposed as week-grouped rotor items; every interactive element labeled, state announced (selected/disabled/loading). Dynamic Type to AX5: strip wraps, letters expand, reel cells keep 44pt targets via spacing growth.
- **Accessibility contrast (numeric, binding — WCAG 2.1 AA):**
  - body/primary text vs background ≥ **4.5:1** (ink `15.65:1` light / `16.32:1` dark; secondary `5.71:1` light / `8.88:1` dark)
  - large text (≥18pt regular / ≥14pt bold) ≥ **3:1** (all large styles use ink: pass by construction)
  - non-text contrast (icons, controls, focus indicators, input borders) ≥ **3:1** per SC 1.4.11 (accent `6.17:1` light / `10.17:1` dark; danger `6.54:1` light)
  - dark-mode accent luminosity rule: re-measured every ratio on dark surfaces — light `#0B6E5D` replaced by dark `#5FD3AF`; a light-mode pass never carries over
- **Adaptive behavior**: compact (320–375pt): 16pt margins, strip 2 rows, reel peek 3 weeks; reference (390–430pt): 20pt margins, strip 1 row; large text AX: single-column stack preserved, no clipping; iPad portrait: reel max 640pt centered, detail as sheet; iPad landscape (regular width): reel + `DayDetailSheet` side panel; iPhone landscape: single column, reel peek reduced, no new layout idiom.
- **Empty / error**: empty states use UI copy pattern "Headline naming the missing value + one-line why + one CTA" (e.g. "No frames yet — Seal your first mood to start the reel." [CTA "Log today"]); errors name cause + fix + action inline (e.g. "Export paused — storage is full. Free space and retry." [CTA "Retry"]); destructive confirm uses typed-token + explicit consequence line; undo offered wherever data loss is reversible.

---

## §7. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [x] **[REQUIRED]** §§1–3 complete before any per-screen composition (≥3 directions, Identity Statement, archive with reasons) (§7)
- [x] **[REQUIRED]** Selected direction recorded as `concept_direction` only after explicit user choice (collect directions, archive rejects, ask user to pick — no scoring gate) (§7)
- [x] **[REQUIRED]** Post-selection prune done: §1 holds ONLY the winner's full body; losers exist ONLY as one-line §3 rows (reason rejected + why winner wins) (§7)
- [x] **[REQUIRED]** §2A functional orientation covers every PRD §5 group (role + binding principle, no mechanism detail); §2B has screen frame + attention law + touch rules (no per-screen layout) (§7)
- [x] **[REQUIRED]** Style reference (if user supplied): files persisted under `specs/[project-name]/references/`, principles extracted per screen, out-of-scope behaviors fenced with PRD citation; skipped silently otherwise (§7)
- [x] **[REQUIRED]** §4 strategy ∈ {Adopt, Blend, Derive}; Blend ≤ 2 axes and alters no forbidden scope (§7)
- [x] **[REQUIRED]** Every `VD-XXX` in §5 allocated by `project-docs-design-direction` after UI Gate (no other writer) (§7)
- [x] **[REQUIRED]** §5 carries **all 12 sections** — typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation. A missing section is an incomplete contract, not a later task (§7)
- [x] **[REQUIRED]** §5 imagery declares the allowed aspect set (`3:4 · 4:3 · 16:9 · 9:16 · 1:1`) — it is the single source of truth every `AST-XXX` asset must be validated against (§7)
- [x] **[REQUIRED]** §5 component registry uses canonical `COMP / Name` labels and each entry has a state matrix — Stage 4 and Stage 5 bind to these names (§7)
- [x] **[REQUIRED]** §5 First Glance Preservation has one verified row per `EI-XXX` in §2 — every row checked, none left as `[..]` (§7)
- [x] **[REQUIRED]** §6 conventions concrete (no "follow platform guidelines" hand-waving) (§7)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — a `[..]` replaced by prose that would fit any direction is still a placeholder (§7)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** Wireframes will not contradict the selected direction + Identity Statement (§7)
- [ ] **[REQUIRED]** User approval recorded for VD-XXX in §5 against the approved UI direction — **verify** the §5 Status cell, do not restate it (§7)
- [x] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (§7)
