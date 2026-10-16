# Wireframes — <domain-slug>

> **Per-domain wireframe file.** Copy to `wireframes/NN-<domain-slug>.md` (NN follows the PRD feature-group order), fill every `[..]` slot, delete this notice. Catalog: `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_common-components.md` (read once, cite per component — never redefine inline). App-wide patterns: `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/_app-wide-patterns.md`.
> Post-Gate prune: after §C records Approve, shrink §B–§E to one-line archive rows (composition rationale + date); §G is the only build source. Never prune before Approve, never delete a section heading.

- **Design System**: [token-name from `Design_Direction.md` §5 VD Annex]

---

## §A. Domain + Sources

- Domain scope: [what this domain covers, in one sentence] · Tier: [core | support | commodity] (absent reads as `core`; depth by tier — `project-docs-wireframes` §5.2)
- Source UC: `UC-XXX` (PRD §5) · Source FS: `FS-XXX` · First Glance: [the 3-second read] · Scan Trace: [eye path in words]
- Screen Value Contract: [the value every screen in this domain delivers]
- Entry: [how users arrive] / Exit: [where they go next]

## §B. Composition

- The ONE composition per screen: the structural choices (composition · interaction · hierarchy · disclosure · content relationship · information carrier · value pacing · navigation · mental model), each grounded in the Stage-3 direction / PRD / platform number, plus `informed-by:` and the `b1-… / b3-…` batch path (ANALYSIS group Gx). No alternatives, no visual styling.
- [Screen 1]: [the composition in one line]

## §C. Composition Check & UX Direction Gate

- Fidelity check of the single composition: direction First Glance holds · neutrality · EI/UC fidelity · research numbers applied. No WF allocation here.
- **Decision**: [Approve / Revise] — [the research law behind each decision: Fitts / Hick / Cowan / Doherty / Gestalt / WCAG / Apple HIG / Material — never "judgment" alone]

## §D. Interaction Walkthrough

- Task path (taps/gestures + recovery, single-pointer equivalents): [..] · Function Visibility Matrix: [..] · state sequence with touch targets: [..]
- Function placement / disclosure / risks: [..]

## §E. Verification Notes

- Remove 30%: [what was cut, what regressed] · Power User: [what survives compression]

## §F. UX Direction Gate

- Decision recorded once in §C (pointer only — no second decision, no override block).

## §G. Approved Wireframes

**Screen**: `WF-XXX`

1. `Screen value sentence:` [..]
2. `Primary meaning and action:` [..]
3. `Minimum evidence visible now:` [..]
4. `Supporting and deferred information:` [..]
5. `Dominant information carrier:` [..]
6. `Grouping map and relationship type:` [single group, sequential relationship]
7. `Container inventory with justification:` [one card — it bounds the form]
8. `Open-space role:` [..]
9. `Overload / long-content strategy:` [..]
10. `Empty-state value and next action:` [..]
11. `Visual Hierarchy #1 → #4 (eye-priority order):` [title, form, action, help]
12. `Content Zones Map (A/B/C/D):` [A title, B form, C help, D legal]
13. `ASCII layout with component references:` [e.g. `[Component:btnPrimary §X.Y]` under the form]
14. `Component list citing _common-components.md §X.Y:` [inputs and buttons]
15. `Layout variants (≥1 for Medium/Dense):` [stacked narrow variant]
> Tier relief: Commodity/system screens (e.g. launch gate) may merge overload / empty-state / Disabled entries into one line each; Light screens ship one layout (variants required only for Medium/Dense). The 4 machine-checked labels (grouping map, container inventory, VH order, ASCII layout) are never merged.
- 7 States (First Visit / Returning / Error / Loading / Empty / Success / Disabled): [one line per state]
- Archetype: [Discovery / Action / Consumption / Management / Social] · Density: [Dense 6+ / Medium 3-5 / Light 1-2]
- Touch-target row: every tappable sized against the ladder (quick-ref: 44–48 dp/pt, minimum 24px, ideal ~9–10mm); positional thresholds marked lower-confidence where used
- Entry / Exit points (from UC §A.5) · Source UC `UC-XXX` + Source EI `EI-XXX` (FR cite is a Stage-6 back-fill, never written here)
- Image slot citing `_asset-registry.md` (mandatory hero for onboarding screens): [e.g. `AST-00N (§G hero)` — one cite per hero, see `skills/project-docs-feature-screens/references/_onboarding.md` §4]
