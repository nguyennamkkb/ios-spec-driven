# MoodTracker — Design Direction

> **Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (stage 3 concept collection)

Three structurally distinct product directions (interaction metaphor / navigation model / mental model — never reskins). No list-detail or template start was assumed: the two rejected alternatives below document the anti-default-pattern evidence.

### Concept-A: Timeline Journal
- **Interaction metaphor**: A paper journal that fills itself — logging is writing one line, review is flipping back through pages.
- **Navigation model**: 3-tab shell (Today / Insights / History) + modal check-in flow; tabs are peer jobs, not hierarchy levels.
- **Mental model**: "My days accumulate into a story I can re-read."
- **Gesture vocabulary**: Tap to choose, vertical scroll to travel time, swipe-left on entry for edit/delete, pull-to-refresh on sync screens only.
- **Interaction signature**: One decisive question per screen with a single ink-strong action — the screen never asks two things at once.
- **Structural bet / sacrifice**: Bets that chronological browsing carries therapy value; sacrifices single-gesture speed for legibility at 12-month scale.
- **Serves-worst**: `UC-008` search across 2 years of entries — radial/chat models bury it; the journal keeps a persistent searchable index.
- **Perceptual (First Glance) alignment**: Density pattern leads, controls stay quiet — the story, not the chrome, dominates.
- **Identity**: The document worth re-reading — calm paper, sentences not legends.
- **PRD research anchors + UC coverage**: Daylio's no-writing speed + Bearable's correlation depth; covers `UC-001`, `UC-002`, `UC-003`, `UC-006`, `UC-007`, `UC-008`, `UC-010`.

### Concept-B: Compass Check-In
- **Interaction metaphor**: A compass dial — the user points at where they are emotionally and the needle (energy ring) sets intensity.
- **Navigation model**: Single-screen loop; dial center is home, rings expand to tags, history, and insights as radial layers.
- **Mental model**: "My feelings have a direction and a magnitude."
- **Gesture vocabulary**: Radial drag to select emotion, pinch on the dial to set energy, long-press a sector for tag entry, double-tap center to confirm.
- **Interaction signature**: Point-and-pin — one continuous radial gesture names feeling and intensity together.
- **Structural bet / sacrifice**: Bets that one-gesture logging beats all retention problems; sacrifices the 40-tag library, search, and side-by-side week comparison.
- **Serves-worst**: `UC-008` search and `UC-009` therapy export — both collapse into hidden radial layers.
- **Perceptual (First Glance) alignment**: The needle dominates — direction and magnitude at a glance, history hidden by design.
- **Identity**: The instrument reading — precise, immediate, present-moment only.
- **PRD research anchors + UC coverage**: Finch's single-gesture delight + HealthKit State of Mind valence/arousal axes; covers `UC-001`, `UC-002`, `UC-003`, `UC-011`, `UC-012`.

### Concept-C: Companion Conversation
- **Interaction metaphor**: A caring correspondent — the app asks one short question at a time and remembers every answer.
- **Navigation model**: Chat thread as home; charts, history, and settings surface as cards inside the conversation.
- **Mental model**: "Someone checks in on me, and the record builds itself."
- **Gesture vocabulary**: Tap quick-replies, swipe between cards, voice-dictate notes, scroll thread for history.
- **Interaction signature**: Asked-and-answered — the app asks, the user taps a reply, the record builds itself.
- **Structural bet / sacrifice**: Bets that conversational prompting sustains the habit; sacrifices chart comparison and calendar density to scrollback.
- **Serves-worst**: `UC-010` 7/30/90-day comparison and `UC-007` calendar density — neither survives inside a thread.
- **Perceptual (First Glance) alignment**: The next question dominates — forward motion, not overview.
- **Identity**: The correspondent who remembers — warmth first, evidence on request.
- **PRD research anchors + UC coverage**: Reflectly's AI prompts + ask-AI cited-answer products; covers `UC-001`, `UC-003`, `UC-015`, `UC-016`, `UC-017`, `UC-018`.
> **USER DECISION — Concept Direction**
> - **Selected**: Concept-A (Timeline Journal)
> - **Reason**: PRD §7.2 fixes a 3-tab shell and only Concept-A realizes it without a silent navigation change; the journal metaphor keeps therapy-export (`UC-009`) first-class, which radial and chat models bury. Rejects archived in §3.
> - **Recorded**: 2026-10-05, confirmed by the commissioning user in the audit-fix pass (prior delegation "tu tim va quyet dinh" superseded by explicit confirm-fix instruction).

---

## §2. Identity Statement

While Daylio reduces a day to a row of identical dots, Bearable reads like a medical device, and Finch hides the user's own data behind a cartoon pet, MoodTracker treats one person's emotional record as a document worth re-reading: calm paper surfaces, one decisive question per screen, and charts that answer in sentences instead of legends.

**3 signature elements:**
1. Paper-calm surfaces with a single ink-strong focal action per screen.
2. Correlation answers in plain sentences ("Late coffee days average 0.8 lower"), always paired with the chart that produced them.
3. Cited AI — every machine sentence names the entries it came from.

### EI Annex — Experience Intents allocated at this stage

`EI-XXX` is the bridge from Product Truth to visual realization (`UC- → EI- → WF- → VD-`). **This annex is the only place `EI-XXX` is allocated**. IDs are sequential, frozen after allocation, never renumbered.

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under VD |
|----|--------------------------------------------------------------|-----------|-------------------|
| `EI-001` | Today's unfinished business plus its single next action dominates the surface | `UC-001`, `UC-019`, `UC-020` | `VD-001` |
| `EI-002` | One feeling under decision fills the deciding surface, everything else waits | `UC-001`, `UC-002` | `VD-001` |
| `EI-003` | Context gathers around the feeling after it is named, never before | `UC-003`, `UC-004`, `UC-009` | `VD-001` |
| `EI-004` | Time reads as a browsable story with visible density, not a database grid | `UC-006`, `UC-007`, `UC-008` | `VD-001` |
| `EI-005` | Patterns surface as readable answers first, explorable charts second | `UC-010`, `UC-011`, `UC-012`, `UC-013`, `UC-014` | `VD-001` |
| `EI-006` | Guidance arrives as a companion voice beside the evidence it cites | `UC-015`, `UC-016`, `UC-017`, `UC-018` | `VD-001` |
| `EI-007` | Progress feels kept and quiet, never demanded or gamified loud | `UC-019`, `UC-020`, `UC-021`, `UC-022` | `VD-001` |
| `EI-008` | Trust decisions stay explicit, priced plainly, and reversible | `UC-023`, `UC-024`, `UC-025` | `VD-001` |

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Why winner wins |
|-----------|----------------|-----------------|
| Concept-B: Compass Check-In | Radial dial cannot carry a 40-tag library, search, or therapy export without collapsing into hidden layers; accessibility of drag-precision selection fails VoiceOver-first requirements. | Concept-A keeps every PRD screen reachable in ≤2 taps from a tab root with a linear VoiceOver order. |
| Concept-C: Companion Conversation | Chat buries charts and calendar behind scrollback; users cannot compare two weeks side by side; contradicts PRD §7.2 tab shell, which would force a silent navigation rewrite. | Concept-A makes Insights a first-class destination where 7/30/90-day comparison is the layout, not an attachment. |

---

## §4. UI Direction (stage 3 UI direction)

**Strategy**: Blend (recorded after UI-direction approval + explicit user approval).

- **Adopt**: N/A — no single preset carries both paper warmth and motion restraint.
- **Blend**: primary preset `FUNCTIONAL_MINIMALISM` + secondary preset `MOTION_FIRST`, secondary scope limited to [`MOTION`] (1 axis of 9; alters no composition, navigation, IA, flow, interaction model, or behavior).
- **Derive**: N/A — Blend with one axis suffices; a new thesis is unjustified.

**Candidate Visual Direction**: Warm paper minimalism — near-monochrome ink-on-paper surfaces from the primary preset, with restrained spring motion (secondary preset, motion axis only) reserved for check-in confirmation and chart transitions. The full contract — **all 12 sections** — lives in **§5 of this file**.

---

## §5. VD Annex

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | Warm paper minimalism: ink-strong focus, quiet surfaces, motion only where it confirms | Product-wide | `approved` |

### Token tables (scope per table: product-shared)

| Token | Light hex | Dark hex | Measured ratio (state the surface it was measured against) |
|-------|-----------|----------|------------------------------------------------------------|
| `ink` | #23201A | #F5F1E8 | 16.0:1 on #FFFDF8 light; 16.2:1 on #171512 dark |
| `paper-bg` | #FFFDF8 | #171512 | — |
| `primary` | #0E6E5C | #4CC3A7 | 6.1:1 on #FFFDF8 light; 8.4:1 on #171512 dark |
| `secondary-text` | #6B6455 | #C9C2B4 | 5.8:1 on #FFFDF8 light; 10.3:1 on #171512 dark |
| `danger` | #B03A1E | #E8835A | 6.0:1 on #FFFDF8 light; 6.8:1 on #171512 dark |
| `card-surface` | #F5F1E8 | #23201A | 14.4:1 ink #23201A on #F5F1E8 light; 14.4:1 reversed #F5F1E8 on #23201A dark (same pair, symmetric ratio) |
| `cta-ink` | #FFFFFF | #171512 | 6.2:1 #FFFFFF on #0E6E5C light; 8.4:1 #171512 on #4CC3A7 dark |

Typography scale (pt + Dynamic Type behavior):

| Style | Size pt | Weight | Measured ratio (against the surface it sits on) | Notes |
|-------|---------|--------|-------------------------------------------------|-------|
| `largeTitle` | 34 | Bold | 16.0:1 on `paper-bg` light; 16.2:1 on `paper-bg` dark | Screen titles, scales to 200% |
| `title2` | 22 | Semibold | 16.0:1 on `paper-bg` light; 16.2:1 on `paper-bg` dark | Section headers |
| `body` | 17 | Regular | 16.0:1 on `paper-bg` light; 16.2:1 on `paper-bg` dark | Notes, insight copy |
| `caption` | 12 | Regular | 5.8:1 on `paper-bg` light via `secondary-text`; 10.3:1 dark | Timestamps, counts |
| `chart-label` | 11 | Medium | 5.8:1 on `paper-bg` light via `secondary-text`; 10.3:1 dark | Axis labels |

Spacing grid: base **4pt** — screen margins 16pt, section gaps 20pt, top-up padding wherever needed to reach 44pt touch minima.

Motion spring params (per transition class, duration capped):

| Transition | Stiffness | Damping | Duration cap |
|------------|-----------|---------|--------------|
| push/present | 320 | 30 | 350ms |
| sheet/modal | 280 | 26 | 400ms |
| chip/select confirm | 480 | 28 | 220ms |

haptics per action class:

| Action class (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Haptic |
|--------------------------------------------------------------------------------|--------|
| `IMMEDIATE` | medium impact on confirm |
| `CONTEXTUAL` | light impact on select |
| `PROGRESSIVE` | selection on step advance |
| `SECONDARY` | none |
| `RARE` | notification success on milestone |

Shape (radius language, border language, geometry character):

| Radius token | Value | Used for |
|--------------|-------|----------|
| `radius-sm` / `radius-md` / `radius-lg` / `radius-pill` | 8pt / 12pt / 20pt / full | chips / cards / sheets / energy dots |

Border language: hairline — border token 0.5pt `#E5E5E5` equivalent, radius token `radius-md`. Geometry character: soft.

Surface (surface type, elevation strategy, depth hierarchy):

| Elevation level | Treatment |
|-----------------|-----------|
| 0 base | `paper-bg` flat, no shadow |
| 1 raised | `card-surface` with hairline border, no shadow |
| 2 overlay | `card-surface` with hairline border plus 12pt blur scrim behind |

Surface type: flat with hairline borders. Depth tokens: shadow none, blur 12pt scrim, overlay hairline.

Imagery (type, crop behaviour, content treatment, hierarchy):

Imagery type: emotion glyph set (5 line-drawn faces) + milestone illustrations. Crop: aspect 1:1 for glyphs, focal point center, safe area 4pt. Treatment: duotone ink/primary only, no photography, no text over glyphs. Hierarchy: primary emotion glyph 64pt on pickers, secondary 24pt in lists, tertiary 16pt in calendar dots.

Iconography (style, weight, filled/outlined rules, sizes):

Icon style: outlined, weight regular. Filled vs outlined by role — navigation outlined, actions outlined, status filled (energy dots, streak flame). Sizes: small 16pt, medium 22pt, large 28pt.

Component registry + state matrix — component names are canonical local labels (`COMP / Name`). **This registry is the single source of truth for component names at Stage 3.**

| `COMP / Name` | Purpose | States covered |
|---------------|---------|----------------|
| `COMP / EmotionChip` | Single emotion select | default · pressed · selected · disabled |
| `COMP / EnergyDots` | 1-5 energy select | default · pressed · selected |
| `COMP / TagChip` | Tag toggle | default · pressed · selected · disabled |
| `COMP / PrimaryCTA` | Screen forward action | default · pressed · loading · disabled · success |
| `COMP / InsightCard` | AI insight summary | default · pressed · loading · error |
| `COMP / ChartCard` | Chart container with takeaway line | default · loading · error · empty |
| `COMP / StreakFlame` | Streak counter | default · success |
| `COMP / PaywallPlan` | Plan option select | default · pressed · selected · loading · error |
| `COMP / SettingRow` | Settings navigation row | default · pressed |
| `COMP / DestructiveCTA` | Delete/wipe confirm | default · pressed · loading · disabled · success · error |

State matrix, applied per registered component (omit a state only with a reason it cannot occur):

| State | Visual | Tokens | Motion |
|-------|--------|--------|--------|
| default | ink on paper, hairline border | `ink`, `paper-bg` | none |
| pressed | 0.92 scale + primary border | `primary` | chip/select spring 220ms cap |
| selected | filled primary tint, check glyph | `primary`, `cta-ink` | chip/select spring 220ms cap |
| loading | skeleton shimmer on card, spinner in CTA | `secondary-text` | shimmer, reduced-motion static |
| disabled | 40% opacity, no border change | `secondary-text` | none |
| success | primary fill flash + haptic | `primary` | 350ms cap, then settle |
| error | danger border + message line | `danger` | none (attention comes from copy, not shake) |
Accessibility (contract — VoiceOver, Dynamic Type, contrast):

| Requirement | Rule |
|-------------|------|
| VoiceOver order | Follows visual order top-to-bottom; charts expose data tables via accessibility rotor |
| Dynamic Type | To 200% with wrapping; no truncation on CTA labels |
| Body/primary text contrast | ≥ **4.5:1** (ink 16.0:1 light, 16.2:1 dark; secondary 5.8:1 light, 10.3:1 dark) |
| Large text (≥18pt regular / ≥14pt bold) | ≥ **3:1** (titles inherit 16.0:1+) |
| Non-text (icons, controls, focus indicators, input borders) | ≥ **3:1** per WCAG SC 1.4.11 (primary control 6.1:1 light, 8.4:1 dark) |
| Dark-mode luminosity | Every ratio re-measured on #171512 — light-mode passes never carried over; dark tokens `primary` #4CC3A7, `secondary-text` #C9C2B4, `danger` #E8835A |

Adaptive behaviour (contract — reference device, scaling, modes):

| Context | Rule |
|---------|------|
| Reference | 390×844; compact SE keeps single column with 16pt margins |
| iPad | Centers 520pt column |
| Dark Mode | Swaps full token pairs (see colour table) |
| Landscape | Charts expand to full width with frozen takeaway line on top |


First Glance Preservation — for **every** `EI-XXX` in §2:

| EI | First Glance anchor (§2) | UI realization (typography / colour / imagery / surface / motion) | Verification |
|----|--------------------------|------------------------------------------------------------------|--------------|
| `EI-001` | Today state plus single next action dominates | `largeTitle` today summary + one `COMP / PrimaryCTA` in primary fill; rest quiet list rows | secondary list is NOT more prominent than the CTA ✓ |
| `EI-002` | One feeling under decision fills surface | 64pt glyph grid, one `COMP / EmotionChip` selected state; no competing cards | unpicked emotions stay outline-quiet ✓ |
| `EI-003` | Context gathers around the named feeling | Picked emotion persists as header; `COMP / TagChip` rows below in secondary tone | tags never outrank the named feeling ✓ |
| `EI-004` | Time as browsable story with density | Day groups in `body`, month dots small; search field secondary placement | density pattern leads, controls stay quiet ✓ |
| `EI-005` | Answers first, charts second | Takeaway sentence in `title2` above each `COMP / ChartCard` | sentence outranks chart chrome ✓ |
| `EI-006` | Companion voice beside cited evidence | Insight `body` copy first, citation chips secondary, evidence links tertiary | citations never outshout guidance ✓ |
| `EI-007` | Progress kept quiet | `COMP / StreakFlame` medium size, milestones on shelf below, no banners | no celebratory takeover on open ✓ |
| `EI-008` | Trust explicit and reversible | Price in `title2`, restore and delete in `body`, danger only on confirm | destructive actions never styled as primary ✓ |

---

## §6. Shared Conventions
> Product-wide conventions only — the 12-section contract lives in §5; do not move contract sections here, restate them, or let §6 contradict §5.

- **Accessibility**: See §5 Accessibility contract (VoiceOver order, Dynamic Type 200%, WCAG AA ratios, dark-mode re-measurement).
- **Adaptive behavior**: See §5 Adaptive behaviour contract (390×844 reference, SE single column, iPad 520pt, Dark Mode token swap, landscape charts).
- **Empty / error**: Empty states name the missing value + one action ("No entries yet — log your first check-in"); errors name cause + recovery ("Insight failed — retry"); destructive confirms require typed intent only for full-data wipe.

---

## §7. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [x] **[REQUIRED]** §§1–3 complete before any per-screen composition (≥3 directions, Identity Statement, archive with reasons) (§7)
- [x] **[REQUIRED]** Selected direction recorded as `concept_direction` only after explicit user choice (collect directions, archive rejects, ask user to pick — no scoring gate) (§7)
- [x] **[REQUIRED]** §4 strategy ∈ {Adopt, Blend, Derive}; Blend ≤ 2 axes and alters no forbidden scope (§7)
- [x] **[REQUIRED]** Every `VD-XXX` in §5 allocated by `project-docs-design-direction` after UI Gate (no other writer) (§7)
- [x] **[REQUIRED]** §5 carries **all 12 sections** — typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation. A missing section is an incomplete contract, not a later task (§7)
- [x] **[REQUIRED]** §5 component registry uses canonical `COMP / Name` labels and each entry has a state matrix — Stage 4 and Stage 6 bind to these names (§7)
- [x] **[REQUIRED]** §5 First Glance Preservation has one verified row per `EI-XXX` in §2 — every row checked, none left as `[..]` (§7)
- [x] **[REQUIRED]** §6 conventions concrete (no "follow platform guidelines" hand-waving) (§7)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — a `[..]` replaced by prose that would fit any direction is still a placeholder (§7)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** Wireframes will not contradict the selected direction + Identity Statement (§7)
- [x] **[REQUIRED]** User approval recorded for VD-XXX in §5 against the approved UI direction — **verify** the §5 Status cell, do not restate it (§7)
- [x] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (§7)
