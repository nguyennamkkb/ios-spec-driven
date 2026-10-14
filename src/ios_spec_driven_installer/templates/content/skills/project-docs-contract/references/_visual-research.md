# Visual Research — `references/visual-research/` + `pinterest-scout` hooks

> **Contract-owned shared reference (read by `project-docs-design-direction`
> Phase A/P1, `project-docs-feature-screens` P0/P1/P4, and
> `project-docs-wireframes` P1/§B).** Single source of truth for learning
> from found images: what each stage may consume, what is fenced, and what
> the gates check. The `pinterest-scout` skill itself runs unchanged —
> this contract only binds its output into the pipeline. No stage mints
> rules outside this file; a run that invents its own visual-research shape
> fails the gates below, not the prose.

A body cites visual research iff it contains a `visual-research/` path
cite in the canonical form:

`` `visual-research/bN-<slug>/<file>_keep.jpg` `` (or `_maybe`)

resolved under `specs/[project]/references/`. Anything else — a bare pin
URL, a `research-screen/` path outside `specs/`, a screenshot filename
with no batch — is not a cite, and does not count for or against the
gates. There is no zero-cite exemption: the batch itself is required
(fence 6); per-screen cites stay optional but always resolved.

## 2. The six fences (violations fail, never warn)

1. **HOME.** Pipeline visual research lives under
   `specs/[project]/references/visual-research/bN-<slug>/` — never the
   repo-root `research/`, never a bare `research-screen/` outside the
   project. The pipeline writes only under `specs/[project]/`; gates can
   only check what they can read.
2. **Pixels → Stage 3 only.** Found-image pixels feed concept collection
   (Phase A) and the §6C style-reference mechanism (P1) — nowhere else.
   Stages 4–5 consume the ANALYSIS structural columns only, never pixels.
   A wireframe stage that opens reference pixels has broken the same
   neutrality as loading `Design_Direction.md` §§4–5: STOP.
3. **Never a behavior source.** Visual research never creates, deletes,
   or reprioritizes `F-XXX`/`FR-XXX`/`UC-XXX`. It informs grouping,
   tiers, carriers, counter-hypotheses, and divergence — the *how-it-reads*,
   never the *what-it-does*. New behavior travels the Design-Discovered
   Protocol or it does not travel.
4. **Reference ≠ Asset.** Scouted downloads are study-only. Product
   imagery ships exclusively through `AST-XXX` original briefs; a registry
   row whose style source is a scout file fails `asset-no-style-source`
   without any new check.
5. **Inspiration ≠ Evidence.** Pins are not market evidence and never
   enter the PRD Evidence Table. Every pin cite carries its `pin_url` +
   collected date in the manifest (research hygiene, not proof).
6. **Required at every run, no opt-out.** The Stage-3 hook always fires —
   every spec reaching Stage 3 ships ≥1 batch with `SELECTION.md` + ≥1 keep
   file, or all three stage gates fail `visual-research-missing`. The trigger
   (user request or stage need) is still recorded as one line in the manifest
   (`trigger: ...`). No daemon → hard fail, fail-closed like every gate: fix
   the daemon, record nothing, do not proceed. There is no `DEFERRED` path
   and no zero-batch project past Stage 3.

## 3. Manifest shape (gate-checked parts marked *)

Batch folder `references/visual-research/bN-<slug>/` holds:

- `SELECTION.md` (*) — one row per keep/maybe: file + `pin_url` +
  collected date + `informs:` (stage/screen/concept it serves) + one-line
  verdict reason. Missing file with cites present fails
  `visual-ref-no-manifest`.
- `ANALYSIS.md` — one section per keep: visible functions + their
  on-screen tiers, composition/disclosure/navigation axes, steal-vs-avoid,
  and (for wireframe concepts) the `differs-by` axis it enables. Skill
  prose requires it; gates do not parse it.
- `images/*_keep.jpg` (+ `_maybe`) (*) — every cited file exists on disk
  or the cite fails `visual-ref-dangling`.

## 4. Skill map (hook order, no skips)

| Step | Hook | Reads | Writes |
|---|---|---|---|
| 3 Phase A | After P0 knowledge (PRD §5 + mobile libs) and before drafting, required batch per anticipated direction cluster (metaphor/mood → drafted directions + Identity + anti-default alternatives) | PRD §5 + mobile libs + this file | batch dir + SELECTION + ANALYSIS; `informs:` lines; direction record cites |
| 3 P1 | Keeps feed the §6C style-reference mechanism | manifest keeps | per-screen principles fenced to §§4–5; source type `Pinterest keep <file>, <pin_url>, collected <date>` |
| 4 P0 | ANALYSIS function-distribution informs Necessity/merge-split thinking | ANALYSIS structural columns | thinking record only — map rows still derive from PRD §5 |
| 4 P1/P4 | §3 grouping, §8 tier rationale, Counter Hypothesis, hero carrier cite ANALYSIS rows | ANALYSIS rows | canonical cites in screen files |
| 5 P1/§B | The single composition records `informed-by:` (keep file + ANALYSIS row); no `differs-by:` (nothing to differ from) | ANALYSIS axes | grounding proof in §B; composition stays pixel-blind |

## 5. Per-stage cite placement (the only legal spots)

- DD direction record (§1/§3 bodies): `` informed-by: `visual-research/…` ``.
- FS §3/§8 prose: `` see `visual-research/…` (ANALYSIS row …) ``.
- WF §B composition: `` informed-by: `visual-research/…` (ANALYSIS row …) ``.
- Anywhere else (Evidence Table, FR derivation, registry style source,
  state file) — not a cite, and the stage's own bans already cover it.

## 6. Checklist (gates enforce; prose ticks do not)

- [ ] **[REQUIRED]** Every spec reaching a stage gate ships ≥1 batch with `SELECTION.md` + ≥1 keep file (`visual-research-missing`, all three stage gates — no opt-out, no `DEFERRED`).
- [ ] **[REQUIRED]** Every cited batch ships `SELECTION.md` (`visual-ref-no-manifest`, all three stage gates).
- [ ] **[REQUIRED]** Every cited keep/maybe file exists under `references/` (`visual-ref-dangling`, all three stage gates).
- [ ] **[REQUIRED]** No stage mints behavior from images (fence 3 — enforced by existing derive/ban checks, restated here so the exemption is explicit: there is none).
- [ ] **[REQUIRED]** No registry row cites a scout file as style source (fence 4 — enforced by existing `asset-no-style-source`).
