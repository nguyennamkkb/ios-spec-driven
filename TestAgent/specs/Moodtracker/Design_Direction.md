# Moodtracker — Design Direction

> Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction). §§1–3 approved with Concept-A selected 2026-10-15. §§4–5 pending P1 UI direction.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (stage 3 concept collection)

3 structurally distinct product directions explored (interaction metaphor / navigation model / mental model). Post-selection prune applied 2026-10-15: §1 keeps ONLY the winner; losers live in §3.

### Concept-A: Playful Companion — SELECTED
- **Interaction metaphor**: companion faces — the feeling itself is the biggest tappable object; a mascot-eye moment opens entry, then steps aside and never repeats inside the loop.
- **Navigation model**: single-root Today stack, no tab bar (bound by PRD §7.2 deliberate departure; alternatives rejected below).
- **Mental model**: outcome-centric — "how is today shaped and what is the one thing to do about it".
- **Motion personality**: springy and breath-paced; confirmations inhale/exhale rather than flash.
- **Information pacing**: outcome-first — state verb first, evidence attached, history one push away.
- **Gesture vocabulary**: tap = select (face, energy blob, tag); press-hold = lock in today's reading with a haptic pop (signature); swipe-horizontal = move across the week strip; system back-swipe everywhere (no custom edge gestures, no hidden long-press actions).
- **Anti-goal (quantified, ≥1)**: zero numeric scores on the emotional state (no 75, no rings on feelings); mascot appears at most once per session and never inside the daily loop; onboarding states value in ≤2 beats before any input is asked.
- **Entry & first-value moment**: cold start → floating-faces value intro (1 screen, zero data entry, UC-001) → local profile → reminder window → Today check-in prompt; first value (a saved 2-tap state) within 60 seconds of install; splash: static launch only, no advertised splash (per apple-design-iphone: splash never blocks); personalization: nickname + reminder window only, no account.
- **PRD research anchors + UC coverage**: serves G2 (UC-006–UC-012) best — face/blob pick is the ≤15s verb; G1 (UC-001–UC-005) via 3-beat paced entry; G6/G9 forgiveness via statement voice (UC-011, UC-030, UC-043); serves G4 reports worst (deliberately thin — reports are presentation of the insight aggregate, shipped after G3 per Overview §3).
- **Structural bet**: warmth + speed beat density — a user who smiles at entry returns on day 7. Sacrifices: data density on Today (one state, one action, history one push away).
- **Alternatives considered and why they lost**: tab bar (rejected: PRD §7.2 fixes single-root stack; a persistent bar would occupy the thumb zone the check-in controls need and dilute the single daily verb); dashboard home (rejected: chart-first default reproduces the Daylio "data with nothing to do" complaint in PRD §3); onboarding carousel with account wall (rejected: Feely-style login + tabs are OUT of scope — PRD ships no account; value must precede input).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G1+G2)

**Selected direction**: Concept-A Playful Companion — recorded as `concept_direction = "Concept-A"` after explicit user choice 2026-10-15 ("đi theo hướng playful").

---

## §2. Identity Statement

With the logo hidden, a Moodtracker screen is recognizable as the one where your feeling is bigger than the app around it: one oversized face or blob-cluster stating today in a word, one plain-spoken forgiving sentence, and nothing counting you. Against Daylio (fast but numb charts), Finch (a pet that gamifies the feeling itself), and Stoic (an overwhelming library that demands paragraphs), Moodtracker is the honest-playful one — Headspace-grade warmth with Daylio-grade speed, and the only one whose loudest sentence is permission ("it's okay to take a day off") rather than a score.

**3 signature elements:**
1. Visual: the feeling-as-object — oversized face / organic blob-cluster + one word (CALM, GLOOMY) as the check-in control and history cell, shape-and-label differentiated (never color alone).
2. Interaction: press-hold to lock in the day — a breath-paced haptic pop confirms the save; undo rides the same gesture within the confirm window.
3. Structural: the forgiving sentence — one non-punitive statement owns every absence/skip moment (back-fill, plan skip, paused reminders); no streak counter exists anywhere to contradict it.

---

## §2A. Functional orientation (direction level)

| # | Group (PRD §5) | Role in Playful Companion | Binding principle |
|---|---------------|---------------------------|--------------------|
| F1 | G1 — Onboarding & Consent | doorway, not a funnel | Max 3 entry beats, value stated before any input (UC-001 first); no account, no paywall at entry; each beat states exactly one promise |
| F2 | G2 — Daily Check-in | the daily verb, backbone | Energy × Emotion completable in ≤15s one-handed; faces/blobs ≥44pt, shape+label differentiated; no network, entitlement, or consent branch on this path |
| F3 | G3 — Insight Engine | the reward | Max 3 insights, each carries its cited days visibly (AC-012); nothing renders below 7 check-ins (AC-009); suppressed patterns stay suppressed, never teased |
| F4 | G4 — Reports | the mirror | Reports present the same aggregate insights read — no new computation claims; face/dot density cells, never score gauges on feelings |
| F5 | G5 — AI Coach | the upstairs room | Exists only behind explicit per-feature consent; declined state costs the core loop nothing; no raw note text leaves without separate opt-in |
| F6 | G6 — Energy Planning | the one thing to do | Exactly one suggested action sized to today's energy; adapt/skip speaks in the forgiving voice; verification is one tap (yes / partly / no) |
| F7 | G7 — History & Calendar | the river | Month density grid (AC-014) with face/blob cells; any day opens in ≤2 taps; back-fill celebrated, never penalized |
| F8 | G8 — Subscription | the fence, not the furniture | Free/Plus/price stated once per gated capability before any purchase control (AC-018); check-in, insight engine, 30-day history never gated (AC-019) |
| F9 | G9 — Privacy & Data | the lock on the diary | Face ID gate before any data renders; export/erase reachable in ≤3 taps from Today; erase demands double confirmation and rebuilds the aggregate |

**Build priority:** F2 → F1 → F3 → F7 → F4 → F6 → F9 → F8 → F5 (check-in engine first so the aggregate table exists before Insights; consent ships with the feature it gates; subscription before AI Coach per Overview §3).

## §2B. Arrangement orientation (direction level)

**Screen frame (from single-root stack + face-first grammar):**
1. **Today stage** — one feeling-object + today's one action; owns first paint.
2. **Week strip** — ambient dots/faces under the stage; evidence presence, never scores.
3. **Push destinations** — history, insights, plan, settings; each one idea per screen.
4. **Sheets** — tags, note, confirmations; short, dismissible, never stacked.

**Attention law (binding):** feeling-object + forgiving sentence > primary action (check-in CTA / plan CTA) > week strip > supporting evidence. Exceptions: crisis path and error/recovery states may win when present; paywall statements win only on the paywall screen itself.
**First-run order:** faces + one promise > Get Started > profile nickname > reminder window > Today prompt (value before input; no-entry alternative rejected — the product needs a reminder window to form the habit, PRD UC-003).

**Touch rules:** core check-in ≤1 tap per axis from Today (energy tap, emotion tap); any past day ≤2 taps from Today; destructive actions (erase) ≥2 explicit confirmations; all check-in targets ≥44pt with thumb-zone placement (primary CTA in green bottom zone).

---

### EI Annex — Experience Intents allocated at this stage

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under VD |
|----|--------------------------------------------------------------|-----------|-------------------|
| `EI-001` | The feeling itself is the biggest tappable object on the check-in | UC-006, UC-007, UC-008 | VD-001 |
| `EI-002` | The current state reads as one image plus one word at first glance | UC-008, UC-018 | VD-001 |
| `EI-003` | First-run value is understood before any input is asked | UC-001 | VD-001 |
| `EI-004` | Forgiveness speaks louder than chrome at every absence or skip | UC-011, UC-030 | VD-001 |
| `EI-005` | Days render as living objects in history, never as numbers | UC-031, UC-032 | VD-001 |
| `EI-006` | Every claim carries its proof attached beneath it | UC-014, UC-016 | VD-001 |
| `EI-007` | Entry promises exactly one thing per screen | UC-001, UC-002, UC-003 | VD-001 |

> EI-003 covers the first-run value moment (entry-moment coverage satisfied; no `no-entry` case — the product needs G1 onboarding). Theses are perceptual rules reusable across screens (EI-001 may realize several check-in surfaces); none names a single screen as its anchor. `Realized under VD` fills at P1 UI direction — no VD exists before strategy choice.

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Why winner wins |
|-----------|----------------|-----------------|
| Concept-B River of Days | Calendar-hub navigation buries the ≤15s verb one level too deep; serves historians, not the daily habit | A keeps check-in at zero depth (Today IS the verb) while borrowing B's living-day cells for history |
| Concept-C Coach Plan-first | Leads with conversation before the user has data worth discussing; plan-first on day 1 is a guess, not grounded advice | A earns the plan (G6 ships after the state loop exists); C's intensity-swipe survives as the plan-intensity control inside A |

---

## §4. UI Direction (stage 3 UI direction)

**Strategy**: Derive — new product-level visual language `VD-001 Honest Playful` (approved-side status lands in §5 after explicit user Approve).

- **Why not Adopt**: no preset carries feeling-as-tappable-object + forgiving-statement voice together; adopting a calm-minimal preset would lose the playful glanceability the user chose (Concept-A), adopting a gamified preset would violate the zero-scores anti-goal.
- **Why not Blend**: the secondary influence (bold statement typography over a calm tonal loop) touches TYPOGRAPHY + SURFACE_DEPTH + IMAGERY + MOTION (4 axes > 2 allowed) — per Blend scope rules this must Derive.
- **Derive thesis**: a calm warm-paper loop dressed with oversized honest faces and one forgiving sentence per forgiving moment — saturated color is scarce currency spent only on feelings and forgiveness, never on chrome.

**Candidate Visual Direction**: `VD-001 Honest Playful` — full contract (all 12 sections) in §5 below. Style-reference keeps from `visual-research/b1-concept-checkin` feed §§4–5 only as `Pinterest keep <file>, <pin_url>, collected 2026-10-15` (fenced: pins never become tokens, never a behavior source).

## §5. VD Annex

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 Honest Playful | Calm warm-paper loop + oversized honest faces + one forgiving sentence per forgiving moment | product-level, all G1–G9 | `approved` (+ `confirmed_at` 2026-10-15) |

> Status is written once — in this cell. §7 verifies against it and never restates it.

Invocation record (mobile-ui-master §16 + §19): `mode=ui + archetype=standard` (product-level contract; per-screen archetype rows apply at Stage 4–5 detailing). MUST-loaded: 00, 02, 03, 04, 05, 06, 07, 12. Design knowledge: apple-design-iphone §2/§5/§13, mobile-ux-fundamentals (44pt, thumb green zone, <100ms feedback, state lifecycle), mobile-ui-style-engine (no prior product screens — DNA established here, STYLE stable from this file onward), surface-background-design-skill (L0–L4, treatment vocabulary: tonal + organic-motif + material-sheet only).

### Perceptual grounding (mobile-ui-master 00)

- First Glance (Today): today's feeling-object (face/blob + word) dominates; user understands "this is how today stands" in ~1s; must NOT win: week strip, settings, paywall.
- Scan trace: feeling-object → forgiving/primary sentence → primary CTA (check-in / plan) → week strip evidence → peripheral (history entry, settings).
- Alternative considered: evidence-first (insight headline wins) — rejected: on day 1 there is no evidence yet (AC-009), so evidence-first fails the first-run state; object-first works in every state including empty.
- Grayscale test: hierarchy survives (size + position carry it; faces keep distinct silhouettes). One-second test: face + word dominate. 150% text: scan holds (fluid components, no fixed heights).

### 1. Typography

SF Pro (platform system; mobile-ui-master §16 compliant). Dynamic Type styles, never hard-coded points in implementation (pt below = default-size reference).

| Style | Size pt | Weight | Measured ratio (against the surface it sits on) | Notes |
|-------|---------|--------|-------------------------------------------------|-------|
| `display` (forgiving statements, onboarding) | 34 | Bold | 16.19:1 on `background` | Entry/skip moments only, max 2 lines, circled-word emphasis allowed |
| `title` (screen titles, insight claims) | 22 | Semibold | 16.19:1 on `background` | One claim per screen |
| `headline` (section heads, day words CALM) | 17 | Semibold | 16.19:1 on `background` | Letterspaced +2% for day words |
| `body` | 17 | Regular | 16.19:1 on `background` | Default reading |
| `secondary` | 15 | Regular | 5.82:1 on `background` | Supporting copy only, never primary action labels |
| `caption` | 13 | Regular | 5.82:1 on `background`, 5.19:1 on `tonal` | Weekday labels, metadata; never below 13pt |

Type anti-goals: max 1 family (SF Pro); no display type inside the daily loop (reserve for entry/forgiveness); no all-caps outside day words + statement emphasis.

### 2. Color

Thesis (mobile-ui-master 03): warm-paper neutrals carry 90% of the field; one deep-green primary for action/identity; saturated hues exist ONLY as feeling-objects (energy fills, emotion wells) and forgiveness fields. Error reserved for error/destructive.

Primitive palette: paper `#FFF7EF`, tonal `#F6EAD8`, ink `#221A10`, bark `#6E5F4C`, pine `#235C3E` / pressed `#1A4A31`, honey `#F5A623`, ember `#B6492B`, moss `#3F7D5D`, ochre `#9A6A00`, slate `#6E7488`, flame `#B3261E`, focus-blue `#1F6FEB`; wells: joy `#FFE7B3`, calm `#D9EEDD`, gloom `#DCE7F5`, anger `#F6DCD2`. Dark: bg `#171209`, tonal `#241C10`, parchment `#F6EEDF`, sand `#B8A88F`, primary `#8FD6A4` / on-primary `#10251A`, accent `#F5B83D`, e-low `#7CC9A2` / on `#0E241A`, e-bright `#F0905C` / on `#2A1206`, e-drained `#3A3F52`, e-steady `#F2C14E`, error `#FF9E8A`, focus `#7AA7FF`, wells deep: joy `#4A3608`, calm `#123526`, gloom `#1B2C48`, anger `#4A1F16`.

| Token | Light hex | Dark hex | Measured ratio (state the surface it was measured against) |
|-------|-----------|----------|------------------------------------------------------------|
| `text.primary` | `#221A10` | `#F6EEDF` | 16.19:1 on `background` light; 16.16:1 on `background` dark |
| `text.secondary` | `#6E5F4C` | `#B8A88F` | 5.82:1 on `background` light; 8.02:1 on `background` dark; 5.19:1 on `tonal` light; 7.24:1 on `tonal` dark |
| `background` | `#FFF7EF` | `#171209` | — (canvas) |
| `tonal` (L1 section grouping) | `#F6EAD8` | `#241C10` | — (grouping by tone, never a card default) |
| `primary` (action/identity) | `#235C3E` | `#8FD6A4` | white 7.86:1 on light; `#10251A` 9.47:1 on dark |
| `primary.pressed` | `#1A4A31` | `#8FD6A4` (same, scale 0.97 feedback) | white 10.16:1 on light pressed |
| `accent` (celebration/entry fields only) | `#F5A623` | `#F5B83D` | ink 8.47:1 on light; ink 9.65:1 on dark (ink text only — never light text on accent) |
| `energy.drained` | `#6E7488` | `#3A3F52` | white 4.65:1 on light fill; white 10.43:1 on dark fill; fill 4.38:1 vs `background` light (large-graphic ≥3:1) |
| `energy.low` | `#3F7D5D` | `#7CC9A2` (ink `#0E241A` glyphs) | white 4.88:1 on light fill; ink 8.35:1 on dark fill; fill 4.60:1 vs `background` light |
| `energy.steady` | `#9A6A00` | `#F2C14E` (ink `#221A10` glyphs) | white 4.73:1 on light fill; ink 10.23:1 on dark fill; fill 4.46:1 vs `background` light |
| `energy.bright` | `#B6492B` | `#F0905C` (ink `#2A1206` glyphs) | white 5.28:1 on light fill; ink 7.45:1 on dark fill; fill 4.98:1 vs `background` light |
| `emotion.joy.well` | `#FFE7B3` | `#4A3608` | ink 14.17:1 on light well; parchment 9.99:1 on dark well |
| `emotion.calm.well` | `#D9EEDD` | `#123526` | ink 14.08:1 on light well; parchment 11.65:1 on dark well |
| `emotion.gloom.well` | `#DCE7F5` | `#1B2C48` | ink 13.73:1 on light well; parchment 12.14:1 on dark well |
| `emotion.anger.well` | `#F6DCD2` | `#4A1F16` | ink 13.15:1 on light well; parchment 12.15:1 on dark well |
| `error` | `#B3261E` | `#FF9E8A` | 6.16:1 on `background` light; 9.33:1 on `background` dark; white 6.54:1 on light error fill |
| `success` | `#2E7D4F` (fill; white glyphs) | `#7CC9A2` | ink 14.08:1 on `#D9EEDD` well light; parchment 11.65:1 on `#123526` well dark (success speaks via well + label, never bare green) |
| `focus.ring` | `#1F6FEB` | `#7AA7FF` | 4.37:1 vs `background` light; 7.81:1 vs `background` dark (≥3:1 SC 1.4.11 both themes) |

Fenced exclusion (measured, forbidden): parchment `#F6EEDF` on primary `#8FD6A4` = 1.48:1 — this combination SHALL NOT ship; dark-mode on-primary is always `#10251A`. 39 measured pairs, 38 pass, 1 fenced exclusion.
Triple-redundancy rule (non-color cues, mobile-ui-master 04): every state meaning rides hue + shape + word together — energy levels differ in fill + blob silhouette + label; emotion differs in face + well + word; selection adds outline + label weight + VoiceOver `selected`.

### 3. Spacing

Base **4pt**. Screen margins 20pt (16pt minimum at compact widths); section gaps 24pt; related-group gaps 12pt; row gaps 8pt; top-up padding wherever needed to reach 44pt touch minima. Check-in axis gap ≥12pt center-to-center so adjacent 64pt+ targets never mis-tap. Whitespace role: isolate the feeling-object (Today), pace entry beats, reserve the press-hold interaction area.

### 4. Shape

| Radius token | Value | Used for |
|--------------|-------|----------|
| `radius-sm` | 10pt | chips, tags, weekday dots |
| `radius-md` | 16pt | buttons, sheets, insight evidence rows |
| `radius-lg` | 24pt | hero feeling-object wells, onboarding fields |
| `radius-pill` | full | CTA, week-strip pills |

Border language: none by default (tonal separation first); hairline `bark` at 38% only for input boundaries and selected-state outlines; standard 2pt for selection ring + focus ring. Geometry character: organic-soft — feeling-objects use iOS continuous corners / squircle blobs, never sharp rectangles; chrome stays rectangular-calm so feelings own the curves.

### 5. Surface

Type: layered-tonal (flat canvas + tonal grouping), 1 shadow max per screen, material sheets. Depth tokens: shadow `0 10px 28px rgba(34,26,16,0.14)` raised-only; blur: system UltraThinMaterial for sheets; overlay scrim `ink` 40%.

| Elevation level | Treatment |
|-----------------|-----------|
| 0 base | `background` canvas, no surface (editorial copy, section heads — L0) |
| 1 grouped | `tonal` field, no border, no shadow (history groups, evidence rows — L1) |
| 2 interactive | `background` on `tonal` + hairline border, radius-md (controls, pickers — L2) |
| 3 overlay | system material sheet, grabber, detents (tags, note, consent — L3) |
| 4 expressive | flat color field (`accent` / pine / ink) + wave/organic divider + illustration (entry + forgiveness beats only — L4, never in the daily loop) |

Container justification (mobile-ui-master 12): a visible container must be an interaction boundary (picker, chip), a repeated comparable unit (day cells, evidence rows), or a state boundary (sheet); grouping by proximity/type rhythm otherwise — no decorative card-in-card, no identical boxes for unrelated groups.

### 6. Imagery

Type: flat playful illustration only (Headspace-grade bar per KEEP-14; no photography, no 3D stickers in-ship — Feely-style 3D stays research-only). Crop: aspect ∈ {3:4, 4:3, 16:9, 9:16, 1:1} (every future `AST-XXX` must use one of these). Focal point: faces/figures upper-third; safe area 12% all sides. Treatment: flat fills from token wells + ink linework; no filters, no overlays behind text. Text-over-image policy: statements sit on flat L4 fields ONLY, never over illustration detail; faces never carry text. Hierarchy: entry/forgiveness illustration (primary, L4 beats) > week-strip micro-faces (secondary) > empty-state spot illustrations (tertiary, one per empty state max).

### 7. Iconography

SF Symbols, rounded weights (medium face glyphs, semibold action glyphs). Filled = selected/primary action; outlined = rest/unselected — fill state always paired with label-weight change (triple redundancy). Sizes: small 17pt (metadata), medium 22pt (rows), large 34pt+ (feeling-objects are illustration, not icons). Icon-only controls always carry `accessibilityLabel`; nothing icon-only is the sole path (press-hold confirm always has a visible Save alternative).

### 8. Motion

Thesis: breath, not bounce — motion explains state continuity and selection; celebration is rationed (first check-in + 7-day insight only).

| Transition | Stiffness | Damping | Duration cap |
|------------|-----------|---------|--------------|
| push/present (stack) | system | system | 300ms |
| sheet (detents) | 300 | 30 | 350ms |
| face/blob select (spring pop) | 400 | 22 | 250ms |
| press-hold confirm (inhale scale 1.0→1.06) | 200 | 26 | 400ms, coupled to touch (cancels on release) |
| week-strip settle | 350 | 28 | 250ms |

Feedback <100ms on every tap (haptic first, paint second). Interruption: all springs retarget; press-hold cancels on lift. Reduced motion: breath-scale → opacity fade 200ms; no meaning rides motion alone (selection persists as fill + label + VoiceOver).

| Action class (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Haptic |
|--------------------------------------------------------------------------------|--------|
| `IMMEDIATE` (face/energy tap) | selection (light) |
| `CONTEXTUAL` (press-hold lock-in) | medium at threshold + success on save |
| `PROGRESSIVE` (sheet detent, week scrub) | light per detent |
| `SECONDARY` (tag toggle, adapt/skip) | selection (light) |
| `RARE` (erase confirm, trial start) | notification (warning/success accordingly) |

Intentionally omitted: entrance animations on routine screens; celebratory motion on repeated check-ins; shimmer (local store is instant — skeleton only for AI Coach network waits).

### 9. Component States

Registry is the single source of truth for component names (Stage 4/5 bind to these; never invent a second vocabulary).

| `COMP / Name` | Purpose | States covered | Sizing (fixed / fluid + rule) |
|---------------|---------|----------------|-------------------------------|
| `COMP / FeelingFace` | emotion pick + history cell | Rest · Active · Focus-Visible · Disabled · Selected (Loading/Error n/a — local instant; reason recorded) | `fixed` 64pt well, grows to 96pt as Today hero; never stretched |
| `COMP / EnergyBlob` | energy pick | Rest · Active · Focus-Visible · Disabled · Selected (same n/a reason) | `fixed` 64pt, hero 96pt |
| `COMP / PrimaryButton` | the one action per screen | Rest · Active · Focus-Visible · Disabled · Loading (AI/paywall waits) | `fluid` width (min 44pt height, max 2 lines) |
| `COMP / ForgivingStatement` | entry + skip/back-fill voice | Rest only (+ Focus-Visible as text) — no interaction, never a button | `fluid` (min 2 lines room, no max) |
| `COMP / WeekStrip` | ambient evidence presence | Rest · Selected · Focus-Visible | `fixed` 28pt cells, horizontal fit |
| `COMP / DayCell` | calendar month cell | Rest · Selected · Focus-Visible · Disabled (future dates) | `fixed` square, fits grid |
| `COMP / InsightCard` | claim + cited days | Rest · Active · Focus-Visible (tap → detail) | `fluid` (evidence rows repeat, no height cap) |
| `COMP / PlanCard` | one sized action + adapt/skip | Rest · Active · Focus-Visible · Disabled (no plan before check-in) · Success (verified) | `fluid` |
| `COMP / TagChip` | context tags, max 3 | Rest · Selected · Focus-Visible · Disabled (at 3 selected) | `fixed` height 44pt, `fluid` width to label |
| `COMP / ConsentSheet` | per-feature consent + pickers | Rest · Loading (receipt/proxy waits) · Error (explicit, with retry) | `fluid` to content, detents medium/large |

State matrix (per registered component; Hover omitted with reason — touch-first iOS, no pointer hover path):

| State | Light | Dark | Tokens | Motion |
|-------|------|------|--------|--------|
| Rest | paper/tonal per roles | bg/tonal-dark | semantic roles only | none |
| Active | pressed fills (`primary.pressed`, scaled 0.97) | same + scale | `primary.pressed` | 100ms feedback + haptic |
| Focus-Visible | 2pt `focus.ring` outline, 2pt offset | 2pt `focus.ring` dark | `focus.ring` | none (static ring) |
| Disabled | bark text at 60% on tonal, no interaction | sand at 60% on tonal-dark | text at opacity (worst case ≈3.1:1, holds SC 1.4.11) | none |
| Loading | label persists + spinner beside (never label-hidden) | same | `text.secondary` + spinner | system indeterminate; reduced-motion: static "Working…" text |
| Selected | fill swap + 2pt outline + label semibold + VO `selected` | same model, dark tokens | energy/emotion fills + outline | spring pop 250ms / fade reduced |
| Success | well + label ("Saved", "Day off, kept") | dark well | `success` well | single medium haptic, no animation loop |
| Error | message + cause + retry action, dominates region | same, dark tokens | `error` | none (static, VoiceOver announced) |

### 10. Accessibility

Contrast: 38 measured pairs pass (text ≥4.5:1, non-text ≥3:1), 1 fenced exclusion — see §2 table. Targets: check-in picks 64–96pt, all controls ≥44×44pt, center spacing ≥60pt where mis-tap unwinds state. Dynamic Type: all text reflows to max sizes; `FeelingFace`/`EnergyBlob` rows wrap 4→2×2 grid at large sizes; CTA never clipped (fluid height). VoiceOver order: feeling-object → word → CTA → week strip → peripheral; faces announce meaning ("Joy, selected, 2 of 4") never file names. Non-color: triple-redundancy rule (§2). Keyboard/Switch: full check-in path operable; press-hold has visible Save alternative. Reduced motion per §8.

### 11. Adaptive Behavior

Compact phone (default, 390pt): single column; face row 4-up at 64pt; statement max 2 lines. Reference/large phones: 96pt hero faces; margins 20pt. Landscape: reports only (charts + evidence rows reflow two-column; check-in stays portrait — AC-001 targets assume portrait ergonomics). iPad/Mac: OUT at launch (PRD §7.1) — no tablet composition specified. Dark Mode: full token map above, luminosity re-measured (no carry-over passes).

### 12. First Glance Preservation

| EI | First Glance anchor (§2) | UI realization (typography / colour / imagery / surface / motion) | Verification |
|----|--------------------------|------------------------------------------------------------------|--------------|
| `EI-001` | feeling is biggest tappable object | 64–96pt faces/blobs on paper, word in headline, CTA pill below at 0.6× face scale | secondary CTA is NOT more prominent than the feeling-object ✓ |
| `EI-002` | one image + one word | blob + day word headline, week strip at caption scale beneath | strip/dots cannot out-shout the hero (size ratio ≥2:1) ✓ |
| `EI-003` | value before input | L4 field + display statement + single CTA, zero inputs on beat 1 | no field, no login, no paywall on first paint ✓ |
| `EI-004` | forgiveness louder than chrome | display-scale forgiving sentence owns skip/back-fill screens; chrome reduced to back + CTA | statement 34pt vs chrome 17pt ✓ |
| `EI-005` | days as living objects | face/dot cells in calendar, blooms/dots for streaks — no numerals on feelings | no scores, no rings on emotional state ✓ |
| `EI-006` | claim carries proof | title claim + attached cited-day rows in tonal L1 (evidence before any follow action) | CTA placed after evidence rows, inline not persistent ✓ |
| `EI-007` | one promise per screen | one display/headline idea + one CTA per entry beat; supporting copy secondary-capped | single focal per beat, no competing second CTA ✓ |

### Per-domain UI specs (P7 — direction level; per-screen detail at Stage 4–5)

| Group | A. Domain overview (VD, entry–exit) | B. Component realization | C. Motion | D. A11y mapping | E. Adaptive | F. Cross-domain refs |
|-------|--------------------------------------|--------------------------|-----------|-----------------|-------------|----------------------|
| G1 Onboarding | VD-001; cold start → Today prompt | `ForgivingStatement` + `PrimaryButton` ×3 beats; L4 fields | sheet 350ms between beats; breath CTA | one idea/beat; VO order statement→CTA | same all phones | hands `COMP` names TO all |
| G2 Check-in | VD-001; Today → saved | `FeelingFace` + `EnergyBlob` + `PrimaryButton`; L0 canvas (no cards) | select pop 250ms; hold-confirm 400ms coupled | triple redundancy; 64–96pt targets | 4→2×2 wrap at max type | TO G6 (state), G3 (readings) |
| G3 Insights | VD-001; list → detail | `InsightCard` ×≤3 + evidence rows L1 | none beyond push 300ms | evidence rows VO-grouped with claim | same | FROM G2/G7 (days) |
| G4 Reports | VD-001; entry → 7/30-day | density cells + `DayCell` multiples; tonal, no gauges | none (static render) | dots paired with words on detail | landscape 2-col | FROM G3 aggregate |
| G5 AI Coach | VD-001; consent → chat → delete | `ConsentSheet` + chat rows (Stage 6 detail) | skeleton only for network waits | consent announced; unavailable state explicit | same | FROM G8 (entitlement), G9 (consent) |
| G6 Planning | VD-001; plan → adapt/skip → verify | `PlanCard`; forgiving voice on skip | success haptic only | verify one-tap trio ≥44pt | same | FROM G2 (energy), TO G3 (verification feeds findings) |
| G7 History | VD-001; month → day → back-fill | `DayCell` grid + `WeekStrip`; L1 grouping | week scrub coupled | future dates disabled+announced | same | FROM G2 (cells), TO G3 (cites) |
| G8 Subscription | VD-001; gate → paywall → manage | `PrimaryButton` + statement rows; free/Plus/price stated once | none | price/duration/terms in body text, never fine print | same | gates G5/G6-Plus |
| G9 Privacy | VD-001; settings → export/erase | destructive rows + double-confirm sheet | none | erase flow focus-trapped in sheet, escaped on cancel | same | guards everything |

### VD-annex review (P6 — complete/revise per dimension, no scores)

- Product/Behavior Fidelity: complete — no new behavior (energy label names marked proposed-copy for FR; no paywall/value-teaser invented at entry).
- Perceptual Fidelity: complete — 7/7 First Glance rows verified; alternative (evidence-first) considered and rejected with reason.
- Visual Hierarchy & Readability: complete — attention law §2B holds in type scale (34/22/17/15/13) + size ratios.
- Accessibility: complete — 38 pairs pass, fenced exclusion recorded, triple-redundancy rule, 04 checklist satisfied at spec level.
- Platform Fit: complete — single-column compact, safe areas, material sheets, SF Pro + SF Symbols, haptics per class.
- Design-System Coherence: complete — foundations→semantic→component layers separated; Adopt/Blend rejected with written reasons.
- Adaptive + State Completeness: complete — compact/large/landscape/dark mapped; state matrix covers Rest→Error; Hover omitted with reason.
- State Token Matrix: complete — every registered component mapped Light/Dark per state table.
- Motion Appropriateness: complete — breath thesis, capped durations, interruption + reduced-motion defined, 3 intentional omissions recorded.
- Adversarial (K): attacked — (1) "yellow joy fails text contrast" → resolved: ink features + words carry meaning, exclusion fenced; (2) "mascot everywhere" → resolved: ≤1/session anti-goal; (3) "L4 fields shout over loop" → resolved: L4 fenced to entry/forgiveness beats; (4) "faces alone = emotion-only reskin of KEEP-03" → resolved: Energy × Emotion dual axis preserved in G2 spec. No attention inversion, no undiscoverable decisions, no focal suppressions, no state-attention contradictions, no container-driven hierarchy, no value-density failure found.
- Cross-screen consistency: complete — one height rule per family (faces 64/96, cells 28, CTA 44-min fluid), one symbol set, one semantic palette, `COMP / Name` single vocabulary.

**Status metadata**: `Visual Status: Not Render-Validated` (no render pipeline; validation is user approval).

## §6. Shared Conventions

- **Accessibility**: VoiceOver exposes each of the 4 energy + 4 emotion options as individually focusable labelled elements (meaning, not icon name); shape+label differentiation in addition to colour (3:1 non-text); 44pt minimum targets; Dynamic Type to max sizes with reflow; Reduce Motion honored (breath-spring degrades to fade).
- **Accessibility contrast (numeric, binding — WCAG 2.1 AA):** body/primary text vs background ≥ 4.5:1; large text ≥ 3:1; non-text (faces, blobs, input borders, focus indicators) ≥ 3:1 per SC 1.4.11; dark-mode ratios re-measured on dark surfaces (measured table lands in §5).
- **Adaptive behavior**: iPhone portrait primary (compact width, single column); landscape for report reading; dark mode first-class.
- **Empty / error**: empty states state what + why + one next action (onboarding voice); errors state cause + recovery action; offline is a full state for everything except AI Coach (explicit unavailable, never a spinner).

---

## §7. Checklist

> Status 2026-10-15: full file complete and user-Approved (Stage 3 done).

- [x] **[REQUIRED]** §§1–3 complete before any per-screen composition (3 directions explored, Identity Statement, archive with reasons)
- [x] **[REQUIRED]** Selected direction recorded as `concept_direction` only after explicit user choice (Concept-A, user: "đi theo hướng playful")
- [x] **[REQUIRED]** Post-selection prune done: §1 holds ONLY the winner's full body; losers exist ONLY as one-line §3 rows
- [x] **[REQUIRED]** §2A functional orientation covers every PRD §5 group (role + binding principle, no mechanism detail); §2B has screen frame + attention law + touch rules (no per-screen layout)
- [x] **[REQUIRED]** Style reference: no user-supplied images — pipeline visual research used instead (`visual-research/b1-concept-checkin`, 8 keep + 4 maybe, SELECTION + ANALYSIS + GROUPING verdict on disk); skipped silently per §6C
- [x] **[REQUIRED]** §2 EI Annex allocated: 7 EI rows, each with Source UC; realizing VD fills at P1 (no VD exists before strategy choice)
- [x] **[REQUIRED]** entry-moment coverage: EI-003 covers the first-run value moment; §1 records entry per direction; §2B records first-run order
- [x] **[REQUIRED]** §4 strategy ∈ {Adopt, Blend, Derive} — Derive (VD-001 Honest Playful; Adopt/Blend rejected with written reasons)
- [x] **[REQUIRED]** §5 all 12 sections — complete (tokens + registry + state matrix + per-domain specs + review)
- [x] **[REQUIRED]** §5 First Glance Preservation one verified row per EI — 7/7 verified
- [x] **[REQUIRED]** No placeholders — §§4–5 complete; `Visual Status: Not Render-Validated` recorded honestly
