# MoodTracker — Design Direction

> **Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

**Directions explored: 3 (Concept-A/B/C). §1 keeps ONLY the winner (Concept-A); Concept-B/C live ONLY as one-line §3 archive rows.**

---

## §1. Concept Directions (stage 3 concept collection)

> Post-selection prune applied 2026-10-12: this section holds ONLY the winner's full body.

### Concept-A: Sunny Pinboard (SELECTED)

- **Interaction metaphor**: A pinboard of today's state. Home is a vertical stack of solid pastel status cards (today number, week strip, streak, quote, insight), each card answering one glanceable question. Detail lives one tap down; the board itself never scrolls past two screenfuls.
- **Navigation model**: PRD-fixed tab bar (Today, Stats, Calendar, More) + center check-in button (PRD §7.2). No alternative navigation explored — overruling a PRD-fixed navigation model is out of bounds for this stage.
- **Mental model**: Outcome-centric ("how is my day going") over object-centric ("my entries"). Cards show verdicts (streak 12, mood Low, best day Friday), evidence one tap away.
- **Motion personality**: Snappy + warm. Springs under 350 ms, count-up numerals on Stats, single celebratory sheet on badge earn. No theatrical transitions.
- **Information pacing**: Outcome-first. Headline numeral → supporting chart → action. Journal text and settings always last.
- **Gesture vocabulary**: Tap (primary everywhere, widgets included) · swipe (week/month/year pagers, habit backfill) · drag (energy/sleep sliders). Signature gesture: **one-tap center-FAB check-in** — Home → check-in sheet in 1 tap, save in ≤2 taps total.
- **Structural bet**: Assumes users open the app for a 3-second verdict (streak? today logged? weekly direction?) and log in under 10 seconds. Sacrifices: dense data tables, feed-style browsing, chat-style guidance.
- **Anti-goals (quantified, binding)**:
  - AG-1: Max 2 font families — SF Pro (+ SF Rounded for display numerals only). No custom fonts.
  - AG-2: Zero gradients on data surfaces — solid pastels only; gradients banned on cards, charts, rings.
  - AG-3: Max 1 container level — a card never contains another card; chips/pills/buttons MAY live inside cards (allowed: `MoodChip`, `CTAPill`, icon-buttons, `WeekStrip` cells).
  - AG-4: Body text ≥ 4.5:1 on every surface it sits on (measured ratios in §5); on pastel cards use `ink` only — `ink-secondary` is banned below 17pt on pastels (its 5,72:1 holds on `paper` only).
  - AG-5: Core actions ≤ 2 taps from Home (log ≤ 1 tap to sheet, save = 2nd tap).
- **Anti-default-pattern evidence**: Did not start from a generic dashboard — rejected (a) chronological feed backbone (buried charts, see §3 Concept-B) and (b) conversational coach flow (broke sub-10s logging + PRD §12 out-of-scope AI chat, see §3 Concept-C). Flow derives from PRD §5 GF-001…GF-010, not from competitor screen inventories.
- **PRD research anchors + UC coverage**:
  - Anchor 1: "Sub-10-second mood pick" is the most-loved element across reviews (PRD §3 Key Insights) → center-FAB + 2-tap save (UC-001, UC-016).
  - Anchor 2: "Paywalled history/charts" is the top complaint (PRD §3) → weekly/monthly/year charts + Year in Pixels free on Stats, verdict-first (UC-008…UC-011).
  - Anchor 3: State-of-Mind duplication is a day-one complaint (Overview §3) → Health badge is ambient on Home card, never a blocking gate (UC-027).
  - Serves best: GF-001 (quick check-in), GF-003 (charts + insight), GF-004 (habits/streaks). Serves worst: GF-007 deep history search (timeline is one tap down, not on the board).
- **First Glance**: On Home, today's headline numeral (streak + today state) dominates; pastel cards group by question, not by feature. On Stats, the verdict (91%, best day Friday) dominates; charts are evidence below.
- **Counter Hypothesis**: Anchor on the week strip instead — a 7-dot rhythm bar as the persistent top element on every tab. Impact: stronger routine cue, but it demotes the check-in CTA and today's verdict, adds a foreign persistent device PRD never requires, and duplicates widget/complication territory. The chosen thesis wins because PRD success criteria are check-in completion (70%) and D7 retention — the CTA and today's verdict must win, not the calendar.

**Selected direction**: Concept-A Sunny Pinboard — user-approved 2026-10-12 on the supplied pastel-cards style reference (chat attachment). Recorded as `concept_direction = "Concept-A"`.

---

## §2. Identity Statement

MoodTracker looks like a calm morning kitchen pinboard, not a clinic and not a game: Daylio leads with dense diary rows, Finch leads with a pet that talks first, Moodnotes leads with grey clinical minimalism. With the logo hidden, ours is recognizable by oversized friendly numerals on solid pastel cards over warm white, a yellow center check-in button floating in the tab bar, and verdict-first insight cards ("Best day: Friday · Walks lift you +0.8") where competitors show either raw charts or locked paywalls.

**Design reference (user-supplied, binding for UI direction):** pastel health-cards reference — `specs/moodtracker/references/style-ref-pastel-cards.jpg` (persisted 2026-10-12, 3 phone screens: week-strip screen (reference shows calorie data); progress/meal dashboard with greeting header; calories/water ring dashboard with macro pills). Visual principles extracted per screen (applied to Concept-A): (1) week-strip screen → 7 pill day-cells in one row, selected day filled, headline numeral + segmented progress bar below; (2) dashboard screen → greeting header + search/bell, hero card with giant percent + ring, paired stat tiles with sparklines; (3) rings screen → ring + vertical bar card pair, pill macro row, bottom tab bar with yellow center action. OUT of PRD scope — must NOT copy: food/calorie logging, macro (protein/carb/fat) tracking, weight tiles, water intake bars, friend-sharing boards (no food/weight/water/social in PRD §5; social feed explicitly out in §12). Replacements: reference `⋮` menus → native iOS swipe-actions/edit sheets; avatar/share rows → one-way share-PNG only (PRD #6 AC, #22 export).

**3 signature elements:**
1. Visual: **sunny status cards** — warm-white base, solid pastel cards (mint/blue/cream/peach), one oversized numeral per card, single container level.
2. Interaction: **one-tap center-FAB check-in** with toast + streak delta, medium haptic on save.
3. Structural: **hero `VerdictCard` on Home** — streak numeral + today state + quote card + quick-log CTA always above the fold.

---

## §2A. Functional orientation (direction level)

> Binding principles only. Mechanism detail belongs to Stage 6 FR.

| # | Group (PRD §5) | Role in Sunny Pinboard | Binding principle |
|---|---------------|------------------------|-------------------|
| F1 | G1 Quick Check-in | backbone | Check-in sheet opens ≤1 tap from anywhere on Home; save is the 2nd tap; draft persists in under 500 ms. |
| F2 | G2 Context Enrichment | spice | Tags/energy/sleep/journal attach on the same sheet — never a second screen in the log path for context fields (LB-001, 2026-10-12: the PRD §8 #8 system media picker is excepted); sheet must stay sub-10s. |
| F3 | G3 Charts and Insights | reward | Stats is verdict-first: headline (percent/best day/AI summary) above charts; charts are evidence, never the lead. |
| F4 | G4 Habits and Streaks | ambient proof | Streak numeral lives on hero `VerdictCard`; repair/backfill ≤2 taps; no alarm-red styling for broken streaks. |
| F5 | G5 Widgets and Reminders | front door | Widget/complication write to the same store with the same 2-tap shape; quiet hours 22:00–07:00 hard. |
| F6 | G6 Watch Companion | pocket door | Watch log mirrors phone minimalism (4 moods + energy + 3 tags); 50-entry queue, latest-timestamp wins. |
| F7 | G7 History and Export | drawer | Timeline/search/export one tap down from Home — reachable, never on the board; search under 300 ms for 5,000 entries. |
| F8 | G8 Privacy Lock Health | safety net | Face ID gate + Health badge are ambient (badges, not blockers); no cloud-sync UI in MVP; local-only copy throughout. |
| F9 | G9 Motivation System | celebration | Badges/quotes appear as single sheets over the board, max once per earn; never a feed, never a paywall teaser. |
| F10 | G10 Onboarding Premium | doorway | 3-step onboarding to free Home; paywall on demand only — no insight card may upsell Premium. |

**Build priority:** F1 → F3 + F4 → F2 → F5 + F6 → F8 → F7 → F9 → F10 (P1 export last).

## §2B. Arrangement orientation (direction level)

**Screen frame (tab-bar + pinboard grammar from the reference):**
1. **Header** — greeting/identity + search (→ `Search Entries`, PRD #11) + bell (→ `Reminders List`, PRD #32); one line, no hero art. No global search on Home — search lives in Timeline.
2. **Hero verdict card** — today's headline numeral card (Home) / insight headline (Stats). Wins first glance.
3. **Board** — vertical stack of single-level pastel cards, one question per card, max two screenfuls on Home.
4. **Tab bar** — 4 tabs + yellow center check-in FAB; persistent on main tabs only.
5. **Sheets** — check-in, celebration, insight detail; slide from bottom, dismiss by swipe.

**Attention law (binding):** hero verdict card + primary CTA > week strip / chart > streak proof > quote/spice > settings chrome. Exceptions: Face ID gate, error/recovery, and paywall-when-user-invoked may win when present; nothing else may outrank the verdict zone.

**Touch rules:** log ≤1 tap to sheet (save = 2nd tap); insight detail ≤2 taps from Stats; habit backfill ≤2 taps; export ≤3 taps from Home; nothing core exceeds 3 taps. **Date navigation:** Home uses swipe week-pager, Stats uses month/year pagers — the reference `∨` dropdown pattern is banned (no `Today ∨` / date-dropdown pickers).

---

### EI Annex — Experience Intents allocated at this stage

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under VD |
|----|--------------------------------------------------------------|-----------|-------------------|
| `EI-001` | Today's headline numeral (streak + today state) dominates Home | UC-001, UC-015 | `VD-001` |
| `EI-002` | The one-tap check-in entry wins over all navigation chrome | UC-001, UC-016, UC-019 | `VD-001` |
| `EI-003` | The week strip reads as one glanceable row; the selected day pops | UC-008, UC-013 | `VD-001` |
| `EI-004` | Insight cards read verdict-first: headline verdict, evidence below | UC-012, UC-034, UC-035 | `VD-001` |
| `EI-005` | Streak/progress persists as ambient proof and never alarms | UC-015, UC-028 | `VD-001` |
| `EI-006` | Empty states show the next action, never blank pastel | UC-001, UC-008, UC-013 | `VD-001` |
| `EI-007` | Launch gate resolves to exactly one onward route — status first, never a menu | UC-025 | `VD-001` |
| `EI-008` | Object reading is headline-first: verdict line dominates, evidence below | UC-009, UC-023, UC-029 | `VD-001` |

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Why winner wins |
|-----------|----------------|-----------------|
| Concept-B: Timeline Journal (chronological entry feed as backbone) | Buries charts/comparison below the fold; conflicts with charts-first differentiator and Ken's compare-months goal (PRD §2/§3). | Pinboard puts verdict + charts at glance level while keeping entries one tap down. |
| Concept-C: Coach Dialogue (conversational guided check-in) | Breaks sub-10s logging success criterion; overlaps PRD §12 out-of-scope AI chat therapist; adds friction for commuter one-tap logging. | Pinboard + FAB keeps logging to 2 taps with the AI button as opt-in summary, not a chat. |

---

## §4. UI Direction (stage 3 UI direction)

**Strategy**: Derive → `VD-001` Sunny Pinboard.

- **Derive thesis**: Warm-white base, solid pastel status cards with one oversized numeral each, single container level, yellow center-FAB tab bar. Adopt insufficient: no off-the-shelf preset encodes this reference grammar (pastel pinboard + verdict-first numerals + FAB tab bar) with the measured contrast pairs below; Blend of any two axes could not carry the card language + verdict typography + FAB pattern together without exceeding the 2-axis cap.
- **Candidate Visual Direction**: §5 below carries the full 12-section contract — the single container of record.

---

## §5. VD Annex

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | Sunny pinboard: warm white, solid pastel single-level cards, oversized verdict numerals, yellow FAB | Product-wide (all G1–G10) | `approved` (2026-10-12) |

> Status written once, here. Visual Status: `Not Render-Validated` (no render pipeline; validation is user approval).

### Token tables (product-shared)

| Token | Light hex | Dark hex | Measured ratio |
|-------|-----------|----------|----------------|
| `ink` (primary text) | `#1B1E21` | `#F4F1E8` | 16,74:1 on `#FFFFFF` · 16,13:1 on `#171512` |
| `ink-secondary` | `#61676D` | `#B9B4A6` | 5,72:1 on `#FFFFFF` · 8,80:1 on `#171512` |
| `paper` (background) | `#FFFFFF` | `#171512` | — |
| `card-mint` | `#D6EDD1` | `#2B4030` | ink 13,47:1 on light · 9,90:1 on dark |
| `card-blue` | `#CBE7F6` | `#26394B` | ink 13,00:1 on light · 10,51:1 on dark |
| `card-cream` | `#FBE7A1` | `#4A3F22` | ink 13,59:1 on light · 9,18:1 on dark |
| `card-peach` | `#F6C9A8` | `#6B4232` | ink 11,03:1 on light · 7,59:1 on dark |
| `card-lavender` | `#CFC5F1` | `#3A3355` | ink 10,29:1 on light · 10,42:1 on dark |
| `track` (bar/chart track) | `#F0EEE7` | `#2A2721` | ink 14,42:1 on light track |
| `sparkline` (micro trend lines) | `#61676D` | `#B9B4A6` | 5,72:1 on paper · 8,80:1 on dark-bg |
| `fab` (center action) | `#F6C945` | `#F6C945` | ink 10,65:1 |
| `success` | `#2E7D32` | `#8FD694` | 5,13:1 on `#FFFFFF` |
| `error` | `#B3261E` | `#FFB4A6` | 6,54:1 on `#FFFFFF` |

> Ratios computed by relative-luminance (WCAG formula) for the exact pairs above. Peach/lavender carry no body text — graphics only. Dark-mode accents re-measured on dark surfaces (no carry-over). Lavender is a derived (not photo-sampled) accent — sole usage: heatmap low-mood cells + correlation highlights.

Typography scale (system SF Pro + SF Rounded display numerals; Dynamic Type to AX5 without truncation):

| Style | Size pt | Weight | Measured ratio | Notes |
|-------|---------|--------|----------------|-------|
| `verdict` (headline numerals: 1230, 91%) | 34–40 | Bold (Rounded) | 16,74:1 ink on paper | One per card max; scales with Dynamic Type, card is fluid |
| `title` (card titles, insight headlines) | 20 | Semibold | 16,74:1 ink on paper | Verdict-first wording, ≤2 lines |
| `body` | 17 | Regular | 16,74:1 ink on paper | Journal, detail, settings |
| `caption` (labels, units, timestamps) | 13 | Regular secondary | 5,72:1 on paper | Units (%, counts) never below 13pt |
| `caption-bold` (values in pills/tiles) | 15–17 | Semibold ink | ≥10:1 on all pastel cards | Habit/streak pills, streak counters |

Spacing grid: base **4pt** — screen margins 20pt, card gaps 16pt, section gaps 20pt, top-up padding wherever needed to reach 44pt touch minima.

Motion spring params (duration capped):

| Transition | Stiffness | Damping | Duration cap |
|------------|-----------|---------|--------------|
| push (detail drill) | 320 | 30 | 300ms |
| sheet (check-in/celebration/insight) | 280 | 28 | 350ms, swipe-to-dismiss |
| toast | 400 | 32 | 250ms in/out |
| numeral count-up (Stats verdict) | — (linear-eased) | — | 600ms, skipped under Reduce Motion |

haptics per action class:

| Action class | Haptic |
|--------------|--------|
| `IMMEDIATE` (check-in save) | medium on save |
| `CONTEXTUAL` (day select, pager swipe) | selection |
| `PROGRESSIVE` (badge earn, streak extend) | notification-success once |
| `SECONDARY` (toggles, filters) | light or none |
| `RARE` (delete, Face ID fail) | notification-error / heavy |

Shape (radius language, border language, geometry character):

| Radius token | Value | Used for |
|--------------|-------|----------|
| `radius-lg` | 22pt | status cards, hero cards, sheets (top) |
| `radius-md` | 16pt | tiles, pills rows, insight cards |
| `radius-sm` | 12pt | chips, day cells, badges |
| `radius-pill` | full | CTA pill, FAB (circle 56pt), filter chips |

Border language: none on cards (pastel fill carries separation); hairline `ink at 12%` on paper-clipped rows (timeline dividers) only. Geometry character: soft/rounded everywhere; zero sharp corners on user-facing surfaces.

Surface (surface type, elevation strategy, depth hierarchy):

| Elevation level | Treatment |
|-----------------|-----------|
| 0 base | `paper`, flat |
| 1 raised | pastel card fill, no shadow (color separation, not depth) |
| 2 overlay | sheet/tab-bar: `paper` at 96% + system blur + hairline top edge; toast: `ink` fill, white text |

Surface type: flat + layered (no materials/glass on cards). Depth tokens: shadow none on cards; sheet shadow 8pt/12% black; overlay scrim black 32%. The grey swirl backdrop in the reference photo is presentation staging, not app background — the app always uses `paper`.

Imagery (type, crop behaviour, content treatment, hierarchy): No photography in MVP chrome. Quote cards: text-only on cream. Achievement badges: SF Symbol duotone on pastel discs. Share PNG (Year in Pixels): 1080×1080 render of board cards on paper. Text-over-image policy: body text never over imagery — share cards render text on solid fills only.

Iconography (style, weight, filled/outlined rules, sizes): SF Symbols, medium weight. Navigation: outlined; selected tab: filled. Actions (FAB, add): filled bold. Status (sync/health/lock badges): filled duotone. Sizes: 20pt chrome, 24pt FAB glyph, 28pt badge discs. Tab icons: house (Today), chart.bar (Stats), calendar (Calendar), ellipsis (More) — outlined at rest, filled when selected.

Component registry + state matrix (`COMP / Name` — single source of truth for Stage 4/5):

| `COMP / Name` | Purpose | States covered | Sizing |
|---------------|---------|----------------|--------|
| `COMP / VerdictCard` | One-question pastel status card with headline numeral | Rest · Active · Disabled · Loading (Hover/Focus-Visible omitted — touch platform, no pointer) | `fluid` (min 96pt height, grows with Dynamic Type) |
| `COMP / WeekStrip` | 7 pill day-cells, selected = cream fill + ink + dot (reference grammar) | Rest · Active(selected) · Disabled(empty future) | `fluid` width, fixed 64pt cell |
| `COMP / SegmentBar` | Multi-segment progress bar (streak/energy) | Rest · Loading (skeleton shimmer) | `fluid` width, 12pt track |
| `COMP / ProgressRing` | Ring gauge with center numeral | Rest · Loading | `fixed` 120pt (Stats hero) / 64pt (tiles) |
| `COMP / SparkTile` | Paired stat tile with sparkline + delta callout | Rest · Loading | `fluid` (tile action keeps 44pt target) |
| `COMP / MoodChart` | Swift Charts line/bar (weekly/monthly/yearly) | Rest · Loading · Empty (CTA overlay) | `fluid` (min 200pt height, grows with AX) |
| `COMP / MoodGrid` | Month heatmap + Year-in-Pixels 365-dot grid | Rest · Active (tap-to-highlight) · Loading | `fluid` (cell ≥28pt, grid scrolls vertically) |
| `COMP / DonutCount` | Per-mood donut + filter badges | Rest · Active (badge filters timeline) | `fluid` (donut 120pt, badges wrap) |
| `COMP / ActivityBars` | Per-activity bars + top-3 callout | Rest · Loading | `fluid` (rows keep 44pt touch) |
| `COMP / CenterFAB` | Yellow circular check-in action in tab bar | Rest · Active · Disabled (during save) | `fixed` 56pt circle |
| `COMP / CTAPill` | Full-width pill CTA ("Log mood >>>") | Rest · Active · Disabled · Loading | `fluid` width, min 52pt height |
| `COMP / MoodChip` | 4-mood selector + tag chips | Rest · Active(selected) · Disabled | `fluid` (wraps, min 44pt target) |
| `COMP / InsightCard` | Verdict-first weekly/monthly/AI summary card | Rest · Active (tap → detail) · Loading | `fluid` |
| `COMP / BadgeDisc` | Achievement/health/lock status disc | Rest only (status, no interaction) | `fixed` 28–44pt |
| `COMP / AppSheet` | Bottom sheet (check-in/celebration/insight detail) | Rest · Loading · Error (form errors dominate) | `fluid` (detents medium/large) |
| `COMP / AppToast` | Confirmation + streak delta | Rest (auto-dismiss) | `fluid` width, fixed content |

State matrix, applied per registered component (Light/Dark mapped before approve):

| State | Light | Dark | Tokens | Motion |
|-------|-------|------|--------|--------|
| Rest | pastel fill + ink | dark fill + dark ink | per-token table | none |
| Active | fill darkened 8% + scale 0.97 | fill lightened 8% + scale 0.97 | same tokens | 150ms ease-out |
| Disabled | fill at 40% + secondary text | fill at 40% + dark secondary | opacity only | none |
| Loading | skeleton shimmer on track | skeleton shimmer on dark track | `track` | 1200ms loop, off under Reduce Motion |

First Glance Preservation — one verified row per `EI-XXX`:

| EI | First Glance anchor (§2) | UI realization | Verification |
|----|--------------------------|----------------|--------------|
| `EI-001` | Today numeral dominates Home | `verdict` 34–40pt ink numeral on hero `VerdictCard` (mint); board cards use `title` max | No secondary card uses `verdict` size ✓ |
| `EI-002` | Check-in entry wins over chrome | `fab` 56pt yellow circle, highest-chroma element; header icons monochrome 20pt | Header/search/bell never exceed FAB chroma/size ✓ |
| `EI-003` | Week strip reads as one row | 7 `radius-sm` cells, selected = cream fill + ink numeral + dot per reference (Home mini-strip = reduced Stats pager); unselected = track fill | Selected cell pops by fill + dot, siblings stay muted ✓ |
| `EI-004` | Insight verdict-first | `title` verdict line on cream/blue card; charts/rings below at ≤50% card height | Evidence charts never above the verdict line ✓ |
| `EI-005` | Streak ambient, never alarming | Streak numeral in hero `VerdictCard`, `success` only on extend; broken streak = secondary text, no red | Error red never used for streak state ✓ |
| `EI-006` | Empty states show next action | Empty card keeps pastel + `CTAPill` ("Log your first mood"); no blank gaps | Zero empty-state screens without a CTA ✓ |
| `EI-007` | Gate status resolves to one route | Status badge plus single onward route, no menu or list | No secondary element competes with the route ✓ |
| `EI-008` | Detail, grid, config and onboarding read headline-first | `title` verdict line above evidence wherever cited (detail, grid, editors, hubs) | Evidence never sits above the headline ✓ |

Per-screen UI direction (core screens from PRD §8; token mapping + states; no pixel coordinates):

- **Home Today**: `VerdictCard` mint hero (streak + today state, `EI-001`) · `WeekStrip` mini · quote cream card · `CTAPill` quick-log (`EI-002`, `EI-006` empty). Tokens `${ink}/${paper}/${card-mint}/${fab}`. VoiceOver order: verdict → CTA → strip → quote.
- **Check-in Sheet** (`AppSheet` large): 4 `MoodChip`s → energy drag → tags → journal row; Save = `CTAPill`. Error (e.g. save fail) dominates sheet per state rules.
- **Stats Dashboard**: verdict hero (`ProgressRing`/`verdict` numeral) + `fab`-adjacent "AI Phân tích" `CTAPill` → weekly/monthly/year charts → `InsightCard`s (weekly, monthly, AI summary, `EI-004`). Count-up motion 600ms.
- **Weekly/Monthly Report + AI Insight Sheet**: `InsightCard` expanded in `AppSheet`: verdict title → top driver → mini evidence → share/export actions. AI sheet carries "on-device" footnote line.
- **Calendar / Habits / Timeline / Settings**: board grammar reused — month grid in `card-blue` tints; habit cells `radius-sm`; timeline rows hairline-divided on paper; settings rows paper with `BadgeDisc` status. Face ID/health rows show status, never block.

VD review result (no scores — complete/revise per dimension): Product/Behavior Fidelity complete · Perceptual Fidelity complete · Visual Hierarchy complete · Accessibility complete (ratios measured above; 44pt targets; AX5 fluid cards) · Platform Fit complete (SF/Swift Charts/WidgetKit palette parity) — 1 forwarded risk for Roadmap: custom tab-bar overlay for CenterFAB (+2–3 days, test 4 tabs + FAB VoiceOver focus order) · Design-System Coherence complete (single COMP vocabulary) · Adaptive + State Completeness complete (state matrix mapped; tablet/landscape below) · Motion Appropriateness complete (all ≤600ms, reduced-motion variants defined).

Adaptive behavior: 375pt compact (single-column board, hero ring 120→96pt) · 393/430pt reference/large (same grid, wider cards) · iPad regular (two-column board, charts full-bleed) · landscape (charts row-first, verdict pinned leading) · Dark Mode per token pairs above; peach/lavender graphics-only tokens unused for text in both modes.

---

## §6. Shared Conventions

- **Accessibility**: VoiceOver order verdict → action → evidence on every board screen; Dynamic Type to AX5 with fluid cards (no truncation, min 44pt targets preserved); contrast binding below.
- **Accessibility contrast (numeric, binding — WCAG 2.1 AA):**
  - body/primary text vs background ≥ **4.5:1** (ink 16,74:1 on paper; secondary 5,72:1; ink ≥10:1 on all pastel cards)
  - large text (verdict numerals) ≥ **3:1** (exceeded at ≥10:1 everywhere)
  - non-text (FAB glyph, chips, focus rings, input borders) ≥ **3:1** per SC 1.4.11 (FAB ink-on-cream 10,65:1; selected day-cell 14+:1)
  - dark-mode pairs re-measured above; light-mode passes never carry over
- **Adaptive behavior**: compact/regular/iPad/landscape per §5; Dark Mode token pairs binding.
- **Empty / error**: empty → pastel card + CTA pill + one-line reason ("No entries yet — log your first mood"); error → toast/sheet dominated by recovery action ("Save failed — Retry"), error red `#B3261E` reserved for recovery states only, never for streak/health status.

---

## §7. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [x] **[REQUIRED]** §§1–3 complete before any per-screen composition (3 directions explored: A winner in §1, B/C archived in §3; Identity Statement; archive with reasons) (§7)
- [x] **[REQUIRED]** Selected direction recorded as `concept_direction` only after explicit user choice (user approved pastel-cards reference 2026-10-12; no scoring gate) (§7)
- [x] **[REQUIRED]** Post-selection prune done: §1 holds ONLY the winner's full body; losers exist ONLY as one-line §3 rows (§7)
- [x] **[REQUIRED]** §2A functional orientation covers every PRD §5 group (F1–F10 for G1–G10); §2B has screen frame + attention law + touch rules (§7)
- [x] **[REQUIRED]** Style reference folded: principles extracted per screen, out-of-scope behaviors fenced with PRD §12 citation; file persisted at `specs/moodtracker/references/style-ref-pastel-cards.jpg` (§7)
- [x] **[REQUIRED]** §4 strategy = Derive (Adopt/Blend insufficient — thesis recorded); no forbidden scope altered (§7)
- [x] **[REQUIRED]** `VD-001` in §5 allocated by `project-docs-design-direction` (no other writer) (§7)
- [x] **[REQUIRED]** §5 carries **all 12 sections** — typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation (§7)
- [x] **[REQUIRED]** §5 component registry uses canonical `COMP / Name` labels with state matrix per entry (§7)
- [x] **[REQUIRED]** §5 First Glance Preservation has one verified row per `EI-XXX` in §2 (§7)
- [x] **[REQUIRED]** §6 conventions concrete (numeric contrast, adaptive rules, empty/error copy) (§7)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` content placeholders; the only `DEFERRED` mentions left are the mobile-ui-master note and template boilerplate — neither is a content gap (§7)
- [ ] **[REQUIRED]** Wireframes will not contradict the selected direction + Identity Statement (downstream gate — checked at Stage 5) (§7)
- [x] **[REQUIRED]** User approval recorded for `VD-001` in §5 against the approved UI direction — **verify** the §5 Status cell, do not restate it: `approved` 2026-10-12 (§7)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (downstream gate) (§7)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** Wireframes will not contradict the selected direction + Identity Statement (§7)
- [x] **[REQUIRED]** User approval recorded for VD-XXX in §5 against the approved UI direction — **verify** the §5 Status cell, do not restate it: VD-001 `approved` 2026-10-12 (§7)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (§7)

> Notes: (1) `mobile-ui-master` `mode=ui` pass is `DEFERRED: harness has no project-skill invocation — adversarial dimensions (First Glance, FR-behavior, WF-structure, value-density, anti-boxing) reviewed inline above`. (2) Approval items stay unchecked until you reply Approve.
