# WF-005 Home Today

**Screen**: `WF-005`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-005 | Home Today | FS-005 | UC-001, UC-030 | EI-001, EI-002 | F-053 | Discovery | IMMEDIATE: hero verdict numeral; CONTEXTUAL: quick-log CTA plus reflection row; SECONDARY: quote plus week strip |

## §A. Domain + Sources

- **Domain scope**: G1 quick check-in Today tab root. Persistent verdict board (hero numeral, reflection, quote, quick-log CTA, week strip) and the single-tap doorway to check-in.
- **Source UC**: UC-001 (log mood under 10s) plus UC-030 (reflection prompt), PRD Product Truth G1. **Source EI**: EI-001 (headline numeral dominates Home) plus EI-002 (one-tap check-in wins over chrome). **Owner function**: F-053 answer reflection prompt (check-in opening rides the same CTA surface).
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard leads Home with today's headline numeral; pastel cards group by question, not by feature.
- **Wireframe structural interpretation**: Hero verdict card wins the glance; quick-log CTA converts the verdict beside it; reflection row plus quote card spice the mid-board; week strip proves rhythm below; tab bar with center check-in persists. Nothing outranks the verdict except error recovery.
- **EI-001 plus EI-002 Scan Trace**: 1. Focal (hero numeral plus today state) → 2. Supporting (week strip, streak proof) → 3. Decision (log now or reflect) → 4. Primary action (quick-log CTA, center control) → 5. Peripheral (quote, status cards).
- **Wireframe compositional mapping**: Hero zone realizes step 1; strip plus supporting cards realize step 2; reflection row realizes step 3; CTA plus center control realize step 4; quote plus status cards realize step 5.
- **Screen Value Contract**: Primary value is the 3-second verdict (how today is going) plus the 1-tap log doorway. Minimum evidence is the hero numeral with streak and today state. Supporting information is reflection, quote, and strip. Deferred information is timeline, stats detail, and settings. Dominant information carrier is a verdict object (numeral card) with a preview strip.
- **Entry**: Today tab default landing; returns from WF-006 cancel, WF-009 cycle, and WF-004 completion. **Exit**: Center control or quick-log CTA to WF-006; timeline card to WF-010; streak card to streak view; quote card to quote detail; tab switches.
- **Archetype**: Discovery. **Density**: Dense. **Importance**: Core.

## §B. Divergent Composition Concepts

- **Concept A — Verdict hero plus board (selected)**: Hero numeral card dominates above the fold; CTA sits directly beneath the verdict; reflection row, quote card, week strip, and status cards stack below in one scroll; center check-in floats in the tab bar. Interaction model is tap throughout with horizontal strip scroll. Hierarchy is single-focal (verdict). Disclosure is immediate for verdict plus CTA, progressive for board depth. Navigation is tab root with drill exits. Mental model is outcome-centric (how is my day going).
- **Concept B — CTA-first board**: Oversized quick-log control headlines; verdict numeral compresses to a caption above it; board identical below. Interaction model is tap with the CTA reachable in one motion. Hierarchy is action-first. Disclosure is immediate for the CTA. Navigation matches Concept A. Mental model is task-centric (log first, read later).
- **Concept C — Strip-first rhythm board**: Seven-day strip headlines as a persistent rhythm bar; verdict numeral sits beneath at reduced size; CTA pins above the tab bar. Interaction model is tap plus horizontal strip paging. Hierarchy is comparison-first (week rhythm). Disclosure is immediate for rhythm, progressive for verdict. Navigation matches Concept A. Mental model is routine-centric (keep the chain unbroken).

## §C. Low-Fi Structural Evidence

- **FS-005 / Concept-A / lowfi**: Checked. Distinctness holds (only screen with verdict hero plus tab root). Neutrality holds. EI fidelity holds (numeral dominates, CTA converts beside it). UC fidelity holds (today state, streak, quote, reflection row, quick-log doorway, strip).
- **FS-005 / Concept-B / lowfi**: Checked. Distinctness holds (CTA-dominant hero exists nowhere else). Neutrality holds. EI fidelity is weak (bare CTA gives no motive; verdict demoted to caption). UC fidelity holds mechanically but retention motive drops.
- **FS-005 / Concept-C / lowfi**: Checked. Distinctness holds (strip-dominant hero exists nowhere else). Neutrality holds. EI fidelity is weak (rhythm outranks today verdict and CTA, duplicating widget territory per the Counter Hypothesis record). UC fidelity holds mechanically.
- **Candidate selection input**: Concepts A and B advance to prototyping (verdict-led versus action-led is the genuine open question); Concept C archived for duplicating widget territory and demoting the CTA. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Core screen: two mandatory candidates (top Low-Fi directions), each with matrix, state sequence, task path, placement, and risks.

- **Prototype-A (Concept A) Function Visibility Matrix**: Hero verdict numeral is IMMEDIATE (central question, earns the 3-second verdict; frequency is every visit, importance is retention-defining). Quick-log CTA is CONTEXTUAL (converts the verdict beside it). Reflection row is CONTEXTUAL (daily spice, supports but never precedes). Quote card is SECONDARY (ambient motivation). Week strip is SECONDARY (rhythm proof for returners).
- **Prototype-A State Sequence**: P0 resolving (waiting placeholders on hero plus board) → P1 content (verdict plus CTA plus board) → P2 acting (CTA to WF-006, or reflection submit inline) → P3 refreshed (today state plus streak updated after the WF-009 cycle). Empty branch: P0 → P1e first-run card ("Log your first mood" plus CTA) → P2. Failure branch: P0 → P1f message plus retry → P1.
- **Prototype-A Task Path**: Verdict read is 0 taps; log path is 2 taps total (CTA, then Save on WF-006); reflection path is type plus submit. Strip scrolls horizontally with tappable day cells (single-pointer taps, no gesture-only step). No dead ends: every card drills to a defined target; retry loops inline.
- **Prototype-A Function Placement + Disclosure Model**: Verdict plus CTA above the fold always; board scrolls beneath; quote and strip never precede the CTA; center check-in persists in the tab bar as the global doorway.
- **Prototype-A Risks**: Discoverability risk is low (CTA beside verdict). Density risk is medium (dense board) contained by one-question-per-card grouping. Power-user cost is low (1-tap doorway). Accessibility risk is reading order plus numeral scaling, mitigated per §G. Implementation complexity is medium (several live cards).
- **Prototype-B (Concept B) Function Visibility Matrix**: Quick-log CTA is IMMEDIATE (action-first thesis). Verdict caption is CONTEXTUAL (motive compressed). Reflection, quote, and strip match Prototype-A tiers.
- **Prototype-B State Sequence**: P0 resolving → P1 content (CTA hero plus caption plus board) → P2 acting (same exits as Prototype-A). Empty and failure branches mirror Prototype-A.
- **Prototype-B Task Path**: Log path is 2 taps (identical mechanics, different motive order); reflection identical. No gesture-only steps.
- **Prototype-B Function Placement + Disclosure Model**: CTA hero above the fold; verdict caption above the CTA; board beneath.
- **Prototype-B Risks**: Motive risk is high (bare CTA without verdict converts worse per PRD retention criteria); density matches Prototype-A; all other risks match Prototype-A.
- **Cross-links**: Check-in exits target WF-006; timeline card targets WF-010; confirmation cycle returns through WF-009. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are motive order (verdict earns the tap) and glance value for non-logging visits. Weaknesses are CTA prominence slightly below maximum and dense-board scroll length.
- **Prototype-B critique**: Strengths are maximum CTA prominence and fastest muscle path. Weaknesses are motive loss (no reason to tap on low-motivation days) and a caption verdict too small for the 3-second glance.
- **Remove 30% Stress Test**: Attempted removal of the quote card, the week strip, and one status card from Prototype-A. Result: quote and strip stay (non-clinical open reason plus rhythm proof), one status card defers to a later visit section. What improves is above-fold focus; what regresses is return-visit warmth, contained to one deferred card. Prototype-B gains nothing from removal because its weakness is order, not count.
- **Power User Stress Test**: Daily loggers reach check-in in 1 tap from the center control without reading the board; reflection power users submit inline without leaving; strip power users page horizontally with tappable cells. Neither candidate buries repetition; Prototype-A additionally preserves motive for streak-repair days.
- **Comparison table**: Motive order favors A; tap count ties (2 taps); glance value favors A; density ties after the 30% pass; accessibility ties with §G mitigations.
- **Recommendation**: Approve Prototype-A.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus two prototype state evidences with matrices (§D) plus stress tests and comparison (§E).
- **Decision**: Approve Prototype-A, allocate WF-005.
- **Research law citations**: Cowan 2001 (one question per card keeps meaning groups near 4, justifying the deferred status card); Hick-Hyman law (one primary CTA plus one center control bound the decision set, which is why secondary cards never carry competing CTAs); Fitts law (52pt CTA plus 44pt strip cells near the thumb minimize time for the highest-frequency action); Gestalt common region (single-level cards group by question, never nested); Doherty Threshold (waiting placeholders reserve the sub-400ms perception budget); WCAG contrast and Dynamic Type discipline; Apple HIG (44pt floors, tab bar at most 5 items, primary CTA in lower-middle reach).
- **No silent override**: Verdict-first composition realizes EI-001 and EI-002 exactly.

## §G. Approved Wireframes

Screen value sentence: Home answers how today is going in three seconds and converts the answer into a logged entry in two taps.
Primary meaning and action: Meaning is today verdict plus streak; action is quick-log or center check-in (reflection inline).
Minimum evidence visible now: Hero numeral with streak and today state plus quick-log CTA plus reflection row plus quote plus week strip.
Supporting and deferred information: Supporting is strip, quote, and status cards; deferred is timeline detail, stats detail, and settings.
Dominant information carrier: Verdict object with preview strip.
Grouping map and relationship type: Hero card isolates as focal by size and position; CTA groups with the hero by proximity (motive plus action); reflection plus quote group by similarity as editorial spice; strip cells group by uniform shape as one rhythm object; status cards group by common region below.
Container inventory with justification: Hero verdict card plus quote card plus status cards justify as semantic boundaries (one glanceable question each, single container level, never nested); week strip cells justify as tappable rhythm units per _common-components.md §4.1 and §10.3; tab bar persists per §2.
Open-space role: Open space separates verdict from board so the glance completes before the scroll begins, and separates the CTA from spice so action never competes with reading.
Overload / long-content strategy: Board scrolls to two screenfuls maximum; the deferred status card moves to a later visit section; strip pages horizontally; Dynamic Type growth to 200% wraps card text with the CTA pinned.
Empty-state value and next action: First-run card ("Log your first mood") with a working CTA carries empty-state value; filter-style empties do not apply here.
Visual Hierarchy #1 → #4 (eye-priority order): #1 hero verdict numeral with streak; #2 quick-log CTA; #3 reflection row; #4 week strip with quote and status cards peripheral.
Content Zones Map (A/B/C/D): Discovery archetype — Zone A hero (verdict card); Zone B engagement (CTA plus reflection); Zone C discovery (quote, strip, status cards); Zone D utility (tab bar with center check-in).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:heroCard §4.1]           |
|   numeral + streak + today state     |
|  [Component:ctaLog §3.1]  Log now    |
|  [Component:reflectRow §7.1]         |
|  [Component:quoteCard §4.1]          |
|  [Component:weekStrip §10.3] 7 cells |
|  [Component:statusCard §4.1]         |
|  [Component:tabBar §2] + center FAB  |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: heroCard, quoteCard, and statusCard per §4.1 Standard Card; ctaLog per §3.1 Primary Button; reflectRow per §7.1 List Row; weekStrip per §10.3 Tag/Chip; tabBar per §2 Tab Bar.
Layout variants (≥1 for Medium/Dense): Dense ships a default plus a compact variant (status cards collapse to one row, strip stays) plus a 200% Dynamic Type variant (hero numeral scales, CTA pins above the tab bar, board scrolls).
State matrix (7 states): First Visit shows the never-logged card with CTA; Returning shows verdict plus streak plus board; Loading shows waiting placeholders on hero plus board; Error shows the message plus retry; Empty shows the first-run card (never blank); Success shows populated verdict plus board with confirmation haptic echo; Disabled is not applicable for browsing and renders as content with permission states as badges only.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); CTA is 52pt; strip cells are 44pt minimum; reflection row is 48pt; hero card taps across a 96pt area per _app-wide-patterns.md §1.8.
Thumb-zone placement: CTA and center control sit lower-middle in thumb reach; hero verdict needs no reach (read-only); top cards carry no actions requiring fallback.
Meaning-group cap: Five visual groups compress to four meaning groups (verdict-plus-CTA as one motive unit) within the Cowan limit after deferring one status card.
Link/CTA discipline: The single app-wide link color appears only on the CTA, center control affordance, and drill accessories; never on numerals, quotes, or strip cells.
Entry / Exit points: Entry is tab default, WF-006 cancel, WF-009 cycle, WF-004 completion; exits are WF-006 (CTA, center control), WF-010 (timeline card), streak view, quote detail, and tab switches.
Cross-references: Source UC UC-001 plus UC-030; Source EI EI-001 plus EI-002; Owner function F-053.
a11y notes: VoiceOver order is verdict, CTA, reflection, quote, strip, cards per _app-wide-patterns.md §1.1 with the numeral announced as one unit; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with pinned CTA; Reduce Motion replaces count-up with instant values per §1.4.
Reactions: CTA tap pairs [Haptic §3.1 Light] with [Transition §4.4 Slide] to WF-006; reflection submit pairs [Haptic §3.1 Light] with [Inline Success §2.4]; save-cycle return pairs [Toast §2.1] with [Haptic §3.4 Success]; failures pair [Inline Error §2.3] with [Recovery §5.2 Retry button].
