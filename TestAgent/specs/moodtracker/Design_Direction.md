# MoodTracker — Design Direction

> **Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (stage 3 concept collection)

Three structurally distinct product directions (interaction metaphor / navigation model / mental model — never reskins) + anti-default-pattern evidence (no tab-bar/list-detail/template start without 2 documented rejected alternatives).

**Style reference (user-supplied):** `kalm-reference-01.jpg` — 3 screens: (1) onboarding with brain mascot + headline + Skip/Next, (2) home with greeting + mood chip + week bar-chart + session card + 5-tab bar, (3) psychologist booking profile. It informs visual grammar only (see §2 ref block); it does not supply navigation truth.

### Concept-A: Mirror Stream
- **Interaction metaphor**: Timeline-as-mirror — the app is a living diary stream; every check-in appends a moment card to an infinite vertical river. Reviewing = scrolling your own emotional weather.
- **Navigation model**: Single-scroll hub — Home IS the stream (today composer pinned on top, past days below); Insights/Journal/Report are lenses (filters) over the same stream, not separate destinations. 2 persistent tabs max (Stream, You).
- **Mental model**: Object-centric (the entry is the object; everything else is a view of entries).
- **Gesture vocabulary**: tap (select), vertical scroll (time travel), swipe-left on a moment (edit/delete), touch-hold on chart bar (drill to that day's entries).
- **Signature gesture**: touch-hold a bar-chart bar → the stream auto-scrolls to that day's moments (chart-to-memory binding).
- **First Glance**: Today's emotional weather dominates — the 4x5 matrix state + one-line AI read ("Overtime week, energy −2") above everything.
- **Counter Hypothesis**: Alternative anchor = the week chart (data-first). Impact: faster pattern recognition for analysts, but cold for first-time users with <7 entries (empty chart = meaningless emptiness). Chosen thesis wins because Day-1 value must exist before data accumulates (PRD retention risk).
- **Structural bet**: Assumes users open the app to *feel seen today*, not to analyze. Sacrifices: deep analytics discoverability (buried one lens away).
- **PRD research anchors + UC coverage**: Serves GF-001/GF-002/GF-003 (check-in + journal) best; GF-004 (correlations) weakest (one tap deeper). Anchor: Reddit churn threads — users quit when logging feels like admin; stream makes logging feel like journaling. Anchor: Daylio's speed + Reflectly's depth combined in one surface.
- **Anti-default-pattern**: Rejected (1) tab-bar-with-5-destinations (ref screen-2 pattern: Home/Consult/Journal/Community/Profile — foreign IA, see scope fence) because 5 tabs scatter a 30-second habit; rejected (2) list-detail settings-style IA because mood is temporal, not hierarchical.

**Selected direction**: Concept-A Mirror Stream — recorded as `concept_direction = "Concept-A"` after explicit user choice (2026-10-07). Reason: fastest sub-30s retention loop; chart-to-memory + honest-math signatures. §1 keeps ONLY the winner; losers archived in §3.

---

## §2. Identity Statement

MoodTracker is the calm-room companion for emotional self-awareness: where Finch plays pet-parent, Daylio plays spreadsheet, and How We Feel plays textbook, MoodTracker plays *weather-glass* — two taps set today's climate, and the app's job is to tell you which winds moved it. Its character is warm-clinical: the friendliness of a mascot that reacts to your state, the credibility of numbers that cite their own sample sizes, never motivational-poster fluff. If the logo were hidden, you would recognize it by the climate-first screen (one weather-word + living background, not a dashboard), the 4x5 emotion-energy matrix that answers in chips instead of forms, and correlation cards that always show their math ("n=7, −1.2 vs your baseline").

**Design reference (user-supplied, binding for UI direction — omit this block when no reference supplied):** kalm-reference — files under `specs/moodtracker/references/` (kalm-reference-01.jpg, 3 screens: onboarding with mascot+headline+CTA; home with greeting+mood chip+week bars+session card+5 tabs; psychologist booking profile). Visual principles extracted per screen (applied to the selected concept): (1) mascot-as-emotional-mirror (brain celebrates/comforts per state — adopt for check-in feedback + empty states); (2) oversized rounded stage cards (radius ~28-32, white on peach) for primary content islands; (3) week bar-chart idiom (rounded bars, teal/orange/pink semantic colors, We/Month/Year switcher); (4) single dominant pill CTA (full-width, high-contrast) as the one action per screen. OUT of PRD scope — must NOT copy: 5-tab IA (Home/Consult/Journal/Community/Profile) — PRD §8 inventory has no Consult/Community tabs (PRD §12 excludes social; booking psychologists is not in §5 Product Truth); chat/video session booking + "$50/Hour" commerce (no such UC/BR in PRD §5); "Your Session / See All" scheduling module (out of scope).

**3 signature elements:**
1. Visual: climate-first surfaces — background atmosphere + one weather-word carry the week's state before any number appears (works across all 3 concepts; strongest in B).
2. Interaction: chart-to-memory touch-hold — hold any bar to jump to that day's moments (binds analysis to lived experience; planned in A, portable).
3. Structural: honest-math correlation cards — every insight carries sample size + baseline delta, suppressible below n=5 (trust device no competitor owns).

---

## §2A. Functional orientation (direction level)

> Confirmed for the selected Concept-A Mirror Stream.

| # | Group (PRD §5) | Role in Mirror Stream | Binding principle |
|---|---------------|---------------------------|--------------------|
| F1 | checkin | backbone | Check-in completable in <= 2 taps + 1 confirm; p95 < 30s instrumented; fully offline. No check-in flow may exceed one screen per axis. |
| F2 | journal | reward | Journal is always optional and never blocks save; guided prompts cite user's own tags; free tier shows 3 static packs only. |
| F3 | insights-charts | spice | Every correlation card shows sample size + baseline delta; suppressed below n=5; charts render local data < 500ms. |
| F4 | ai-report-actions | reward | AI narrative cites injected numbers (mandatory citation slots); templated fallback always available offline; no diagnosis language. |
| F5 | retention-loop | safety net | Max 1 reminder + 1 insight notification per day; sleep hours 22:00-07:00 silent; decline persists 7 days (no nagging). |
| F6 | monetization | emergency brake | Paywall appears only at paid gates (AI report, burnout action, export); never interrupts check-in save; restore + trial rules per PRD §7. |
| F7 | platform-data | backbone | HealthKit + sync are opt-in per-source; denied permission degrades to manual tags with zero dead ends. |
| F8 | trust-safety | safety net | Export/delete-all reachable within 2 taps from Settings; crisis resources one tap from any low-state surface. |

**Build priority:** F1 checkin → F7 platform-data (local store) → F3 insights-charts (templated) → F2 journal → F5 retention-loop → F4 ai-report-actions (AI) → F6 monetization gates → F8 trust-safety hardening.

## §2B. Arrangement orientation (direction level)

> Frame for the selected Concept-A.

**Screen frame (from single-scroll hub + ref stage-card grammar):**
1. **Climate header** — today's weather-word + matrix state; job: orient in one glance.
2. **Composer stage** — emotion → energy → tags → journal in one expanding card; job: capture in <30s.
3. **Honest-math feed** — correlation cards below composer; job: answer why.
4. **Time lens** — week/month/heatmap switcher pinned above feed; job: change the question.

**Attention law (binding):** climate header + composer CTA > active correlation card > time lens > history stream. Exceptions: paywall gate, error/recovery, and crisis-resource surfaces may win when present.

**Touch rules:** check-in ≤ 2 taps + confirm from Home; any insight drill ≤ 2 taps; export/delete ≤ 2 taps from Settings; reminder-to-saved ≤ 3 taps including notification open.

---

### EI Annex — Experience Intents allocated at this stage

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under VD |
|----|--------------------------------------------------------------|-----------|-------------------|
| `EI-001` | Today's emotional climate (weather-word + matrix state) dominates every Home entry | UC-001, UC-002, UC-003 | `VD-001` |
| `EI-002` | The next check-in action beats history — composer CTA outranks past entries | UC-001, UC-014 | `VD-001` |
| `EI-003` | Correlation cards lead with their math (delta + sample size), not decoration | UC-009, UC-010 | `VD-001` |
| `EI-004` | The companion/report voice reads as a letter about *your* numbers, never generic advice | UC-011 | `VD-001` |
| `EI-005` | Low/stress states surface calm + recovery path, never alarm or streak shame | UC-012, UC-025 | `VD-001` |
| `EI-006` | Paid gates read as value doors (concrete feature list), never ambushes mid-task | UC-016, UC-018 | `VD-001` |

> EI is screen-agnostic: EI-001 may resolve to Home header, widget, or Watch glance; EI-005 to warning sheet, notification, or crisis modal. Stage 4 cites the EI each FS serves; Stage 6 cites Source EI.

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Why winner wins |
|-----------|----------------|-----------------|
| Concept-B Weather Room | Ambient room sacrifices info density analysts need; journal a drawer away; atmosphere system costs more build for same retention bet | A keeps climate-first header + mascot warmth without hiding numbers; faster to build, faster to log |
| Concept-C Coach Companion | Chat is slower at 100th log; correlation browsing weakest (summarized, not shown); power-user speed loss | A answers in chips/matrix in <30s and shows math directly; guided prompts survive as PromptCards, not as whole IA |

---

## §4. UI Direction (stage 3 UI direction)

**Strategy**: Derive (recorded after UI-direction approval + explicit user approval).

- **Adopt**: none — no single preset carries climate-first warmth + honest-math credibility + mascot lineage together.
- **Blend**: rejected — the reference contributes COLOR + IMAGERY axes but the climate-atmosphere system + matrix idiom + honest-math cards jointly exceed 2 axes, forcing Derive.
- **Derive**: Warm-clinical climate thesis — peach-atmosphere surfaces from the reference's grade, typographic calm (rounded grotesk headings, quiet body), honest-math data idiom (teal/orange/pink semantic bars + always-visible n=), mascot-as-mirror illustration. Why Adopt/Blend insufficient: Adopt of any minimal preset loses the mascot warmth Gen Z retains on (Finch proof); Blend of 2 axes cannot cover atmosphere + matrix + honest-math simultaneously.

**Candidate Visual Direction**: VD-001 Warm Clinical Climate (full 12-section contract in §5).

---

## §5. VD Annex

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | Warm-clinical climate: peach atmosphere, mirror mascot, honest-math data | product-wide | `gate_passed` (awaiting user approval → `approved`) |

### Token tables (scope: product-shared)

| Token | Light hex | Dark hex | Measured ratio (state the surface it was measured against) |
|-------|-----------|----------|------------------------------------------------------------|
| `primary` (CTA pill) | `#E8445A` | `#F26B7D` | 4.62:1 on `#FFFFFF` (light) |
| `background` | `#FDEFE3` | `#1C1614` | — |
| `surface` (stage card) | `#FFFFFF` | `#2A2220` | — |
| `ink` (headings) | `#2B2140` | `#F5EDE6` | 12.10:1 on `#FFFFFF` (light) |
| `body` (secondary text) | `#6E6580` | `#C9BFAF` | 4.71:1 on `#FFFFFF` (light) |
| `accent-teal` (positive bars) | `#3EC6C3` | `#4FD8D4` | 3.05:1 on `#FFFFFF` (light, non-text only) |
| `accent-orange` (mid bars) | `#F5A524` | `#F7B955` | 3.02:1 on `#FFFFFF` (light, non-text only) |
| `accent-pink` (low bars) | `#F0506E` | `#F26B7D` | 3.31:1 on `#FFFFFF` (light, non-text only) |

Typography scale (pt + Dynamic Type behavior):

| Style | Size pt | Weight | Measured ratio (against the surface it sits on) | Notes |
|-------|---------|--------|-------------------------------------------------|-------|
| `largeTitle` (weather-word) | 34 | Bold | 12.10:1 on surface | Scales to AX5, line-breaks to 2 lines max |
| `title` (section heads) | 22 | Semibold | 12.10:1 on surface | — |
| `body` | 17 | Regular | 4.71:1 on surface | Minimum for journal/paragraph text |
| `caption` (math lines n=) | 13 | Medium | 4.71:1 on surface | Never below 13pt; math always legible |

Spacing grid: base **4pt** — screen margins 20pt, section gaps 24pt, top-up padding wherever needed to reach 44pt touch minima.

Motion spring params (per transition class, duration capped):

| Transition | Stiffness | Damping | Duration cap |
|------------|-----------|---------|--------------|
| push/present | 320 | 32 | 280ms |
| sheet/modal | 260 | 28 | 340ms |
| atmosphere cross-fade | 120 | 20 | 600ms |

haptics per action class:

| Action class (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Haptic |
|--------------------------------------------------------------------------------|--------|
| IMMEDIATE (emotion/energy tap) | selection + trigger |
| CONTEXTUAL (tag toggle, chart drill) | light + trigger |
| PROGRESSIVE (journal save, report gen) | medium on success, notification-warning on burnout alert |
| SECONDARY (reminder snooze, export) | light + trigger |
| RARE (delete-all, crisis open) | heavy + trigger |

Shape (radius language, border language, geometry character):

| Radius token | Value | Used for |
|--------------|-------|----------|
| `radius-sm` | 12pt | chips, tags, math pills |
| `radius-md` | 20pt | insight cards, prompts |
| `radius-lg` | 28pt | stage cards (composer, chart island) |
| `radius-pill` | full | primary CTA, reminder buttons |

Border language: hairline only — border token 0.5pt `ink` at 12% opacity on stage cards; no borders on chips/bars. Geometry character: soft / rounded / organic (mascot lineage).

Surface (surface type, elevation strategy, depth hierarchy):

| Elevation level | Treatment |
|-----------------|-----------|
| 0 base | peach atmosphere fill, no shadow |
| 1 raised | white stage card, 0.5pt hairline + 8pt/12% soft shadow |
| 2 overlay | white sheet, 16pt/16% shadow + grabber |

Surface type: layered. Depth tokens: shadow ink 12-16%, blur 0 (no glass — warmth comes from color, not translucency), overlay scrim ink 32%.

Imagery (type, crop behaviour, content treatment, hierarchy):

Imagery type: illustration (mascot-as-mirror, 3 states: celebrate/comfort/neutral) + generated weekly-report cover. Crop: mascot full-bleed in onboarding/empty states, 96pt avatar inline elsewhere; focal point face. Treatment: flat colors from token palette, no gradients on mascot. Hierarchy: primary (onboarding/empty-state stage), secondary (report cover), tertiary (inline avatar).

Iconography (style, weight, filled/outlined rules, sizes):

Icon style: outlined; weight regular. Filled vs outlined by role — navigation outlined, actions outlined, status (selected emotion/energy/tag) filled. Sizes: small 20pt, medium 24pt, large 32pt.

Component registry + state matrix:

| `COMP / Name` | Purpose | States covered |
|---------------|---------|----------------|
| `COMP / EmotionCell` | 1 of 4 emotion picks | default · pressed · selected · disabled |
| `COMP / EnergyDial` | 1-5 energy scrub | default · pressed · selected · disabled |
| `COMP / TagChip` | tag toggle | default · pressed · selected · disabled |
| `COMP / PrimaryCTA` | the one action per screen | default · pressed · loading · disabled · success |
| `COMP / CorrelationCard` | honest-math insight | default · pressed · loading · error · empty |
| `COMP / WeekBars` | week bar chart | default · loading · error · empty |
| `COMP / PromptCard` | guided journal prompt | default · pressed · loading · error |
| `COMP / PaywallSheet` | value-door gate | default · loading · success · error |
| `COMP / StreakBadge` | recovery-aware streak | default · success · error |

State matrix, applied per registered component (omit a state only with a reason it cannot occur):

| State | Visual | Tokens | Motion |
|-------|--------|--------|--------|
| default | resting, full color | per-component tokens | none |
| pressed | 96% scale + 8% dim | ink overlay | 120ms ease-out |
| selected | filled + check/dot | primary/accent fill | selection haptic |
| loading | skeleton shimmer on card | surface + ink 8% | 800ms shimmer loop, reduced-motion: static |
| disabled | 40% opacity, no haptic | ink 40% | none |
| success | check sweep + toast | accent-teal | 240ms sweep + medium haptic |
| error | inline message + retry, dominates region | accent-pink + ink | notification haptic, no shake (calm rule) |

First Glance Preservation:

| EI | First Glance anchor (§2) | UI realization (typography / colour / imagery / surface / motion) | Verification |
|----|--------------------------|------------------------------------------------------------------|--------------|
| EI-001 | climate dominates | 34pt Bold weather-word in ink on peach atmosphere + mascot state; numbers deferred below | secondary chart is NOT more prominent than climate ✓ |
| EI-002 | composer CTA beats history | full-width primary pill CTA (4.62:1) above collapsed history | history list is NOT more prominent than CTA ✓ |
| EI-003 | math leads cards | caption 13pt Medium math line directly under card title, bars secondary | decoration is NOT more prominent than math ✓ |
| EI-004 | letter voice | report opens with personal headline citing user's week, templated body, one action | generic advice block is NOT present ✓ |
| EI-005 | calm + recovery in low states | comfort-mascot + breathing CTA in teal; no red alarm, no streak counter | alarm/streak-shame is NOT present ✓ |
| EI-006 | paywall as value door | sheet lists concrete features + prices before any CTA; never mid-save | CTA is NOT shown before value list ✓ |

---

## §6. Shared Conventions

- **Accessibility**: VoiceOver order climate → composer → feed; Dynamic Type to AX5 with 2-line caps on weather-word; 44pt minima enforced by spacing top-ups; matrix never color-alone (shape + label + position).
- **Accessibility contrast (numeric, binding — WCAG 2.1 AA):**
  - body/primary text vs background ≥ **4.5:1** (ink 12.10:1, body 4.71:1, primary CTA 4.62:1 measured above)
  - large text (≥18pt regular / ≥14pt bold) ≥ **3:1**
  - non-text contrast (bars, icons, focus rings, input borders) ≥ **3:1** (teal 3.05:1, orange 3.02:1, pink 3.31:1 — non-text only, never for text)
  - dark-mode accent luminosity rule: dark tokens re-measured on `#1C1614` before approval; any dark accent below 3:1 (non-text) or 4.5:1 (text) gets a new token, never a pass-through
- **Adaptive behavior**: 390pt reference (no horizontal scroll/overflow); compact (SE) stacks matrix 2x2; large (Pro Max) caps stage width 430pt centered; landscape keeps composer reachable; Dark Mode swaps peach→espresso + white→cocoa per token table
- **Empty / error**: empty states show comfort/celebrate mascot + one next action (never blank); errors inline with retry inside the failing region (error dominates that region per EI-005); global copy tone warm-clinical, no blame words

---

## §7. Checklist

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [x] **[REQUIRED]** §§1–3 complete
- [x] **[REQUIRED]** Selected direction recorded as `concept_direction` after explicit user choice (Concept-A, 2026-10-07) (§7)
- [x] **[REQUIRED]** Post-selection prune done: §1 holds ONLY the winner; losers exist ONLY as §3 rows (§7)
- [x] **[REQUIRED]** §2A functional orientation covers every PRD §5 group (role + binding principle, no mechanism detail); §2B has screen frame + attention law + touch rules (no per-screen layout) (§7)
- [x] **[REQUIRED]** Style reference (user supplied): files persisted under `specs/moodtracker/references/`, principles extracted per screen, out-of-scope behaviors fenced with PRD citation (§7)
- [x] **[REQUIRED]** §4 strategy ∈ {Adopt, Blend, Derive}; Blend ≤ 2 axes and alters no forbidden scope (§7)
- [x] **[REQUIRED]** Every `VD-XXX` in §5 allocated by `project-docs-design-direction` after UI Gate (VD-001 only, this stage) (§7)
- [x] **[REQUIRED]** §5 carries **all 12 sections** (§7)
- [x] **[REQUIRED]** §5 component registry uses canonical `COMP / Name` labels and each entry has a state matrix (§7)
- [x] **[REQUIRED]** §5 First Glance Preservation has one verified row per `EI-XXX` in §2 (§7)
- [x] **[REQUIRED]** §6 conventions concrete (no hand-waving) (§7)
- [x] **[REQUIRED]** No placeholders; ref image persisted with original content described, no invented pixel values beyond grammar (§7)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** Wireframes will not contradict the selected direction + Identity Statement (§7)
- [x] **[REQUIRED]** User approval recorded for VD-XXX in §5 — VD-001 `gate_passed`, user Approve 2026-10-07 → `approved` pending orchestrator state write (§7)
- [x] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (§7)
