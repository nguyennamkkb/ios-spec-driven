# WF-015 — Reminder Config

**Screen**: `WF-015`

**Design System**: VD-001 (derive) · Archetype: Management · Density: Medium

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-015 | FS-020 | UC-010 | EI-008 | F-021 | Management |

- **First Glance restate (Concept-A Thumb Instrument):** The instrument wins Today by being one action. WF-015 is a control room, so the direction transfers as consequence-visibility: the reminder times with their next-fire text dominate the first viewport per EI-008 (every control exposes its options with the consequence visible) — each time shows when the app will speak. Quiet hours, permission plumbing, and Save attach below in that order.
- **Scan Trace mapping (direction attention law → this screen):** instrument + CTA > quiet strip > tab bar > gear maps to: times + next-fire (#1) > quiet-hours coverage (#2) > Save commit (#3) > permission state + test (#4). Reached from Settings; the 3-tab root (PRD §7.2) is untouched — this screen pushes above it and pops back.
- **Screen Value Contract restate:** Set up to three daily times, bound them with quiet hours, and see the next-fire consequence of every choice — misconfiguration silently kills the habit, so nothing consequential hides (PRD §8 position 20; Engagement & Reminders group).

## §B. Divergent Composition Concepts

Supporting screen (FS-020 counter-hypothesis rejects smart-defaults-only; chronotypes differ, so configurability is the anchor) → 3 structurally distinct concepts.

**Concept 1 — Schedule ledger with pinned Save.**
Structural axes: composition = single-scroll ledger (times list → quiet hours → permission footer); interaction = edit-rows then pinned Save commit; hierarchy = schedule first, suppression second, plumbing last; disclosure = all-at-once; navigation = pushed screen, Back abandons drafts; mental-model = settings ledger with consequences inline.

**Concept 2 — Day-planner timeline.**
Structural axes: composition = times as timeline rows with day dots inline and quiet hours as a shaded-band row; interaction = tap-time to edit, tap-days to toggle, coverage line recalculates live; hierarchy = the day reads as a plan, not a form; disclosure = attached (each row carries its next-fire consequence); navigation = pushed screen with the same Back-abandons rule; mental-model = planning the day the app may speak.

**Concept 3 — Stepped focus groups.**
Structural axes: composition = one scroll in three staged groups (times group → quiet-hours group → permission group) with a single Save at the end; interaction = finish one group, the next reads as the follow-up question; hierarchy = temporal order of decisions; disclosure = progressive (permission group expands its grant path only when denied); navigation = pushed screen, Back abandons drafts; mental-model = three small questions, not one form.

## §C. Low-Fi Structural Evidence

- **Concept 1 substance:** distinct in composition (ledger) and navigation (pinned commit); neutrally described — rows, toggles, coverage line, no persuasion copy; faithful to EI-008 (next-fire consequence per row) and UC-010 (user-chosen times, quiet hours, local-only). No imagery hero on this screen.
- **Concept 2 substance:** distinct in composition (timeline metaphor) and interaction (inline day dots + live coverage); neutral — the same three fields, replanned spatially, no behavior added; faithful to FS-020 §4 field types and §5 over-limit / last-day-off guards. No imagery hero on this screen.
- **Concept 3 substance:** distinct in disclosure (progressive staged groups) and mental-model (questions, not form); neutral — staging reorganizes placement only, Save still commits once explicitly, drafts never auto-commit; faithful to UC-010 and FS-020 §2 exit rules. No imagery hero on this screen.
- **Shared fidelity:** all three keep the 3-time cap with over-limit hint, the keep-one-day refusal, the invalid-window clamp, and the OS-denied grant path with test-send hidden until granted.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-020 §8):**

| Element | Visibility | Rationale carried into prototype |
|---------|-----------|---------------------------------|
| Reminder times + next-fire | IMMEDIATE | the schedule with its consequences is the central question |
| Quiet hours | CONTEXTUAL | suppression attaches to the schedule it bounds, after times |
| Save | CONTEXTUAL | commit offered once the schedule reads valid; never silent auto-commit |
| Permission state + test | SECONDARY | plumbing visibility that matters on failure days, not config days |

**Prototyped candidates:** Concept 1 (ledger) and Concept 2 (timeline). Concept 3 carried as paper reference; its staged disclosure is covered by Concept 1's section order.

**State sequence:** P0 resting content (times + quiet hours + permission state, rendered synchronously from cached prefs — no skeleton: sub-second render shows nothing per iPhone short-load rule) → P1 commit moment on Save (brief, non-blocking; confirmation arrives as toast, label preserved) → P2 Error inline retry on Save commit-failed with drafts intact → P3 OS-denied variant (grant path + what-breaks explanation, test-send hidden) and all-disabled Empty variant (honest unset state + one-tap re-enable preset).

**Task path (Concept 1, tappable path):**

1. Arrive from WF-011 Settings notification row (or WF-004 Notification recovery affordance with time-row highlight, or WF-024 Reminder Time review link with preset carry) — times render with next-fire text, coverage line reads correctly.
2. Tap add (tap; single-pointer native) → time picker row appears (max 3; 4th refused with over-limit hint, existing three kept).
3. Tap a time row (tap) → adjust HH:MM; duplicates collapse; next-fire recalcs.
4. Tap day toggles ≥44pt (tap) → next-fire recalcs; last-day-off refused with keep-one-day hint.
5. Set quiet-hours window / flip enable (tap + picker) → coverage line updates ("reminders can fire 7:00–22:00"); start = end clamped with hint.
6. Tap Save (tap; enabled with ≥1 time + ≥1 day, or all-disabled) → brief commit → origin with confirmation toast.
7. Tap test-send ≥44pt (tap; permission granted only) → exactly one test notification fires, never loops. OS-denied → grant path to OS settings, schedule preserved for return.

**Gesture / single-pointer equivalence:** row delete offers both swipe-delete and an explicit remove control (tap) — the tap is the single-pointer equivalent and VoiceOver path; no pinch, long-press, or drag exists. Time pickers use the native sheet control, operable by tap alone.

**Risks:** next-fire text truncation at 200% sizes (mitigation: wrapping rows, 16pt margins); Back-without-Save losing drafts (mitigation: drafts-abandon is the documented contract — Save is verb-labeled "Save schedule" so the outcome is explicit); denied permission silently killing the habit (mitigation: what-breaks explanation + persistent grant path).

## §E. Prototype Comparison + State Matrix

- **Concept 1 critique:** strongest ledger clarity; pinned Save keeps commit in thumb reach; weakest on day-at-a-glance readability across three times.
- **Concept 2 critique:** strongest consequence readability (coverage recalculates beside the plan); timeline metaphor costs vertical space on compact widths.
- **Remove 30% result:** removing the permission footer keeps both prototypes completable (configure → Save → toast) but strands denied users; removing quiet hours instead breaks the chronotype promise — permission footer compresses to one row before quiet hours is cut.
- **Power User result:** a power user with three times + quiet window configures everything in one scroll on either prototype; a VoiceOver power user hears times-with-consequences first, Save announced with its enabled condition — both pass.
- **Comparison + recommendation:** recommend Concept 1 ledger with Concept 2's live coverage line grafted (coverage recalculates on every toggle). Ledger wins on management-clarity per EI-008; the live line buys the planner's consequence without its space cost.

**7-state table:**

| State | WF-015 rendering |
|-------|------------------|
| First Visit | default single 21:00 daily preset shown as editable rows, coverage line reading, Save offered |
| Returning | stored times + days + window with current next-fire consequences recalculated |
| Error | commit-failed → inline Retry on Save, drafts intact; invalid-window clamped with hint |
| Loading | none persisted (synchronous cached render; commit is brief and non-blocking) |
| Empty | all-disabled honest unset state with one-tap re-enable preset, never a bare toggle |
| Success | Save commit → origin with confirmation toast (single, ≤1 action, never the only path) |
| Disabled | OS-denied → grant path + what-breaks explanation; test-send hidden until granted |

**touch target audit (44–48 ladder, traced to the platform ladder):** time rows ≥44pt; day toggles ≥44pt; add/remove ≥44pt; window pickers ≥44pt; enable toggle ≥44pt with state label; grant path ≥44pt; test-send ≥44pt; Save ≥44pt pinned lower-middle. Build target 44pt throughout; absolute floor 24px honored — smaller visuals (day dots, chevrons, disclosure glyphs) live inside ≥44pt rows, never as standalone targets. 8pt minimum spacing between tappables.

**Layout variant (Medium required):** Variant A — reference 390pt ledger with pinned Save. Variant B — compact 375pt: day toggles wrap to two rows, next-fire text wraps under each time, Save stays pinned; no horizontal overflow at either width; 200% text stacks sections with Save still reachable.

## §F. UX Direction Gate

**Decision: Approve Concept 1 ledger + live coverage graft.** Key choices with research laws: (1) times-with-next-fire first — Hick's law, the schedule is the genuine decision and its consequence decides it; (2) Save pinned lower-middle with verb + outcome label — Fitts's law, shortest thumb travel for the commit, Back-abandons as the explicit fallback; (3) ≤4 meaning groups (times / quiet / permission / commit) — Cowan's chunk limit for a management screen; (4) ≥44pt targets, 4.5:1 body / 3:1 large+UI contrast — Apple HIG + WCAG AA via `_app-wide-patterns.md §1.8` and `§1.3`; (5) drafts-abandon on Back with explicit Save — error-prevention over recall, the commit moment is unmistakable. No choice rests on bare judgment.
Archive: §B — three concepts compared, ledger approved with coverage graft. §C — substance checks passed, no imagery hero. §D — two candidates prototyped, tap path with tap-equivalent delete and recovery intact. §E — ledger recommended after Remove-30% and Power-User passes.

## §G. Approved Wireframe

**Screen value sentence:** The user sets when the app may speak, bounds it with quiet hours, and sees the next-fire consequence of every choice before committing.
**Primary meaning and action:** The meaning is a schedule with visible consequences; the action is Save schedule (verb + outcome labeled), enabled with ≥1 time + ≥1 day or all-disabled.
**Minimum evidence visible now:** Up to three time rows with next-fire text, per-day toggles, quiet-hours window + coverage line, permission state, Save.
**Supporting and deferred information:** OS grant path (denied only), single-fire test-send (granted only), one-tap re-enable preset (all-disabled only); nothing else hides.
**Dominant information carrier:** Text schedule rows (times + next-fire consequences) using ${type.headline} for times and ${type.body} for consequence lines on ${surface.card} over ${surface.page}.
**Grouping map and relationship type:** Four meaning groups (≤4 cap held): times cluster + quiet-hours cluster + permission cluster + commit cluster; relationship is configure-then-commit — edit freely, Save once explicitly.
**Container inventory with justification:** Pushed management screen over the 3-tab root: [Component: Nav Bar §1] standard with Back; [Component: Standard Card §4.1] times and quiet sections on ${surface.section}; [Component: List Row §7.1] time rows, window rows, grant row; [Component: Switch §9.1] day toggles + quiet enable with state labels; [Component: Primary Button §3.1] Save pinned; [Component: Toast §8.1] save confirmation; [Component: Inline Error §8.3] commit-failed retry + hints.
**Open-space role:** Open space separates the schedule (decision) from the permission footer (plumbing) so failure-day UI never taxes configuration-day attention.
**Overload / long-content strategy:** Single scroll with Save pinned; permission footer compresses to one row before quiet hours is cut (Remove-30% rule); three-time cap bounds list growth by contract.
**Empty-state value and next action:** All-disabled shows the honest unset state ("no reminders set") with a one-tap re-enable preset as the next action — never a bare toggle, never a blank.
**Visual Hierarchy #1 → #4 (eye-priority order):** #1 reminder times + next-fire → #2 quiet-hours coverage → #3 Save commit → #4 permission state + test.
**Content Zones Map (A/B/C/D):** Management archetype — Zone A schedule ledger (times), Zone B suppression control (quiet hours), Zone C commit utility (Save), Zone D plumbing status (permission + test).
**ASCII layout with component references:**
```
+--------------------------------------+
| Nav Bar: Back | Reminder config      |  [Nav Bar]
| Time row 21:00 + next-fire text      |  [List Row]
| Time row 08:30 + next-fire text      |  [List Row]
| [Add time]              Day dots row |  Zone A [Standard Card]
+--------------------------------------+
| Quiet hours enable toggle + label    |  [Switch]
| Window pickers + coverage line       |  Zone B [List Row]
+--------------------------------------+
| Permission state + grant path        |  Zone D [List Row]
| [Send one test] (granted only)       |
+--------------------------------------+
| [        Save schedule (pinned)   ]  |  [Primary Button]
+--------------------------------------+
```
**Component list citing _common-components.md §X.Y:** [Component: Nav Bar §1], [Component: Standard Card §4.1], [Component: List Row §7.1], [Component: Switch §9.1], [Component: Primary Button §3.1], [Component: Toast §8.1], [Component: Inline Error §8.3].
**Layout variants (≥1 for Medium/Dense):** Variant A reference 390pt as drawn; Variant B compact 375pt with wrapped toggles and wrapped next-fire lines, Save pinned; both hold 200% text by stacking sections.
Meaning-group cap note: four groups maximum held (times / quiet / permission / commit).
Thumb-zone note: Save pinned lower-middle above the home indicator; fallback is Back (abandons drafts explicitly) — no top-only commit.
Link-color note: a single app-wide action color marks only interactive rows, toggles-on, and Save; next-fire consequence text and coverage lines never borrow it.
A11y notes: touch target floor 44pt per `_app-wide-patterns.md §1.8` (24px absolute floor honored; sub-44 visuals inside rows only); body 4.5:1 and large/UI 3:1 per `_app-wide-patterns.md §1.3`; VoiceOver times → quiet → commit → permission per `_app-wide-patterns.md §1.1`; Dynamic Type to 200% with wrapping rows per `_app-wide-patterns.md §1.2`; toggles crossfade under Reduce Motion per `_app-wide-patterns.md §1.4`.
Entry: WF-011 Settings notification row, WF-004 Notification deferral recovery (highlight time row), WF-024 Reminder Time review link (preset carry) — matching FS-020 §2. Exit: Save → WF-011 Settings (or origin) with toast; disable-all confirms inline and stays with unset state; Back abandons drafts — matching FS-020 §2.
Source cites: UC-010 (user-chosen times, quiet hours, local-only notifications) · EI-008 (every control exposes its options with the consequence visible — each time shows its next-fire consequence) · F-021 (times / days / save / test-send).
touch target row: time rows ≥44pt; day toggles ≥44pt; add/remove ≥44pt; pickers ≥44pt; toggles ≥44pt labeled; grant + test ≥44pt; Save ≥44pt; 8pt spacing minimum.
