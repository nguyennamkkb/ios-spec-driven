# Wireframe — WF-037 Quote Card Detail

**Screen**: `WF-037`
**Owner FS**: `FS-037` Quote Card Detail | **Source UC**: UC-029, UC-030 | **Source EI**: EI-008 | **Owner F**: F-050 | **Archetype**: Consumption | **Importance**: Supporting | **Density**: Light | **Group**: g9

## §A. Domain + Sources

Domain scope: G9 Motivation System — daily quote reading surface: full card with author, optional reflection answer, save and share moves.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-037 | Quote Card Detail | FS-037 | UC-029, UC-030 | EI-008 | F-050 | Consumption | IMMEDIATE: quote card section; CONTEXTUAL: keep-share section; SECONDARY: reflection section |

**Selected direction First Glance (from Design_Direction)**: object reading is headline-first — the quote card dominates, response and keep-share follow.
**Wireframe structural interpretation**: the full quote text wins first glance as the readable object; keep-share controls follow once the words land; the reflection prompt invites last as an optional response; saves earn library growth through resonance, never through control-first pressure.

**EI-008 Scan Trace**: 1. Focal (quote card) → 2. Supporting (author line) → 3. Decision (save, share, or reflect) → 4. Primary action (save or share tap) → 5. Peripheral (reflection answer row).
**Wireframe compositional mapping**: Zone A carries the hero reading object; Zone B carries key info (author) plus keep-share moves; Zone C carries the reflection detail.

**Screen Value Contract**: primary value is today's words read in full; minimum evidence is quote text plus author; supporting information is save state and share; deferred information is the saved collection on WF-038. Dominant carrier is the reading card object.

Entry: from Home via daily quote card with date param; from WF-038 via saved quote row with quote param. Exit: back returns to origin with save state persisted immediately.

## §B. Divergent Composition Concepts

Concept A — Reading-first card (composition: full quote card, then keep-share row, then reflection prompt with answer row; interaction: read then tap; hierarchy: words first, moves second, response third; disclosure: reflection answer inline and optional; navigation: drill from Home or WF-038; mental model: object-centric reading). Long quotes scroll within the card bounds.

Concept B — Controls-first keeper (composition: save plus share hero above a compact quote strip, reflection behind a tab; hierarchy: moves first, words second; disclosure: full text behind an expand control; navigation: same drill; mental model: outcome-centric collecting). Differs from A on hierarchy (controls first vs words first), disclosure (collapsed text vs full card), and pacing (act-before-read vs read-before-act).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on reading dominance; neutral; EI-008 fidelity holds (card dominates, moves follow); UC-029 plus UC-030 fidelity holds (view, save, share, reflection placed). Pass.

Concept B check: structurally distinct (controls hero); neutral; EI-008 fidelity fails (controls win over the object); UC fidelity weakens (saves precede resonance, reflection buried behind a tab). Pass with fidelity failure recorded.

Candidate selection input: prototype Concept A; Concept B loses because act-before-read asks users to keep words they have not read, which earns no resonance and starves the library of meaning.

## §D. Functional Prototype Sprint

Prototype: FS-037 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here save-state flipping plus image rendering for share plus length-capped reflection make the reading path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| View daily quote (F-050) card | IMMEDIATE | high | high | reading zone | today's words are the screen |
| Save-share quote (supporting F-051) | CONTEXTUAL | medium | high | moves row | keeping and spreading once read |
| Answer reflection prompt (supporting F-053) | SECONDARY | medium | medium | response zone | optional answer after the quote lands |

State Sequence: P0 entry with date or quote param → P1 Loading (skeleton over the card) → P2 Success content (full quote plus author plus moves plus prompt) → P3 save tap flips to saved state plus [Toast §2.1] and [Haptic §3.4 Success] → P4 share tap renders the image then opens the system surface → P5 reflection answer committed within the length cap with saved state plus toast. Failures keep state with [Recovery §5.2 Retry button]; over-length reflection stays for trimming with [Inline Error §2.3].

Task Path: read path is zero taps; save path is 1 tap; share path is 1 tap; reflect path is type plus commit. All steps are single-pointer taps; no gesture-only step.

Function Placement + Disclosure Model: card stays visible; moves stay contextual; reflection stays secondary and optional; library browsing defers to WF-038.

Risks: long-quote overflow (mitigated by in-card scroll); share-image render delay (mitigated by inline progress); reflection-length rejection (mitigated by inline guidance, nothing discarded).

## §E. Prototype Comparison

Concept A critique: strengths are resonance-first reading with honest saves; weakness is a taller card for long quotes, handled by in-card scroll. Concept B critique: strengths are fast collecting; weaknesses are unread keeps and a buried prompt.

Remove 30% stress test: removed the author portrait ornament and the reflection prompt from first glance into a below-moves position (already secondary, kept); card plus save plus share remain. Result: reading intact; ornament deferred without losing the prompt.

Power User stress test: daily quote visits are read-only with zero cost; save is one tap with instant flip; share reuses the rendered image within the visit. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Words before controls | yes | no |
| Save meaningfulness | resonance-earned | premature |
| Prompt reachability | 1 scroll | behind tab |

Recommendation: Concept A wins; allocated as WF-037.

Seven-state coverage: First Visit shows the card with a one-line orientation; Returning restores saved state for the quote; Error shows the retry card; Loading shows the card skeleton; Empty never applies structurally (the local bundle always yields a quote); Success is the full card with moves; Disabled covers no gating beyond loading (stated).

## §F. UX Direction Gate

Decision: Approve Concept A as WF-037. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt figure-ground (one reading card against quiet moves); Cowan cap (3 groups); Hick's law (two moves, one optional response); Fitts's law (save and share 44pt minimum); WCAG touch and contrast floors; Apple HIG reading order. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-037 presents the daily quote as a full reading card with author, followed by save, share, and an optional reflection answer.
Primary meaning and action: today's words are the meaning; save or share is the action.
Minimum evidence visible now: full quote text, author line, save and share controls.
Supporting and deferred information: supporting is the reflection prompt and answer row; deferred is the saved collection on WF-038.
Dominant information carrier: reading card object with moves below.
Grouping map and relationship type: quote text groups with author by common region as one object; save groups with share by proximity as the moves row; reflection groups apart by distance as the optional response.
Container inventory with justification: one container for the quote card (semantic boundary of the readable object) plus no container for moves (action row, not content); reflection is a plain row, justified because responses must not compete with the object.
Open-space role: space between card and moves marks reading-versus-acting; space before reflection marks required-versus-optional.
Overload / long-content strategy: long quotes scroll inside the card bounds; moves stay reachable below; large text grows the card with the page scrolling.
Empty-state value and next action: no structural empty state — the bundle always yields a quote; load failure routes to Error with Retry.
Visual Hierarchy #1 → #4 (eye-priority order): #1 quote card text; #2 author line; #3 save plus share controls; #4 reflection prompt and answer row.
Content Zones Map (A/B/C/D): Consumption archetype — Zone A Hero reading object (card); Zone B Key Info plus CTA (author plus keep-share); Zone C Detailed Content (reflection); Zone D not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; quote card [Component:card §4.1] with author line; save control [Component:btnSecondary §3.2]; share control [Component:btnSecondary §3.2]; reflection prompt with answer row [Component:textField §5.1]; card skeleton [Component:skeleton §12.4].
Component list citing _common-components.md §X.Y: navBar §1, card §4.1, btnSecondary §3.2, textField §5.1, skeleton §12.4, toast §8.1.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where the card grows and the page scrolls with moves still reachable.
State matrix (7 states): First Visit — card plus orientation; Returning — saved state restored; Error — retry card; Loading — card skeleton; Empty — none structurally (stated); Success — full card with moves; Disabled — none beyond loading (stated).
Touch-target row: save and share 44pt minimum each; answer row 44pt; card text read-only with adjacent 44pt controls as minima; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: save and share sit in the reachable band beneath the card; answer row rides above the keyboard; no top-only critical control.
Meaning-group cap: 3 groups (card, moves, reflection) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on save and retry with identical behavior, never decorative.
a11y notes: card text exposed as one readable element with author label per _app-wide-patterns.md §1.1; Dynamic Type to 200% with in-card scroll per §1.2; text contrast 4.5:1 and control contrast 3:1 per §1.3; all controls at 44pt minimum per §1.8.
Entry / Exit points: entry from Home and WF-038; exit by back with save state persisted.
Cross-references: Source UC UC-029, UC-030; Source EI EI-008; Owner F F-050.
