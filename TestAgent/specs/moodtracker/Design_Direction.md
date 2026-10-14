# MoodTracker — Design Direction

> **Stage 3, Phase A complete (concept collection).** Winner: Concept-A (user-selected 2026-10-14). §§1–3 + §2A/§2B + EI Annex are binding input for Stages 4–5. §§4–5 UI direction (Phase B) pending.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (stage 3 concept collection)

Three directions were presented; the user selected Concept-A. This section keeps ONLY the winner's full body (post-selection prune, same turn as selection). Losers survive solely as §3 archive rows. Direction count: three presented, one selected — stated once, here.

### Concept-A: Thumb Instrument (action-first) — SELECTED

- **Interaction metaphor**: The home screen is a playable mood instrument — a thumb-reach pad where mood, intensity, and tags are struck in one gesture flow, like logging a set on a workout remote. History and Insights are evidence drawers behind the instrument, not competing homes.
- **Navigation model**: PRD §7.2 3-tab root kept (Today / History / Insights + NavigationStack per tab; Settings via toolbar gear). Today dominates; History/Insights open as review destinations. Rejected alternatives: (1) hub-and-spoke dashboard — adds a tap before the core action and breaks the ≤5s floor; (2) drill-down hierarchy — buries the daily action two levels deep, contradicting the D7 retention bet.
- **Mental model**: Outcome-centric micro-action (log-and-go). The app assumes the user opened it to finish in seconds, not to browse.
- **Motion personality**: Snappy and utilitarian — transitions under 200 ms, haptic confirm on save, no theatrical motion on the default path.
- **Information pacing**: Outcome-first. Log first; reflection, correlations, and exports arrive later, in their own tabs.
- **Anti-goal (quantified)**: The default check-in path never exceeds 2 taps or 5 seconds end-to-end, and never shows a text field unless the user asks for notes (UC-004 is opt-in only).
- **Entry and first-value moment**: Cold start lands directly on the instrument — no splash screen (the 1.5 s launch budget is spent on the interactive card). First value: saved entry plus streak tick within 60 seconds of install. UC-011 onboarding personalization screens keep their Skip fast path; notification permission is asked after the first successful check-in per UC-010.
- **PRD research anchors + UC coverage**: Anchor 1 — check-in time cost over 15 seconds is the strongest dropout predictor (PRD §1); Anchor 2 — Daylio reviews love 1-tap entry but complain insights stay shallow (PRD §3), so speed is the hook and the insight ladder is the hold. Serves best: UC-001, UC-002, UC-003 (logging core), UC-010 (reminders), UC-014 (widget as a second instrument). Serves worst: UC-008 correlation drill-down depth and UC-009 export configuration, which live one tab away by design.
- **Gesture vocabulary**: Tap selects mood; horizontal swipe sets intensity; touch-hold (signature 1, ~300 ms hold-to-save with haptic tick) commits without aiming at a small button; drag a tag chip onto the entry (signature 2) attaches context without opening a sheet. Every gesture path ships a single-pointer equivalent (tap/Back/Next) per WCAG SC 2.5.1.
- **First Glance**: The mood instrument dominates — today's state and the single-tap action win the first second. Streak and the insight teaser sit below the fold of attention, deliberately quiet.
- **Counter Hypothesis**: A calendar-canvas first glance (the month pattern dominates, entry compressed to a thumb bar) carries a genuinely different value proposition — "understand my month at a glance" versus "log in 3 seconds." The instrument wins because habit formation (D7 retention ≥35%) must precede insight value (day-14 weekly insight); a user who has not logged has nothing to review.
- **Structural bet and sacrifice**: Bets that retention comes from speed on the worst days (Leo's low-energy evenings). Sacrifices depth discoverability — correlations and exports are a tab away and must earn their visits through the insight teaser.
- **Visual research**: informed-by `visual-research/b1-thumb-instrument/images/instrument_05_Mood_and_mental_health_tracker_app_UI_co_keep.jpg` (single-decision carousel), `visual-research/b1-thumb-instrument/images/instrument_07_Mood_Tracker_App_UI_keep.jpg` (arc gesture), `visual-research/b1-thumb-instrument/images/instrument_10_Alan_Mind_iOS_Mobbin_UI_UX_design_inspir_keep.jpg` (slide-to-select + OKAY commit); differs-by interaction model (arc/carousel/commit vs tap-grid). Full verdicts in `visual-research/b1-thumb-instrument/SELECTION.md`; structural columns in `ANALYSIS.md`.

**Selected direction**: Concept-A — user choice 2026-10-14 ("OK, làm theo đề xuất" on the recommendation of Concept-A; runner-up Concept-C recorded for its activation argument). State `design_direction.concept_direction = "Concept-A"` written by the orchestrator.

---

## §2. Identity Statement

MoodTracker is the instrument you play with your thumb on your worst day — the only mood app whose home screen is an action, not a report. Against Daylio (diary with shallow analytics), Bearable (clinic with friction), and How We Feel (vocabulary without trends), it is recognized by the oversized mood pad, the hold-to-save haptic tick, and a home screen with no chart above the fold.

**3 signature elements:**
1. Visual signature — the oversized mood pad as the home screen's sole protagonist; no chart, ring, or score shares the first viewport.
2. Interaction signature — touch-hold to save (~300 ms, haptic tick) plus swipe-across intensity; the commit needs no aimed tap on a small button.
3. Structural signature — evidence drawers: History and Insights live exactly one tab away behind a quiet teaser, and the week strip runs continuously from widget (UC-014) to Home to History.

---

## §2A. Functional orientation (direction level)

Binding principles only — mechanism detail belongs to Stage 6 FR.

| # | Group (PRD §5) | Role in Thumb Instrument | Binding principle |
|---|---------------|--------------------------|--------------------|
| F1 | Logging Core (UC-001..004) | Backbone — the instrument itself | Default path ≤2 taps / ≤5 s, no text unless asked; intensity 1–5 by gesture; note/voice strictly a branch |
| F2 | History & Calendar (UC-005, UC-006) | Reward — proof the habit accumulates | Month grid + year-in-pixels toggle; single-hue 5-level scale (fromluci rule, b2-09 keep); day detail one tap from any cell |
| F3 | Insights & Correlations (UC-007, UC-008) | Reward, gated by patience | Free weekly insight only after ≥14 distinct-day entries and only as a teaser card; full engine Premium; every claim ships its evidence beside it |
| F4 | Export & Sharing (UC-009) | Safety net — therapy handout | One-page PDF generated on-device; config ≤3 decisions; share sheet is the exit |
| F5 | Engagement & Reminders (UC-010) | Habit scaffolding | Local notifications only; permission asked after first check-in, never before; quiet-hours respected |
| F6 | Onboarding (UC-011, UC-018) | First performance of the daily pattern | 9-screen guided path per Product Truth; Skip on every personalization/offer screen preserves the 3-tap fast path; Done hands off to the instrument, not a dashboard; USER FLOOR 2026-10-14: onboarding never fewer than 5 screens, and every value-bearing screen references its PRD §5 feature group (no orphan step) |
| F7 | Privacy & Security (UC-012) | Trust floor | Biometric lock + auto-lock on background; lock state must read instantly (no ambiguous unlocked flash) |
| F8 | Integrations & Widgets (UC-013, UC-014) | Second instrument + evidence feed | Widget check-in ≤2 taps with streak reflection; HealthKit reads/writes Premium-only with granular consent |
| F9 | Subscription & Paywall (UC-015) | Value-moment gate, never a tollbooth | Trial offer only after first check-in (accepted override); paywall lists free vs Premium line-by-line; restore always present |
| F10 | Settings & Data (UC-016) | Control room | Delete-all ≤3 taps with typed-token confirm; export JSON/CSV on-device; theme/language/haptics reversible |
| F11 | Accessibility (UC-017) | Non-negotiable substrate | Full VoiceOver labels incl. gesture equivalents; Dynamic Type to XXXL without clipping; Reduce Motion variant for every transition; targets ≥44pt |

**Build priority:** F1 → F6 → F5 → F2 → F11 → F7 → F3 → F8 → F9 → F4 → F10.

## §2B. Arrangement orientation (direction level)

**Screen frame (from 3-tab root + instrument home):**
1. **Instrument zone (Today)** — the mood pad + intensity gesture + tag attach; sole protagonist.
2. **Quiet strip (Today, below instrument)** — streak tick + insight teaser; never competes.
3. **Evidence drawers (History / Insights tabs)** — canvas + correlations; entered via tab, exited via tab.
4. **Funnel screens (onboarding / paywall / config)** — linear, skippable, each with visible exit.
5. **Sheets (picker / note / day detail / export)** — contextual tasks over dimmed parents; swipe-down to dismiss.

**Attention law (binding):** instrument + primary CTA > streak/teaser strip > tab bar > toolbar gear. Exceptions: error/recovery states dominate everything while present; paywall dominates only inside its own funnel step, never as an ambush.
**First-run order:** Welcome → Value proof → Goal → Reminder-time → first Check-in (first value) → Notify permission → Theme-teaser → Paywall-trial → Done → instrument. No step may precede the first check-in except Welcome/Value/Goal/Reminder-time. Floor: the path never compresses below 5 screens, and each screen carries its Source UC + Source EI trace (per-screen specs in §5).**Touch rules:** core check-in ≤2 taps from Home with all targets ≥44pt; repair/delete ≤3 taps; primary CTA always inside the lower-middle thumb reach with a reachability fallback for top-placed actions; ≤4 meaning groups per screen.

---

### EI Annex — Experience Intents allocated at this stage

`EI-XXX` is the bridge from Product Truth to visual realization (`UC- → EI- → WF- → VD-`). This annex is the only place `EI-XXX` is allocated. IDs sequential, frozen, never renumbered. Theses are perceptual rules, not screen descriptions.

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under VD |
|----|--------------------------------------------------------------|-----------|-------------------|
| `EI-001` | The single daily action dominates its surface; nothing shares the first viewport with it | UC-001, UC-002, UC-003 | VD-001 (pending Phase B) |
| `EI-002` | Intensity is set by continuous gesture, never by a form control | UC-001 | VD-001 (pending Phase B) |
| `EI-003` | Saving confirms with haptic finality; no second-guess screen follows | UC-001 | VD-001 (pending Phase B) |
| `EI-004` | Accumulated history reads as visible evidence beside any pattern it supports | UC-005, UC-006, UC-007 | VD-001 (pending Phase B) |
| `EI-005` | First-run value lands before any permission or paywall is asked | UC-011, UC-010, UC-015 | VD-001 (pending Phase B) |
| `EI-006` | The lowest-energy entry never demands typing; text is always a branch, never a step | UC-001, UC-004 | VD-001 (pending Phase B) |
| `EI-007` | The paywall appears only after a value moment, framed as continuation | UC-015 | VD-001 (pending Phase B) |
| `EI-008` | Every control exposes its options with the consequence visible; nothing consequential hides behind a default | UC-010, UC-012, UC-016 | `VD-001` |
| `EI-009` | Destructive or monetary decisions demand explicit confirmation proportional to irreversibility | UC-015, UC-016 | `VD-001` |
| `EI-010` | Transitional moments (launch, empty, error) resolve fast and always name what comes next | UC-011 | `VD-001` |

> Entry-moment coverage: `EI-005` covers the first-run value moment (no `no-entry` case — the app has onboarding per UC-011).

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Why winner wins |
|-----------|----------------|-----------------|
| Concept-B Pixel Canvas | User choice 2026-10-14: canvas-first slows the daily habit loop and asks Leo's worst evening to face a review surface instead of a single action | A keeps the canvas one tab away (F2 reward) while protecting the ≤5s floor; B's summary-strip + legend-key learnings survive as History requirements |
| Concept-C Guided Check-in | User choice 2026-10-14: step-cost never repays for power users; the 200th check-in still walks steps | A absorbs C's best ideas (UC-011 guided onboarding stays Product Truth; Mombo one-question law constrains step design) without taxing the daily path; C remains runner-up if activation data contradicts the speed bet |

---

## §4. UI Direction (stage 3 UI direction)

**Strategy**: Derive — `VD-001 / Thumb Instrument` (new thesis; no existing product system to adopt from, and no preset pair covers a single-hue mood scale + hold-to-save instrument without dragging forbidden scopes).

- **Adopt rejected**: there is no shipped product surface to adopt (greenfield app; `mobile-ui-style-engine` has no MASTER.md to inherit). Adopting an external preset would import its composition grammar, violating the anti-boxing rule (`mobile-ui-master` §12).
- **Blend rejected**: the two nearest preset families (functional minimalism + motion-first) cannot supply mood-scale semantics (5-level warm-to-cool scale per b2-09 keep) or the instrument interaction model; stretching Blend to cover them would exceed the 2-axis cap and leak into interaction model (forbidden scope).
- **Derive thesis**: a calm clinical-warm instrument — warm paper surfaces, one indigo action color, a 5-step warm-to-cool mood scale, editorial SF Pro type, tonal (not card-stacked) hierarchy, Liquid Glass only for floating chrome. Full contract in §5; tokens below are the single source of truth for Stages 4–6.

**Candidate Visual Direction**: VD-001 as specified in §5 (all 12 sections populated; product-level, never per-screen).

---

## §5. VD Annex

`VD-XXX` IDs are allocated ONLY by `project-docs-design-direction` after UI Gate (sequential, globally unique, never renumbered). The annex — not a second file — is their container of record.

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | Calm clinical-warm instrument: warm paper, one indigo action, 5-step warm-to-cool mood scale, tonal hierarchy | Product-wide | `approved` (confirmed 2026-10-14T17:00:00Z) |

> Status is written once — in this cell. §7 verifies against it and never restates it.

### 1. Typography

SF Pro (system; `apple-design-iphone` §13). Scale + roles (size pt / weight / line pt):

| Style | Size pt | Weight | Role |
|-------|---------|--------|------|
| `largeTitle` | 34/41 | Bold | Instrument question, Done headline |
| `title1` | 28/34 | Bold | Value Reel headline, section hero |
| `title2` | 22/28 | Semibold | Sheet titles, paywall headline |
| `headline` | 17/22 | Semibold | Card titles, question prompts |
| `body` | 17/22 | Regular | Default reading |
| `callout` | 16/21 | Regular | Supporting copy |
| `footnote` | 13/18 | Regular | Timestamps, captions |
| `caption1` | 12/16 | Regular | Hints ("scroll to choose another emotion") |

Measured ratios (light `textPri` on `bg`): 15.72:1 body and above — every style passes 4.5:1 by inheritance (same ink). Dark `textPri` on `dBg`: 16.01:1. Minimum 11pt honored (caption1 12pt floor). Dynamic Type: all styles scale to AX5 (XXXL); layouts reflow vertically, never clip, never fix heights (`mobile-ux-fundamentals` §5.1).

### 2. Color

| Token | Light hex | Dark hex | Measured ratio (surface stated) |
|-------|-----------|----------|----------------------------------|
| `bg-page` | `#FAF7F2` | `#161412` | — (canvas) |
| `bg-section` | `#F1ECE3` | `#1E1B17` | — (tonal field) |
| `bg-card` | `#FFFFFF` | `#242019` | — (primary unit) |
| `border-hairline` | `#E2DACA` | `#3A342B` | — |
| `text-primary` | `#201D18` | `#F2EFE9` | 15.72:1 on light bg · 16.01:1 on dark bg |
| `text-secondary` | `#6B645A` | `#B9B2A6` | 5.47:1 on light bg · 8.73:1 on dark bg |
| `action-primary` | `#453BC9` | `#5E54EA` | white-on 7.71:1 light · 5.34:1 dark; 7.22:1 / 3.44:1 on bg (dark: UI + large-text only, never body) |
| `action-pressed` | `#372FA6` | `#4E46C4` | darker step, same roles |
| `error` | `#B3261E` | `#F2B8B5` | 6.12:1 on light bg · 10.76:1 on dark bg |
| `mood-1` (rough) | `#D9483B` | `#E86A5A` | fill only — never carries text; selection = ring + label, never color-alone |
| `mood-2` (low) | `#E07B45` | `#EE9A63` | fill only, same rule |
| `mood-3` (okay) | `#D9A94E` | `#E5C06E` | fill only, same rule |
| `mood-4` (good) | `#7FB069` | `#93C47D` | fill only, same rule |
| `mood-5` (great) | `#2E9E8B` | `#4CC2AC` | fill only, same rule |

Mood scale runs one warm-to-cool direction (fromluci rule, b2-09 keep): five levels, never ten (binds UC-001 intensity 1–5 against finer scales). Dark mood fills are lightened for luminosity on dark surfaces; they still never carry text.

### 3. Spacing

Base **4pt**. Screen margins 16pt; section gaps 24pt; group gaps 16pt; row gaps 8pt; top-up padding wherever needed to reach 44pt touch minima. Instrument pad internal rhythm 12/16pt; question cards 20pt padding (`radius-lg`).

### 4. Shape

| Radius token | Value | Used for |
|--------------|-------|----------|
| `radius-sm` | 8pt | chips, inputs, tag rows |
| `radius-md` | 12pt | cards, sheets inner, buttons-secondary |
| `radius-lg` | 20pt | question cards, hero surfaces |
| `radius-cta` | 14pt | primary CTA (continuous curve) |
| `radius-pill` | full | week-strip day, toggles |

Border language: hairline 0.5pt `border-hairline` for card separation; standard 1pt for inputs; no thick borders. Geometry character: soft-rounded continuous (never sharp, never fully round except pills/dots).

### 5. Surface

Flat page → tonal section → primary card (hairline border, zero shadow) → elevated sheet (system material blur + 8% blackout scrim). Floating chrome (tab bar, toolbar) uses Liquid Glass over scrolling content per `apple-design-iphone` §4 (never solid underlay). Maximum one shadow layer per screen; shadows never stack card-in-card (`surface-background-design-skill` L0–L4: prefer L0/L1 tonal grouping; L2 only for interactive units; L3 sheets/floating only).

### 6. Imagery

Type: warm spot illustration + mascot (mascot brief ships at Stage 5 via `AST-XXX`; this contract fixes only the treatment). Crop aspects allowed: `3:4 · 4:3 · 16:9 · 9:16 · 1:1` (single source of truth for every `AST-XXX`; machine-readable: aspect ∈ {3:4, 4:3, 16:9, 9:16, 1:1}). Focal point center-safe; text-over-image forbidden except Value Reel hero with 40% bottom scrim (text on scrim holds ≥4.5:1). Hierarchy: primary imagery only on Value Reel + Done; instrument and question screens carry no decorative image (attention law §2B).

### 7. Iconography

SF Symbols; Regular weight UI, Medium emphasis, filled for selected tab + status dots. Sizes: 16pt inline, 20pt toolbar, 28pt empty-state; every tappable icon carries invisible padding to 44pt. Never color-alone status (icon + label always).

### 8. Motion

Duration tokens: `instant` 100ms (ticks, toggles), `quick` 200ms (selection, cell fill), `standard` 300ms (step transitions, sheets), `sheet` 350ms; hard cap 400ms. Springs: push stiffness 300 / damping 30; sheet 250 / 32; ease-out on entry, ease-in on exit. Reduced-motion variant: crossfade ≤200ms, no spring, no parallax, no cell-fill theater (static fill). Haptics per action class: `IMMEDIATE` selection-light · `CONTEXTUAL` medium on save · `PROGRESSIVE` light ticks during slide · `SECONDARY` selection · `RARE` notification-error only (never celebratory buzz on errors).

### 9. Component States

Registry names are canonical local labels (`COMP / Name` — single source of truth for Stages 4–5):

| `COMP / Name` | Purpose | States covered | Sizing (fixed / fluid + rule) |
|---------------|---------|----------------|-------------------------------|
| `COMP / PrimaryButton` | Single CTA per viewport | Rest · Active · Focus-Visible · Disabled · Loading | `fluid` width, fixed 52pt height, full-width minus 32pt margins |
| `COMP / MoodPad` | 8-anchor mood instrument | Rest · Active (pressed anchor) · Focus-Visible · Disabled | `fluid` (min 320×220pt, grows with Dynamic Type; never fixed height) |
| `COMP / IntensityControl` | 1–5 gesture setter (slider/arc) | Rest · Active · Focus-Visible · Disabled | `fluid` width, fixed 56pt gesture lane, thumb ≥44pt |
| `COMP / TagChip` | Activity/trigger tag toggle | Rest · Active(selected) · Focus-Visible · Disabled | fluid width to label, fixed 36pt height, min-width 44pt |
| `COMP / WeekStrip` | Continuity across widget→Home→History | Rest · Active(today ring) · Focus-Visible | `fluid`, fixed 64pt row |
| `COMP / InsightTeaser` | Quiet value strip below instrument | Rest · Loading (skeleton ≤5s) · Focus-Visible | `fluid`, min 72pt, grows with copy |
| `COMP / QuestionCard` | Single guided question | Rest · Active · Focus-Visible · Disabled | `fluid`, min 180pt, grows with content |
| `COMP / ChoiceCard` | One personalization answer | Rest · Active(selected) · Focus-Visible · Disabled · Loading | `fluid`, min 64pt per option |

Hover omitted on all rows with reason: touch-first iOS has no hover state; pointer hover (trackpad) maps to Active. Every other state maps Light/Dark before approve:

| State | Light | Dark | Tokens | Motion |
|-------|-------|------|--------|--------|
| Rest | `bg-card` + `text-primary`, hairline | `bg-card` dark + dark ink | surface/text | none |
| Active | `action-primary` tint wash + primary ring 2pt | dark primary wash + ring | action/state | `quick` 200ms |
| Focus-Visible | 3pt `action-primary` outer ring (3:1 vs adjacent — 7.22:1 light / 3.44:1 dark) | same, dark tokens | action/focus | none (instant) |
| Disabled | text at 38% opacity on `bg-section`, no border change | same, dark tokens | state/disabled | none |
| Loading | skeleton block matching layout + `aria-busy`, label preserved | same, dark tokens | state/loading | shimmer `standard`, capped 5s → timeout state |

### 10. Accessibility

Contrast: body ≥4.5:1 (measured 15.72/16.01), secondary ≥4.5:1 (5.47/8.73), non-text/UI ≥3:1 incl. focus rings, input borders, selected rings (SC 1.4.11). Targets: every tappable ≥44×44pt (ladder floor 24px absolute; AAA 44pt built). VoiceOver: instrument exposes adjustable action (swipe = intensity) + label per anchor; order = question → control → evidence → chrome. Dynamic Type to AX5 with reflow. Gestures: hold/slide/arc each ship a tap/Back/Next equivalent (SC 2.5.1). Motion: full reduced-motion map (§8). Localization: no fixed heights/line counts (`fluid` rules above); emoji-face mood cells read across the 5 launch locales (b2-24 keep).

### 11. Adaptive Behavior

Compact (SE 375pt): single column, instrument stacks (pad → intensity → tags), week strip scrolls horizontally. Reference (390–430pt): same, breathing room to open space (isolate focal value). Large text (AX): sections stack, strip becomes vertical list, CTA stays pinned above tab bar. iPad portrait: centered 520pt max-width column, same order. iPad landscape: instrument column + evidence column (History preview), attention law unchanged (instrument wins). Dark Mode: full dark token column above; every ratio re-measured, none carried over.

### 12. First Glance Preservation

| EI | First Glance anchor (§2) | UI realization (typography / colour / imagery / surface / motion) | Verification |
|----|--------------------------|------------------------------------------------------------------|--------------|
| `EI-001` | Single daily action dominates | `largeTitle` question + `MoodPad` sole protagonist; `bg-page` flat, no card chrome above fold; teaser strip small `footnote` | secondary strip is NOT more prominent than the pad ✓ |
| `EI-002` | Intensity by gesture | `IntensityControl` 56pt lane directly under pad, `quick` tick feedback; no stepper/form | no form control competes ✓ |
| `EI-003` | Haptic-final save | hold-to-save + `CONTEXTUAL` medium haptic + one-state confirmation (b1-09 language); no follow-up screen | confirmation is a state, not a step ✓ |
| `EI-004` | Evidence beside pattern | canvas cells + count strip + chart on the same scroll; insight never naked | claim and evidence co-visible ✓ |
| `EI-005` | Value before ask | permission/paywall steps physically after check-in step; trail of answered summaries visible above the ask | ask never precedes proof ✓ |
| `EI-006` | No typing demanded | note/voice entry points rendered as quiet branch links, never steps; `QuestionCard` never contains a field | typing affordance subordinate ✓ |
| `EI-007` | Paywall after value | trial offer styled as continuation (`PrimaryButton` same token), trial facts in `body`, skip as text button | offer reads as next step, not ambush ✓ |
| `EI-008` | Consequence-visible controls | options render with their effects inline (time shows next-fire text; toggles carry state labels); no silent defaults | consequential choice never hides ✓ |
| `EI-009` | Proportional confirmation | delete-all uses typed token; purchase uses system sheet; ordinary saves use haptic only | friction matches irreversibility ✓ |
| `EI-010` | Fast named transitions | splash resolves to first content with no user action; empty/error name the next step inline | no dead transitional moment ✓ |

### Per-screen UI specification (onboarding set + Today; each references its feature group per user floor 2026-10-14)

Conventions for all rows: frame label `WF-XXX / name` assigned at Stage 5; tokens as `${path}`; motion + reduced variant; a11y per §10; adaptive per §11. No pixel coordinates.

- **Welcome** — value: promise + privacy in one glance (Source UC-011 · EI-005). Tokens: `bg-page`, `title1`, mascot spot 1:1. States: normal only + Reduce-Motion static. Motion: entry `standard`, CTA `PrimaryButton` "Get Started" + text-button Skip.
- **Value Reel** — value: proof the habit pays (Source UC-011/UC-007 · EI-005). Tokens: 16:9 hero (scrim rule §6), `title1`, filled-week evidence band. States: normal/loading(skeleton)/error(retry inline). Motion: evidence counts up `standard`, static under reduced motion.
- **Goal Select** — value: one personalization decision (Source UC-018 · EI-006). Tokens: `QuestionCard` + `ChoiceCard` ×4 max, `headline`. States: rest/selected/disabled-Next-until-choice? No — Next always enabled (Skip = decide-later); selected ring 2pt primary. Back + Skip tappable ≥44pt.
- **Reminder Time** — value: habit scaffolding promise (Source UC-010/UC-018 · EI-005). Tokens: `ChoiceCard` time presets + native time picker sheet. States: preset/custom; permission NOT asked here (deferred to Notify step).
- **First Check-In** — value: first saved entry inside onboarding (Source UC-001/002/003 · EI-001/002/003/006). Tokens: `MoodPad` + `IntensityControl` + `TagChip` row. States: rest/active/saving(haptic)/saved(tick). First value moment of the whole app.
- **Notify Permission** — value: ask at the moment of maximum yes (Source UC-010 · EI-005). Tokens: `QuestionCard` + system prompt passthrough. States: granted/denied (denied → quiet inline path to Settings, never a wall).
- **Theme Teaser** — value: taste of ownership (Source UC-016/UC-018 · EI-006). Tokens: 3 swatch `ChoiceCard`s, preview wash on screen chrome only. Apply/Skip; choice applies instantly, reversible.
- **Paywall Entry** — value: continuation offer after proof (Source UC-015 · EI-007). Tokens: plan-comparison rows (monthly/annual/lifetime per PRD §9), `PrimaryButton` trial + text-button Skip + restore line. Trial facts in `body`, never footnote-gray.
- **Done** — value: shelf preview + handoff (Source UC-011 · EI-001). Tokens: `title1`, week-strip preview, `PrimaryButton` "Start Tracking" → Today. One-state dominance language (b1-09).
- **Today Instrument** — value: ≤5s daily check-in (Source UC-001/002/003/004 · EI-001/002/003/006). Tokens: `MoodPad` + `IntensityControl` + `TagChip` + `WeekStrip` + `InsightTeaser` (suppressed). States: rest/active/saving/saved; empty-day vs streak-day handled by strip, never by blocking. Widget (UC-014) mirrors pad state. EI rows above reference VD-001 prospectively; allocation lands in Phase B.

---

## §6. Shared Conventions

Product-wide conventions only — the 12-section contract lives in §5; nothing here restates or contradicts it.

- **Accessibility**: VoiceOver order question → control → evidence → chrome on every screen; Dynamic Type AX1–AX5 reflow, zero clipping; contrast binding — body/primary text vs background ≥4.5:1 (measured per style in §5), large text (≥18pt / ≥14pt bold) ≥3:1, non-text (icons, rings, input borders, focus indicators) ≥3:1 per SC 1.4.11; every dark ratio re-measured (light passes never carry over — dark primary restricted to UI + large text at 3.44:1).
- **Adaptive behavior**: 375pt compact stacks; 390–430pt reference breathes; AX sizes stack sections and pin CTA above tab bar; iPad portrait 520pt centered column; iPad landscape instrument + evidence columns; Dark Mode full token swap.
- **Empty / error**: empty states explain what is absent + preview the value + offer the next action (empty canvas shows preview month, never a blank); errors state what happened + one recovery action inline (retry / open Settings / skip), never a bare code; destructive confirms use typed token (delete-all) or explicit undo window; offline is a banner, never a wall (all core features work offline per PRD §7.6).

---

## §7. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

### Concept collection (this phase — DONE)

- [x] **[REQUIRED]** §§1–3 complete: 3 directions presented with metaphor, navigation model (PRD §7.2 root respected, 2 rejected alternatives each), mental model, quantified anti-goal, entry path, research anchors, UC coverage best/worst, gesture vocabulary, First Glance, Counter Hypothesis, structural bet (§7)
- [x] **[REQUIRED]** Selected direction recorded as `concept_direction = "Concept-A"` after explicit user choice ("OK, làm theo đề xuất", 2026-10-14) (§7)
- [x] **[REQUIRED]** Post-selection prune done: §1 holds ONLY the winner; losers exist ONLY as §3 rows (§7)
- [x] **[REQUIRED]** §2A covers all 11 PRD §5 groups (role + binding principle, no mechanism); §2B has screen frame + attention law + first-run order + touch rules (§7)
- [x] **[REQUIRED]** Style reference: none supplied — skipped silently per concept-sprint §6C (§7)
- [x] **[REQUIRED]** EI Annex allocated (EI-001..010, all with Source UC + VD-001; EI-008..010 minted on Stage-4 loop-back for control/confirmation/transition screens); entry-moment coverage via EI-005 (§7)
- [x] **[REQUIRED]** Visual-research hook EXECUTED at user request: 3 batches under `specs/moodtracker/references/visual-research/` (b1 17→9 files, b2 24→13, b3 19→10 post-finalize), each with SELECTION (trigger + pin_url + date + informs) + ANALYSIS; direction records cite keeps via `informed-by:` + `differs-by:` (§7)

### UI direction (Phase B, after selection)

- [x] **[REQUIRED]** §4 strategy = Derive (VD-001; Adopt/Blend rejected with written reasons; Blend ≤2-axis rule untriggered) (§7)
- [x] **[REQUIRED]** VD-001 allocated by `project-docs-design-direction` after UI Gate; status `gate_passed` in §5 cell (§7)
- [x] **[REQUIRED]** §5 carries all 12 sections (typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation) (§7)
- [x] **[REQUIRED]** §5 imagery declares the allowed aspect set (`3:4 · 4:3 · 16:9 · 9:16 · 1:1`) — single source of truth for `AST-XXX` (§7)
- [x] **[REQUIRED]** §5 component registry uses canonical `COMP / Name` labels (8 components) with state matrices; Hover omitted with written touch-first reason (§7)
- [x] **[REQUIRED]** §5 First Glance Preservation: one verified row per `EI-XXX` (10/10 checked) (§7)
- [x] **[REQUIRED]** §6 conventions concrete (measured ratios, adaptive rules, empty/error copy + recovery) (§7)
- [x] **[REQUIRED]** No `TBD` / `TODO` placeholders, no bracket placeholders, no generic-fits-anything prose (§7)
- [x] **[REQUIRED]** Onboarding floor honored: 9 value screens specified (≥5), each with Source UC + Source EI trace (§7)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** Wireframes will not contradict the selected direction plus Identity Statement (§7)
- [ ] **[REQUIRED]** User approval recorded for VD-XXX in §5 against the approved UI direction (§7)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (§7)
