**Design System**: VD-001 (derive) — Archetype Action, Density Medium

# WF-010 Export Report Config

**Screen**: `WF-010`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-010 | FS-014 | UC-009 (CSV/JSON export + one-page therapist PDF, Premium, on-device) | EI-008 | F-019 | Action |

**First Glance restate (Concept-A Thumb Instrument):** Funnels are linear with a visible exit; this Action surface therefore opens on its central question — what leaves the device — with the format choice and its consequence line (contents, destination, size estimate) dominating. Range, scope, and the therapist-summary toggle attach to the format they modify; Generate follows the decision and the preview-plus-share terminal beat closes the session in the same screen.

**Scan Trace mapping:** format rows with consequence lines → range presets + date bounds → included-signals scope + therapist-summary toggle (Premium) → Generate → inline preview expansion with page count → system share sheet. Cancel returns to origin with the session config preserved.

**Screen Value Contract restate:** Configure → preview → share is one focused session: no export ships data the reader never chose, the free tier meets an honest page-1 PDF preview with a paywall route while CSV/JSON stay available, and generation failures keep the config intact with retry plus a CSV fallback.

## §B. Divergent Composition Concepts

**Concept B1 — Decision stack (format → scope → generate → preview).** Three grouped sections in dependency order with consequence lines under every option; Generate sits after scope validity; success expands the preview inline above the share row. Structural axes: composition ordered stack; disclosure progressive (preview reveals after generation); hierarchy decision > action > review; mental model guided form. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_17: summary band above detail, here the consequence line under each format row). differs-by: decision axis (privacy-consequential config vs review canvas).

**Concept B2 — Config-plus-preview two-pane.** Upper pane holds format and scope controls; lower pane holds a live preview surface that updates from the current config (page count, included signals, honest empty when the range holds nothing); Generate compiles the final document and hands to the OS share sheet. Structural axes: composition two-pane rhythm in one scroll; disclosure live (preview tracks config); hierarchy decision = review side by side; mental model workbench. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_18: canvas + day-detail list two-pane rhythm in one scroll). differs-by: grouping (decision/review panes vs day objects with tags).

## §C. Low-Fi Structural Evidence

**B1 substance check:** Distinct in composition (ordered stack) and disclosure (preview gated behind generation). Neutrally described. EI-008 fidelity: every option exposes its consequence before the action — the exact demand the FS-014 counter-hypothesis (one-tap export) fails. UC-009 fidelity: PDF/CSV/JSON rows, scoped range default, Premium PDF lock with honest preview, on-device progress.

**B2 substance check:** Distinct in composition (side-by-side panes) and disclosure (live preview). Neutrally described. EI-008 fidelity holds only if the live preview is clearly marked as draft until Generate compiles — otherwise a draft could be mistaken for the shipped document. UC-009 risk: live preview of a locked PDF must still show only the honest page-1 preview, never the full document.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-014 §8):**

| Element | Visibility | Prototype treatment |
|---------|-----------|---------------------|
| Format choice + consequences | IMMEDIATE | Three rows (PDF/CSV/JSON) each with consequence line |
| Range + scope | CONTEXTUAL | Attached below format; presets + toggles with state labels |
| Generate | CONTEXTUAL | Offered once scope is valid; deterministic progress while building |
| Preview + share | PROGRESSIVE | Inline expansion with page count, then OS share sheet |

**State sequence:** P0 resting config per entitlement with prefilled scoped range. P1 Loading generation progress with deterministic page/file feedback (never indeterminate past 5s) plus brief writing state for data files. P2 Error inline retry with config preserved (CSV fallback after second PDF failure); honest empty when the range holds nothing, with range-widening shortcut; invalid ranges clamp with a hint instead of an error state; free-tier PDF shows honest page-1 preview + route to WF-013.

**Task path (taps + single-pointer equivalents):** Entry from WF-006 scoped Share, WF-008 export affordance, or WF-011 data row (range prefilled or full-history default) → tap format row (≥44pt touch target) → consequence updates → tap range preset or dates (≥44pt) → scope summary updates → tap Generate (primary action) → preview expansion with page count → tap share (≥44pt) → OS share sheet; Cancel returns to origin with config kept for the session. Date picking uses a sheet with tap selection; toggles are taps — no drag, swipe, or long-press anywhere, so the single-pointer equivalent is the tap itself.

**Risks:** A one-tap path must never appear (privacy consequence first). The free-tier PDF row must route honestly without blocking CSV/JSON. Config must survive generation failure untouched.

## §E. Prototype Comparison + State Matrix

**Per-candidate critique:** B1 is the simplest honest build — dependency order enforces consequence-before-action structurally, and the FS-014 chosen anchor (format choice + consequences) is literally the top section. B2 gives faster feedback for scope tweaks but needs the draft-vs-final distinction to avoid shipping confusion, which is extra machinery on a trust-critical screen.

**Remove 30% result:** Dropping the live preview pane and the therapist-summary toggle leaves format + range + generate + static preview; the UC-009 core (scoped export with preview before share) survives — Premium summary toggle waits, acceptable for a first slice.

**Power User result:** A therapy-prep reader scoping 90 days with signals wants consequence lines (size estimate) and page count before sharing; both concepts deliver this, B2 faster per tweak, B1 with fewer misread states.

**Comparison + recommendation:** B1 recommended — on an irreversible-share surface, structural ordering beats live feedback, and the prototype needs no draft/final state machine. B2 archived if iteration-speed testing shows readers re-generate repeatedly to tune scope.

**7-state table:**

| State | WF-010 treatment |
|-------|------------------|
| First Visit | Format rows with consequence lines; range prefilled from entry scope; preview area shows its pre-generation placeholder |
| Returning | Session config retained (format/range/scope); origin return keeps values until tab switch |
| Loading | Deterministic generation progress; brief writing state for CSV/JSON |
| Empty | Honest empty when the range holds no entries, with range-widening shortcut — never a blank preview |
| Error | Inline retry with config intact; second PDF failure offers CSV fallback; backwards ranges clamp with hint |
| Success | Preview expansion with page count, then OS share sheet (resting terminal state) |
| Disabled | Free-tier PDF row locked with honest page-1 preview + WF-013 route; CSV/JSON stay enabled; export with zero entries disabled with reason |

**touch target row:** format rows, presets, toggles, paging all ≥ 44pt; Generate is the 52pt primary action; share ≥ 44pt; all on the 44–48 ladder with ≥ 8pt spacing; consequence text non-interactive. Number trace: 24px WCAG 2.5.8 floor, 44pt Apple HIG build target (Generate at 52pt exceeds it), 48dp Material headroom, spacing ≥ 8pt per _app-wide-patterns.md §1.8.

**Layout variant (≥1 for Medium):** V1 default 390pt single column. V2 AX5 reflow: consequence lines and estimates wrap fully, locked rows stack badge under title. V3 iPad portrait: config column left, preview pane right (B2 arrangement as a responsive variant, draft-labeled).

## §F. UX Direction Gate

**Approve: Concept B1 (decision stack).** Key choices with research law cites: (1) Format + consequences first — EI-008 structuralized plus Hick's Law (three explicit formats with visible consequences decide faster than a default with hidden scope). (2) Generate after valid scope, preview before share — Doherty Threshold + Gestalt sequencing (action follows decision within one screen, review precedes the irreversible handoff). (3) Locked PDF row with honest page-1 preview instead of a hidden row — WCAG/Apple HIG honesty (text-labeled lock state, 44pt route to WF-013; CSV/JSON never blocked). (4) Clamp backwards ranges with a hint instead of an error state — Cowan-friendly forgiveness (one gentle correction, zero new meaning groups; groups stay at 4: format, scope, generate, preview).

**Archive (one line each, full content lives in §G):** §B archive: two divergent compositions logged (ordered stack vs live two-pane workbench) with precedent rows and differs-by axes. §C archive: per-concept substance checks passed on distinctness, neutrality, and EI-008/UC-009 fidelity. §D archive: prototype sprint ran the FS-014 visibility matrix with tap-only paths from WF-006, WF-008, and WF-011 to preview and share. §E archive: comparison recommends B1; 7-state table, touch-target row, and three layout variants recorded.

## §G. Approved Wireframe

Screen value sentence: Choose exactly what leaves the device, see the consequence before acting, review the built document, then hand it to the share sheet.
Primary meaning and action: Pick a format with its consequence visible; scope the range; Generate, review the preview, share. One primary per state: Generate is the sole primary while configuring, and share becomes the terminal action only after the preview renders — never two primaries at once.
Minimum evidence visible now: Three format rows with consequence lines, prefilled range summary, scope toggles with state labels, Generate availability state.
Supporting and deferred information: Page count and compiled preview defer until generation; the OS share sheet owns the terminal handoff; size estimates ride with their rows rather than in a separate screen.
Dominant information carrier: Option rows with consequence text; preview document as the review carrier.
Grouping map and relationship type: Format group (three similar rows) → scope group (range + signals + summary toggle, proximity group) → Generate action zone → preview enclosure; locked PDF state attaches to its own row (containment).
Container inventory with justification: Format rows [Component: List Row §7.1] with consequence subtitles because uniform rows compare cleanly; scope toggles [Component: Switch §9.1] with text state labels; Generate [Component: Primary Button §3.1] at 52pt because the compiling action must be unmissable yet gated by validity; preview panel [Component: Standard Card §4.1]; progress [Component: Progress Bar §12.2]; honest empty [Component: Banner §8.5]; range picker sheet [Component: Bottom Sheet §6.1].
Open-space role: Separation between format and scope groups marks the decision boundary (what vs which slice); generous space around Generate prevents accidental taps next to destructive-adjacent sharing.
Overload / long-content strategy: Single scroll; scope grows vertically without fixed heights; preview pages with ≥44pt paging; estimates wrap, never truncate.
Empty-state value and next action: Empty range shows honest copy with a range-widening shortcut; zero-entry export disables with reason; failures retry inline with config preserved.
Visual Hierarchy #1 → #4 (eye-priority order): #1 format rows + consequences; #2 range + scope summary; #3 Generate; #4 preview + share.
Content Zones Map (A/B/C/D): Action archetype — A format choice (hero decision), B scope controls (engagement), C preview (discovery), D progress/share utilities.
ASCII layout with component references:
```
+--------------------------------------+
| Nav: Export + Cancel       [§1]      |
+--------------------------------------+
| FORMAT ${surface.card} rows [§7.1]   |
| (o) PDF clinician + consequence line |
| ( ) CSV + consequence  | locked→WF13 |
| ( ) JSON + consequence line          |
+--------------------------------------+
| RANGE + SCOPE ${surface.section}     |
| presets: 30d/90d/All [≥44pt]         |
| signals toggles + state labels [§9.1]|
| therapist summary toggle (Premium)   |
+--------------------------------------+
| [ Generate 52pt §3.1 ] (valid-gated) |
| progress determinate [§12.2]         |
+--------------------------------------+
| PREVIEW CARD [§4.1] page count +     |
| paging ≥44pt  [ Share ≥44pt ]        |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Nav Bar §1]; [Component: List Row §7.1]; [Component: Switch §9.1]; [Component: Primary Button §3.1]; [Component: Standard Card §4.1]; [Component: Progress Bar §12.2]; [Component: Banner §8.5]; [Component: Bottom Sheet §6.1]; [Component: Secondary Button §3.2]; [Component: Inline Error §8.3].
Layout variants (≥1 for Medium/Dense): V1 390pt single column; V2 AX5 reflow with wrapped consequences and stacked lock badges; V3 iPad portrait config-left/preview-right with draft labeling.
Meaning groups: 4 (format, scope, generate, preview) within the ≤4 cap.
Thumb-zone note: Generate sits in the lower-middle thumb reach as the 52pt primary action; format rows above have full-row ≥44pt targets; share inside preview carries a full-width ≥44pt row with OS-sheet fallback.
Link-color note: the single app-wide action color appears only on interactive elements (format selection, Generate, share, retry, paywall route) — never on consequence text, estimates, or preview body copy.
A11y notes (_app-wide-patterns.md §1.8 touch targets ≥ 44pt, Generate 52pt; §1.3 contrast 4.5:1 body text, 3:1 large text and UI components; §1.2 Dynamic Type to 200% with wrapping estimates and subtitles; §1.1 VoiceOver: each row announces option + consequence + lock state as one label, toggles announce state; Reduce Motion keeps generation feedback to a static determinate fill per _app-wide-patterns.md §1.4).
Entry/exit matching FS §2: entry from WF-006 scoped Share (range preset param), WF-008 export affordance (insight scope), WF-011 data row (full-history default); exit Generate → inline preview expansion → OS share sheet terminal, Cancel → origin with session config preserved; Back pops with config kept for the session, reset on tab switch.
Source UC/EI/F cites: Source UC-009 (CSV/JSON + one-page therapist PDF, Premium, on-device); Source EI-008 (options with consequences visible); Owner F-019 with sibling format/range and data-file actions present per FS-014 §5.
touch target row: format rows ≥ 44pt; presets ≥ 44pt; toggles ≥ 44pt; Generate 52pt; share ≥ 44pt; paging ≥ 44pt; all on the 44–48 ladder, spacing ≥ 8pt; 24px floor, 44pt build target, 48dp headroom.
