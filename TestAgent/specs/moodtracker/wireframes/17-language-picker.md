# WF-017 — Language Picker

**Screen**: `WF-017`

**Design System**: VD-001 (derive) · Archetype: Discovery · Density: Light

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-017 | FS-022 | UC-016 | EI-008 | F-043 | Discovery |

- **First Glance restate (Concept-A Thumb Instrument):** The instrument wins Today by being readable at a glance. WF-017 transfers that to comprehension: the five locale rows, each rendered in its own script plus the current language's gloss, dominate per EI-008 (every control exposes its options with the consequence visible) — a language you cannot recognize is a choice you cannot make, so recognition precedes everything.
- **Scan Trace mapping (direction attention law → this screen):** instrument + CTA > quiet strip > tab bar > gear maps to: dual-script options (#1) > Apply on the previewed locale (#2) > applied marker (#3) > consequence notice (restart / vocabulary) (#4). Pushed from Settings; the 3-tab root (PRD §7.2) re-renders in the new locale on apply.
- **Screen Value Contract restate:** Choose the language the whole app thinks in, see every option in its own script first, and learn upfront what re-renders instantly versus what needs a restart — bilingual users pick emotional vocabulary, not a phone setting (PRD §8 position 22; Settings & Data group).

## §B. Divergent Composition Concepts

Supporting screen (FS-022 counter-hypothesis rejects system-locale-only; feelings live in a different language than phones for real bilinguals) → 2 structurally distinct concepts.

**Concept 1 — Dual-script ledger.**
Structural axes: composition = five full rows, each own-script name + current-language gloss + applied marker; interaction = tap row to preview chrome in that locale, tap Apply on the previewed row; hierarchy = recognition first, consequence second; disclosure = all-at-once (all five always listed); navigation = pushed screen, Back keeps the applied locale; mental-model = recognition ledger.

**Concept 2 — Compact list + consequence card.**
Structural axes: composition = compact locale rows top, one consequence card below that updates with the previewed locale (instant vs restart, emotion-vocabulary count); interaction = tap row to preview + refresh the consequence card, Apply bar under the card; hierarchy = choice and consequence adjacent; disclosure = attached (consequence card binds to the selection); navigation = pushed screen with the same Back-keeps-locale rule; mental-model = choose with the price of the choice beside it.

## §C. Low-Fi Structural Evidence

- **Concept 1 substance:** distinct in composition (full dual-script rows) and disclosure (all-at-once); neutrally described — names in own script plus gloss, marker text-accompanied, notice below the decision never above it; faithful to EI-008 (consequence visible: you can read what you pick before switching) and UC-016 (five launch locales). No imagery hero on this screen.
- **Concept 2 substance:** distinct in composition (list + live consequence card) and interaction (selection refreshes restart/vocabulary facts); neutral — the same five locales and the same instant-or-stated-restart contract, re-adjacent, no behavior added; faithful to FS-022 §3 notice content (what re-renders instantly vs restart; 16–24 localized secondary emotions per locale). No imagery hero on this screen.
- **Shared fidelity:** both keep one-tap apply with immediate revert shape, automatic revert + inline note on corrupt bundles, AX5 zero-truncation wrapping, and bundled offline-identical content.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-022 §8):**

| Element | Visibility | Rationale carried into prototype |
|---------|-----------|---------------------------------|
| Dual-script options | IMMEDIATE | readability in both scripts is the decision |
| Apply | CONTEXTUAL | commit attaches to the previewed locale once its effect is seen |
| Consequence notice | SECONDARY | restart/vocabulary facts support without preceding |
| Applied marker | SECONDARY | current-state evidence answering "what am I in" |

**Prototyped candidates:** Concept 1 and Concept 2 (both prototyped; Light density keeps the cost low).

**State sequence:** P0 resting content (options + notice, rendered synchronously) → P1 apply moment (brief re-render shimmer only if the re-render exceeds 200ms; capped ~5s → timeout note with retry; stated restart shown upfront when required) → P2 apply-failed automatic revert to prior locale + inline note.

**Task path (Concept 1, tappable path):**

1. Arrive from WF-011 Settings language row — all five locales (English, Spanish, Portuguese (BR), French, German) render in own-script plus gloss with the applied marker.
2. Tap an option row ≥44pt (tap; single-pointer native) → chrome previews in that locale (reversible).
3. Read the consequence notice (non-interactive; restart affordance ≥44pt only when a restart is required) → instant re-render versus stated restart known before committing.
4. Tap Apply on the previewed row with verb + outcome label (tap) → app thinks in the new locale, marker moves, no data touched.
5. Tap Back (tap) → WF-011 Settings with the applied locale persisted immediately.

**Gesture / single-pointer equivalence:** no swipe, pinch, long-press, or drag exists — preview, Apply, and Back are all taps, so pointer equivalence is native.

**Risks:** dual-script truncation at 200% text (mitigation: wrapping rows, 16pt margins, zero-truncation acceptance); restart surprise (mitigation: consequence notice states restart before Apply, never after); corrupt bundle stranding the user mid-locale (mitigation: automatic revert + inline note).

## §E. Prototype Comparison + State Matrix

- **Concept 1 critique:** strongest recognition fidelity (own-script + gloss always co-visible); consequence notice sits below and may be skipped by fast tappers.
- **Concept 2 critique:** strongest consequence adjacency (restart/vocabulary facts update with selection); compact rows risk shrinking the own-script below comfortable reading size.
- **Remove 30% result:** removing the consequence card (Concept 2) collapses it into Concept 1 — the ledger is load-bearing; removing the gloss instead breaks bilingual recognition — gloss stays, notice compresses to two lines minimum.
- **Power User result:** a bilingual power user switching between English and Portuguese previews both and Applies once on either prototype with instant revert; a VoiceOver power user hears own-script name + gloss + applied state per row — both pass.
- **Comparison + recommendation:** recommend Concept 1 dual-script ledger with Concept 2's consequence card grafted as the footer notice (restart/vocabulary updating with preview). Recognition wins the decision; the live notice buys informed consent without shrinking scripts.

**7-state table:**

| State | WF-017 rendering |
|-------|------------------|
| First Visit | five locales own-script + gloss, marker on current, consequence notice below |
| Returning | marker on the applied locale; notice reflects its restart/vocabulary facts |
| Error | apply-failed → automatic revert + inline note |
| Loading | re-render shimmer only past 200ms on apply; capped ~5s → timeout note |
| Empty | not applicable as data-Empty — five locales always ship |
| Success | app re-rendered (or stated-restarted) in the new locale, marker moved, data untouched |
| Disabled | not applicable as permission-Disabled (language requests nothing) — shown as the honest no-block row |

**touch target audit (44–48 ladder, traced to the platform ladder):** option rows ≥44pt; Apply ≥44pt with verb + outcome label; restart affordance (when present) ≥44pt; Back ≥44pt; notice non-interactive. Build target 44pt throughout; absolute floor 24px honored — smaller visuals (marker glyph, chevrons) live inside ≥44pt rows, never as standalone targets. 8pt minimum spacing.

**Layout note (Light):** single-column ledger; no variant required beyond the AX stacking hold — dual-script rows wrap with zero truncation at AX5; content clears the top safe area and the home indicator.

## §F. UX Direction Gate

**Decision: Approve Concept 1 dual-script ledger + live consequence notice.** Key choices with research laws: (1) dual-script IMMEDIATE — recognition before recall, the option must be readable to be choosable; (2) Apply attached to the previewed locale — Hick's law, one commit bound to the seen effect; (3) notice below options, never above — Gestalt figure-ground, decision first, consequence supporting; (4) ≥44pt targets, 4.5:1 body / 3:1 large+UI contrast — Apple HIG + WCAG AA via `_app-wide-patterns.md §1.8` and `§1.3`; (5) AX5 zero-truncation wrapping — the acceptance test that binds the bilingual promise. No choice rests on bare judgment.
Archive: §B — two concepts compared, ledger approved with notice graft. §C — substance checks passed, no imagery hero. §D — both candidates prototyped, tap-only path with revert intact. §E — ledger recommended after Remove-30% and Power-User passes.

## §G. Approved Wireframe

**Screen value sentence:** The user recognizes their language in its own script, previews the app thinking in it, and applies it knowing exactly what restarts.
**Primary meaning and action:** The meaning is comprehension choice; the actions are Preview locale (tap row, reversible re-render) and Apply locale (verb + outcome labeled) on the previewed row.
**Minimum evidence visible now:** Five locale rows (own-script + gloss + applied marker), consequence notice (instant vs restart, emotion-vocabulary note of 16–24 localized secondary emotions per locale), Apply, Back.
**Supporting and deferred information:** Restart affordance (only when a restart is required); corrupt-bundle note (failure only); locale bundles are on-device, never fetched.
**Dominant information carrier:** Dual-script text rows using ${type.headline} for own-script names and ${type.body} for glosses and notice on ${surface.card} over ${surface.page}.
**Grouping map and relationship type:** Three meaning groups (≤4 cap held): locale-options cluster + consequence-notice cluster + commit cluster (Apply/Back); relationship is recognize-then-commit — read in your script, then apply.
**Container inventory with justification:** Pushed discovery screen over the 3-tab root: [Component: Nav Bar §1] standard with Back; [Component: Standard Card §4.1] options section; [Component: List Row §7.1] five locale rows + notice rows; [Component: Badge §8.6] applied marker with accompanying text; [Component: Inline Error §8.3] apply-failed note.
**Open-space role:** Open space separates the five options (choice) from the notice (consequence) so restart facts never precede the decision they support.
**Overload / long-content strategy:** Five fixed rows scroll within 16pt margins; notice compresses to two lines before any gloss is cut (Remove-30% rule); rows wrap, never truncate.
**Empty-state value and next action:** No data-Empty exists (five locales always ship); the nearest edge is apply-failed → automatic revert with inline note, next action is re-tap any locale.
**Visual Hierarchy #1 → #4 (eye-priority order):** #1 dual-script options → #2 Apply on previewed locale → #3 applied marker → #4 consequence notice.
**Content Zones Map (A/B/C/D):** Discovery archetype — Zone A locale ledger (recognition), Zone B commit engagement (Apply), Zone C consequence discovery (notice), Zone D utility (Back).
**ASCII layout with component references:**
```
+--------------------------------------+
| Nav Bar: Back | Language             |  [Nav Bar]
| English — English              [Mark]|  [List Row + Badge]
| Espanol row + gloss                  |  [List Row]
| Portugues (BR) row + gloss           |  [List Row]
| Francais row + gloss                 |  [List Row]
| Deutsch row + gloss                  |  [List Row]
+--------------------------------------+
| Consequence notice (restart/vocab)   |  Zone C
| [Apply locale (on previewed row)]    |
+--------------------------------------+
```
**Component list citing _common-components.md §X.Y:** [Component: Nav Bar §1], [Component: Standard Card §4.1], [Component: List Row §7.1], [Component: Badge §8.6], [Component: Inline Error §8.3].
**Layout variants (≥1 for Medium/Dense):** Single-column holds at all widths; AX5 variant wraps dual-script rows with zero truncation and keeps Apply reachable (documented though Light density requires none).
Meaning-group cap note: three groups maximum held (options / notice / commit).
Thumb-zone note: Apply sits with the previewed row within reach while choosing; fallback is Back (applied locale persists immediately) — no top-only commit.
Link-color note: a single app-wide action color marks only tappable rows and Apply; own-script names, glosses, and notice text never borrow it.
A11y notes: touch target floor 44pt per `_app-wide-patterns.md §1.8` (24px absolute floor honored; marker glyphs inside rows only); body 4.5:1 and large/UI 3:1 per `_app-wide-patterns.md §1.3`; VoiceOver name + gloss + applied state per row per `_app-wide-patterns.md §1.1`; Dynamic Type to 200% with AX5 zero-truncation per `_app-wide-patterns.md §1.2`; re-render crossfades under Reduce Motion per `_app-wide-patterns.md §1.4`.
Entry: WF-011 Settings language row (no params) — matching FS-022 §2. Exit: apply stays with app re-rendered (restart-free where possible, stated restart when required); Back → WF-011 Settings with locale persisted immediately — matching FS-022 §2.
Source cites: UC-016 (locale selection across five launch locales) · EI-008 (every control exposes its options with the consequence visible — each language previews in its own script) · F-043 (preview + apply locale).
touch target row: option rows ≥44pt; Apply ≥44pt; restart affordance ≥44pt when present; Back ≥44pt; 8pt spacing minimum.
