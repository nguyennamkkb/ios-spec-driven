---
name: project-docs-wireframes
description: Generate split Wireframes with one best composition per screen (no alternatives), a slim interaction walkthrough, the existing UX Direction Gate verification, and post-decision WF allocation. Use after Design Direction approval when function placement, progressive disclosure, contextual actions, screen economy, and structural interaction must be proven before UI styling. Use when defining structural design, composition, interaction, and navigation before UI styling.
---

# Create Wireframes Document Set

## When to Use
- PRD Product Truth (§5) is approved
- Need to define structural design: composition, interaction, navigation
- Need to allocate WF-XXX IDs (after Design Direction is approved)

## Objective
Generate the **split Wireframes document set** at `specs/[project-name]/`:

```
Wireframes.md                              # Master index (≤200 dòng)
wireframes/
├── _common-components.md                  # Cross-screen component catalog (copied from template)
├── _app-wide-patterns.md                  # App-wide patterns (copied from template)
├── _asset-registry.md                     # App-wide image briefs, `AST-XXX` (copied from template)
├── NN-[slug].md                           # Per-screen wireframes 1:1 with FS-NNN-[slug].md (NN = WF = FS number; functional-requirements/ mirrors it at Stage 6; follows inline §A-G from this skill §5.2)
└── ...
```

**Outputs:**
- `WF-XXX` IDs (allocated here, consumed by UX Flow and UI Design)
- One best composition per screen (no alternatives — bám sát Stage 3 + references, làm sao cho tốt nhất)
- Interaction walkthrough per screen (task path + state sequence + Function Visibility Matrix), slim by construction
- Per-screen structural spec (composition + interaction + navigation + states)
- Per-screen information budget, grouping map, container inventory/justification, open-space role, and empty/overload strategy
- Cross-screen component consistency
- Asset registry `AST-XXX` — image briefs (aspect ∈ the DD §5 set, produce-ready prompt, alt/decorative, variants, delivery)

## Prerequisites
- `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/Wireframes.md` — Wireframes master index template (read first)
- `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_common-components.md` — cross-screen component catalog
- `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_app-wide-patterns.md` — a11y / responsive / dark mode / Figma
- `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_asset-registry.md` — app-wide image briefs; `AST-XXX` is minted here only
- `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/_onboarding.md` — onboarding-set contract (FS-owned; read when the FS index holds onboarding screens — §§2/4 bind P0/P5/P7/P10)
- `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/_visual-research.md` — visual-research contract (FS-shared; read at stage 5 — manifest required as Stage-3 output; ANALYSIS axes only, never pixels)
- `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_prompt-authoring.md` — how to compose each image-brief prompt + negative (anatomy + rules)
- `generating-oneshot-image-prompts` — one-shot prompt craft: 5-layer formula, per-aspect framing, isolated negative block (invoke; its default medium is overridden by `Design_Direction.md` §5)
- Per-screen structure reference: inline §A-G in §5.2 below (skeleton merged into this skill)
- `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/_actions-catalog.md` — reaction vocabulary (for citing UI feedback)
- `project-docs-lifecycle` — Lifecycle: dir setup, file safety, user confirmation (invoke)
- `project-docs-contract` — Workflow contract: slug alignment + sub-spec rule + ID ownership (invoke)
- `mobile-ui-master` — creative composition principles + target-specific `mode=review` evidence checks (invoke with: mode=review + target=<lowfi|prototype>; MUST-load per master §16 `review` row — 06/10/13/14/15 stay closed)
- `apple-design-<device>` (default `apple-design-iphone`, set by PRD §7.1 `Devices`) — platform navigation/layout conventions (§3–§4), component library (§5), and ergonomics (§9) used to review each wireframe (invoke)
- `mobile-ux-fundamentals` — numeric evidence for the gate: target sizes / thumb zone (§4–§5.1), state lifecycle (§6), accessibility (§9) — cite numbers, not taste (invoke)
- `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md` — Product Concept Sprint protocol (Phase A reference; production owned by `project-docs-design-direction`)
- `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/references/12-creative-information-composition.md` — Screen Value Contract, information budget, container justification
- `specs/[project-name]/PRD.md` — REQUIRED (Product Truth §5 + Overview context)
- `specs/[project-name]/Design_Direction.md` §§1–3 — REQUIRED from Phase A onward (approved concept direction + Identity Statement; persist target)
- `specs/[project-name]/Feature_Screen.md` (`FS-XXX`) — REQUIRED from stage 4 onward: screens + functions with UC trace (+ frozen `feature-screens/_function-map.md`; every FS §5 action cites its `F-XXX`)
- `functional-requirements/` MUST NOT exist yet — FR is Stage 6 (after this stage); reading it is a forward-read. The Design-Discovered Protocol is the only path from a wireframe to new behavior (WF → candidate → user → UC update → FR at Stage 6).

## Non-Negotiable Rules
Shared rules (file location, file safety, user confirmation, chain/ID ownership, split format) → `project-docs-lifecycle` + `project-docs-contract`, never restated here.

1. **Restate direction intent.** Read the selected direction + First Glance + Counter Hypothesis from `Design_Direction.md` §§1–3. Restate First Glance + Scan Trace before drawing. NO Design System selection here.
2. **Design token/preset is NOT selected in Wireframes.** Visual style selection happens at stage 3 UI direction. Design token files are NOT loaded at this step. **Sole exception — asset briefs:** composing `_asset-registry.md` prompts reads `Design_Direction.md §5 imagery` only (imagery type, crop/aspect, treatment, hierarchy); no other token is read and wireframe composition stays token-blind.
3. **WF-XXX IDs allocated here ONLY.** No other skill allocates WF-XXX — not upstream (PRD, Design Direction), not downstream (UI Design).
4. **Wireframes own STRUCTURAL DESIGN decisions.** Composition, interaction model, hierarchy, disclosure, content relationship, navigation, mental model.
5. **No silent override of the selected direction's First Glance.** If wireframe cannot realize the perceptual thesis, record the conflict in the Design Direction record and ask the user — do NOT silently modify the direction.
6. **One composition per screen, no alternatives.** Each screen gets exactly ONE composition — the best reading of the approved Stage-3 direction + PRD + platform references. No Concept A/B/C, no divergence quota. Quality comes from depth (direction fidelity + research numbers + walkthrough), not from comparing options.
7. **Interaction walkthrough + UX Direction Gate verification must be recorded** before WF-XXX allocation (see P6). The gate verifies the single composition (Approve / Revise) — it never selects between options.
8. **Every screen references Source EI + Source UC.** FR is not cited (allocated at Stage 6, after this stage).
9. **Every screen must have an Archetype.** Discovery / Action / Consumption / Management / Social.
10. **Visual Hierarchy #1-#4 required** before layout.
11. **Layout Variants** — ≥1 for Medium/Dense screens.
12. **7 States per screen** — First Visit / Returning / Error / Loading / Empty / Success / Disabled (canonical; FS uses 6, see the State Crosswalk in `Wireframes.md` §2).
13. **Components reference `_common-components.md`** — don't redefine inline.
14. **a11y / responsive / dark mode cite `_app-wide-patterns.md`** — don't redefine inline.
15. **File 1:1 alignment (WF↔FS at ID and file level)**: `wireframes/NN-[slug].md` mirrors `feature-screens/FS-NNN-[slug].md` 1:1 (NN = WF number = FS number, same slug). The WF↔FS bijection (P0 trace table) holds at ID level; this rule extends it to file level — exactly one screen per file, never grouped by domain. `functional-requirements/` mirrors the same per-screen layout at Stage 6 (downstream sets own that migration).
16. **Sub-spec rule**: >5 High-priority screens OR >15 total screens OR >500 lines → split into sub-spec folder.
17. **Compose directly into §B.** The single composition is written straight to the matching `wireframes/NN-[slug].md §B` — no draft concepts, no duplicate documents.
18. **No WF allocation before the walkthrough is complete**: task path + state sequence + visibility matrix must be recorded before UX Direction Gate verification and §G Approved Wireframes.
19. **Screen Value Contract must survive structural realization.** Every WF records primary value/action, minimum evidence, supporting/deferred information, and its dominant information carrier.
20. **Containers require justification.** Cards/surfaces are allowed only for semantic or interaction boundaries; repeated decorative wrappers and card-in-card composition require justification (per-screen §B checklist).
21. **Density is state-aware.** Specify normal, empty, long-content, returning, and power-user distribution so the screen is neither meaninglessly empty nor overloaded.
22. **Function is not control.** Classify every function as `IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, or `RARE`; do not give every function permanent screen real estate.
23. **Walkthrough depth by screen importance.** Core screens record the full task path (every tap/gesture + recovery); Supporting screens record the primary path + states; Commodity screens may cite the native convention with a one-line justification. No prototypes, no candidates.
24. **Walkthrough stays neutral and pre-FR.** It may reorganize where/when/how functions appear but must not invent required behavior, business rules, permissions, or outcomes.
25. **Phase A Concept Sprint is owned by `project-docs-design-direction`.** This skill consumes its approved output (`Design_Direction.md` §§1–3 + `concept_direction`), never produces it. Per-screen composition must not contradict the selected direction.
26. **Every image carrier has an asset-registry block.** `AST-XXX` is minted **here only**, and this stage is the **terminal owner** of image briefs — there is **no other stage** (no "UI application" step) that writes prompts. An **image carrier** is any FS `§3 imagery:` sub-line with `source: produced` (a missing `source` reads as `produced`), whether or not the per-screen file draws a placeholder for it; each maps to exactly one `## AST-XXX` block in `_asset-registry.md`, and every drawn `NN-[slug].md §C`/`§D` image slot cites its `AST-XXX`. `aspect` ∈ the `Design_Direction.md` §5 imagery set; every block carries `alt` text or the literal `decorative` and cites `Design_Direction.md §5 imagery`. The registry is a text doc-artifact, never a render.

## Workflow
### Step 4 lives elsewhere — NOT in this skill
Step-4 Feature Screens (function map, `FS-XXX` / `F-XXX`, per-screen files, handoff gate) are owned by `project-docs-feature-screens`. This skill consumes its frozen output and never mints `FS-XXX` / `F-XXX`.
### P0: Restate Direction Intent — MANDATORY before drawing
**Do NOT select design system here.** Design tokens are recorded in `Design_Direction.md` §5 VD Annex at stage 3 UI direction — not at this stage.
For each FS screen in Feature_Screen.md:
1. **Read direction intent from `Design_Direction.md` §§1–3** — get selected direction, First Glance, Counter Hypothesis, Identity Statement, rejected archive.
2. **Restate First Glance** in structural terms: **Selected direction First Glance (from Design_Direction)**: <verbatim §2 First Glance> + **Wireframe structural interpretation**: <how composition will realize this perceptual thesis — zones, focal point, suppression>.
3. **Restate Scan Trace** in compositional terms: **EI-007 Scan Trace**: 1. Focal → 2. Supporting → 3. Decision → 4. Primary action → 5. Peripheral + **Wireframe compositional mapping**: <which zones/regions realize each scan step>.
4. **Restate Screen Value Contract**: primary value/action, minimum evidence, supporting/deferred information, and memorable carrier. Treat it as a structural invariant alongside First Glance.
5. **Verify the direction can be realized structurally.** If NO (e.g., direction requires gesture-driven but no touch surface exists in current platform):
   - STOP
   - Record the conflict in the Design Direction record and ask the user
   - Do NOT silently modify the approved direction
6. **Emit the Upstream Anchor trace table — MANDATORY before any §B composition.** Read the FULL Step-4 output (not just the index): `Feature_Screen.md` (master index) + every `feature-screens/FS-NNN-[slug].md` + frozen `feature-screens/_function-map.md`. For each FS screen, emit one row BEFORE composing:
```markdown
| WF (to allocate) | FS screen | Owner FS-XXX | Source UC (PRD §5) | Source EI (DD §2) | Owner F-XXX (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| (next WF-XXX) | FS-001 Home | FS-001 | UC-012 | EI-007 | F-003, F-004 | Action | IMMEDIATE: primary CTA; CONTEXTUAL: … |
```
Rules:
- **WF → FS:** every `WF-XXX` names its `Owner FS-XXX` (`FS-\d{3}` matching exactly one `feature-screens/FS-NNN-*.md` file) and cites `Source UC` + `Source EI` + `Owner F-XXX`. A WF with no FS file is invented structure — STOP. Two WFs sharing one `FS-XXX` or one screen name is a broken bijection — STOP.
- **FS → WF:** every FS index screen MUST have WF coverage (except `deferred` rows, which the gate skips). A screen with no WF is a dropped screen — STOP and close the gap (merge/split recorded, never silent).
- **DD → WF:** the selected concept direction + Identity Statement choose the archetype; First Glance / Counter Hypothesis choose what wins attention at hierarchy #1; the FS Function Visibility Matrix (`IMMEDIATE` … `RARE`) drives the WF display tiers.
- **FORBIDDEN inputs:** `Design_Direction.md` §§4–5 (VD tokens — neutrality holds) and anything under `functional-requirements/` (does not exist yet at this stage). Loading either is a STOP. **Sole exception:** the asset-brief step reads **`Design_Direction.md §5 imagery` only** to write prompts; any other part of §§4–5 is still a STOP.
- **No §B composition without the trace table.** A composition step that cannot point at its trace row does not start.

### P1: Compose the Single Composition
For each screen, compose exactly ONE composition — the best structural reading of the approved Stage-3 direction + PRD + platform references. No alternatives, no Concept A/B/C, no divergence quota.
**Structural vocabulary (how to describe the composition, not options to multiply):**
- composition (vertical stack vs horizontal split vs spatial canvas)
- interaction model (tap vs swipe vs gesture vs voice)
- hierarchy (single focal vs comparison vs progressive)
- disclosure (immediate vs progressive vs contextual)
- content relationship (linear vs parallel vs branching)
- information carrier (object/preview/comparison/timeline/visualization/editorial flow)
- value pacing (context-first vs outcome-first; simultaneous vs progressive evidence)
- navigation (tab vs drill vs modal vs spatial)
- mental model (object-centric vs outcome-centric vs guided)
**Persuasion vocabulary (narrative/onboarding screens only — welcome/paywall/value moments):**
- message-framing (benefit-led vs evidence-led vs social-proof-led)
- proof-strategy (interactive demo vs preview vs testimonial vs count)
- objection-ordering (which user fear each section answers, in what order)
- commitment-pacing (value before ask vs ask up front vs progressive profiling)
**Style-only is forbidden:** "blue vs glass vs gradient", "card vs list vs grid" as the only difference, "rounded vs sharp corners" are never composition decisions.
**Carrier-vs-style carve-out:** hero-as-evidence (product preview, social proof, live count as the dominant information carrier) is NOT style-only even when it looks visual — `illustration vs preview vs photo` is a carrier decision when the element carries the value argument. Decoration without an evidence job is still forbidden.
- **Visual-research hook (required, P1/§B).** The single composition records `informed-by:` (manifest keep file + ANALYSIS row that grounds the structural choice). No `differs-by:` — there is nothing to differ from. Pixel-blind holds: cite ANALYSIS axes, never open reference pixels (contract `_visual-research.md` fence 2).
- Record `informed-by:` + `b{1,3}-…` batch path per contract §5 (ANALYSIS group Gx) — b1 + b3 groups; b2 stays Stage-4 FS scope; pixel-blind restated — cite ANALYSIS axes, never open reference pixels; new scout → STOP. Stage 5 reuses batches only, never runs a new scout.
- **Image sizing rule (measure first, place second):** every `§C`/`§D` image slot states cover-vs-fit + the numbers BEFORE placing — texture/background → COVER + crop sides + bleed through safe area (`cover-crop <file W>×<file H> → <slot W>×<slot H>`, FIT forbidden); content image → `slot_h = slot_w × aspect`, shrink width to fit the slot budget, never fix the slot then crop (`aspect-lock <slot W>×<slot H>, file <W>×<H>`, file at @3x — `@2x` in `variants` relaxes it). Measure the real file dimensions first, compute, then advise — never advise `full-bleed`/`full-width` without math (gate `asset-placement-mismatch` / `asset-under-resolution`). Background blend is decided here too: `edge-to-edge` or `tone-match <hex>` (`<hex>` ∈ DD §5 — the app background is immutable; gate `asset-no-blend` / `asset-blend-drift`) — a floating image background on a different screen tone with neither is a fail (sticker edge). Review order: size first, position second.

### P2: Read Context (Selective per Domain)
**Selective-read rule**: for each per-screen wireframe file you generate, read **only** the matching FS file plus the shared inputs below:
1. `Feature_Screen.md` master index (the FULL screen list — coverage is checked against this, never against memory) + every `feature-screens/FS-NNN-[slug].md` in this domain (sections, fields, actions, states, §8 Visibility Matrix, §1 trace) + frozen `feature-screens/_function-map.md` (frozen `F-XXX` behind every §5 action — minted by `project-docs-feature-screens` P0, never here)
2. `Design_Direction.md` §§1–3 + §2 EI Annex (selected direction, First Glance, Counter Hypothesis, Identity, EI theses). **Do NOT read §§4–5** — VD tokens stay unread at this stage (neutrality holds); loading them is a STOP. **Sole exception:** when composing asset-brief prompts, read **`§5 imagery` only** (see `_prompt-authoring.md`).
3. `PRD.md` §5 Product Truth (feature groups, GF flows, ACs)
**Cache once** (do not re-read for every domain): `wireframes/_common-components.md`, `wireframes/_app-wide-patterns.md`, `wireframes/_asset-registry.md`, `skills/project-docs-contract/references/_actions-catalog.md`.

### P3: Create Directory Structure
```bash
mkdir -p specs/[project-name]/wireframes
```

### P4: Seed Cross-Cutting Files
```bash
cp -n {{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_common-components.md \
      specs/[project-name]/wireframes/_common-components.md
cp -n {{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_app-wide-patterns.md \
      specs/[project-name]/wireframes/_app-wide-patterns.md
cp -n {{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_asset-registry.md \
      specs/[project-name]/wireframes/_asset-registry.md
```

### P5: Generate Per-Screen Wireframe Files
For each FS screen (in PRD §8 order; `functional-requirements/` mirrors this per-screen order at Stage 6): ASCII layout uses pattern names from `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_app-wide-patterns.md §6` (customized via design tokens at UI Design step).

**Image carriers + briefs.** Mint `AST-XXX` here — this stage is the terminal owner; **no other stage** writes prompts. For **every** FS `§3 imagery:` sub-line with `source: produced` (the strict default when `source` is absent), add exactly one `## AST-XXX` block to `wireframes/_asset-registry.md` (fields top-down: placed-on → screen → role → aspect → prompt → negative → style source → alt → variants → delivery → status); when a composition also draws the image, cite its `AST-XXX` in the slot. Compose the `prompt` and `negative` per `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_prompt-authoring.md` (which defers the phrasing craft to `generating-oneshot-image-prompts`), with `aspect` from the DD §5 set and `style source` = `Design_Direction.md §5 imagery`. Keep `prompt` all-affirmative; exclusions go in the `negative` field. The registry is the single place prompts live.
#### 5.1 Determine file path
```
slug = the FS file slug from feature-screens/FS-NNN-[slug].md (reuse verbatim, never re-slug)
file_path = wireframes/{NN:02d}-[slug].md  (NN = WF number = FS number)
# MUST mirror the FS file 1:1 (functional-requirements/{NN:02d}-[slug].md mirrors this at Stage 6)
```

#### 5.2 Generate the file using the 7-section skeleton
Every per-screen wireframe file MUST follow the canonical §A-G structure defined inline below:
| Section | Required content |
|---------|------------------|
| **A. Domain + Sources** | Domain scope, Source UC (PRD §5) + Source FS, First Glance, Scan Trace, Screen Value Contract, entry/exit |
| **B. Composition** | The ONE composition: structural choices (composition, interaction, hierarchy, disclosure, navigation, mental model) each grounded in Stage-3 direction / PRD / platform number + `informed-by:` + `b1-… / b3-…` batch path per contract §5 (ANALYSIS group Gx) — NOT visual styling, NO alternatives; structural gates fail `visual-analysis-missing` / `visual-grouping-missing` / `visual-informs-missing` append-only |
| **C. Composition Check & UX Direction Gate** | Fidelity verification of the single composition + the single **Approve / Revise** record (every decision citing its research law). The merged record: §F carries the pointer, never a second decision |
| **D. Interaction Walkthrough** | Task path (taps/gestures + recovery, single-pointer equivalents), state sequence, Function Visibility Matrix, function placement/disclosure; no new behavior |
| **E. Verification Notes** | Remove-30% result + Power User result, one line each |
| **F. UX Direction Gate** | Pointer: the Approve / Revise decision is recorded once, in §C (one record, one home). No override block, no selection |
| **G. Approved Wireframes** | Post-decision WF allocation: the 15-item canonical required-output block per screen (see §5.4), each item on its own labeled English line. Main-Frame-Single-Path: the main canvas draws the Happy Path only — Error/Empty states are described through the State Matrix, never cloned into new screen drawings. |

**Depth by tier.** A screen's tier is declared on its §A line (`Tier: core | support | commodity`; absent reads as `core`). **Tier changes depth only** — every tier keeps all §A–§G headings, the 15-item §G required-output block and the 7 state words, because the machine contract is tier-blind (a condensed screen still sizes its touch targets and names every state).

| Tier | §A | §B | §D | §E |
|------|----|----|----|----|
| **core** | full: scope + sources + First Glance + Scan Trace + Screen Value Contract + entry/exit | the one composition, every choice grounded | full walkthrough: matrix + state sequence + task path + placement | Remove-30% + Power User, one line each |
| **support** | one line: scope + Source UC / Source FS | one paragraph | task path + matrix rows; state sequence on one line | one line |
| **commodity** | one line + `cite native: <platform pattern>` | one line | one line: path + placement | one line |

A commodity screen (launch gate, permission interstitial, system-sheet passthrough) cites the native pattern it adopts instead of inventing a bespoke walkthrough — the citation IS the design record. A support screen condenses the walkthrough; it never drops the task path. Depth goes down with the tier, never the required outputs.

**Tier is not a discount.** `commodity` is limited to the enumerated cases above (system-sheet passthrough, launch gate, permission interstitial); any other screen claiming it needs an explicit reviewer confirmation recorded in §C, and when in doubt the screen is `core`. A tier never relaxes a required output — it only shortens the prose.

#### 5.3 Slug alignment check (mandatory)
Before writing:
- `wireframes/{NN}-{slug}.md` target mirrors `feature-screens/FS-NNN-[slug].md` (same NN, same slug)
- `functional-requirements/{NN}-{slug}.md` will mirror this `{NN}-{slug}` at Stage 6 (do not create it here)
Mismatched slug fails the Checklist.

#### 5.4 Per-screen minimum content
For each WF-XXX in §G, must include the 15-item canonical required-output block (each item on its own labeled English line; 4 labels machine-checked), then the per-screen extras below:
- `Screen value sentence:`
- `Primary meaning and action:`
- `Minimum evidence visible now:`
- `Supporting and deferred information:`
- `Dominant information carrier:`
- `Grouping map and relationship type:` — machine-checked; every container in the map has a semantic/interaction reason
- `Container inventory with justification:` — machine-checked (or ≥1 `[Component:` cite in §G)
- `Open-space role:`
- `Overload / long-content strategy:`
- `Empty-state value and next action:`
- `Visual Hierarchy #1 → #4 (eye-priority order):` — machine-checked
- `Content Zones Map (A/B/C/D):` — per archetype semantics, see `_app-wide-patterns.md`
- `ASCII layout with component references:` — machine-checked (e.g. `[Component:btnPrimary §X.Y]`)
- `Component list citing _common-components.md §X.Y:`
- `Layout variants (≥1 for Medium/Dense):`
- 7 States (First Visit / Returning / Error / Loading / Empty / Success / Disabled)
- a11y notes citing `_app-wide-patterns.md §1.X` — with DIRECT numbers: touch floor per the ladder (Appendix), contrast 4.5:1 (≤17pt) / 3:1 (≥18pt or bold), Dynamic Type to 200%
- Entry / Exit points (from UC §A.5)
- Cross-references: Source UC + Source EI (FR cite is a Stage-6 back-fill, never written here)
- Touch-target row: every tappable shows its size class against the ladder (quick-ref: 44–48 dp/pt, minimum 24px, ideal ~9–10mm); positional thresholds applied with lower-confidence mark where used
- Thumb-zone placement: primary CTA in the lower-middle thumb reach; top-of-screen actions carry a reachability fallback
- Meaning-group cap: ≤ ~4 meaning groups per screen (Cowan); more → progressive disclosure or split
- Link/CTA color: the single app-wide link color, same behavior everywhere
**No design token paths** — wireframe does not specify `${token.color.primary}`. That comes at UI Design.

#### 5.5 Sub-spec rule check
After generating the file, count total lines (one screen per file by rule 16 — screen-count triggers do not apply). A single-screen file exceeding 500 lines → split into a sub-spec folder:
```
wireframes/NN-[slug]/
├── 00-index.md
├── 01-[part-1].md
└── ...
```

### P6: Walkthrough → Verification Notes → UX Direction Gate
One composition, verified in depth — no candidates, no comparison, no scoring.
#### 6.1 Composition check (doc-artifact, no renders)
Finish and save §B, then verify the single composition against: direction First Glance holds structurally · neutrality (no style decisions) · EI/UC fidelity · research numbers applied (touch ladder, thumb zone, ≤4 meaning groups, contrast). Record the check in §C; failures loop back to §B revision, never forward.
#### 6.2 Interaction walkthrough
Persist in §D (depth by importance — rule 23):
1. **Function Visibility Matrix** — every function classified as `IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, or `RARE`, with frequency, importance, context, and reason.
2. **State Sequence** — `P0/P1/...` from entry through primary outcome or recovery; every transition names the trigger, function visibility change, progress preservation, and next state.
3. **Task Path** — decisions, taps/gestures, navigation, mode switches, repeated decisions, dead ends, and recovery. Every path-based or multipoint gesture in the path (swipe, pinch, long-press-drag) MUST name its single-pointer equivalent beside it (WCAG SC 2.5.1) — a Task Path that can only be traversed by gesture fails review.
4. **Function Placement + Disclosure Model** — what remains visible, appears contextually, defers, moves inline/sheet, or no longer needs a separate screen.
These decisions are final once the composition check passes; no actor may classify or move functions outside §D.
#### 6.3 Verification notes (one line each, in §E)
- **Remove 30%**: attempt to remove or defer roughly 30% of visible controls, then record what improves and what task/power-user cost regresses. The final design need not remove exactly 30%.
- **Power User**: verify repeated/high-frequency actions are not buried behind excessive disclosure, repeated sheets, or unnecessary mode switches.
#### 6.4 UX Direction Gate (verification, not selection)
UX Direction Gate verifies the single composition:
- Composition rationale (every structural choice grounded — P1 grounding rule).
- Composition check (§C).
- Walkthrough (§D: matrix + state sequence + task path).
- Verification notes (§E).
**UX Direction Gate decision (judgment, no weighted rubric): record one decision per screen — ONCE, in §C (the merged check + gate record; §F carries the pointer). Each decision cites its research law:
- **Approve**: check complete AND every decision cites its research law (Fitts/Hick/Cowan/Doherty/Gestalt/WCAG/Apple HIG/Material — a record that says only "judgment" is incomplete); allocate WF-XXX.
- **Revise**: check incomplete or fidelity floor missed (see below); rework the composition, regenerate. Cannot proceed without a recorded approve decision. User feedback arrives as Revise via lifecycle Modify — there is no selection to override, so no override block.
An attractive composition with weak fidelity or function composition must be rejected. Use-case fidelity is the floor.
**Reject and revise when:** the composition's value cannot be stated, several primary decisions compete without sequence, required walkthrough is deferred past the decision, repeated/nested decorative containers replace hierarchy, the normal/empty state has no meaningful value or next action, density hides the focal task/recovery, a function appears outside its required context without justification, a required task becomes unreachable, progress/recovery breaks, product behavior is invented, Remove 30% or Power User note is absent, or function-placement decisions were made outside §D.
**Do NOT allocate WF-XXX** until the walkthrough is complete and the UX Direction Gate decision is recorded.
**Gray-area warning — hidden FR (human judgment, never regex).** A sentence can look purely presentational while smuggling a business rule, and no linter catches it — e.g. *"nếu tổng giỏ > $50, hiện icon FreeShip"*: a UI conditional on a monetary threshold IS a business rule, so it must travel the Design-Discovered path (candidate → user review → UC → FR), never ship as layout text. When the §C review spots one, escalate it instead of drawing around it.
**§F is the UX Direction Gate pointer.** The judgment decision is recorded in §C with its evidence — it is not a "handoff slot" system and mints no slot IDs. Any proposal involving slot codes or handoff-slot vocabulary does not belong here.
#### 6.5 Post-Gate prune (mandatory before P7)
After §C records Approve, prune §C–§E in each per-screen file to one-line archives. Keep all §A–§G headings (gate + contract tests require them); §B keeps the composition rationale (it IS the design record) and only §G carries full build content.
```markdown
## §C. Composition Check & UX Direction Gate
- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied); Approve — cited law. No WF allocation here.
## §D. Interaction Walkthrough
- Matrix + state sequence + task path retained in §G. No new behavior invented.
## §E. Verification Notes
- Approved (§C); Remove 30% + Power User results summarized in one line each.
## §F. UX Direction Gate
- Decision recorded in §C.
```
Rules: prune NEVER before §C records Approve; NEVER delete a section heading; NEVER rewrite §B/§G during prune; record prune date on the §C line.

### P7: Allocate WF-XXX IDs
After the UX Direction Gate decision is recorded, allocate WF-XXX IDs:
```text
EI-007 (selected direction) → WF-013, WF-014
```
Rules:
- Sequential
- Globally unique
- Never renumbered
- One EI can map to one or more WF (1:1 not required)
- Optional: WF can be omitted if EI realization needs no dedicated screen (e.g., gesture-only, inline-only)
**Cross-reference format:**
- `WF-013` lists `Source EI: EI-007`, `Source UC: UC-012`
- UC `UC-012` does NOT list `WF-013` (UC has no WF refs in v2)
- EI `EI-007` does NOT list `WF-013` (EI has no WF refs in v2 — EI is screen-agnostic)
**Back-fill into FS §1 (SOLE exception to feature-screens file ownership).** After allocation, write each `WF-XXX` into the corresponding `FS-XXX` §1 trace (two-phase trace, phase 2). `FS-XXX` files are owned by `project-docs-feature-screens` — this back-fill write is the ONLY write this skill ever makes into `feature-screens/`. FS screens recorded at Step 4 carry UC trace only until this back-fill lands.

### P8: Run Cross-Screen Component Consistency Audit
After all screens are drafted:
```
Component → Screen: Expression
  btnPrimary → WF-004 (default), WF-005 (default), WF-008 (default) — consistent
  navBar → WF-004 / WF-005 / WF-006 / WF-008 — all standard variant
  card → WF-004 / WF-006 / WF-007 — all standard card
```
Then run the discipline checks:
- **Link/CTA color:** exactly ONE link/CTA color app-wide; everything in that color has the same behavior; link color never used for keywords, headings, or decorative icons (NN/g).
- **Touch ladder:** spot-check tappables against the quick-ref (44–48 dp/pt, minimum 24px, ideal ~9–10mm); positional thresholds flagged lower-confidence where applied.
- **Contrast/DP:** spot-check 4.5:1 (≤17pt) / 3:1 (≥18pt or bold) and Dynamic Type 200% coverage on Medium/Dense variants.
Any deviation requires explicit documentation in §G Approved Wireframes.

### P9: Rewrite Wireframes.md as Master Index
Overwrite with template content, filling:
- §1 Project Meta (project name, size, WF total count, EI coverage)
- §2 Domain Map (auto-fill from `wireframes/NN-*.md` filenames, paired with UC + EI)
- §3 WF Inventory Summary (compact table grouped by domain, citing Source EI + Source UC + Owner F-XXX)
- §4 UX Direction Gate Results (per screen: walkthrough coverage, check status, approved composition)
- §5 Checklist status (initial state: all unchecked)
Do NOT copy detailed wireframe content here — it lives in per-screen files.

### P10: Checklist and Confirmation
1. **Run Checklist sections** at end of:
   - `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/Wireframes.md` (master index — also covers per-screen Checklist)
   Self-verify every item before declaring complete.
2. **Verify two-way upstream alignment (checkable):**
   - **WF → FS:** every WF-XXX names its Owner `FS-XXX` (exact file match) and cites `Source UC` + `Source EI` + `Owner F-XXX` — no orphan WF, no invented screen, no shared FS, no shared name.
   - **FS → WF:** every FS index screen has WF coverage (`deferred` rows excluded) — walk the FULL FS index, not memory; a screen with no WF is a dropped screen, STOP and close the gap.
   - **DD → WF:** archetype + density drive the layout variants; First Glance / Counter Hypothesis own hierarchy #1; the FS Visibility Matrix drives the display tiers.
3. **Verify walkthrough coverage** — Core screens carry the full task path + recovery; Supporting/Commodity carry the primary path + states or the native-convention justification.
4. **Verify verification notes + UX Direction Gate decision recorded** — no screen advances without an Approve.
5. Fix any items that fail the check
6. Update state file: `checklists.wireframes = "complete"`, `completed_steps` includes 5.
7. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

## Archetype Zone Override Table
(From `_app-wide-patterns.md §X`.)
| Archetype | Zone A | Zone B | Zone C | Zone D |
|---|---|---|---|---|
| **Discovery** (default) | Hero | Engagement | Discovery | Utility |
| **Discovery** (feed variant) | Hero / Featured | Main Feed / Grid | Discovery Sections | Navigation + Tab Bar |
| **Action** | Context / Summary | Input Area + Primary CTA | Proof (narrative screens only: evidence band supporting the Zone B decision; omit elsewhere) | Navigation |
| **Consumption** | Hero Media (full-bleed) | Key Info + CTA (sticky) | Detailed Content | — |
| **Management** | — | Actionable List | — | Navigation + Filter Bar + Edit Bar |
| **Social** | — | Content / Activity + Compose | — | Profile Header |
**Rules:** zone assignment MUST match archetype ("—" = zone not required); archetype derives from the approved direction's perceptual thesis (First Glance / Counter Hypothesis in Design_Direction). Narrative/persuasion screens under Action may use Zone C as Proof; all other Action screens leave it "—".

## State writes
- `checklists.wireframes = "complete"`
- `completed_steps` includes 5
- `state.validator_runs` += Stage-5 wireframe gate run `{"stage": 5, "script": "validate_wireframe.py", "at": <ISO8601>, "result": "pass|fail", "failures": [...], "engine": "<engine-id>", "run-id": "<unique-per-run>"}` (one entry per run; `engine` + `run-id` non-empty REQUIRED; see Checklist bootstrap)
- `concept_direction` is read-only here (owned by `project-docs-design-direction`); this skill never writes it

## Checklist
Validation by (pointer — item texts live in the template; gate commands stay here):
- **Checklist sections** at end of `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/Wireframes.md` (master index — also covers per-screen Checklist) — self-verify every item before declaring complete.
- **Machine handoff gate (Stage 4 → Stage 5)** is owned by `project-docs-feature-screens` — it runs BARE (pre-backfill) at Stage 4 and blocks Stage 5 on non-zero exit. This skill consumes its passing output; re-runs AFTER this skill's Step-5 WF back-fill must pass `--allow-backfill`.
- **Composition check + walkthrough review** — single composition verified complete and reviewed
- **UX Direction Gate** (P6) — all EI reviewed and decided
- **Machine wireframe gate (Stage 5 → Stage 6)** — run `python {{IDE_CONFIG_DIR}}scripts/validate_wireframe.py <spec-dir>` BARE (pre-FR-backfill) after allocation + FS back-fill. Non-zero blocks Stage 6; the run is appended to `state.validator_runs` (with `engine` + `run-id`; gate fails `record-incomplete` without them). First clean run still reports `gate-not-recorded` — append the pass entry ONLY when it is the sole remaining failure, re-run to exit 0 (`project-docs-workflow` §State writes). A checklist ticked in prose is not a gate; this is. Re-runs AFTER Stage 6 back-filled FR cites into the `FR (back-fill)` column must pass `--allow-backfill`.
- **Onboarding set** — `references/_onboarding.md` §§2 + 4 (6 distinct screens, hero slots + `AST-XXX`, first-class cites); the gate enforces `onboarding-min-6`, `onboarding-needs-cites`, `onboarding-hero-missing`.
- **Visual-research cites** — `references/_visual-research.md` §4 (`informed-by:` on the single composition); the gate enforces `visual-ref-no-manifest` / `visual-ref-dangling`.

## Error Handling
- **No direction intent from Design_Direction**: stop. Direct user to complete concept + Identity + First Glance/Counter Hypothesis first.
- **Cannot realize direction structurally**: STOP. Record the conflict in the Design Direction record and ask the user. Do NOT silently modify the approved direction.
- **UX Direction Gate decision is revise**: rework the composition, regenerate. Cannot proceed without a recorded approve decision.
- **Walkthrough incomplete/fails**: preserve P3 state, revise §D, re-run the composition check; do not allocate WF-XXX.
- **Walkthrough discovers product behavior change**: record a Design-Discovered Requirement and reopen UC review; do not silently alter Product Truth.
- **Visual styling selected outside stage 3 UI direction**: STOP. Design tokens are chosen at stage 3 UI direction and recorded in `Design_Direction.md` §5. Remove any visual styling from wireframes.
- **Slug mismatch**: STOP. Align the file 1:1 with `feature-screens/FS-NNN-[slug].md` (same NN, same slug); `functional-requirements/` mirrors this layout at Stage 6.
- **WF-XXX ID reused**: STOP. WF IDs are globally unique. Renumber.
- **Checklist incomplete**: revise, re-run checklist.
- **FS screen without WF coverage**: STOP. The FS index screen has no WF — close the gap (merge/split recorded, never silent); do NOT invent a screen outside the FS index.
- **WF cites missing Source UC / Source EI / Owner F-XXX**: STOP. Every WF carries all three cites from the Upstream Anchor trace table; a missing cite is an untraced screen, not a later task.
- **Conflict with DD direction/Identity/First Glance**: STOP. Record a `PDR-` entry and the gap; do NOT silently override the approved direction.
- **Loaded `Design_Direction.md` §§4–5 or `functional-requirements/`**: STOP. VD tokens and FR are forbidden inputs at this stage (neutrality + no forward reads); unload and re-run from the Upstream Anchor.

## Output Contract
- File set: `specs/[project-name]/Wireframes.md` (master, ≤200 lines) + `specs/[project-name]/wireframes/NN-*.md` (per-screen, 1:1 with FS, slug-aligned) + 3 cross-cutting files + the Upstream Anchor trace table (WF↔FS↔DD rows, emitted before §B composition)
- **Always split format** — never monolithic
- **1:1 file alignment** — one screen per file mirroring FS; `functional-requirements/` mirrors this layout at Stage 6
- IDs: `WF-XXX` (sequential, globally unique, never renumbered)
- Every WF references Source EI + Source UC + Owner F-XXX (two-way alignment verified in P10)
- Required walkthrough (task path + state sequence + Function Visibility Matrix) and verification notes (Remove 30% + Power User, one line each) are persisted before allocation
- UX Direction Gate decision recorded for all EI, each decision citing its research law
- No design tokens, no visual styling in this output (UI Design step concern); no repo-local reference paths — numbers are inlined, sources are external
- Every reaction cites `skills/project-docs-contract/references/_actions-catalog.md §X.Y`
- Every a11y / responsive / dark mode cites `_app-wide-patterns.md §X.Y` with direct numbers (touch floor, 4.5:1 / 3:1, Dynamic Type 200%)

## Appendix: Research-Backed Layout Numbers
Apply in §B–§G; cite the law in the §C Gate record. Every number below is a requirement, not inspiration. Each cites its EXTERNAL source — no repo-local reference may appear here. Where the corpus records UNKNOWN, this skill records UNKNOWN: never invent a threshold.
### Touch target ladder (apply the smallest applicable floor, then position)
1. **Absolute floor: every tappable ≥ 24×24 CSS px.** A smaller visual is legal ONLY with spacing equal to a Ø24px circle that does not intersect another target. 5 exceptions: Spacing, Equivalent, Inline, User-Agent Control, Essential (WCAG 2.2 SC 2.5.8, Level AA). Best practice: reach 24px even when spacing suffices.
2. **Important/frequent controls: 44×44 CSS px** (WCAG 2.2 SC 2.5.5, Level AAA). Keep a priority list of which controls need AAA (frequency × irreversibility); do NOT force 44px on everything.
3. **iOS hard rule: hit region ≥ 44×44pt for every button, any input** (finger, pointer, eye, remote); pad small icons invisibly. visionOS: 60×60pt, centers ≥ 60pt apart + 4pt padding (Apple HIG).
4. **Cross-platform (Android): ≥ 48×48dp (~9mm);** elements 7–10mm; spacing ≥ 8dp; a 36dp visual still carries a 48dp target (Material Design).
5. **Windows/touch-laptop floor: 7.5mm** (40×40px @135ppi). Dangerous controls (delete, pay) get extra padding and separation from frequent zones (Microsoft Learn).
6. **Independent convergence (stakeholder evidence): ≥ 1cm×1cm physical** (Parhi et al., via NN/g); MIT finger-pad → 10×10mm minimum; independent sources converge on 44pt / 48px / 9mm / 1cm (NN/g).
7. **Positional thresholds — LOWER CONFIDENCE (single-source lineage; mark C in reviews):** top of screen 11mm (31pt/42px), bottom 12mm (34pt/46px), middle minimum 7mm (20pt/27px) including width + padding; sticky menus 44–46px; header/footer larger than the middle band (Hoober, via Smashing Magazine).
8. **Quick-ref rounding: 44–48 dp/pt, minimum 24px, ideal ~9–10mm.**
### Reach & placement (design for the thumb, allow every grip)
9. **Observed holds (n=1333): one hand 49%, cradle 36%, two hands 15%;** one-handed: right thumb 67%, left 33%; 75% of control interactions use the thumb (Hoober). Design for the thumb by default; grips change with the task, so the safe band is the lower-middle of the screen.
10. **Sticky bottom menu for few links; full-screen overlay for many; bottom tab bar ≤ 5 items;** primary CTA in the lower-middle thumb reach; a top hamburger needs a reachability fallback (Smashing Magazine; NN/g).
### Attention & load (earn every pixel)
11. **Working memory is ~4 chunks (3–5), not 7±2** (Cowan 2001). More than ~4 meaning groups per screen → progressive disclosure or split the screen.
12. **Decision time grows with option count and complexity** (Hick–Hyman law): cut options, split tasks, highlight the recommended choice — the standing justification for the Remove-30% stress test and for capping peer-level CTAs.
13. **Interaction under 400ms unlocks a productivity jump** (Doherty Threshold). Response timing is FR territory, but WF MUST reserve skeleton/loading state for it (the 7 States already require this).
14. **Touch time = f(distance, size)** (Fitts's law): put the primary CTA near the thumb; make distant targets larger — the mechanism behind the positional thresholds above.
15. **Progressive disclosure improves learnability, efficiency, and error rate** (NN/g). This justifies the 5-tier Function Visibility Matrix as a CANDIDATE structure — hiding is organization, never invented behavior.
16. **Minimize load: no clutter; build on existing mental models** (Jakob's law); **offload** — replace text with images where apt, redisplay already-entered data, smart defaults (NN/g). Mobile forms MUST redisplay entered data across steps.
17. **Grouping (Gestalt, similarity): same color/shape/size reads as related; color is the strongest grouping cue** (beats layout); similarity is weaker than proximity/common region but the most durable across layouts (NN/g). Group cards with consistent color+shape+size; selected/unselected states MUST differ in an obvious similarity cue.
18. **Link/CTA color discipline: ONE link/CTA color for the whole app;** everything in that color has the same behavior; NEVER use link color for keywords, headings, or decorative icons (NN/g). Enforced in the P8 audit and `_common-components.md`.
### Type, color, motion-readiness (numbers, not vibes)
19. **Contrast, direct numbers (WCAG AA): text ≤ 17pt → 4.5:1; ≥ 18pt or bold → 3:1.** Never carry information by color alone.
20. **Dynamic Type to 200% (watchOS 140%); use system colors** (auto-adapt to Increase Contrast / Dark Mode). Layout Variants for Medium/Dense screens MUST cover 200%.
21. **Look up pattern libraries before inventing** (Neil, Mobile Design Pattern Gallery); **run review checklists** (Lidwell, Universal Principles of Design, 125); **apply Fitts/Hick/Miller/Jakob directly** (Yablonski, Laws of UX). A composition that is a reskin of a default pattern with no structural grounding fails the composition check.
22. **Ethical retention: Hook-style loops are allowed, but manipulative patterns are banned** — nagging, streak-anxiety, toxic-positivity, false-hierarchy (screened by the FR dark-pattern screen at Stage 6). WF never draws a manipulative pattern even when it would lift retention (Eyal, Hooked).
23. **Every mobile trade-off ships with its research rationale** (Greever): the §C Gate record cites the LAW behind each decision, not just "judgment".
24. **Every gesture path needs a single-pointer equivalent (WCAG SC 2.5.1, Level A).** Any function operable by a path-based or multipoint gesture (swipe, pinch, long-press-drag) MUST also be operable by single-pointer activation (tap/click, button, key) — unless the gesture itself is essential (no alternative input can achieve it). Swipe carousels, swipe-to-delete, and pinch-zoom are NOT essential: ship Next/Prev buttons, an explicit Delete control, and zoom controls. This rule is enforced by human review of the §D Task Path, never by machine regex — the word "swipe" also appears in legitimate single-pointer contexts (e.g. "swipe to reveal, tap to confirm"), so a regex would false-positive.
### UNKNOWN — do not invent
- Tablet/iPad-specific thumb zones; foldables; landscape reach; left-hand mirror beyond the 67/33 split; per-interaction timing beyond the Doherty 400ms mark; per-posture size/placement thresholds (holds are observed at 49/36/15 but no per-posture thresholds exist; reach charts are approximate per person, device, and grip). **Where a number is UNKNOWN, record UNKNOWN and take the conservative floor above.**
