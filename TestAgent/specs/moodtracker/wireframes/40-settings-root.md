# WF-040 — Settings Root

**Screen**: `WF-040`

| WF (allocated) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype | Density | Group |
|---|---|---|---|---|---|---|---|---|
| WF-040 | Settings Root | FS-040 | UC-033 | EI-008 | F-058 | Management | Light | g10 |

## §A. Domain + Sources

- **Domain scope**: G10 Onboarding Premium settings hub. WF-040 is the root of the More tab; it routes to appearance, privacy, backup, health, notifications, premium, watch, widgets, and export destinations.
- **Source UC**: UC-033 (settings and appearance). **Source EI**: EI-008 (object reading is headline-first: section headers lead, destination rows stay reachable). **Owner F**: F-058 (open settings section).
- **Archetype**: Management. **Density**: Light. **Importance**: Supporting.
- **Selected direction First Glance (from Design_Direction §§1–3)**: Concept-A Sunny Pinboard — verdict-first single-level cards over a calm base, one-tap center check-in, outcome-first pacing.
- **Wireframe structural interpretation**: The More tab reads as a directory board: a short local-only reassurance line, then grouped destination rows with state captions. No verdict numeral competes here; findability is the focal job.
- **EI-008 Scan Trace**: 1. Focal (group headers) → 2. Supporting (row titles + state captions) → 3. Decision (which group holds the task) → 4. Primary action (tap the row) → 5. Peripheral (version caption).
- **Wireframe compositional mapping**: Zone B carries the grouped rows; Zone D carries tab bar persistence; the local-only line sits above Zone B as context.
- **Screen Value Contract**: primary value — locate any setting in one scan; primary action — tap a destination row; minimum evidence — group headers plus row titles with current-state captions; supporting — version caption; deferred — destination screen content itself; memorable carrier — grouped actionable list.
- **Entry**: More tab selection; app-level settings deep link. **Exit**: destination screens WF-041 through WF-050 and export; tab switch preserves scroll position.

## §B. Divergent Composition Concepts

- **Concept A — Grouped directory list**: single-column grouped rows (Personalization / Privacy and data / Companion / Premium and about), captions under row titles. Axes: composition vertical stack; interaction tap-to-drill; hierarchy multi-focal by group; disclosure immediate for rows, contextual for captions; navigation tab root + drill; mental model outcome-centric (tasks grouped by goal).
- **Concept B — Search-led directory**: compact filter field pinned under the header, groups collapse into one scrollable result list. Axes: composition stack with pinned filter; interaction type-to-narrow plus tap; hierarchy single focal (filter) then results; disclosure progressive (groups collapse); navigation tab root + drill; mental model object-centric (settings as searchable objects). Prototype when non-trivial: chosen as candidate because filtering changes reachability structure, with the reason that 9+ destinations risk scan cost (Hick's law).
- **Low-Fi substance note**: both concepts stay neutral (no styling decisions); both honor EI-008 header-first order and UC-033 routing completeness.

## §C. Low-Fi Structural Evidence

- **Concept A check**: distinct (group scan vs filtered scan); neutral (structure only); EI fidelity holds (headers lead); UC fidelity holds (all 9 destinations reachable). Pass.
- **Concept B check**: distinct (filter-first vs group-first); neutral; EI fidelity holds with filter as support, not hero; UC fidelity holds. Pass with risk: filter adds a control to a Light screen (density cost).
- **Candidate selection input**: prototype Concept A (winner on simplicity for a Light root) against Concept B's filter behavior only if row count grows; §D prototypes Concept A fully and records Concept B's filter as a deferred alternative.

## §D. Functional Prototype Sprint

- **Candidates**: P-A grouped directory (full prototype); P-B filter behavior (documented alternative, not built — Light density keeps the list fully visible without filtering).
- **Function Visibility Matrix**: F-058 open destination — IMMEDIATE (grouped rows, the screen's only job); local-only reassurance line — CONTEXTUAL (read once, then ignored); state captions — CONTEXTUAL (matter while scanning a row); Premium row WF-046 — SECONDARY (commerce never outranks tasks); version caption — RARE (support conversations only).
- **State sequence**: P0 entry from WF-005 Home tab switch → P1 rows render with captions → P2 tap row (highlight + [Haptic §3.1 Light]) → P3 destination among WF-041, WF-042, WF-043, WF-044, WF-045, WF-046, WF-047, WF-050 → P4 return preserves scroll position. Trigger, visibility change, progress preservation, and next state are named at each step.
- **Task path**: 1 decision (which group), 1 tap (row), 0 mode switches, 0 dead ends; recovery is system back. Every gesture path has a single-pointer equivalent: tap rows (no path-based gesture required); scroll is optional with all groups reachable by short scroll.
- **Function placement + disclosure**: all F-058 entries stay visible; nothing defers to a sheet; captions stay inline under rows.
- **Risks**: discoverability — 9 destinations need group headers to scan (mitigated by 4 groups); density — Light, no overload; power-user cost — one extra tap vs deep link (deep link lands here, acceptable); accessibility — row targets clear the ladder; platform fit — tab root convention; implementation — trivial.

## §E. Prototype Comparison

- **P-A strengths**: zero learning curve, matches tab-root convention, captions visible without interaction. **Weaknesses**: longer scroll than filtered variant (still under two screenfuls).
- **P-B strengths**: faster for named-setting jumps. **Weaknesses**: filter control taxes every visit; empty-result state adds failure surface; overkill at 9 rows.
- **Remove 30% result**: removed the version caption, the local-only line, and per-row icons (3 of ~10 visible elements ≈ 30%). What improves: scan speed to first tap. What regresses: first-time trust (no account-free reassurance) and support debuggability (no version). Decision: keep the local-only line, drop per-row icons, keep the version caption as one line — net removal ≈ 20% with zero task cost.
- **Power User result**: repeated settings visits cost 2 taps (tab + row); deep links land directly on WF-040, and captions prevent mis-taps. No disclosure buries frequent rows; verdict: no power-user regression.
- **Comparison table**: P-A wins on simplicity, EI fit, and zero failure states; P-B wins only on named jumps. **Recommendation**: ship P-A.

## §F. UX Direction Gate

- **Decision**: Approve P-A grouped directory for WF-040.
- **Evidence reviewed**: rationale (§B) + Low-Fi checks (§C) + prototype matrix, state sequence, task path (§D) + Remove 30% + Power User (§E).
- **Research-law cites**: Hick's law (4 groups beat 9 flat rows for decision time); Cowan (4 meaning groups fit working memory); Fitts's law (full-row 52pt targets near thumb); WCAG SC 2.5.8 floor via _app-wide-patterns.md §1.8; Apple HIG 44pt minimum.
- **Fidelity floor**: UC-033 routing complete; EI-008 header-first order kept; no behavior invented.

## §G. Approved Wireframe

- Screen value sentence: WF-040 lets the user find any setting group in one scan and reach its destination in one tap.
- Primary meaning and action: a grouped directory of settings destinations; the primary action is tapping a row.
- Minimum evidence visible now: four group headers with destination rows and current-state captions.
- Supporting and deferred information: supporting — local-only reassurance line and version caption; deferred — all destination screen content.
- Dominant information carrier: actionable list (Management Zone B grammar).
- Grouping map and relationship type: header group (context, common-region) + Personalization group (similarity of look-and-feel tasks) + Privacy and data group (similarity of trust tasks) + Companion group (similarity of surface-extension tasks) + Premium and about footer (proximity, de-emphasized by position).
- Container inventory with justification: header block (semantic boundary for trust context) + three task group containers (interaction boundaries that scope each goal) + footer block (semantic boundary separating commerce from tasks); no nested containers — single level only.
- Open-space role: breathing room between groups encodes goal separation so four groups read as four tasks.
- Overload / long-content strategy: Light density never overloads; if rows grow, groups collapse progressively with headers pinned (never a second screen for overflow).
- Empty-state value and next action: no Empty variant — static navigation always renders; unreadable snapshot shows dashes with Retry inline.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 group headers + row titles → #2 state captions → #3 local-only reassurance line → #4 version caption.
- Content Zones Map (A/B/C/D): Management archetype — Zone A none; Zone B actionable grouped list; Zone C none; Zone D tab bar + system back behavior.
- ASCII layout with component references:
```
+--------------------------------------+
| [Component:navBar §1]  Settings      |
| Local-only reassurance line          |
| -- Personalization ----------------- |
| > Appearance .... caption .........  |
|   [Component:listRow §7.1]           |
| > Notifications .. caption ........  |
| -- Privacy and data ---------------- |
| > Privacy Lock ... caption ........  |
| > Backup Status .. caption ........  |
| > Health ....... caption ..........  |
| -- Companion ----------------------- |
| > Watch .... > Widgets .... Export  |
| -- Premium and about --------------- |
| > Premium ........ [Component:tag §10.3]
| version caption (single line)        |
| [Component:tabBar §2]                |
+--------------------------------------+
```
- Component list citing _common-components.md: navBar standard (_common-components.md §1); tabBar 4-tab host (_common-components.md §2); listRow 52pt full-row target (_common-components.md §7.1); tag for premium marker (_common-components.md §10.3); skeleton rows while snapshot reads (_common-components.md §12.4); toast on destination failure (_common-components.md §8.1).
- Layout variants (≥1 for Medium/Dense): Dynamic Type large — captions wrap to two lines, rows grow fluidly, groups keep order; landscape — single column with readable margins, tab bar persists.
- State matrix (7 states): First Visit — reassurance line emphasized, captions at defaults; Returning — scroll position preserved, captions refreshed; Loading — skeleton rows over Zone B; Error — "Settings could not be read." with inline Retry, rows show dashes; Empty — N/A by construction (static navigation), covered by dashes state; Success — grouped rows with live captions; Disabled — N/A for permissions on this screen, rows never inert (maps to no-op visit state).
- Accessibility notes: _app-wide-patterns.md §1.8 touch floor — rows 52pt (above 44pt minimum; quick-ref 44–48 dp/pt, absolute floor 24px); §1.3 contrast — body text 4.5:1, large headers 3:1, information never carried by grouping shade alone; §1.2 Dynamic Type to 200% — rows grow fluidly without truncation; §1.1 VoiceOver — row labels name destinations ("Appearance settings", not "Row").
- Entry / Exit: entry — More tab, settings deep link; exit — WF-041, WF-042, WF-043, WF-044, WF-045, WF-046, WF-047, WF-050, export center; back — tab root, no back stack.
- Touch-target row (touch target): every row 52pt tall, full-row tappable (exceeds 44pt floor; ideal ~9–10mm); reassurance indicator 44pt focus target; no target below the 24px absolute floor.
- Thumb-zone placement: rows fill the lower-middle thumb reach; Premium row sits below task groups so commerce never intercepts the thumb path; tab bar carries tab switches.
- Meaning-group cap: 4 task groups plus header/footer ≈ 4 meaning chunks (Cowan); more destinations collapse into existing groups, never a fifth group.
- Link treatment discipline: single app-wide interactive treatment; only rows and the premium entry carry it; captions and version text never carry interactive treatment.
- Cross-references: Source UC UC-033; Source EI EI-008; Owner F F-058; Owner FS FS-040.
- Reactions: row tap [Haptic §3.1 Light]; failure toast [Toast §2.1]; skeleton-to-content swap [Transition §4.3 Fade].
