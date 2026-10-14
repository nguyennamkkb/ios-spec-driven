# WF-016 — Theme Picker

**Screen**: `WF-016`

**Design System**: VD-001 (derive) · Archetype: Discovery · Density: Light

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-016 | FS-021 | UC-016 | EI-008 | F-042 | Discovery |

- **First Glance restate (Concept-A Thumb Instrument):** The instrument wins Today by showing its effect, not its name. WF-016 transfers that literally: each theme's live mini-preview of the actual app chrome dominates per EI-008 (every control exposes its options with the consequence visible) — a theme name without its effect asks for blind commitment, so the effect is co-visible before any tap.
- **Scan Trace mapping (direction attention law → this screen):** instrument + CTA > quiet strip > tab bar > gear maps to: live previews (#1) > Apply on the previewed option (#2) > applied marker + revert (#3) > locked Premium rows (#4). Pushed from Settings; the 3-tab root (PRD §7.2) is untouched and re-renders app-wide on apply.
- **Screen Value Contract restate:** Preview each theme live, apply with one tap and instant reversible effect, revert to System any time — exploration is play, never commitment (PRD §8 position 21; Settings & Data group).

## §B. Divergent Composition Concepts

Supporting screen (FS-021 counter-hypothesis rejects blind name-list picking; appearance needs its effect co-visible) → 2 structurally distinct concepts.

**Concept 1 — Preview gallery.**
Structural axes: composition = vertical option cards, each carrying its own live mini-preview strip of app chrome; interaction = tap option to wash this screen's chrome live, tap Apply on the previewed card; hierarchy = every option equal weight with the applied one marked; disclosure = all-at-once (all previews visible); navigation = pushed screen, Back keeps the applied theme; mental-model = gallery of live effects.

**Concept 2 — Compact list + shared stage.**
Structural axes: composition = compact option rows top, one shared preview stage below; interaction = tap a row to wash the shared stage, Apply bar under the stage; hierarchy = list decides, stage confirms; disclosure = attached (effect appears on selection in the stage); navigation = pushed screen with the same Back-keeps-theme rule; mental-model = choose-then-confirm on a stage.

## §C. Low-Fi Structural Evidence

- **Concept 1 substance:** distinct in composition (per-option live strips) and disclosure (all-at-once); neutrally described — previews show chrome, markers are text-accompanied, locked rows carry text labels; faithful to EI-008 (consequence visible before committing) and UC-016 (reversible theme control). No imagery hero on this screen.
- **Concept 2 substance:** distinct in composition (list + stage split) and interaction (selection washes a shared stage); neutral — the same options and the same instant-apply contract, restaged, no behavior added; faithful to FS-021 §5 (preview local, apply instant, revert to System, locked rows route to paywall info). No imagery hero on this screen.
- **Shared fidelity:** both keep choices applying on tap with no save step, the applied marker text-accompanied (never icon-only), corrupt-bundle revert with inline note, and bundled offline-identical content.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-021 §8):**

| Element | Visibility | Rationale carried into prototype |
|---------|-----------|---------------------------------|
| Live previews | IMMEDIATE | seeing the consequence is the decision |
| Apply | CONTEXTUAL | commit appears on the previewed option, attached to its effect |
| Applied marker + revert | SECONDARY | current-state evidence persists quietly |
| Locked rows | SECONDARY | Premium themes exist as discoverable facts, never the main event |

**Prototyped candidates:** Concept 1 and Concept 2 (both prototyped; Light density keeps the cost low).

**State sequence:** P0 resting content (options + previews + applied marker, rendered synchronously from the cached registry — no skeleton: sub-second render shows nothing per iPhone short-load rule) → P1 instant apply wash (app-wide switch, marker moves, no loading state) → P2 apply-failed automatic revert to prior theme + inline note.

**Task path (Concept 1, tappable path):**

1. Arrive from WF-011 Settings theme row — every theme shows its live mini-preview with the applied marker on the current one.
2. Tap an option row ≥44pt (tap; single-pointer native, previews non-interactive) → live wash over this screen's chrome (reversible play).
3. Tap Apply on the previewed option with verb + outcome label (tap) → app-wide theme switches instantly, marker moves, no save step.
4. Tap revert ≥44pt (tap; visible while current differs from System) → System default restored.
5. Tap a locked Premium row ≥44pt (tap) → paywall info route (WF-013 Paywall) — discovery, never a wall.
6. Tap Back (tap; single-pointer native) → WF-011 Settings with the applied theme intact.

**Gesture / single-pointer equivalence:** no swipe, pinch, long-press, or drag exists — option select, Apply, revert, and Back are all taps, so pointer equivalence is native.

**Risks:** preview wash confusing "previewed" with "applied" (mitigation: marker moves only on Apply; preview wash labeled as preview); corrupt bundle leaving the app theme-less (mitigation: automatic revert to prior working theme + inline note); locked rows reading as errors (mitigation: honest lock rows with text labels routing to info, never dead ends).

## §E. Prototype Comparison + State Matrix

- **Concept 1 critique:** strongest EI-008 fidelity (every effect co-visible, zero blind taps); costs vertical space per option on compact widths.
- **Concept 2 critique:** most compact; risks decoupling choice from effect — the stage must sit adjacent to the list or the eye shuttles.
- **Remove 30% result:** removing the shared stage (Concept 2) collapses it into Concept 1 — the gallery is the load-bearing form; removing locked rows instead keeps the screen completable but hides Premium discovery — locked rows compress to one-line rows before previews are cut.
- **Power User result:** a power user sampling all themes taps each option and Applies once on either prototype with instant revert available; a VoiceOver power user hears option name + applied state + lock state per row — both pass.
- **Comparison + recommendation:** recommend Concept 1 preview gallery. Appearance decisions need their effect co-visible per the FS-021 counter-hypothesis; the gallery pays space to remove every blind tap.

**7-state table:**

| State | WF-016 rendering |
|-------|------------------|
| First Visit | all options with live previews, applied marker on System default, locked rows labeled |
| Returning | marker on the currently applied theme; previews re-rendered in current chrome |
| Error | apply-failed → automatic revert + inline note; never a stranded theme |
| Loading | none persisted (synchronous cached registry; instant apply has no loading state) |
| Empty | not applicable as data-Empty — registry always ships ≥2 themes |
| Success | instant app-wide apply with marker moved; Back keeps the applied theme |
| Disabled | not applicable as permission-Disabled (appearance requests nothing) — locked Premium rows are discovery facts with info routes, never blocks |

**touch target audit (44–48 ladder, traced to the platform ladder):** option rows ≥44pt; Apply ≥44pt with verb + outcome label; revert ≥44pt; locked rows ≥44pt to paywall info; Back ≥44pt. Build target 44pt throughout; absolute floor 24px honored — smaller visuals (applied marker glyph, chevrons) live inside ≥44pt rows, never as standalone targets. 8pt minimum spacing.

**Layout note (Light):** single-column gallery; no variant required beyond the AX stacking hold — previews keep 16pt margins, option text wraps with zero truncation; content clears the top safe area and the home indicator.

## §F. UX Direction Gate

**Decision: Approve Concept 1 preview gallery.** Key choices with research laws: (1) live previews IMMEDIATE — Gestalt similarity of cause and effect, option and outcome grouped so the eye never shuttles; (2) Apply attached to the previewed option with verb + outcome label — Hick's law, one commit bound to the understood effect, never a global Apply for an unseen choice; (3) ≤3 meaning groups (options / marker-revert / locked) — Cowan's chunk limit for a discovery screen; (4) ≥44pt targets, 4.5:1 body / 3:1 large+UI contrast — Apple HIG + WCAG AA via `_app-wide-patterns.md §1.8` and `§1.3`; (5) instant reversible apply — Doherty threshold, the effect answers immediately so exploration stays play. No choice rests on bare judgment.
Archive: §B — two concepts compared, gallery approved. §C — substance checks passed, no imagery hero. §D — both candidates prototyped, tap-only path with revert intact. §E — gallery recommended after Remove-30% and Power-User passes.

## §G. Approved Wireframe

**Screen value sentence:** The user sees what each theme does to the real app chrome, taps once to apply it everywhere, and reverts freely.
**Primary meaning and action:** The meaning is reversible visual play; the actions are Preview (tap option, local wash) and Apply theme (verb + outcome labeled) on the previewed option, plus Revert to System.
**Minimum evidence visible now:** System / Light / Dark / seasonal mood theme options each with a live mini-preview, applied marker (text-accompanied), locked Premium rows with text labels.
**Supporting and deferred information:** Corrupt-bundle note (failure only); full Premium offer lives on WF-013 Paywall, reached via locked-row info routes.
**Dominant information carrier:** Live mini-preview strips of actual app chrome using ${surface.card} and ${text.primary} treatments on ${surface.page}, with ${type.body} option names.
**Grouping map and relationship type:** Three meaning groups (≤4 cap held): options-with-previews cluster + applied-marker/revert cluster + locked-rows cluster; relationship is sample-then-commit — wash freely, Apply once.
**Container inventory with justification:** Pushed discovery screen over the 3-tab root: [Component: Nav Bar §1] standard with Back; [Component: Standard Card §4.1] per-option preview cards; [Component: List Row §7.1] option rows + locked rows; [Component: Badge §8.6] applied marker with accompanying text label; [Component: Inline Error §8.3] apply-failed note.
**Open-space role:** Open space isolates each preview strip so washes read as separate effects rather than one blended surface.
**Overload / long-content strategy:** Vertical gallery scrolls within 16pt margins; locked rows compress to one-line rows before any preview is cut (Remove-30% rule); previews are non-interactive so scroll never fights selection.
**Empty-state value and next action:** No data-Empty exists (registry ships ≥2 themes); the nearest edge is apply-failed → automatic revert with inline note, next action is re-tap any option.
**Visual Hierarchy #1 → #4 (eye-priority order):** #1 live previews → #2 Apply on previewed option → #3 applied marker + revert → #4 locked Premium rows.
**Content Zones Map (A/B/C/D):** Discovery archetype — Zone A preview gallery (options with effects), Zone B commit engagement (Apply), Zone C locked discovery rows, Zone D utility (Back + revert).
**ASCII layout with component references:**
```
+--------------------------------------+
| Nav Bar: Back | Theme                |  [Nav Bar]
| Option card: System                  |
|  [live mini-preview strip]  [Applied]|  [Standard Card + Badge]
| Option card: Light                   |
|  [live mini-preview strip] [Apply]   |  [Standard Card]
| Option card: Dark                    |
|  [live mini-preview strip]           |  [Standard Card]
| Locked row: seasonal theme (Premium) |  [List Row]
| [Revert to System] (when applicable) |
+--------------------------------------+
```
**Component list citing _common-components.md §X.Y:** [Component: Nav Bar §1], [Component: Standard Card §4.1], [Component: List Row §7.1], [Component: Badge §8.6], [Component: Inline Error §8.3].
**Layout variants (≥1 for Medium/Dense):** Single-column holds at all widths; AX variant stacks preview strips full-width with wrapped option text and zero truncation (documented though Light density requires none).
Meaning-group cap note: three groups maximum held (options / marker-revert / locked).
Thumb-zone note: Apply sits on the previewed card within thumb reach while choosing; fallback is Back (applied theme persists, never staged) — no top-only commit.
Link-color note: a single app-wide action color marks only tappable options, Apply, revert, and locked-row routes; preview chrome and marker text never borrow it.
A11y notes: touch target floor 44pt per `_app-wide-patterns.md §1.8` (24px absolute floor honored; marker glyphs inside rows only); body 4.5:1 and large/UI 3:1 per `_app-wide-patterns.md §1.3`; VoiceOver option name + applied/lock state per row per `_app-wide-patterns.md §1.1`; Dynamic Type to 200% with wrapping per `_app-wide-patterns.md §1.2`; wash crossfades under Reduce Motion per `_app-wide-patterns.md §1.4`.
Entry: WF-011 Settings theme row (no params) — matching FS-021 §2. Exit: apply stays with app-wide effect; Back → WF-011 Settings with choice persisted immediately, no save step — matching FS-021 §2.
Source cites: UC-016 (theme control) · EI-008 (every control exposes its options with the consequence visible — each theme previews live) · F-042 (preview + apply + revert + locked info).
touch target row: option rows ≥44pt; Apply ≥44pt; revert ≥44pt; locked rows ≥44pt; Back ≥44pt; 8pt spacing minimum.
