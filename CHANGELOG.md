# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- **Onboarding-set contract (`references/_onboarding.md`, Stage-4-owned).**
  A set with onboarding holds **≥6 distinctly named screens** (zero with a
  concept-approved no-entry record, never 1–5); each screen carries a §3
  hero `imagery` line (`role: evidence`/`illustration`, `source: produced`)
  and a §8 value-proof row naming one `P0`/`P1` function from the frozen
  map. New machine checks: `onboarding-min-6`, `onboarding-hero-missing`,
  `onboarding-value-proof` (`validate_handoff.py`, blocks Stage 5) and
  `onboarding-min-6`, `onboarding-needs-cites`, `onboarding-hero-missing`
  (`validate_wireframe.py`, blocks Stage 6). New tests in
  `tests/test_onboarding_contract.py`.
- **Visual-research parasite (`pinterest-scout` × Steps 3–5), REQUIRED.**
  New shared contract `project-docs-contract/references/_visual-research.md`:
  the Stage-3 hook always fires — every spec ships ≥1 batch under
  `specs/[project]/references/visual-research/` with `SELECTION.md` + ≥1
  keep file, or all three stage gates fail `visual-research-missing` (no
  opt-out, no `DEFERRED`; no daemon → hard fail). Pixels feed Stage 3 only
  (concept anchors + §6C style input); Stages 4–5 read the ANALYSIS
  structural columns. Per-screen cites stay optional but always resolved
  (`visual-ref-no-manifest`, `visual-ref-dangling`). New tests in
  `tests/test_visual_research_contract.py`; existing gate fixtures now carry
  a demo batch.
- **Visual-research 3-batch + STYLE-CARD + GROUPING (REQUIRED, append-only).**
  Every batch now ships `SELECTION.md` with a non-empty `informs:` cell per
  KEEP/MAYBE row plus `ANALYSIS.md` with one STYLE-CARD per keep
  (Archetype/Layout/Hierarchy/DNA/ValueCarrier/Steal/Avoid/Informs) and a
  closing `GROUPING` block (2–4 groups + `Verdict:`). Batch slugs:
  `b1-concept-*` (Stage 3) + `b2-onboarding-value-*` +
  `b3-functional-pattern-*` (Stage 4); Stage 5 reuses groups only, never
  scouts. Three new structural fails across all three stage gates:
  `visual-analysis-missing`, `visual-grouping-missing`,
  `visual-informs-missing` (`validate_design_direction.py` A1–A3,
  `validate_handoff.py` H1–H3, `validate_wireframe.py` W1–W3). Existing
  strings (`visual-research-missing`, `visual-ref-no-manifest`,
  `visual-ref-dangling`, `no-state`, `gate-not-recorded`), BARE /
  `--allow-backfill`, `validator_runs`, and state schema are untouched. New
  tests in `tests/test_visual_research_contract.py` (plan §3.5); gate
  fixtures backfilled to the new shape.

### Changed

- **Gate state contract now has one home** (`scripts/_gate_state.py`, shared
  by all five machine gates). Shape is checked first, fail-closed: a
  `.project-docs-state.json` that is not an object, or that declares a
  `$schema_version` other than `project-docs-state-v5`, fails with
  `state-schema-unknown` (see the migration note below).
- **Gate records against self-declaration.** A content-clean gate run prints
  the `run-id` it issued (sha256 of script + `at` + gated content, 12 hex) and
  the `at` it used; a pass record carrying `at` must match that id, so a
  fabricated or stale pass (content moved since the run) fails
  `record-incomplete` instead of counting. Legacy free-form records written
  without `at` stay valid, so existing specs keep gating.
- **`validate_traceability.py` has a single owner** — `execution-quality-gates`
  §Gate 3. `execution-implement` and `dev-spec-driven` point at it instead of
  restating the command (pinned by `tests/test_traceability_owner_contract.py`).
- **Asset briefs are machine-checked, fail-closed.** `Design_Direction.md` §5
  now carries a `Style lock block` (3–5 literal lines) that every `AST-XXX`
  prompt must open with verbatim (`asset-style-drift`); the prompt must state a
  background `#hex` from that palette (`asset-prompt-no-background`), stay
  affirmative (`asset-inline-negative`), avoid bare UI nouns (`asset-ui-leak`),
  and the
  block needs a `blend:` of `edge-to-edge` / `tone-match <hex>` where the hex
  must be a DD §5 tone (`asset-no-blend`, `asset-blend-drift` — the app
  background is immutable). Placement is typed and its math checked:
  `cover-crop` must cover the slot, `aspect-lock` must agree with the declared
  `aspect` and ship at `@3x` (`asset-placement-mismatch`,
  `asset-under-resolution`). `_prompt-authoring.md` gained a
  definition-of-ready checklist (10 lines) and the post-generate measurement
  checklist (delivered W×H and background hex measured before
  `status: placed`).
- **Approved spec outputs drop their self-verify Checklist tail.**
  `project-docs-lifecycle` P4 strips that block from every approved file under
  `specs/[project-name]/` — masters and per-domain files — from its `## …Checklist`
  heading to the end of the file or the next `##` heading (whatever followed it
  survives), and replaces it with one line:
  `Verified: <date> — self-checklist passed, stripped on approval`. Doc templates
  keep their Checklist (it is the authoring artifact); nothing else in the output
  file changes. `validate_handoff.py` honours that marker for Feature Screen
  outputs: an approved, stripped `feature-screens/*.md` still passes (the §10
  anchor is restored for the section and acceptance checks, and the dropped-item
  check is skipped by the marker) — a stripped file without the marker fails as
  before. Pinned by `tests/test_approved_spec_checklist_strip_contract.py`
  (old wording `Checklist (self-verify …)` and `Self-verify AFTER writing`).
- **Per-screen wireframe depth by tier.** The §A line declares
  `Tier: core | support | commodity` (absent reads as `core`): core keeps the
  full composition + walkthrough, support condenses the walkthrough, commodity
  cites the native pattern on one line. Every tier keeps all §A–§G headings,
  the 15-item §G required-output block, the 7 states and its touch targets;
  the composition check and the UX Direction Gate decision are now ONE record
  in §C (§F points at it). Doc drift in `_prompt-authoring.md` /
  `_asset-registry.md` fixed (5-layer formula, Step 2 / Step 5 cross-refs,
  AST-001 / AST-002 examples).

- **Stage-5 wireframes go single-composition (no alternatives).** Each
  screen gets exactly ONE composition — the best reading of Stage 3 + PRD
  + platform numbers — with a slim interaction walkthrough (task path +
  state sequence + Visibility Matrix, depth by importance) and one-line
  verification notes (Remove-30% + Power User). The UX Direction Gate now
  verifies (Approve / Revise) instead of selecting; `differs-by:` and the
  prototype-sprint machinery are retired. §A–§G letters are unchanged;
  post-gate prune now keeps the §B rationale and archives only §C–§E.
  `tests/test_functional_prototype_sprint_contract.py` deleted, replaced
  by a single-composition assertion in
  `tests/test_doc_evidence_contract.py`; gate fixtures renamed to the new
  section titles. Old multi-concept specs still pass the machine gate
  (letters + §G labels unchanged) — new runs follow the single shape.

- **System-row cap 3 → 8.** `Wireframes.md` §3 now shows Splash + 6
  onboarding (`WF-002`–`WF-007`, distinct names) + Paywall; onboarding rows
  are first-class (Owner FS + Source UC/EI/F cites, exempt from nothing)
  and each draws a hero `AST-XXX` slot. `test_system_row_cap_fails` now
  fails at 9 system rows.

### Migration — existing specs with 1–5 onboarding screens

Both gates are presence-conditional and fail-closed: a set with 1–5
onboarding screens now fails `onboarding-min-6` at Stage 4 (and Stage 5).
Either complete the set to 6 (PRD §8 positions + EI theses + P0/P1
functions + heroes, see `_onboarding.md`) or record a concept-approved
no-entry onboarding and hold zero onboarding screens — never rename screens
to dodge the detector.

### Migration — existing specs with old-shape visual batches

Old-shape batches (`SELECTION.md` + keeps, no cards/grouping) fail the three
new structural checks on the next gate re-run by design — never silently
grandfathered. Backfill in place, no re-scrape required when keeps already
resolve: keep existing keep files, append one STYLE-CARD per keep to
`ANALYSIS.md`, close it with a `GROUPING` block (2–4 groups + `Verdict:`),
fill the `informs:` column in `SELECTION.md`, then re-run the stage
validator.

### Migration — asset briefs (expected red)

A spec that re-runs the Stage-5 wireframe gate fails `asset-style-drift` until
`Design_Direction.md` §5 gains its `Style lock block` and every `AST-XXX` prompt
opens with that block verbatim — fail-closed by design, never grandfathered.
The other new codes fire with it: a missing `blend`, a hex the DD §5 does not
declare, a `no` / `not` / `without` / `never` in the prompt, a bare UI noun,
placement math that disagrees with the declared `aspect`, or a content file
below `@3x`. Backfill in place: paste the block into DD §5, prefix each prompt
with it, type the placement numbers and the blend, then re-run the stage
validator.

### Migration — gate state records

Old specs keep working untouched: a state file with no `$schema_version` stays
valid, and pre-run-id pass records (free-form `run-id`, no `at`) still count.
Opting in is a two-line change per spec: add
`"$schema_version": "project-docs-state-v5"` to `.project-docs-state.json`,
and from then on append the `run-id:` + `at:` a clean gate run prints instead
of writing a pass record by hand.

## [3.0.1] - 2026-10-14

### Added

- **`figma-layout-scout` skill.** Scout one or more Figma nodes against the
  current code and the user's intent, and write the findings to
  `agent-docs/figma-scout/<slug>/`. Read-only on app code.
- **Design knowledge libraries wired into the pipeline.** 13 self-contained
  design skills now ship and are used by the project-docs steps:
  `apple-design-{iphone,ipad,watch,widget,iphone-duo}`,
  `{mobile,tablet,foldable,wearable,widget}-ux-fundamentals`,
  `mobile-app-ui-design`, `mobile-ui-style-engine` and
  `surface-background-design-skill`. Stage 3 reads them as token sources,
  stage 4 for hierarchy/states, stage 5 for platform conventions + numeric
  evidence; the mandatory `mobile-ui-master` calls still orchestrate, and the
  target platform is read from PRD §7.1 (default iPhone).

### Changed

- **The wireframe stage no longer loads the iOS implementation skills.**
  `ios-components` (SwiftUI implementation + component catalog) and `ios-ui-ux`
  (UI/DSS layer) leaked an implementation layer into the structural wireframe
  document; both invocations and their template pointers were removed. The two
  skills still ship — `ios-components` is still used by `spec-design`.
- **`ios-ui-ux` replaced by `mobile-ux-fundamentals` at the flows stage.** The
  flow-pattern specification now cites `mobile-ux-fundamentals` §7; the app-wide
  pattern catalog lives in `_app-wide-patterns.md §1–§6`.
- **`quick-plan` / `quick-implement` blueprints move to `agent-docs/q-plan/`.**
  The blueprint directory is now `/agent-docs/q-plan/` (was `/q-plan/`).
- **Doc templates now ship inside their owning skill.** Every project-docs
  template moved from the shared `doc-templates/` folder into the `references/`
  folder of the skill that owns it — e.g. `skills/project-docs-prd/references/PRD.md`,
  `skills/project-docs-fr/references/Functional_Requirements.md`,
  `skills/project-docs-roadmap/references/Project_Implementation_Roadmap.md`. The
  shared `_actions-catalog.md` and `project-docs-state.json.template` live in
  `skills/project-docs-contract/references/`. Only the four execution templates
  (`spec-requirements.md`, `spec-design.md`, `spec-tasks.md`, `verification-report.md`)
  stay under `doc-templates/`. The stage chain, ID ownership, gates, and state
  schema are unchanged.
- **`validate_handoff.py` reads `Feature_Screen.md` from the skill and is
  fail-closed.** The gate resolved its checklist template through a bare
  `if template.exists():`, so a missing template silently skipped the
  checklist-item check. It now reads
  `skills/project-docs-feature-screens/references/Feature_Screen.md` and fails
  `template-not-found` when absent.
- **Wireframe now runs before Function.** The project-docs chain is
  `PRD → Overview → Design Direction → Feature Screen → **Wireframe** → Function (FR) → UX Flow → RoadMap`
  (was `… → Function → Wireframe → …`). Structure is proven by Low-Fi + Functional
  Prototype evidence at Stage 5, then behavior is specified at Stage 6 with the
  wireframe as *design evidence* — so an FR is never written blind to the layout
  its own Layout-Leakage Test is meant to survive. Every stage still consumes only
  earlier stages; `AGENTS.md` carries the chain verbatim.
- **Consumption direction is enforced, not just documented.** `Wireframe` (Stage 5)
  consumes PRD §5 + Design Direction §§1–3 + Feature Screen (`F-XXX`) — never FR.
  `Function` (Stage 6) keeps PRD/FS/DD as the behavior source and reads `Wireframes/`
  as design evidence only.
- **Two edge bans, not one.** `validate_roadmap.py` keeps the `WF → FR` ban (now a
  forward-edge ban: WF is frozen at Stage 5, before FR exists) and adds
  `FR --derives--> WF`. `FR --traces/covers--> WF` (a design-evidence cite) stays legal.
- **`validate_fr.py` gains one failing check and one notice.** `unresolvable-wf-cite`
  fails when an FR cites a `WF-XXX` with no matching file under `wireframes/`
  (evidence must exist); `fr-without-wf-evidence` prints an informational note and
  never fails (WF evidence is optional — the behavior source is PRD/FS).
- **`validate_handoff.py` keeps its FORWARD regex verbatim** (`WF-\d{3}|FR-\d{3}|wireframes/`).
  At Stage 4 both WF (now 5) and FR (now 6) are still future, so the forward-read
  ban stays fully lethal; only the user-facing "Stage 6 back-filled" message moved to
  "Stage 5", and `--allow-backfill` is unchanged.

### Migration — `validator_runs` stage renumber (one-shot)

The FR gate moved from Stage 5 to Stage 6, so a recorded pass must move with it or
`validate_fr.py` fails `gate-not-recorded`. In each existing
`specs/<project>/.project-docs-state.json`, rewrite `validate_fr` records only
(handoff Stage-4 records are untouched):

```jsonc
// validator_runs: {"stage": 5, "script": "validate_fr.py", ...} -> {"stage": 6, "script": "validate_fr.py", ...}
```

Schema stays **v5** — `checklists.*` keys are names, not numbers, so no key changes.

### In-flight resume rule (do not grandfather silently)

A state written under the old order with `checklists.fr = "complete"` and
`checklists.wireframes` pending is inconsistent under the new order (FR/new-6 done
while WF/new-5 pending). On resume: **hold at Stage 5 (Wireframe)**, keep the
existing FR artifact, re-run the Layout-Leakage + WF-evidence audit, then re-run
`validate_fr.py` to record a fresh `stage: 6` pass. Never auto-approve and never
renumber `completed_steps` silently. A state completed through old Stage 4 resumes
cleanly at new Stage 5.

### Added

- **Stage 5 has a machine gate: `validate_wireframe.py`.** The WF↔FS/DD alignment that was prose-only (Upstream Anchor trace table, two-way coverage) is now machine-checked after Stage 5, before Stage 6 — non-zero blocks Stage 6, and the run lands in `state.validator_runs` as `stage: 5`. Same shape as the three existing gates: refuses to pass on an empty inventory (`no-domain-files`, `no-inventory`), fails `fs-screen-uncovered` (FS screen with no WF), `wf-not-in-feature-screen` (WF pointing at no FS file), `wf-duplicate` + `wf-numbering-gap`, `no-source-uc` / `no-source-ei` / `no-owner-f` (missing cites; `—` allowed only for `(system)`-domain rows), `unresolvable-uc-cite` / `unresolvable-ei-cite` / `unresolvable-f-cite` (dangling cites against PRD §5, the DD §2 EI Annex, and the frozen function map), `forward-read FR-XXX` in the `FR (back-fill)` column on BARE runs (`--allow-backfill` after Stage 6, mirroring the handoff gate), and `gate-not-recorded` without a `validate_wireframe.py` stage-5 pass. Never writes state — the orchestrator records the run. Not checked: DD §§4–5/VD-token reads and archetype/density judgment. (Hardened in the next entry: ID join, body checks, caps.)
- **Stage-5 gate hardened against 9 audit escapes (audit #022).** `validate_wireframe.py` now joins WF↔FS by hard `Owner FS-XXX` id (new §3 column — a missing column fails `no-fs-column`) instead of screen-name slugs: two WFs sharing one FS fail `fs-double-covered`, two WFs sharing one name fail `wf-name-collision`, a WF pointing at no FS file fails `wf-not-in-feature-screen`, and an `Owner F-XXX` bound to another screen fails `f-wrong-screen` (checked against the function-map `Screen` column). The gate now reads domain bodies: 0-byte files fail `empty-domain-file`, heading-only shells fail `missing-sections` (§A–§G), `FR-` cites fail `forward-read` when bare (`--allow-backfill` allows FR only — `NFR-`/`ERR-`/`VR-XXX` never pass), and files missing state coverage fail `missing-states` / `missing-touch-target-row` (presence only). `(system)` rows are capped at the 3 mandatory system screens (`system-row-cap`); `deferred` FS index rows are excluded from coverage; every non-deferred `FS-*.md` must carry its WF in §1 (`missing-wf-backfill`); a missing state file fails `no-state` (fail-closed). No new check without a paired pass+fail test.
- **Handoff + FR gates fail closed without a state file.** `validate_handoff.py` and `validate_fr.py` used `if state:`, so a spec with no `.project-docs-state.json` skipped `gate-not-recorded` and passed silently — the exact escape the check exists to block. Both now fail `no-state` on a missing file (verbatim the `validate_wireframe.py` wording and `JSONDecodeError`/`OSError` handling); a present file without the record still fails `gate-not-recorded` as before. All three gates behave identically.
- **Stage-4 screen-inflation rule (Task B): overlays are states, not screens.** A new `FS-XXX` is valid only on a change of context — Modal/Bottom Sheet/Accordion/Dialog/Tooltip and Error/Empty/Loading states belong to the parent screen. `validate_handoff.py` fails `screen-inflation` only on the triple conjunction (≤1 §5 action, push-only entry from another screen, overlay kind declared in the entry), so legitimate one-action detail screens still pass. The §8 Function Visibility Matrix is documented as an internal toolkit convention (not ISO/IEEE/W3C): FS sets the display tier, WF chooses the mechanism.
- **Stage-5 Wireframe upgrade (Task C): single-pointer rule, system-state exemption, nav-target check.** Every gesture path needs a single-pointer equivalent (WCAG SC 2.5.1 — enforced by human review of the §D Task Path, never by regex); the main §G canvas draws the Happy Path only; §F stays the UX Direction Gate (gray-area business rules like conditional FreeShip icons escalate via the Design-Discovered path). `validate_wireframe.py`: `missing-states` no longer applies to files whose screens are all `(system)` rows (cap ≤3 unchanged), and §D navigation targets must resolve to §3 (`unresolvable-nav-target`). Component catalog entries declare `fixed`/`fluid` (never a hard-coded height or line count).
- **WF chain Wave 1 (WP1+WP2+WP5): state vocab, §G contract, per-screen state scope.** State lists unified on canonical terms (WF 7, FS 6) with a State Crosswalk table in both templates (`Wireframes.md` §2, `Feature_Screen.md` §6.1: `offline`→`Error`, `permission-denied`→`Disabled`, `First Visit`/`Returning` WF-only). `validate_handoff.py` fails `fs-state-vocab` when the FS master index §6 misses a term. `validate_wireframe.py` enforces the 15-item §G required-output block per screen scope (`no-grouping-map`, `no-container-inventory` — also satisfied by a `[Component:` cite, `no-vh-order`, `no-ascii-layout`; literal English labels, never fuzzy) — the audit's grouped-prose §G now fails instead of exiting 0. `missing-states` is per-screen when a file carries ≥2 `**Screen**:` markers (single-screen wording byte-identical); all-system files keep the U2 exemption for states but not for §G. FS touch-target prose now cites the WF ladder instead of a hard 44pt.
- **WF chain Wave 2 (WP4+WP3): per-domain template, gate registry truth, roadmap state contract.** New `doc-templates/wireframes/_domain-template.md` (§A→§G with sample prose; §G carries the 15 canonical labels character-identical to the shipped skill — verified mechanically; `_` prefix keeps it out of the gate's `[0-9]*-*.md` glob, and it ships with no manifest change). The workflow gate table now names the FR gate (stage 6), records "checklist only — no machine gate" for stage 7, and the roadmap gate (stage 8), with a note that `validate_traceability.py` belongs to the execution chain. `validate_roadmap.py` is fail-closed like the other gates (`no-state` / `gate-not-recorded` for the stage-8 pass, same list and exit code, linkage report unchanged).
- **Removed dead references to the pruned shared guides.** Commit `fe0dd0f` deliberately removed 7 legacy guides from `templates/content/shared/` (including 354-line `COMPONENT_FORMAT.md`); the skills and CLI still pointed at them. All `shared/COMPONENT_FORMAT.md` references are gone (ios-components workflow now starts at component search with contiguous Steps 1–3; DSS source-of-truth lists only `shared/Styles/` runtime files), and `cli.py` no longer advertises shipped Guides. `shared/Styles/` and `shared/Components/` references are untouched — those are runtime artifacts the target project creates, not shipped files. No product behaviour changes.
- **Stage-3 Design Direction upgrade (Task A): WCAG SC 1.4.11 + new machine gate + quantified direction rules.** `validate_handoff.py` now fails a UI-component row claiming under 3:1 (`nontext-contrast` — text rows keep the old honesty-only behavior). New `scripts/validate_design_direction.py` (Stage 3 → blocks Stage 4): refuses empty inventories, requires ≥3 directions (counted across §1 and §3 archive rows, prune-tolerant), a non-empty Identity Statement, §5 EI cites resolving to the §2 annex, and screen-agnostic EI theses (checked against the PRD §8 inventory); fail-closed `no-state` like the other gates. Directions now carry ≥1 quantified anti-goal ("modern, minimal, smooth" does not count); the §5 state matrix maps Rest/Hover/Active/Focus-Visible/Disabled/Loading × Light/Dark before approve; every component registry entry declares `fixed`/`fluid` (never a hard-coded height or line count).
- **Removed dead references to deleted token presets.** The 10 `shared/DESIGN_TOKEN_*.json` presets are gone by Human decision and stay gone: the design-direction skill no longer lists them as input, the "do not load" guards in feature-screens/wireframes/design-direction no longer name files that cannot exist, and the wireframes templates + roadmap phase summary point at the surviving token home (`Design_Direction.md` §5 VD Annex) instead. The installer drops its `shared/COMPONENT_FORMAT.md` marker (a file that never ships, so the marker could never match — the remaining `project-docs-contract` marker keeps the reinstall guardrail working). No product behaviour changes: stage-3 Adopt/Blend/Derive selection and the VD Annex are untouched.
- **The gate fails a section copied verbatim across screens.** A real run shipped
  §4 fields, §5 actions, §7 error mapping and §9 acceptance **identical in all 16
  screens** — a splash screen declaring an `entry_id` that "must exist for
  edit/delete", and `purchase_failed` on every screen including Splash and
  Settings. Identical-across-≥3-screens is boilerplate by construction and
  measurable, so it is now measured. §3 also fired (two groups of 3–4 screens).
- **The gate requires §8 to be a matrix**: one row per element, each row's
  Visibility cell holding exactly one class token. A run packed all five classes
  into the Element cell of a single row and left the Visibility cell `—` — and
  the old check passed it, because it counted `| IMMEDIATE |` cells, found none,
  and read "at most one" as satisfied by zero.
- **The gate fails a screen missing any of §1–§10.** A section the gate cannot
  find is a section it cannot check — which is how a four-screen stub with no
  headings at all slipped past as `acceptance-x0` and nothing else.

### Changed

- **Stage 4 teaches per-screen specificity.** `ios-project-docs` Step 4 and
  `doc-templates/Feature_Screen.md` now name the sections that must differ from
  screen to screen (§2 entry/exit, §4 fields, §5 actions, §7 error mapping, §9
  acceptance), each with the failure it prevents: entry points describe the paths
  **into** a screen, not its contents; fields are **this** screen's inputs; only
  failures this screen can raise; each acceptance criterion must name something
  that exists only here. Two checklist items and a `§8` shape rule back them.

### Fixed

- **Seven malformed `_actions-catalog.md` citations in doc templates.** The
  `` `use-cases/_actions-catalog.md (project copy, seeded by FR P2 §X.Y` `` form
  had an unbalanced paren and a misplaced code span (the same corruption already
  fixed in the skills). Seven occurrences across `UX_Flows.md`,
  `Functional_Requirements.md`, `_fr-skeleton.md`, `_ux-flows-skeleton.md`, and
  `_common-components.md` now read
  `` `use-cases/_actions-catalog.md §X.Y` (project copy, seeded by FR P2) ``.
- **`PRD.md` H1 uses `[Project Name]`.** It was the lone `[App Name]`,
  inconsistent with every other master template.
- **Re-installing no longer deletes the user's specs.** `install()` did a bare
  `shutil.rmtree(config_dir)`, and `specs/` lives inside that directory — so the
  documented way to update the toolkit destroyed the project docs being worked
  on. A 9-screen Stage 1–4 run was lost this way. `specs/` is now carried across
  the wipe, including with `--no-backup`; the pre-existing timestamped
  `backup()` still runs first.

### Fixed — Stage 3 → Stage 4 handoff (the gate was missing, not the diligence)

A real run (63 screens) shipped with **no** reference to the approved visual
direction in any screen file, silently overrode `PRD §7.2`'s navigation model,
and inflated `IMMEDIATE` until it meant nothing. Three of the root causes were
toolkit defects, not agent lapses.

- **`EI-XXX` is now a real allocated ID.** `project-docs-contract` declared it
  "vocabulary for perceptual rationale… no gate allocates EI IDs", while its own
  cross-reference table demands `EI- entries | VD- direction` and the Visual
  Direction Contract verifies "every Core EI". With no producer, the
  `UC- → EI- → WF- → VD-` bridge could not exist: the run's 12 EI IDs appeared
  only at Stage 6 and Stage 4 cited none. `EI-XXX` is now allocated at Stage 3 in
  `Design_Direction.md` §2 EI Annex, cited by Stage 4 and Stage 6, minted nowhere
  else. `ios-project-docs` agrees (`EI-XXX: only project-docs-design-direction`).
- **Feature Screen owns its visibility matrix.** The template told Stage 4 to
  inherit it from `wireframes/0N-[slug].md §D` — a Stage-6 artifact — while the
  same template's two-phase rule forbids forward reads. With no source of truth,
  `IMMEDIATE` was over-assigned (59 of 63 screens). Stage 4 now owns the matrix,
  Stage 5 back-fills the `WF-XXX` binding, and **at most one `IMMEDIATE` element
  is allowed per screen**.
- **Navigation has an arbiter.** `PRD.md` offered `[NavigationStack/TabView]`
  while Stage 3's anti-default-pattern checklist rejects a tab-bar start, and
  `§Authority by Concern` assigned `navigation` to Wireframes with no precedence
  rule. `PRD §7.2` must now fix one concrete model, `PRD §7 model > creative
  hypothesis` is an explicit precedence line, and a Stage-3 disagreement goes
  through a `PDR-` — never a silent override. Feature Screen carries a matching
  gate item.
- **Stage-4 checklist gained the handoff gates it never had**: cite ≥1 `EI-XXX`;
  reference Stage-3 decisions instead of restating them; never re-attribute the
  baseline ergonomics numbers (owned by `ios-project-docs` QC) to Stage 3.
- `Design_Direction.md`: EI Annex; one status cell for a VD (§7 verifies, never
  restates); a `Concept-D` slot for a synthesized direction; the 12-section
  contract pinned to one container; a measured-ratio column so two ratios can no
  longer share an unlabelled cell; no `linked per-WF specs` forward read.
- `project-docs-design-direction`: cite external references by skill name +
  section, never by relative path (the only outside reference it names lives in
  another skill and did not resolve).

### Added

- **The gate now holds a direction to its own numbers.** `Design_Direction.md` §5
  states each contrast ratio beside its hex and its surface, so the ratio can be
  recomputed — and it is. A real run shipped **six of them, all invented**
  (`ink-primary on #FFFFFF` claimed `15.9:1`, truth `17.20`; `danger dark on
  #121212` claimed `6.1:1`, truth `10.97`). Only rows carrying both a ratio and a
  foreground hex are checked: a ratio with no surface beside it cannot be
  recomputed, and guessing which surface was meant would invent the defect rather
  than find it.
- **The gate checks that every UC in Product Truth reaches a screen.** A run
  dropped `UC-013` while its hand-written index claimed "UC-001..UC-024 all map
  to ≥1 FS".
- **The gate requires a Counter Hypothesis in every FS §8** — contract rule 16
  demanded one per screen and the template had no place to put it, so 16/16
  screens shipped without one.

### Fixed

- **The motion token check no longer fires on latency budgets.** It flagged any
  `NNNms`, so `success state shows in <500ms for local ops` — a performance
  number in an acceptance criterion — failed all 16 screens of a clean run. Now
  `stiffness`/`damping` are flagged wherever they appear, and `ms` only beside
  motion vocabulary.
- **The `[..]` placeholder family is banned, and paraphrasing it counts as
  leaving it.** Templates are written in `[..]` (70 uses) but the checklist only
  banned `TBD`/`TODO`, so a run replaced `[..]` with prose that would fit any
  screen and ticked "no placeholders" — §8 and §7 came out as boilerplate in
  16/16 screens. Contract rule 3 and the Feature Screen / Design Direction
  checklists now name the family, and the test is whether the line would change
  if the screen were a different one.
- **`Feature_Screen.md` §8 records the Counter Hypothesis** — the alternative
  attention anchor, why it loses, and the anchor that wins — with a checklist
  item and a gate check behind it.
- **The gate is wired into the workflow's per-step validation table.** It lived
  only in the wireframes skill, which the Stage-4 driver does not read to decide
  what validates Stage 4 — so it might simply never have run.
- **Contract rule 22 pins the stage 1–4 file names.** A run wrote
  `Feature_Screens.md` while Stage 5 looks for `Feature_Screen.md` in 10+ places;
  a renamed master is a silent break, not a style choice.

### Changed

- **The visual direction contract lives in `Design_Direction.md` §5 — there is no
  second file.** `ui-design/_visual-direction-contract.md` and its directory are
  gone. The separate contract was never produced by the last two runs, so every
  reference to it was already dead, and §5 is where the tokens, VD table and EI
  annex already lived.
- **§5 now carries all 12 sections.** It previously held six of them
  (typography, colour, spacing, motion, accessibility, adaptive behaviour) and
  had no home at all for **shape, surface, imagery, iconography, component
  states** and **First Glance Preservation**. The last two were worse than
  missing: the design-direction skill's own checklist and the workflow's Stage-3
  validation row both *required* First Glance Preservation, and the Feature
  Screen checklist already told Stage 4 to cite `COMP /` component names — with
  nothing producing either. §5 gains a component registry (`COMP / Name`) + state
  matrix and a per-`EI-XXX` First Glance Preservation table, and the DD checklist
  now fails when any of the 12 sections is absent.
- **Cleaned the references this exposed.** `project-docs-contract` no longer
  claims a "UI Design (master + per-domain)" doc-set (there is no `UI_Design.md`
  template, and the DD template itself said so) nor a "UI mockup" (there is no
  render pipeline); the contract's Authority row now names the Design Direction
  artifact. `project-docs-roadmap`, `mobile-ui-master` and the design-direction
  skill's file set point at `Design_Direction.md` §5. Two `(per addendum §N)`
  citations are gone — no addendum file has ever existed.

### Added

- **`ShippedReferenceIntegrityTests`** — every path a shipped skill or template
  names must exist. A dead reference is invisible until a run reaches it, which
  is how the contract file and `addendum §7` both survived; the test fails on
  either.
- **The artifact set is English-only** (contract §Non-Negotiable Rules 21). Two
  carve-outs: the product's own name and proper nouns, and quoted user-facing
  copy — a button label or error message stays in the product's UI language and
  is marked as UI copy. English is the language of the *specification*, not of
  the *product*. Enforced by a `**[REQUIRED]** Written in English` item in the
  PRD and Feature Screen checklists, so the failure cascades like any other.
- **`doc-templates/` is now Vietnamese-free**, which was the actual cause of
  Vietnamese output. A shared boilerplate line — *"Hỏi user khi thiếu info…"* —
  sat **inside the document body** of 17 templates, so every produced doc
  inherited it and agents mirrored its language. Also translated: the navigation
  instruction in `PRD.md` §7.2, the *"chất riêng"* line in `Design_Direction.md`,
  and a status line in `_layout-leakage-audit.md`. `tests/test_handoff_contract.py`
  now fails if any shipped skeleton contains Vietnamese diacritics.
- **`scripts/validate_handoff.py`** — the Stage 3 → Stage 4 machine gate: missing
  EI trace, EI that does not resolve to a VD, token leakage, more than one
  `IMMEDIATE`, forward reads, a navigation override without a `PDR-`, and
  acceptance items outside 3–6. `project-docs-wireframes` runs it after Stage 4
  and appends the result to `state.validator_runs`; non-zero blocks Stage 5.
  Deliberately does **not** check geometric constants — those are owned by the
  command skill and legitimately derived (`390 − 2×20 = 350`), and a gate that
  fires on them would be ignored.
- `tests/test_handoff_contract.py` — 22 tests: the gate passes a clean spec and
  fires on each defect class, and the template rules it depends on stay shipped.
- The gate reads what a run **actually** writes, not what the template hopes it
  writes: `# Feature Screen — FS-001` as well as `# FS-001`, `## 8.` as well as
  `## §8.`, and `| IMMEDIATE |` as well as `| `IMMEDIATE` |`. It previously
  matched only the template's own spelling, found zero screens in real output,
  and printed **"0 failure(s)"** — a pass that meant nothing. It now also fails
  loudly when `feature-screens/` yields no screen heading: an empty set is not
  evidence.

## [3.0.0] - 2026-09-29

### Added — 8-Stage Project Docs Pipeline (baseline)

- **Stage 1 PRD** (`project-docs-prd`): `PRD.md` incl. Product Truth §5 + project state init (`.project-docs-state.json`, v5 schema)
- **Stage 2 overview** (`project-docs-prd`): `Overview.md` (standalone; skipped iff size=small + user confirm)
- **Stage 3 design-direction** (`project-docs-design-direction`): `Design_Direction.md` §§1–7 (concept collection + Identity Statement + rejected archive + UI direction + VD annex + Checklist)
- **Stage 4 screenFeature** (`project-docs-wireframes`): `Feature_Screen.md` per screen (`FS-XXX`)
- **Stage 5 function** (`project-docs-fr`): `Functional_Requirements.md` + `functional-requirements/` (`FR-XXX`; Layout Leakage Test + live batch-audit tool)
- **Stage 6 wireframe** (`project-docs-wireframes`): `Wireframes.md` + `wireframes/` (Low-Fi concepts + Functional Prototype Sprint + UX Direction Gate + `WF-XXX` allocation)
- **Stage 7 UX FLOW** (`project-docs-flows`): `UX_Flows.md` + `ux-flows/` (`TF-XXX`/`SF-XXX` allocated here only)
- **Stage 8 RoadMap** (`project-docs-roadmap`): `Project_Implementation_Roadmap.md` + `roadmap/` (UI-direction approval is a hard prerequisite)
- **State schema v5** (`project-docs-state-v5`): `design_direction.{concept_direction, status, confirmed_at}` + `featurescreen.{status, confirmed_at}` + `checklists.*` (8 docs) + `validator_runs`
- **Checklist validation**: every template carries a `## Checklist` section; unchecked REQUIRED holds progression
