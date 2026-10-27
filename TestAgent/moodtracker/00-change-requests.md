# Change Requests

Proposals to change an upstream layer, written by the skills when they find something missing or wrong. Only the user changes `Status` (open → accepted / rejected). Never delete an item; handled CRs stay as history.

## Change requests

### CR-01 · Three design-direction open questions are answered by the screen layer but still listed as open
Raised-by: ios-screens
Affects: DD-02, DD-04, F-02, F-04, F-16
Status: rejected

- Found while: writing `spec/03-screens/SCR-09-today.md`, `SCR-12-history.md` and `SCR-15-stress-tools.md` against `02-design-direction.md@0.5`, whose "Open questions" section lists three unresolved items.
- Proposal: move the three answers into `02-design-direction.md` and close the open questions there.
- Why rejected (withdrawn by the raiser): `02-design-direction.md@0.5` states that each of the three questions blocks the F-02 and F-04 wireframe, so they are deliberately deferred to the screen and wireframe layers; answering them downstream is the designed flow and needs no upstream edit. The answers live in the screen files: the month and the year are mood-only colour fields (F-16), with energy and stress on the day (`SCR-17`, `SCR-13`); the stress action is offered inline on `SCR-09` after a Tense or Overloaded save, with the full set on `SCR-15`; the state band lives on `SCR-09`, while `SCR-12` carries the colour field, the counts and the period word.
- Impact if accepted: not applicable — no upstream file changes.

### CR-02 · A four-level mood icon family is added to the visual language
Raised-by: ios-app-imagery
Affects: DD-06, DD-01, F-01, F-16
Status: accepted

- Found while: planning the image assets for `spec/04-wireframes/_assets.md`; the user asked for a set of four emotion icons (buồn · bình thường · vui · tuyệt vời) on 2026-10-20.
- Proposal: add an icon family to `02-design-direction.md` — four ink line marks, one per mood level, cut as a transparent template set in `generated-images/mood-icons/` (mood-1-sad, mood-2-uneasy, mood-3-content, mood-4-delighted). The icons are monochrome templates tinted at runtime with `color.mood.1…4`; they sit **beside** the level word on `SCR-04`, `SCR-10`, `SCR-12` and `SCR-14`, so the level is carried by word + shape + colour. Map the icons to the PRD §8 words as Heavy → sad, Unsettled → uneasy, Steady → content, Light → delighted.
- Why it needs the design direction: `02-design-direction.md@0.5` DD-06 says a level is carried by "the word and the shape", and its research record rejects emoji faces used as the scale encoding (`b5_01`, `b4_06`, `b6_01` "Avoid: emoji faces as the mark"); a face family that is a separate template beside the word is a new element in the visual language and belongs in the DD, not added downstream.
- Accepted by the user on 2026-10-20, with the decision that the app keeps the PRD §8 words (Heavy · Unsettled · Steady · Light) and the icons sit beside them as the shape (DD-06). The words are not renamed.
- Applied: `02-design-direction` moved to 0.6 with `TOK-66 · icon.mood.level`; the four level faces live in `generated-images/mood-icons/` as ink-only templates; the mood words in the PRD §8 are unchanged.

### CR-03 · The design direction names three tabs but the inventory maps only two
Raised-by: ios-wireframe
Affects: DD-01, F-01, F-02, F-04
Status: accepted
Decided: 2026-10-23, via CR-07 · E

- Found while: writing the wireframes for `SCR-09` and `SCR-12`; `02-design-direction.md@0.6` "Navigation bet" names "three tabs (Today, History, Tools) plus push for entry detail", but `spec/03-screens/_inventory.md` maps no screen to a "Tools" destination, and no screen file describes a Tools tab.
- Proposal: settle the third tab in the screen layer — either name the screen that hosts the stress tools and the badges as the Tools tab, or drop the third tab and keep two tabs (Today, History) with the tools reached from Today.
- Impact if accepted: `03-screens/_inventory.md` and the affected screen files change; the navigation structure in `spec/05-flows.md` (step 5) depends on this answer and cannot be written without it.

### CR-04 · The default starting tags are named two different ways
Raised-by: ios-wireframe
Affects: F-01, F-05
Status: accepted
Decided: 2026-10-23, via CR-07 · F

- Found while: writing the wireframe for `SCR-03`; the personalization map in `spec/03-screens/_inventory.md` says the default four are "Study, Work, Sleep, People", while `spec/03-screens/SCR-03-context.md` lists the same eight starting tags "exactly as the PRD lists them, in that order" — and the PRD §8 order is Work, Study, Sleep, Exercise, …, whose first four are Work, Study, Sleep, Exercise, not People.
- Proposal: name one canonical list. The simplest reading is that the four defaults are Study, Work, Sleep, People (the inventory's named set) and the eight are offered in the PRD §8 order; the screen file's phrase "in that order" should then be dropped.
- Impact if accepted: `spec/03-screens/SCR-03-context.md` wording changes; the wireframe for `SCR-03` follows.

### CR-05 · A full-screen splash is added before onboarding
Raised-by: design (Figma build)
Affects: `03-screens/_inventory.md` (Splash and onboarding), NFR-05
Status: accepted
Decided: 2026-10-23, via CR-07 · D

- Found while: building the onboarding in Retro Bold on 2026-10-22. The user asked for a full-screen splash visual (SCR-00), but the inventory says "Splash: none … a splash would only delay the first check-in" and "the launch screen itself carries no text and no logo".
- Proposal: add SCR-00 Splash: a full-bleed retro poster (AST-224) with the wordmark and tagline, shown only while the app launches (no extra wait added), and keep the static launch screen as the system's first frame.
- Impact if accepted: `_inventory.md` gets an SCR-00 row and its launch-screen line changes; NFR-05 (time to first check-in) must be re-checked, and the splash must never be held longer than app start-up.

### CR-06 · Plus is sold as two plans: Monthly (with the trial) and One-time
Raised-by: design (Figma build), decided by the product owner on 2026-10-22
Affects: F-08, SCR-19, FBK-11, `01-prd.md` pricing lines
Status: accepted
Decided: applied to the spec text on 2026-10-23 (CR-07 · A)

- Decision: drop the Annual plan. Offer **Monthly $3.99/month with a 7-day free trial** and **One-time unlock $49.99, no renewal**, tagged "Best value". Nothing is pre-selected on first view; the CTA reads "Start the 7-day trial" when Monthly is chosen.
- Design applied: SCR-19 Monthly chosen / Nothing chosen, FBK-11 (Trial started: "Free until 29 Oct · then $3.99/mo"), CMP-R16 PlanOption gains a `Show note` badge (yellow "Best value" on a default row, ink "7-day trial" on the selected row).
- Impact: PRD pricing and SCR-19 spec copy must replace the annual plan and its renewal sentence; StoreKit products shrink to one auto-renewing subscription with an introductory offer plus one non-consumable.

### CR-07 · Figma is the source of truth for twelve spec conflicts
Raised-by: design review (Figma vs spec audit, 2026-10-23)
Affects: F-01, F-04, F-06, F-08, F-10, F-23, SCR-00, SCR-03, SCR-04, SCR-05, SCR-08, SCR-10, SCR-11, SCR-13, SCR-14, SCR-16, SCR-17, SCR-18, SCR-19, `_inventory.md`, `02-design-direction.md`
Status: accepted
Decided: product owner, 2026-10-23: "lấy Figma làm nguồn sự thật"

The audit found twelve places where the spec contradicts itself or the Figma build. The product owner decided that the Figma file "namnl" (Retro Dark) wins every one; the spec text below was rewritten to match.

| # | Topic | Decision (as built in Figma) | Spec changed |
|---|---|---|---|
| A | Plans | Two plans: Monthly $3.99 with a 7-day trial, One-time unlock $49.99 ("Best value"). No annual plan. | PRD §1, F-08, §6, open questions · SCR-19 · WF-SCR-19 · WF-SCR-18 |
| B | What Plus sells | Free, always: check-in on phone, watch and Lock Screen; the month and the year of colours; no account, no ads. Plus adds: comparisons over 90 days and a year · export & backup · more reset tools (beyond Breathe, Ground, Reset walk, Reframe). | PRD F-08, F-09 · SCR-08 · SCR-19 · WF-SCR-19 · DD "Don't" line |
| C | Plus gating | The 90-day and year comparisons, export and the extra resets are Plus. Compare frame 9:559 shows a Plus user; the Free locked state is a design gap to draw (audit group 4). | PRD F-03, F-08 · SCR-13 |
| D | Splash | SCR-00 Splash exists (CR-05 accepted): wordmark + tagline over the poster, shown only while the app starts. | `_inventory.md` |
| E | Navigation | Three tabs: Today · History · Tools (CR-03 accepted). Tools hosts SCR-15; Badges (SCR-16) and Settings (SCR-18) are pushed screens, not tabs (Settings opens from the gear on Today). | `_inventory.md` |
| F | Starting tags | Order Study, Work, Sleep, People, Exercise, Food, Health, Commute; the first four are the defaults (CR-04 accepted). | PRD §8 · SCR-03 |
| G | Level order on screen | Lists run from the best level at the top to the worst at the bottom: Light → Heavy, Charged → Drained, Calm → Overloaded. Stored values stay 1–4. | PRD §8 · SCR-04 · SCR-10 · `_inventory.md` |
| H | When a check-in can save | Save is available on every step; mood alone is a complete entry (matches TIP-10). | WF-SCR-10 |
| I | First save fails | SCR-05 "Not saved yet" with Try again / Back to check-in; the flow does not continue as if saved. | SCR-04 edge case |
| J | Note lengths | Check-in note 500 characters; journal page 2000 characters. Entry detail shows the check-in note (500). | WF-SCR-17 (unchanged numbers, rule stated) |
| K | Badge set | First check-in · First week (7 days with a check-in) · First reset · 25 check-ins · Five light days · Ten resets · A full month (a check-in on every day of a month) · 100 check-ins. Earned and Still ahead are listed separately. | PRD F-06, §8 · SCR-16 · WF-SCR-16 |
| L | Voice audio | Dictation only; the audio is always discarded, there is no "Keep audio" control. | PRD F-23, NFR text · SCR-11 · WF-SCR-11 |

- Risk noted with the decision: "Five light days" rewards an outcome (feeling Light), which the PRD constraint "badges reward behaviour" warned against; kept by decision, wording must never imply a failure on other days.
- Risk noted with the decision: B puts export behind Plus, reversing DD's "never hide the export behind Premium"; the record itself still stays free to view.

### CR-08 · Function gaps and differences resolved with Figma as the source of truth
Raised-by: design review (audit group 3, 2026-10-23)
Affects: SCR-04, SCR-05, SCR-07, SCR-09, SCR-10, SCR-12, SCR-13, SCR-14, SCR-15, SCR-16, SCR-17, SCR-18, SCR-19, SCR-20, SCR-21, SCR-22, SCR-23, SCR-24, SCR-27 and their wireframes
Status: accepted
Decided: product owner, 2026-10-23

- **Drawn in Figma (the spec already asked for them, built with existing components):** Settings export marked "Plus ›" (Plan-row value style) · Compare Free state with a locked 90-day bar (LockChip from CMP-R19) · tag rename via iOS context menu + alert (FBK-14, FBK-15) · "See the October recap ›" text link on History · Badges entry from the Today avatar with a new-badge dot · earned-badge detail sheet (CMP-R21, FBK-16) · "Continue free" text action on every paywall · Entry-detail photo thumbnail and read-only past-day habits · SCR-08 handover line · SCR-06 "Next: today at 21:00" · watch first launch works offline · SCR-27 board subtitle corrected.
- **Retired:** FBK-06 (fifth-tag popover) and the CMP-R22 Popover `Kind=Limit` variant — the count line on SCR-03 is the single limit treatment.
- **Already present:** photo remove on SCR-11 (✕ on the photo).
- **Spec follows Figma:** All set? step (SCR-04) · whole-screen Not saved (SCR-05) · Continue saves the after-level (SCR-07) · header avatar + gear, time in the band (SCR-09) · in-place edit, filled day block, level marks (SCR-17) · Saved screen then glance (SCR-21) · time left only (SCR-15, SCR-22) · inline "Or try" list and Slower/Normal/Faster (SCR-15) · Not-enough-days keeps What lifts you (SCR-14) · full-screen paywall with AST-280, check-only chosen mark (SCR-19) · Delete inside Your data, mascot card (SCR-18) · mascot on Recap (SCR-20) · systemSmall opens the app (SCR-23) · Pixels widget fixed to the month (SCR-24).
- Each screen file carries a "Design decisions from Figma (CR-08)" section; each wireframe points to it.

### CR-09 · Missing states drawn (audit group 4)
Raised-by: design review (audit group 4, 2026-10-23)
Affects: SCR-01…SCR-27 (see each screen's "States drawn or dropped" section)
Status: accepted
Decided: product owner, 2026-10-23

- Drawn on iPhone: Recap Year / Empty / Error; Compare Loading and a period "Not recorded"; Insight Loading / Error; Tools no-reading and Live-Activity-off; Badges Error; Entry detail No entry (rebuilt to the spec) and Photo missing; Settings Exporting; Paywall One-time chosen; Goal nothing chosen; All set? with a skipped scale; Reminder set; First reset Paused and Haptics off; FBK-17 habit removed.
- Largest text: Welcome supporting line restored; Today, Check-in, History and Badges adapted. New component variants: CMP-R02 WeekStrip Size=Largest text is now a day list; CMP-R18 BadgeRow gains Size=Largest text (Earned/Locked).
- Boards: Watch check-in Empty; Watch breathe Ready / Stopped early / Haptics off / Always-On; Check-in widget placeholder + couldn't save; Pixels widget 0 days / placeholder / couldn't load; Live Activity paused / placeholder; Siri ambiguous / couldn't save / hand-off; Share loading / error / unsupported / photo.
- Dropped (spec edited): SCR-01…03 loading/error, SCR-08 not-saved and plans-error, SCR-11 draft-restore loading.

### CR-10 · Copy follows the Figma build (audit group 5)
Raised-by: design review (audit group 5, 2026-10-23)
Affects: SCR-01…SCR-09, SCR-13, SCR-15, SCR-18, SCR-21, `_inventory.md`, WF-SCR-18
Status: accepted
Decided: product owner, 2026-10-23

- Every screen whose words differed from the spec now carries a "Copy as built (CR-10)" section quoting the Figma strings; those strings win over older slot examples in the wireframes.
- One exception fixed in Figma instead: Today Empty used "No entry yet / No check-ins yet today"; the app-wide vocabulary (PRD §8) is "Not recorded", so it now reads "0 check-ins · Not recorded yet today".
- Canonical names: Settings row "Replay the intro"; SCR-18 is a pushed main screen (gear on Today), not a system screen; declining the reminder is "Not now" (no "No reminder" tile).

### CR-11 · Light mode and largest text cover every main screen (audit group 6)
Raised-by: design review (audit group 6, 2026-10-23)
Affects: every iPhone SCR (00–20), `02-design-direction.md` theming, CLAUDE.md per-screen checklist
Status: accepted
Decided: product owner, 2026-10-23

- Light: every main iPhone screen has a "(Retro Light)" frame in Figma Section 13 (31 frames: SCR-00…SCR-20 main states). Built from the dark frame by swapping component `Theme=Light` variants and rebinding every paint from the **MT Retro** collection to the same-named variable in **MT Retro Light**; raw neutrals follow their background. The Figma plan allows one mode per collection, so the two themes stay two collections with identical variable names — in code they map to one asset-catalog colour with Any/Dark appearances.
- Light additions: `color/block/violet`, `color/status/error`, `color/status/error-text` now exist in MT Retro Light.
- Splash (SCR-00) is image-led and identical in both themes. Watch, widgets, Live Activity and Siri boards follow the system and are documented in dark only.
- Largest text: every main iPhone screen has a "Largest text (AX adapted) · full scroll" frame under its default (text ≤20 pt ×1.6, larger ×1.3; rows and pills grow, chips wrap, 2-up figure cards stack, segmented labels cap at 20 pt). Component variants carry the AX layout where a component changes shape (WeekStrip, BadgeRow).

### CR-12 · First-visit tips (TipKit) and other design-only additions get a spec home (audit group 7)
Raised-by: design review (audit group 7, 2026-10-23)
Affects: SCR-09, SCR-10, SCR-12, SCR-14, SCR-15, `_inventory.md`, `00-registry.md`
Status: accepted
Decided: product owner, 2026-10-23

- **TIP-01…TIP-10** (Figma Section 14) are first-visit tips built on TipKit: `.popoverTip(tip, arrowEdge:)` plus a custom spotlight overlay (scrim bg/app 62 %, hole = target bounds + 8 pt, radius + 8). Today 1–3 (`TipGroup(.ordered)`), History (hold a day), Insight (What lifts you), Tools (pace), Check-in 1–4. Each tip shows once (`MaxDisplayCount(1)`), "Got it" dismisses; Settings › "Replay the intro" also resets the tip datastore (`Tips.resetDatastore()`).
- Tip copy (title, body and both actions) is quoted in the tips table of `03-screens/_inventory.md`; tips never block a primary action and never appear during onboarding.
- Registry: `00-registry.md` was regenerated by script (ios-trace unavailable) — file versions refreshed; SCR-00, CR-05…CR-12 and TIP-01…TIP-10 added.

### CR-13 · The spec is synced down from the built Figma file
Raised-by: product owner (2026-10-23)
Affects: 01-prd, 02-design-direction, 03-screens/_inventory, 03-screens/_components, SCR-00…SCR-27, _assets, WF-SCR-00…WF-SCR-27
Status: accepted
Decided: 2026-10-23 — the product owner: "Tôi đã thiết kế và sẽ áp dụng bản trên figma, tôi cần bạn sửa lại spec để đồng bộ" — every design and function in the Figma file is written into the spec, and a screen may be several state screens laid out as columns.

- Found while: auditing the twelve earlier sync decisions (CR-05…CR-12). The build had moved ahead of the written direction: an ink ground with a paper light appearance, a cream/ink primary control, coral/yellow/violet/sky/mint blocks, Big Shoulders Display + DM Mono + DM Sans, 28 pt cards, retro faces beside every level word, one mascot, level discs sized by level, three tabs, 16 feedback surfaces and 10 first-visit tips. `02-design-direction.md@0.7` still described a cream-ground, orange-led, mascot-free direction, and the palette did not match any variable in the file.
- Applied: `02-design-direction.md` rewritten to 1.0 from the file (palette and variables read node by node, four colour tokens the build does not define deprecated, `TOK-67`…`TOK-70` added); `SCR-00` splash written as a screen and as a wireframe; every screen and wireframe now carries a `## States drawn (columns, left→right)` table read from the file; the component catalogue (`03-screens/_components.md`) lists 42 sets and 6 single components; `_assets.md` remapped to the build palette and now defines `AST-224` and `AST-280`; the research batch `b10-figma-build` replaces the deleted photo boards.
- Applied in the file on 2026-10-23 (the same decision, second half): the 30 unused text styles (`A/*`, `B/*`, `C/*`, `Pop/*`) deleted, the four hidden `Option · No reminder` layers deleted, the three duplicate component ids renamed (`CMP-R44`, `CMP-R45`, `CMP-R46`), the `MT Space` collection created with `space/4`…`space/48`, `radius/control` and `color/border/subtle` added to both colour collections, and 3 923 raw gaps, paddings, radii and block colours bound to those variables with no value changed.
- Also on 2026-10-23, by the same instruction: the product name changed from "Moodtracker" to **DUOMOOD** — all 24 text layers in the file and 63 strings in the spec.
- Standing rule from this CR, for every later change:
  1. **Appearance goes Figma → spec.** A colour, type style, radius, asset, component or state that exists in the file is written into the spec; the spec never invents a visual value the file does not have.
  2. **Behaviour goes spec → Figma.** An edge case, error path, haptic, Reduce Motion rule or accessibility commitment lives in the spec first; the file then draws the state for it.
  3. **A change on one side bumps the other the same day.** A file edit that alters a screen state re-opens that screen file (`status: review`, version +0.1); a spec edit that changes what a screen shows asks for the frame in the file.
  4. **Closed questions.** The earlier open items are settled by this rule: releases F-06/F-21/F-22/F-23 are MVP; the fifth face stays as spare art in `CMP-R00`; `CMP-R28 LevelMark` keeps its single `Level` property; what cannot be bound stays raw and is recorded in the direction's spacing section.
- Impact: every earlier approved file is `review` again and needs the user's approval; the wireframes for steps 5–7 (flows, logic, roadmap) can now be written against one consistent source.

### CR-14 · The first check-in and the reminder alert follow what the build can draw
Raised-by: product owner (2026-10-23), while the onboarding was coded against the file
Affects: FR-015, FR-027, FR-213, SCR-04.B01, SCR-06.B02, PH-02.T07
Status: accepted
Decided: 2026-10-23 — the product owner: "Sửa lại spec theo figma"

- Found while: implementing PH-01…PH-07 in SwiftUI and checking the code against `06-logic/FR-onboarding.md@0.1`.
- Scale steps: the file draws the mood, energy and stress steps with no commit; "Save check-in" appears only on All set?. FR-015 required it on every scale step. Applied (CR-13 rule 1, the file wins on what a screen shows): FR-015 and its AC2/AC3, `SCR-04.B01` and `PH-02.T07` now state that the scale steps carry no commit and mood alone is saved from All set? after two "Not now".
- Reminder alert: FR-027 and FR-213 asked for the app's own title and body inside the iOS notification alert. iOS gives an app no way to set either, so the requirement could not be met. Applied: both FRs and `SCR-06.B02` now state that the alert is the system's own and that the promise ("One reminder a day." / "Nothing else. We'll ask iOS once.") is made on `SCR-06` before it, as already drawn.
- Impact: `FR-onboarding` 0.2, `FR-feedback` 0.2, `SCR-04` 0.9 and `SCR-06` 0.6 are `review` again; registry titles for FR-015, FR-015.AC2 and PH-02.T07 updated by hand.


### CR-15 · Conflicts found while writing the implementation plans are resolved in the spec
Raised-by: product owner (2026-10-23), while the implementation plans were written against the spec
Affects: FR-042, FR-051, FR-059, FR-069, FR-077, FR-082, FR-086, FR-097, FR-098, FR-101, FR-129, FR-130, FR-133, FR-136, FR-143, FR-147, FR-154, FR-158, FR-160, FR-181, FR-190, FR-192, FR-202, FR-213, FR-224, FR-232, FR-233, FR-235, FR-248, FR-261…FR-270, DM-01, DM-02, DM-09, FL-08.E05, FL-09.E03, FL-09.E04, SCR-09, SCR-10, SCR-11, SCR-12, SCR-14, SCR-15, SCR-17, SCR-21, SCR-22, SCR-23, SCR-26, SCR-27, WF-SCR-09, WF-SCR-11, WF-SCR-18, WF-SCR-23, WF-SCR-27, TIP-01…TIP-10, PH-24, PH-39.T04
Status: accepted
Decided: 2026-10-23 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: writing the implementation plans for the MVP phases against `06-logic/*@0.1`, `05-flows@0.1` and the screen files. Twenty-six conflicts were listed, each with a proposal. CR-13 rule 1 still holds: no visual value is invented. Where a change alters what a drawn frame prints, the frame is named below and needs its text updated in the file (CR-13 rule 3).
- Applied, scope and release:
  - (1) FR-097: the Live Activity is F-12 (v1.1). In the MVP the "Keep on Lock Screen" row is hidden. FR-158 and `SCR-15.B03` say the same.
  - (6) `SCR-17.B04`: the prompt and the photo come from JournalPage (DM-09, v1.1). In the MVP the note card shows the check-in note alone.
  - (26) `PH-39.T04`: the export part runs with PH-49 (v1.1). The deletion tests stay in the MVP. Nothing is renumbered.
- Applied, behaviour aligned to the governing FR:
  - (2) FR-098.AC2: after a short session the level words are drawn but disabled, and nothing is asked or stored. The threshold stays "under ten seconds", as in the drawn note "Under 10 seconds we don’t ask how you feel." and in FR-132.AC3.
  - (3) FR-181: with no stress reading the proposal is Breathe (FR-091.AC2). Ground, the last reset used, stays in the list.
  - (5) `SCR-14` edge cases: the threshold block replaces the score block only (FR-076.AC2). The milestone line (FR-178) is recorded on `SCR-14` as spec-level. **It needs a frame in Figma.**
  - (9) FR-160: erasing everything removes entries, journal pages, badges and sessions. It keeps the habits, reminder, goal, profile and onboarding flag (FR-114.AC3).
  - (15) FL-08.E05: "Great" stays on the paywall's Plus active state (FR-120, FR-211). Only from the export gate does it return to the caller, and the export then resumes (FR-113.AC2).
  - (17) WF-SCR-09.S-loading: the check-in stays tappable while the store opens (FR-230).
  - (20) FR-213.AC2/AC3: `SCR-06` shows its set state ("Continue") or its denied state ("Continue anyway"), as in FR-028 and FR-029.
  - (22) FR-224.AC1: the limit line appears only after a fifth tap. With four chosen the line reads "4 of 4 chosen" (FR-011.AC2).
  - (23) FR-130, FR-133, FR-190 and `SCR-22`: the session runs for the length the offer passes, 30 s Breathe by default. The drawn complication "Breathe · 60 s" stands for a 60-second session.
- Applied, references corrected:
  - (4) FR-202.AC2 cites FR-216.
  - (21) FR-154 traces FL-02.E06, checked in `05-flows`. The PH-24 "Read before coding" list now names FL-02.E06 too.
- Applied, copy added or defined:
  - (7) "Share your year": the year title of the History share preview (FR-069, FR-233.AC3, `SCR-12.B05`). It is not used on the recap, whose share block draws its own copy. "This month couldn’t be read" went to the Month-view counterpart of "This week couldn’t be read" on Insight (`SCR-14`, FR-077 edge case, FR-235.AC3), not to History. The History field's error is already drawn as "Your entries couldn’t be read", and replacing drawn copy would break CR-13 rule 1.
  - (8) FR-086.AC3: the count line is the recorded-days line of each period block, as drawn on `SCR-13` ("6 recorded"). "N days recorded" is not printed on that screen.
  - (16) FR-042.AC4: "About the same as last week" (also in the `SCR-09` copy).
  - (19) The "New tag" alert: title "New tag", placeholder "Name", actions "Add" / "Cancel". It is in FR-051, FR-051.AC4 and `SCR-10.B03`.
- Applied, data model (11):
  - DM-01: `updatedAt` added; the watch merge keeps the later `updatedAt` (FR-128). `createdAt` and `source` already existed; `source` now reads phone · watch · widget · intent · share.
  - DM-02: the `colour` string field is removed. The day colour is derived from `mean`.
  - DM-09: `photoCaption` and `isDraft` added.
  - Storage: file protection is `completeUntilFirstUserAuthentication`.
- Applied, platform limits:
  - (12) FR-059, FR-232.AC3, `SCR-11` and WF-SCR-11: `PhotosPicker` needs no permission. "Photo access is off" is kept only as the fallback when the picker is unavailable or restricted.
  - (13) FR-147, FR-192, FR-248, `SCR-27` and WF-SCR-27: an extension cannot know the source app. Labels read "SHARED TEXT" / "SHARED LINK" / "SHARED PHOTO". The error reads "This item couldn't be read.", followed by the existing "Copy it, then paste it into today's note." because the copy action stays. **The `SCR-27` frames need the text updated ("FROM NOTES", "Notes didn't…").**
  - (14) WF-SCR-18: the reminder row pushes `SCR-06` with the four times (DM-08, FL-08.E07). No system time picker is used.
  - (24) FR-143, FL-09.E04 and `SCR-26`: every App Shortcut phrase contains the app name ("Log my mood in DUOMOOD"). The follow-up prompt is the app's dialog, but Siri may word it its own way. **The board's utterance labels need the text updated.**
  - (25) No public API:
    - FR-130.AC3: haptics-off detection is dropped and the ring always paces the session. The drawn "Haptics off" state is not shown.
    - FR-136, `SCR-23` and WF-SCR-23: the widget plays no haptic.
    - FR-129, FL-09.E03 and `SCR-21`: the watch hands off through Handoff ("Continue on iPhone").
    - FR-101: the activity goes stale at ten minutes and is cleaned up on the next activation of the app.
- Applied, tips (18): FR-tips, the `_inventory.md` tips note, FR-082 and `SCR-14.B05` drop `MaxDisplayCount(1)`. A tip counts as seen only when it is dismissed through its action or when its target is used. Leaving the screen does not count. On the check-in tips, "Open today" only dismisses. CR-12 itself is left as history.
- Applied (10), after review: FR-060.AC1 wins — Save on an empty page writes nothing and the page stays open. FR-232.AC1 now says the same ("Save" writes nothing and keeps the page open).
- Applied (27), after review: FR-045 offered "the user's own reset" while FR-180.AC1 pushes Breathe. FR-045 now offers the reset matched to the level — Breathe at the slower pace — the same rule as FR-091/FR-180.
- Impact:
  - Now `review` (+0.1):
    - Logic: FR-tools 0.2, FR-surfaces 0.2, FR-navigation 0.2, FR-platform 0.2, FR-feedback 0.3, FR-capture 0.2, FR-states 0.2, FR-insight 0.2, FR-history 0.2, FR-tips 0.2, data-model 0.2.
    - Flows and roadmap: 05-flows 0.2, 07-roadmap 0.2.
    - Screens: `_inventory` 0.6, SCR-09 0.8, SCR-10 0.9, SCR-11 0.6, SCR-12 0.7, SCR-14 0.8, SCR-15 0.7, SCR-17 0.6, SCR-21 0.7, SCR-22 0.6, SCR-23 0.6, SCR-26 0.5, SCR-27 0.6.
    - Wireframes: WF-SCR-09 0.5, WF-SCR-11 0.5, WF-SCR-18 0.6, WF-SCR-23 0.4, WF-SCR-27 0.4.
  - Registry rows updated by hand:
    - Titles: FR-059.AC3, FR-082, FR-130.AC3, FR-147.AC1, FR-160.AC1, FR-181.AC2, FR-213.AC3, FR-261…FR-270.AC1.
    - Trace: FR-154.
    - Added: FR-042.AC4 and FR-051.AC4.
    - File versions refreshed.
  - Figma follow-ups: the `SCR-14` milestone line frame, the `SCR-27` labels and error text, and the `SCR-26` utterance labels.

### CR-16 · The onboarding track and the splash ring are read again from the file
Raised-by: verification of commits `09e24c7` and `517c4d0` against Figma (2026-10-23)
Affects: FR-005.AC3, SCR-00.B03, WF-SCR-00, WF-SCR-02, WF-SCR-03, WF-SCR-05, WF-SCR-06, WF-SCR-07, WF-SCR-08, `03-screens/_inventory.md`
Status: accepted
Decided: 2026-10-23 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: checking two spec commits made from a code audit. Both described the file wrongly.
- Track: the commits said the top bar draws a 13-segment track with one segment filled per sub-step. The file draws one continuous bar (`CMP-R25 ProgressBar`, 188 × 4 pt, radius 2, `color/surface/raised` ground, a `color/block/cream` Fill rectangle) with no segments; the frames are named "Track · step n of 13". Applied: FR-005.AC3, the inventory progress line and the six onboarding wireframes now say one continuous bar filled to n/13 at sub-step n, no number.
- Splash ring: the commits said a cream half-ring (`TOK-10`) with a 1 pt ink outline. The file (`39:503` dark, `55:17971` light) draws a 4 pt ink half-arc `#161616` over a full ring of `#1616162E`, identical in both appearances. Applied: `SCR-00.B03` and `WF-SCR-00` now state that; the app's `SplashView` loader draws `TOK-09` ink in both appearances.
- Figma to fix (S→F): every "Track · step n of 13" instance keeps the same Fill width of 58 pt (≈ 4/13), so the drawn fill does not follow the step its name gives; set Fill to round(188 × n / 13) on each.
- Impact: SCR-00 0.2, WF-SCR-00 0.2, WF-SCR-02/03/06/08 0.4, WF-SCR-05/07 0.5 are `review`.

### CR-17 · Plan 01's four unspecified edges are written into the onboarding layer
Raised-by: implementation of `.plans/20261023-01-onboarding-gaps.md` against Figma (`39:1520`, `39:1520` neighbours) and `06-logic/FR-onboarding.md@0.2`
Affects: FR-003.AC2, FR-003.AC4, FR-022.AC3, FR-026.AC3, FR-027.AC3, SCR-05, WF-SCR-05, SCR-06, WF-SCR-06
Status: accepted
Decided: 2026-10-23 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: implementing the plan; four behaviours had no requirement, and one drawn frame contradicted a requirement.
- The denied reminder column draws no status line. `39:1520` carries headline, support, banner, `Open`, the four times, "Continue anyway" and "Turn on later in Settings" — there is no "Next: …" line, while FR-026 said the step states the next occurrence. Appearance follows Figma: FR-026.AC3 now says the line is not drawn in the denied state, and `ReminderStep` hides it there.
- The month-unavailable copy. The plan invented "This month can't be shown right now."; the spec only said the field "states that the month is unavailable" and the file has no such frame. Adopted as the drawn copy in FR-022.AC3, `SCR-05` and `WF-SCR-05.S-error`.
- A failed `scheduleDaily` after an allow. FR-027 covered the refusal but not a thrown schedule. FR-027.AC3 now says the step returns to its default state, keeps the commit, stores no denial and logs the failure — storing a denial would make FR-027.AC1 and FR-213 false.
- The unreadable store on a first run. FR-003.AC1 sent every first run to `SCR-01`, `SCR-00`'s edge sends the same start to `SCR-09` in error. The edge wins: FR-003.AC4 added, and FR-003.AC2 now says the tab is Today on that path whatever `app.lastTab` holds, so the error surface is the one drawn.
- `SCR-06`'s edge line said the banner reads "Reminders are off in iOS Settings"; FR-029, `39:1520` and the built copy use the title "Reminders are off" with the body "Notifications are turned off for DUOMOOD in iOS Settings." The edge line is corrected.
- Impact: FR-onboarding 0.3, SCR-05 0.6, WF-SCR-05 0.6, SCR-06 0.7, WF-SCR-06 0.5 are `review`.

### CR-18 · The platform layer records what the store learnt while slice 1-5 were built
Raised-by: implementation of `.plans/20261023-02-platform-data.md` against `06-logic/data-model.md@0.2` and the spec ACs
Affects: DM-01, DM-02, DM-05, DM-07, DM-10, FR-161
Status: accepted
Decided: 2026-10-23 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: building the schema, the repositories and the onboarding write path; five stored shapes had no spec row, and one AC could not hold without a launch backfill.
- DM-01: the note is stored non-optional (empty means none); `source` stores the raw `EntrySource` string, whose phone value is `iphone`; the entry `id` is its own `localId`, so the two rows carry the same value.
- DM-02: the nearest level is stored as its raw value (`level`, 1…4) and the word is resolved at read, matching `DaySummary.level`.
- DM-05: a removed habit is a soft delete — `removedAt` added, "at most five habits" now reads "at most five live habits"; the row and its ticks stay so past days keep their names.
- DM-07: `progress` is a cache written by the repository and recomputed by the badge service on every read; a full month's threshold is the month's own length, so a fixed per-badge number cannot express it.
- DM-10: `seconds` (active seconds, pauses excluded) and `completed` added — the result's "8 seconds" and "no completion is claimed by a stop" had no field.
- FR-161.AC3 added: a store that already holds entries while the log holds no `first_checkin_saved` gets the event once at the next launch, so AC1 holds for records written before this layer existed. The logger dedupes on the file, so the launch call is safe.
- Also fixed while editing: the duplicated "Given Given / When When / Then Then" prefixes in the acceptance criteria.
- Impact: data-model 0.3 and FR-platform 0.3 are `review`.

### CR-19 · Today is read again from the Figma build while plan 03 is built
Raised-by: implementation of `.plans/20261023-03-today.md` against Figma (`39:1757`, `40:6425`, `10:6401`) and `06-logic/FR-capture.md@0.2`
Affects: WF-SCR-09 (R1, R5, day-mark, week-cell), FR-042
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: building SCR-09. The wireframe describes a white band with one blended-colour disc and week cells filled with each day's blended colour; the file draws something else.
- Band (`CMP-R01 StateBand`): the whole card is filled with the nearest level's mood colour (`color/mood/*`), carries the level's mascot pose (`CMP-R24`, 156 pt, trailing) and a 44 pt ↗ control in ink; empty, loading and error use `color/surface/raised`, the error adds a 2 pt `color/status/error` outline. Appearance follows Figma: R1's surface and the day-mark slot are corrected.
- Week (`CMP-R44 WeekCell`): a recorded day is the nearest level's face (`CMP-R00`) on a cream chip; today is ringed in `color/text/primary`; an empty or upcoming day is a dashed `color/text/secondary` ring at 55 %. The week-cell slot is corrected.
- Delta: FR-042 named the sentences but not the rule. The baseline is the mean of the day-means of the previous seven days that hold an entry; a change of ±0.3 or more reads steadier or heavier, anything smaller reads "About the same as last week"; no recorded day before today means no sentence.
- Impact: WF-SCR-09 0.6 and FR-capture 0.3 are `review`.

### CR-20 · History and the day screen are read again from the Figma build while plan 05 is built
Raised-by: implementation of `.plans/20261023-05-history-entry.md` against Figma (`9:285`, `41:11943`, `41:12140`, `55:15531`, `55:15630`) and `06-logic/FR-history.md`
Affects: SCR-12.B01, SCR-12.B04, SCR-12.B05, SCR-17.B02, SCR-17.B05, FR-062, FR-063, FR-064, FR-069, FR-072
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: building SCR-12 and SCR-17. The file and the spec disagree on a few points, or one of them is silent.
- Share (SCR-12.B05): the entry point is the round share button in the header, as drawn, not a text action after the week goal. Appearance follows Figma.
- Count highlight (SCR-12.B04): Figma draws no highlighted state. The tapped count chip fills cream and its days carry the same cream ring as today; tapping again clears it.
- Loading, thin and error states (SCR-12.B01): the Figma frames hide the counts or the field; the build keeps the field and the counts as FR-062/063/064 require, because behaviour follows the spec. The largest-text state keeps the field below the list of recorded days.
- Week goal glyph: the layer is named `slider.horizontal` but draws a chevron; a chevron is used.
- SCR-17 header: the trailing ellipsis button is not built, because no content for its menu is specified anywhere.
- Edit in place (SCR-17.B05): Figma draws edit mode with the rows unchanged. Tapping a row (or "Edit day") opens that entry's mood, energy and stress as chips inside its own row; tapping an energy or stress chip that is already chosen clears it. A day with no reading gains one draft reading at 12:00 (or now, for today).
- Failed delete (FR-072): no copy exists for a deletion that cannot be committed. The row returns to its place with an error haptic and no toast until copy is written.
- Impact: SCR-12 0.8 and SCR-17 0.7 are `review`.

### CR-21 · Insight and Compare are read again from the Figma build while plan 06 is built
Raised-by: implementation of `.plans/20261023-06-insight-compare.md` against Figma (`9:383`, `9:4077`, `41:13384`, `55:15120`, `9:559`, `55:13957`, `55:14929`) and `06-logic/FR-insight.md`
Affects: SCR-13.B01, SCR-13.B03, SCR-14.B01, SCR-14.B03, SCR-14.B04, FR-077, FR-081, FR-083, FR-085
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: building SCR-14 and SCR-13. The file and the spec disagree on a few points, or both are silent.
- Difference words: one rule for every metric, current minus basis, both rounded to one decimal; a gain of 0.3 or more, 0.1 to under 0.3, under 0.1 either way, a loss of 0.1 to under 0.3, a loss of 0.3 or more. Mood reads "Steadier / A little lighter / About the same as / A little heavier / Heavier"; energy "More charged / A little more charged / About the same as / A little lower / Lower"; stress, where lower is better, "Calmer / A little calmer / About the same as / A little more tense / More tense". In Compare the phrase starts lower-case after the dash.
- Comparison arrow: ↗ when the period is better, → when about the same, ↘ when worse; the file draws only ↗.
- Month threshold: the copy follows the week's with "month" in place of "week" ("Three days make a month readable; you have 2. …"), and the block draws three dots, one per day the rule asks for; the week keeps its seven.
- Press and hold the score, or tap a Compare bar: a popover (CMP-R22) prints the exact value to two decimals over the entry count ("9 entries") on Insight or the day count ("6 days") on Compare. No frame draws it.
- Health off: the file hides the two figures; the build keeps them as FR-081 requires and adds the line and "Settings" under them. Before Health was ever read the figures read "—" with "0 days".
- Insight error: the file hides the blocks; the build keeps the last read under the message, as FR-235.AC3 asks.
- Energy in Compare: no frame draws it. Its bars and difference card use `color/block/sky` like stress, and its gap note ends "never counted as Drained".
- Scale key highlight: no frame draws it. The tapped key fills cream; tapping again clears it.
- Health glyphs: the moon and footprints in the sleep and steps cards are exported from the file as `Glyphs/health-sleep` and `Glyphs/health-steps`; they are not in `_assets.md`.
- Health permission (purpose string, approved by the product owner 2026-10-24): "DUOMOOD reads your sleep and steps to show them beside your mood. Nothing is written to Health." The app target carries `com.apple.developer.healthkit` read-only.
- Impact: SCR-13 0.8 and SCR-14 0.9 are `review`.

### CR-22 · Stress tools are read again from the Figma build while plan 07 is built
Raised-by: implementation of `.plans/20261023-07-reset-tools.md` against Figma (`9:461`, `55:15231`, `55:21930`, `9:4187`, `41:13588`, `55:15264`, `9:4239`, `41:13654`, `10:6922`, `55:20454`, `55:20553`, `39:1189`, `39:1115`) and `06-logic/FR-tools.md`
Affects: SCR-15.B01, SCR-15.B02, SCR-15.B04, SCR-07, FR-091, FR-092, FR-098
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: building SCR-15 and moving the onboarding reset (SCR-07) onto the shared session runner. The file and the spec disagree on a few points, or both are silent.
- Match line: every level reads "Matched to <level>" ("Matched to Calm", "Matched to Mild", "Matched to Overloaded"), following the drawn "Matched to Tense".
- Proposal line: a paced reset states "<length> · <pace> pace" ("30 seconds · normal pace"); an unpaced reset states its length and its one line ("60 seconds · 5-4-3-2-1 with your senses"). With no reading, "30 seconds · a good first reset" stays until a pace is chosen in that visit.
- Change line: one level lower reads "a little calmer", two or more "much calmer", the same level "about the same", any level higher "a little more tense". The file draws only the calmer case, with its arrow; the other cases carry no arrow.
- Lengths are spelled out with a singular unit when it is one ("1 minute", "8 seconds").
- Stopped early: the file (`41:13654`) hides the after-card and "Done — skip it"; the build keeps both, as FR-098.AC2 and SCR-15 0.7 require, because behaviour follows the spec. Disabled level words have no drawn look; they keep the default chip look and are not interactive.
- Close button: the session and result frames draw an `xmark` (CMP-R39) with no behaviour specified; it is not built — "Stop" and the result actions are the exits.
- Pace control and reset rows: the pace is the CMP-R27 filled and outline pills with 24 pt to the rhythm line, and the reset rows are 68 pt with a disc colour per reset, as drawn in both SCR-15 and SCR-07 (`39:1189`, `39:1115`). SCR-07 now uses the same components.
- Lock Screen row: the file draws it on the pick screen; it is shown only in a running session (FR-097), and stays hidden in the MVP.
- Art: the Breathe break-out art (AST-229) and the Reset walk and Reframe disc art are exported from the file; the walk and reframe layers reuse AST-241's name and have no AST id of their own in `_assets.md`.
- Impact: SCR-15 0.8 and FR-tools 0.3 are `review`.

### CR-23 · Badges are read again from the Figma build while plan 08 is built
Raised-by: implementation of `.plans/20261023-08-badges.md` against Figma (`9:1103`, `41:12975`, `55:15406`, `55:17321`, `55:20635`, `55:14225`, `9:4813`, `40:5395`, `9:1195`) and `06-logic/FR-tools.md`
Affects: SCR-16.B01, SCR-16.B02, SCR-16.B03, FR-102, FR-103, FR-104
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: building SCR-16. The file and the spec disagree on a few points, or both are silent.
- Reasons with no drawn copy: Ten resets reads "Finished ten resets", 100 check-ins reads "100 entries saved", A full month reads "A check-in on every day of a month" (from F-06), following "Finished one reset" and "25 entries saved". The long reason is "<reason>. Badges never expire — this one stays with your record."; Five light days keeps the drawn "Five days read Light."
- A full month counts against the current month's length ("19 of 31 days", "12 of 30 days") and is earned only when a whole calendar month has a check-in every day.
- Progress unavailable: the file (`55:15406`) hides NEXT ONE, and the build does too, because no count can be read; the banner glyph is the drawn CMP-R23 one.
- Nothing earned: the file draws three locked rows; the build lists all eight under STILL AHEAD at 0, as the plan and FR-102.AC2 ask.
- Progress bars: the file draws a bar under each locked row and in NEXT ONE; they are built, still with no percentage.
- NEXT ONE medallion: drawn in full colour when something is earned and locked when nothing is, as the two frames draw it.
- Badges are recorded silently when the app becomes active and when Badges opens; a toast is shown only after a saved check-in or a finished reset.
- Art: the eight medallions are exported from the Earned main components (`9:1131` … `9:1187`) as `Badges/badge-*`.
- Impact: SCR-16 0.7 and FR-tools 0.4 are `review`.

### CR-24 · The paywall says what a purchase without a trial, and a one-time purchase, look like
Raised-by: implementation of `.plans/20261023-09-settings-paywall.md` against `06-logic/FR-settings.md`, `03-screens/SCR-19-paywall.md` and the seven paywall frames in Figma
Affects: FR-119, FR-211, SCR-19, WF-SCR-19
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: preparing slice 2 of plan 09. Five strings had no source, and one frame contradicted an AC.
- Monthly without an introductory offer: FR-119 hard-coded the trial wording, so an ineligible user had no line and no commit label. Added FR-119.AC4 with the copy the plan carried: "$3.99 every month from today. Cancel any time in iOS Settings › Subscriptions." and "Subscribe for $3.99".
- One-time purchase receipt: FR-211 described only the trial receipt although the paywall sells a non-consumable. Added FR-119.AC5 ("Plus unlocked" · "Plus is on this Apple ID. Nothing renews." · "$49.99 once") and the same strings in `SCR-19`'s copy block.
- "Terms": Figma draws the word as the tail of the renewal string and only in nothing-chosen and One-time; FR-119.AC1 asks for a link in the Monthly state. `SCR-19` now states that Terms is a control while the Monthly line is shown and that it opens `AppConfig.termsURL` (Apple's standard EULA), which had no home in the spec.
- "Continue free" in Plus active: frame `41:13319` omits it while FR-240.AC3 requires it. Behaviour follows the AC: the text action is drawn in every column.
- Selected row: frame `40:5325` fills the chosen card; `SCR-19` and the wireframe require a check without a fill. Appearance follows the screen file, so the chosen row keeps the ink ground.
- Not built: the wireframe's `record-line` ("3 entries so far") and the AST-05 naming; the screen file and the hero both say AST-280.
- Impact: FR-settings 0.4, SCR-19 0.3 and WF-SCR-19 0.5 are `review`.

### CR-25 · Settings names the one-time plan, the last export and the replayed explanation
Raised-by: implementation of `.plans/20261023-09-settings-paywall.md` slice 4 against `06-logic/FR-settings.md@0.4`, `FR-feedback.md`, and the SCR-18 frames in Figma
Affects: FR-113.AC3, FR-115.AC3, FR-116, FR-261.AC3, SCR-18
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: building the data, plan and replay parts of Settings. Three visible values have no source, and one AC asked for a clear that the plan deferred to the next launch.
- One-time plan row: FR-116 and every SCR-18 frame define only the Free and Monthly rows, so a one-time owner had no note. The value stays "Plus" and the note reads "One-time · no renewal" (the paywall's own one-time wording), added as FR-116.AC4.
- Last export: only "last export never" is drawn. Once an export runs the date uses the same format as the span, as "last export <date>"; FR-113.AC3 now says so.
- Replay: no frame and no title exist. The replay reuses the welcome and free content with its own actions — "Continue" to the second page, "Done" to close, a ✕ closing from either page — never "Start my first check-in", "Not now", "Go to Today" or "See plans", and it writes nothing to the profile. FR-115.AC3 records this.
- Tip reset: FR-261.AC3 requires the datastore to be cleared when the user taps "Replay the intro". The plan deferred it to the next launch; the tap now clears it immediately (`Tips.resetDatastore()`), and the pending flag stays as the launch-time fallback.
- Erase scope stays as plan 09 states (entries, their tags, the day summaries). Journal pages do not exist in this build, so the confirm's "entry, note and photo" promise holds; plan 13 owns the wider erase of FR-160.
- Impact: FR-settings 0.5 and SCR-18 0.3 are `review`.

### CR-26 · The milestone line is named before any frame draws it
Raised-by: implementation of `.plans/20261023-06-insight-compare.md` slice 4 against `03-screens/SCR-14-insight.md@0.8`
Affects: FR-178, SCR-14
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: drawing the line FR-178 already required. `SCR-14:115` records that the line is spec-level and no frame draws it, and no screen carries a sentence for it.
- The line reuses the badge's own drawn words rather than a new sentence: the badge name from `SCR-16` ("First week") followed by its reason ("7 days with a check-in"), in the same order the badges sheet prints them. It sits under the score block only while the visible period earned a badge, carries a chevron, and pushes `SCR-16` with that badge open on the stack that holds Insight.
- Only the most recently earned badge of the period is named; a failed badge read draws no line and leaves the read untouched.
- Figma follow-up (S→F): `SCR-14` needs the milestone-line frame; until it exists the line follows the badge rows' own typography.
- Impact: FR-navigation 0.3 is `review` (AC not changed, the line's form is recorded in `SCR-14`).

### CR-27 · The watch and widget boards are audited against their screens
Raised-by: design check before `.plans/20261023-10-watch-widget.md` slice 0 (watch + widget targets)
Affects: SCR-21, SCR-23
Status: accepted
Decided: 2026-10-24 — the product owner: "Cứ chủ động sửa spec theo đề xuất. không cần hỏi"

- Found while: reading every node of the two boards in Figma (`9:1348`, `9:1492`) against `SCR-21`, `SCR-23` and the plan's copy. Colours, type and copy otherwise match the tokens exactly (`BlockYellow #f7c948`, `BlockSky #a8dceb`, `BlockMint #9be3b6`, `Surface #262626`, `SurfaceRaised #303030`, `BgApp #161616`, `ActionFill #f3ebdd`, `StatusErrorText #ff8a94`).
- Capitals: `SCR-21:165` said only the Energy step sets its four words in capitals. Every level word on the watch board (both the glance and all three steps) carries `textCase: UPPER`, so the parenthetical is wrong — all of them render in capitals. The copy list keeps the words in sentence case, as everywhere else in the spec.
- Lock Screen circular: the frame draws the level's face over a "+"; the copy list recorded only "+". Copy completed.
- Defects fixed in Figma: the first-launch and empty glance carried a "Tense" level mark although neither state has a level (a drawn value that does not exist; `SCR-21` already forbids "an empty mark"); the medium quick log set "Unsettled" at 11 pt while its three siblings are 12; the Energy step's screen frame was named "Watch · Stress 3/3".
- Open: the empty glance's "Not recorded" cannot fit the 180 pt content column at 44 pt and is clipped in the frame today. The treatment is a separate decision (CR-28).
- Impact: SCR-21 0.8, SCR-23 0.9 are `review`.

### CR-28 · The empty glance cannot hold "Not recorded" at 44 pt
Raised-by: design check of `SCR-21` item 8 against the 180 pt content column
Affects: SCR-21
Status: accepted
Decided: 2026-10-24 — the product owner chose A: "44 pt, two lines"

- The watch is 208 pt wide with 14 pt padding, so the glance column is 180 pt. "NOT RECORDED" set at 44 pt ExtraBold measures 222 pt and is clipped in the frame today (`Now` is 222 wide inside a 180 body), so the build cannot copy the frame as drawn.
- The board already draws the same words twice at a size that fits: `SCR-23`'s systemSmall not-recorded widget sets "NOT RECORDED" on two lines at 28 pt on a 170 pt canvas, and the watch's own saved state sets "Saved" at 28 pt.
- Options: (A) keep the 44 pt hero and let the two words wrap onto two lines — 80 pt of the 138 pt body, no mark; (B) set the empty word at 28 pt on two lines, matching the widget's not-recorded treatment; (C) keep one line at a reduced 36 pt, which fits but breaks the 44 pt step the other glance states use.
- Taken: **A**. The empty glance keeps the 44 pt ExtraBold hero with the word wrapping onto two lines inside the 180 pt column (80 pt of the 138 pt body), carrying no level mark; the frame is rebuilt that way. The widget keeps its own 28 pt two-line treatment.
- Impact: SCR-21 0.9 is `review`.

### CR-29 · The crisis-resource card and the care note have no copy
Raised-by: `.plans/20261023-11-mvp-hardening-release.md` slice 3 (PH-40.T03)
Affects: NFR-08, SCR-14, SCR-15
Status: open

- Found while: building PH-40.T03. NFR-08 requires the card (three consecutive Heavy entries → a region-appropriate crisis line and a link to professional help, before any other Insight card) and a one-line "not a substitute for care" note on the stress actions, but no screen, FR or Figma frame carries their words, and the helpline table has no source in the spec.
- Built as a draft so the rule, placement and accessibility can be tested; nothing here ships until the product owner approves it:
  - Card title "Three Heavy check-ins in a row"; body "DUOMOOD can’t give care, but talking to someone can help. If you are in immediate danger, call your local emergency number."; button "Call <name> · <phone>" only when the region has a number; link "Find support near you".
  - SCR-15 note under the reset list: "Resets can ease a moment. They are not a substitute for care."
  - Helplines by `Locale.current.region`: US "988 Suicide & Crisis Lifeline" 988 (988lifeline.org); CA "9-8-8 Suicide Crisis Helpline" 988 (988.ca); GB "Samaritans" 116 123 (samaritans.org); AU "Lifeline" 13 11 14 (lifeline.org.au); any other region, Vietnam included, gets "Find a Helpline" (findahelpline.com) with no number.
- Rule as built: the three newest entries across the whole record are all Heavy; an entry deleted no longer counts; a newer non-Heavy entry removes the card. Haptic TOK-53 when the card appears.
- Needs from the product owner: approve or rewrite the copy; confirm the numbers; decide whether Vietnam gets a local line.
- Figma follow-up (S→F): `SCR-14` needs a crisis-card frame in the destructive role of DD "crisis-resource card".

### CR-30 · The onboarding selection states and the reset end mark gain their motion
Raised-by: motion pass over `SCR-01`…`SCR-08` (q-motion-scout, then swiftui-animation)
Affects: SCR-07, WF-SCR-07
Status: accepted
Decided: 2026-10-25 — the product owner approved the motion pass

- Found while: implementing TOK-48 and TOK-49 in the onboarding views. Every change below already had a token behind it — selection feedback (TOK-48), stage change and range change (TOK-49), the loader (TOK-70) — except the mark on `SCR-07`'s ended state, which the wireframe left undocumented.
- Taken: the done mark answers the end of the session with TOK-48 feedback — one 0.28 s spring, no bounce, no loop, once per session; with Reduce Motion it appears instantly and does not scale. It is feedback on the session having ended, not a celebration of the mood change, so `SCR-07`'s "instead of celebrating" still holds.
- Carried by existing tokens, no further spec change: row and chip selection (fill, check mark, meaning line) at TOK-48; the reset list opening at TOK-49; the phase word changing at TOK-49. Nothing idles and nothing autoplays (DD-04).
- Impact: SCR-07 0.7, WF-SCR-07 0.7 are `review`.

### CR-31 · Onboarding steps travel right to left after an acknowledgement beat
Raised-by: product owner, 2026-10-25 — "cảm xúc, phản hồi, chuyển động mượt mà, phải qua trái, không được chuyển màn ngay khi nhấn"
Affects: DD-04, SCR-01…SCR-08 (onboarding), SCR-04 direction check, TOK-74, TOK-75, TOK-76
Status: accepted
Decided: 2026-10-25 — the product owner asked for it and approved the proposal ("Làm đi"); the values are not in Figma, which draws no motion

- Found while: the onboarding steps only cross-faded (TOK-49) and a commit swapped the step on the same frame as the tap; SCR-04 limited the scale steps to "a short crossfade".
- Taken (outside the original spec, by the product owner's request):
  - Acknowledgement beat (TOK-74): every tap that changes the step first answers in place — press scale, the arrow in the pill nudges forward, the chosen row's mark pops and the other rows dim — then waits a beat before the step changes: commit 150 ms, select 320 ms, skip and Back 120 ms. Taps are ignored during the beat. Stop on a running session still ends it at once (DD-04).
  - Step travel (TOK-75): the content of the new step enters from the trailing edge (60 pt, smooth 0.38 s) while the old one leaves to the leading edge (60 pt, easeIn 0.2 s); Back mirrors the direction. The top bar stays still and the progress bar grows with the travel. Inside each step the blocks arrive in reading order, 24 pt from the same side, 60 ms lead and 40 ms apart, footer last.
  - Emphasis (TOK-76): the chosen mark pops 1 → 1.15 → 1 (0.16 s + 0.24 s springs); a failed save shakes the error line three swings of 8 pt in 0.36 s with TOK-53.
  - Haptics: TOK-51 at the select beat, a light impact at the commit beat, TOK-52 on save; the per-step selection tick is removed so one tap gives one haptic.
  - Reduce Motion: no travel, pop, shake or staggered arrival; the step cross-fades 0.18 s; the beat, colour change and haptics stay.
- Impact: 02-design-direction 1.1 and SCR-04 1.0 are `review`.

### CR-32 · A spotlight tip stays until the user acts on it, and keeps one look in light and dark
Raised-by: product owner, 2026-10-25 — "khi người dùng nhấn ra ngoài thì không biết để chuyển tiếp hoặc làm gì; lỗi sáng tối"
Affects: FR-261…FR-270, CMP-R30, CR-08 (spotlight scrim)
Status: accepted
Decided: 2026-10-25 — product owner bug report; the behaviour follows FR-261…FR-270 (seen only through an action or the target), the look follows CMP-R30

- Found while: a tap outside the system popover closed the popover without marking the tip seen, so the spotlight scrim stayed with nothing on it and the user had no next step; the scrim also showed for tips that were not eligible. The popover used the system material instead of CMP-R30's cream bubble, and the scrim used `bg/app`, which turns into a light veil in the light appearance.
- Taken:
  - The tip is drawn inside the spotlight layer as a CMP-R30 bubble (block/cream, radius 20, mascot 44, title Retro/Headline, message Retro/Callout at 75 %, ✕, divider and actions in Retro/Subhead, all in text/on-block, shadow 0 8 24 at 35 %, arrow 24 × 10 toward the target). Cream and on-block are the same in both appearances, so the tip reads the same in light and dark.
  - A tap on the scrim no longer dismisses: the tip stays and nudges (three 8 pt swings, TOK-76) with a light haptic, so the way forward stays on screen. The target inside the hole still works and counts as using the control. ✕, "Got it" and "Open today" dismiss as before.
  - The scrim is text/on-block (ink) at 62 % in both appearances instead of `bg/app` 62 %; it only shows while a tip is eligible.
  - The bubble sits on the arrow's side; when that side has less room than the other, it moves to the other side (the "never over the control" rule).
  - History's hold-a-day tip (TIP-04) joins the same spotlight instead of a bare popover.
  - UI test scenarios hide tips (`Tips.hideAllTipsForTesting()`), DEBUG only, so the audits reach the screens behind them.
- Not in Figma: the ✕ button's accessibility label "Close tip".
- Impact: FR-tips 0.3 is `review`.

### CR-33 · Tips drop "Open today"; the thin History banner can be hidden; pushed screens hide the tab bar
Raised-by: product owner, 2026-10-25 — "nút open today nghĩa là gì?", "cần ẩn tabbar hợp lý khi push màn", the "Your month starts here" card "không có nút để thu lại"
Affects: FR-261…FR-270, FR-082, TIP-01…TIP-10, SCR-12.B01, SCR-14.B05, CR-32
Status: accepted
Decided: 2026-10-25 — product owner chose "remove, keep only Got it" and "add a ✕ that hides the card"

- Found while: "Open today" read as a navigation the user did not ask for — on Today it went nowhere, on the check-in tips it only dismissed, so it duplicated "Got it" under a misleading name. The History start-here banner stayed for the whole month with no way to put it away. Pushed screens (entry detail, Insight, Compare, Settings) kept the tab bar under their own back control.
- Taken:
  - Every tip offers "Got it" and the CMP-R30 ✕; both only dismiss and record the tip as seen. FR-082.AC2 becomes "Closed with ✕"; Insight stays open.
  - The "Your month starts here" banner carries a top-trailing ✕ (secondary text colour, 16 pt glyph in a 44 pt target). Hiding it is remembered per month in UserDefaults (`history.thinBanner.dismissed`); the next month shows its own banner until three days exist or it is hidden.
  - Every screen pushed onto a tab's stack hides the tab bar; it returns on the way back to the tab root.
  - UI test scenarios clear the remembered last tab (DEBUG only), so each run starts on Today.
- Not in Figma: the banner's ✕ and its accessibility label "Hide"; the tab bar on pushed screens (no pushed frame draws a tab bar, so hiding follows the frames).
- Impact: FR-tips 0.4, FR-insight 0.3, SCR-12 0.9, SCR-14 1.0 and `_inventory` 0.7 are `review`; registry title of FR-082.AC2 updated.

### CR-34 · Vietnamese copy starts with Welcome; Settings gains a language picker
Raised-by: product owner, 2026-10-25 — "Tôi đã thêm strings cho en và vi, tạo bản dịch cho màn đầu onboard tôi xem. Thêm màn chọn ngôn ngữ trong cài đặt."
Affects: SCR-01, SCR-18 (Settings), PRD scope (English-only until now)
Status: accepted
Decided: 2026-10-25 — product owner request

- Found while: the app shipped English only; the product owner added `en.lproj` and `vi.lproj` `Localizable.strings` and asked for a Vietnamese trial on the first onboarding screen and a way to choose the language inside the app.
- Taken:
  - English stays the source copy and the `.strings` key. Vietnamese covers SCR-01 Welcome ("Know why today felt heavy.", its support line, "Start my first check-in", "Not now") plus "Back" and "Progress"; every other screen falls back to English until translated.
  - Settings gains a LANGUAGE group above PLAN & HELP with one row, "Language", showing the current choice. It pushes a Language screen listing "iPhone language", "English" and "Tiếng Việt"; language names are written in their own language.
  - The choice is the app's own `AppleLanguages` override, the same value iOS Settings › DUOMOOD › Language writes; "iPhone language" removes it. It takes effect on the next launch, so the screen says "Close and reopen DUOMOOD to see the new language." while the choice differs from the running one.
- Not in Figma: the LANGUAGE group, the Language screen and all of its copy; built from the existing Settings group, row and header patterns.
- Fonts: DM Sans and DM Mono have no Vietnamese glyphs (Google Fonts lists latin and latin-ext only; 49 letters such as ơ, ư, ạ and ế are missing), so a line would mix two faces. Decided 2026-10-25 by the product owner: when the app runs in Vietnamese, every DM Sans style uses SF Pro and every DM Mono style uses SF Mono, at the same size, weight and Dynamic Type scaling; Big Shoulders Display covers Vietnamese and stays. English keeps the Figma faces.
- Impact: none of the FR files change yet; the screen docs gain the copy when the translation scope is settled.

### CR-35 · Pushed screens use the iOS navigation bar
Raised-by: product owner, 2026-10-25 — "navigation sử dụng mặc định"; chose "Thanh điều hướng iOS mặc định"
Affects: SCR-17 Entry detail, SCR-13 Compare, SCR-14 Insight, SCR-15 Tools when pushed, SCR-16 Badges, SCR-18 Settings with Daily reminder and Language; CR-33 (tab bar on push)
Status: accepted
Decided: 2026-10-25 — product owner decision; it overrides the drawn header of these frames (CR-13 rule: a product decision outranks the frame)

- Found while: every pushed screen hid the system bar and drew its own header (round ‹ button, centred Retro/Title, a balance spacer). With the system bar hidden, the edge swipe back did not work.
- Taken:
  - Pushed screens show the iOS navigation bar in inline mode, with the system back button and the screen name as its title: "Insight", "Compare", "Badges", "Settings", "Daily reminder", "Language" and the day title on Entry detail. The drawn header row is removed, and the edge swipe back works again.
  - In edit mode Entry detail hides the back button and puts the ✕ ("Close") at the leading edge of the bar, so leaving still goes through cancel.
  - Tools pushed from Today keeps its "Tools" display title and Badges button, and shows the bar only on the pick stage; the session and result stages stay full screen.
  - Tab roots (Today, History, Tools) and onboarding keep the drawn headers and hide the bar. History pushed from Insight already used the system bar.
- Not in Figma: the system bar, its title type and the back button glyph come from iOS, not from Retro tokens.
- Impact: SCR docs keep their header descriptions until the next screen-doc pass; this CR is the record.

### CR-36 · The Compare entry is never hidden by missing data
Raised-by: product owner, 2026-10-25 — "Sao tôi không vào được compare", "không được chặn hiển thị. hãy cho vào và để dữ liệu trống cho người dùng biết và có động lực dùng"
Affects: SCR-14.B01, FR-083, FL-04.E02
Status: accepted
Decided: 2026-10-25 — product owner chose "never block the entry; show the empty periods"

- Found while: the way into `SCR-13` was the comparison line inside the score block, and that line existed only when the current *and* the previous period both had three days. Under three days the score block is replaced by the threshold block, and when only the previous period was short the line itself was dropped, so Compare became unreachable — which made FR-083.AC3 (Compare open with two days) impossible to reach.
- Taken:
  - The entry is drawn in every data state of Insight: loading, the threshold block, a score without a previous period, and the failed state.
  - While a comparison sentence exists, that sentence stays the entry, unchanged from the frames. Otherwise the score block, or the threshold block when the score cannot be read, ends with a row reading "Compare" and a trailing arrow, in the body style with the same tap target, opening `SCR-13` with the mood metric.
  - `SCR-13` itself keeps drawing its three periods with "—", "Not recorded" and "0 recorded" and states "A comparison needs 3 days" with the recorded-day count, the check-in action and the bars drawn behind it, so a user with no data at all still sees where the comparison will land.
  - With no day recorded at all the message invites the first check-in instead of counting: "No days recorded yet. Check in today and the bars start filling in." (FR-083.AC5). One and two days keep the counted sentence.
  - FL-04.E02 already states the condition as "always"; the code now matches it and the flow needs no edit.
- Not in Figma: the "Compare" row in the threshold, loading and failed states; Figma draws no frame for a score without a previous period, so the row follows the comparison line's existing style (body text, 16 pt arrow, 44 pt target).
- Impact: SCR-14 1.1 and FR-insight 0.4 are `review`; FR-083.AC4 is new and the registry gains it.

### CR-37 · Every text-only action is underlined
Raised-by: product owner, 2026-10-25 — "Cần rà soát tất cả chữ có thể nhấn thì thực hiện thêm gạch chân để nhận biết. tạo component dùng chung"
Affects: CMP-R26 TextButton, every screen carrying a text action (SCR-01…SCR-20), DD-03 (the comparison sentence in words is also an entry)
Status: accepted
Decided: 2026-10-25 — product owner decision; it adds a decoration the frames do not draw (CR-13: a product decision outranks the frame)

- Found while: the audit of text-only tap targets found 26 of them across the app — 18 through the `textAction` button style, 6 as inline `link`-styled buttons, 2 as body text that opens a screen — and only the Paywall "Terms" link was underlined. Nothing in the design direction, the component catalogue or the screens states a decoration rule, so nothing marked a link as a link.
- Taken:
  - Every control whose only affordance is text draws that text underlined, in the text's own colour, using one shared code component (`LinkText`): the title, the text style, the trailing glyph (`chevron.right` or `arrow.up.right`), an optional leading glyph and the placement (inline, trailing edge, or centred like `CMP-R26 Layout=Full`).
  - The rule covers the text actions, the two body-text entries (the Insight comparison line and the "Compare" row), and the inline links ("Restore purchase", "Open", "Settings", "Change", "See the week", "Show all n days ›", "Find support near you", "Share as image").
  - Controls that draw their own surface keep it and gain nothing: pills, chips, segmented items, option rows, day and week cells, tab bar items, toasts, tip bubbles and every card row. `CMP-R26 TextButton` keeps its two layouts; the underline is what makes either one read as tappable.
  - The Paywall "Terms" link already underlined keeps its attributed style.
- Not in Figma: the underline itself and the underline colour (it follows the text colour, so a token change moves both). The `LinkText` component is code, not a Figma set; screens still name `CMP-R26 TextButton`.
- Impact: `_components.md` gains the rule under `CMP-R26`; screen docs keep their copy and their actions unchanged.

### CR-38 · Two fonts: Big Shoulders Display and SF Pro
Raised-by: product owner, 2026-10-25 — "dùng tối đa 2 font và bộ kích thước và kiểu chữ dễ đọc hơn", "Big Shoulders Display cho tiêu đề và số lớn, SF Pro OK Thay thế đi. cả figma và app"
Affects: TOK-26…TOK-31, the Figma text styles, every screen's text
Status: accepted
Decided: 2026-10-25 — product owner decision

- Found while: the file carried three families (Big Shoulders Display, DM Sans, DM Mono) plus SF Pro Rounded/Text in 23 styles; DM Mono labels at 11–12 pt read poorly and DM Sans lacks Vietnamese glyphs, which forced the CR-34 per-language switch.
- Taken:
  - Figma keeps nine styles, `Type/Display`, `Type/Title`, `Type/Heading`, `Type/Body`, `Type/Body Strong`, `Type/Subhead`, `Type/Subhead Strong`, `Type/Footnote`, `Type/Label`; every text node was rebound or swapped to SF Pro, and the `Retro/*` and `MT/*` styles were deleted.
  - The app maps the SF Pro roles to system text styles (`.title3`, `.headline`, `.body`, `.subheadline`, `.footnote`) and Big Shoulders through `Font.custom(relativeTo:)`; DM Sans and DM Mono are removed from the bundle and every `UIAppFonts` list.
  - The CR-34 Vietnamese font switch is withdrawn: SF Pro covers Vietnamese in every language.
- Impact: 02-design-direction 1.2 is `review`.

### CR-39 · The Context step starts with no tag chosen
Raised-by: product owner, 2026-10-25 — "SCR-03 · Onboarding · Context · Limit reached (Retro Dark) — Không chọn sẵn"
Affects: FR-011, SCR-03.B01
Status: accepted
Decided: 2026-10-25 — product owner decision

- Taken: `SCR-03` arrives with none of the eight tags chosen and the count reads "0 of 4 chosen"; "Continue with these n" is disabled at zero; the skip action still stores Study, Work, Sleep and People (FR-014 unchanged). The limit-reached frame stays as drawn: it shows the state after the user picked four.
- Not in Figma: the zero-selection arrival state; it reuses the drawn unselected chips and the disabled primary pill.
- Impact: FR-onboarding 0.4, SCR-03 0.7 and the roadmap 0.3 are `review`; FR-011 and FR-011.AC1 titles change in the registry.

### CR-40 · Scale steps wait for Continue; every reset is listed; the after-value line goes
Raised-by: product owner, 2026-10-25 — "Tôi cần thêm nút continue sau khi chọn mới đi", "Thể hiện tất cả nút chọn, không cần nút Change reset — Ground, Reset walk, Reframe", "Xóa Same as before — tap if it changed"
Affects: SCR-04.B01…B03, SCR-07.B01, FR-015, FR-016, FR-017, FR-031, FR-036
Status: accepted
Decided: 2026-10-25 — product owner decisions; they override the drawn behaviour where the frames carry the older rule (CR-13)

- Found while: on `SCR-04` one tap on a word advanced the question, so a mis-tap could not be corrected without going back; on `SCR-07` the pick step drew only the suggested reset behind a "Change reset — Ground, Reset walk, Reframe" line while FR-031 already requires the four rows; the end of a session printed "Same as before — tap if it changed" under the after-value chips.
- Taken:
  - Mood, energy and stress keep the step on screen after a word is tapped: the word is marked in the draft and a primary "Continue" appears in the footer, disabled until a word is chosen, and advances on tap. "Not now — leave it empty" still stores empty and advances at once, because it is the skip action rather than a choice.
  - The footers describe the new step: "Question 1 of 3 · pick a word, then Continue" and "Question 2 of 3 · pick a word, then Continue — or Not now" / "Question 3 of 3 · …".
  - The pick step draws all four resets — Breathe, Ground, Reset walk, Reframe — with their lines and lengths, and the "Change reset — Ground, Reset walk, Reframe" line is gone (FR-031, as already written).
  - The end of a session draws the after-value chips under "How tense now?" and nothing else; "Same as before — tap if it changed" is removed, so no line states the value is unchanged.
- Not in Figma: the Continue action on the scale steps and the freed space on the pick step and the end; the frames draw the one-tap rule and the change line.
- Impact: SCR-04 and SCR-07 gain a version, FR-015…FR-017 and FR-031, FR-036 are `review`; the copy lists drop the two removed lines and gain "Continue".

### CR-41 · Tools: an alternate becomes the proposal; close and motion
Raised-by: product owner, 2026-10-25 — "Đọc UI Phần tool… khó dùng", then "Cứ làm theo đề xuất"
Affects: FR-093, SCR-15.B01, SCR-15.B02, SCR-15.B04, CR-22 (no close button)
Status: accepted
Decided: 2026-10-25 — product owner accepted the Tools UX and motion proposal

- Found while: a UX review of the Tools tab. One tap on an "OR TRY" row started a session at once (a two-minute walk by accident); the session and result had no way out but Stop although the frames draw a close (X); the tab bar stayed under a session, and switching tab paused it silently; only Breathe had art on the card; the pacer gave no cue under Reduce Motion.
- Taken:
  - An "OR TRY" row moves its reset into the proposal card and the previous proposal returns to the list; "Start" runs it (FR-093.AC2 rewritten).
  - The session and the result carry the close (X) drawn in the frames, leading the header: on the session it stops the reset, on the result it is "Done — skip it". This withdraws CR-22's "no close button".
  - The tab bar is hidden while a session or its result is on screen.
  - The card shows each reset's own art (`AST` reset art already in the catalogue); Breathe keeps its breakout art. Not in Figma: the card art for Ground, Reset walk and Reframe.
  - Motion with the existing tokens: the card background, the pacer and the done mark share one geometry, so Start grows the card into the pacer and the end shrinks it into the mark; the card title and line interpolate on a swap; the change line slides in; the done mark and the calmer arrow bounce once; a success haptic marks the result. Under Reduce Motion the stages cross-fade and the pacer ring changes opacity with the breath instead of size.
- Impact: FR-tools 0.5 and SCR-15 0.9 are `review`; FR-093.AC2's title changes in the registry.

### CR-42 · Stopped early hides the after-card
Raised-by: product owner, 2026-10-25 — "How tense now? trong tool sau khi thực hiện không chọn được", "Không chọn được 4 nút?" on a 5-second Reframe result
Affects: FR-098.AC2, SCR-15.B04, CR-22 (stopped early keeps the after-card)
Status: accepted
Decided: 2026-10-25 — the disabled level words read as a broken control; the frame `41:13654` already omits them

- Taken: under ten seconds the result shows the length, "<reset> · stopped early" and the ten-second note under it; "How tense now?", the four level words and the change line are not drawn. "Back to tools" and "Done — skip it" stay (FR-098 exits; the frame omits the skip, kept as behaviour). No after-value is stored, unchanged.
- Impact: FR-tools 0.6 and SCR-15 1.0 are `review`.

### CR-43 · The session waits for Start before counting
Raised-by: product owner, 2026-10-25 — "khi vào màn đếm thời gian mà có tip thì không được đếm ngay. Khi vào màn đếm đó cũng không được đếm ngay."
Affects: FR-093, SCR-15.B02
Status: accepted
Decided: 2026-10-25 — product owner decision

- Found while: the session started its clock the moment the screen opened, so TIP-06 "Set your pace" covered a countdown that was already running.
- Taken: the session opens held at its full length ("0:30 left") with the first phase word; the primary control reads "Start" with the play glyph and starts the countdown; then it is "Pause" / "Resume" as drawn. Stop works in the held state and ends the session with 0 seconds (under ten, nothing asked). The onboarding reset (SCR-07) is unchanged.
- Not in Figma: the held state; it reuses the drawn session frame with the primary pill reading "Start" (copy from the proposal card).
- Impact: FR-tools 0.7 and SCR-15 1.1 are `review`.

### CR-41 · One translation file per language, generated into a shared Swift table
Raised-by: product owner, 2026-10-26 — "Không được tách, tạo thêm file dịch"; "lên kế hoạch tạo bản dịch tiếng Anh và tiếng Việt"
Affects: `Localizable.strings` (both languages), `String.localize`, `LocalizationKeyTests`, every target that shows text
Status: accepted
Decided: 2026-10-26 — product owner decides the file layout; the rest follows from the extension-bundle gap

- Found while: the only `Localizable.strings` lived in the app target, so `String(localized:)` in `Shared/`, the widget, the watch app and the watch widget always fell back to the English literal, and `Area.screen.element` keys resolved to nothing there. Plan 16 (`plans/20261025-16-localization.md`) audits 648 user-visible strings outside the 11 migrated keys.
- Taken:
  - One source file per language, no per-area split: `localization/en.strings` and `localization/vi.strings` at the repository root, outside every target, holding every key with `/* MARK: <area> */` groups sorted alphabetically inside a group.
  - `tools/gen-localization.py` reads the two files, validates the key shape and the en/vi parity, and writes `duomood/Shared/Localization/LocalizationTables.swift` — a generated Swift dictionary pair inside the synchronized `duomood` folder, so every target (app, widget, watch, watch widget) compiles the same table without touching `project.pbxproj`.
  - `"key".localize` resolves through that table for the language `Bundle.main.preferredLocalizations` reports, falling back to the key itself; `localize(_:)` formats with positional specifiers.
  - `LocalizationKeyTests` reads the two source files from the repository, and adds three gates: every key used in code exists in both tables, the generated table matches the sources, and translations keep their format specifiers.
  - Interpolated sentences are one key with positional specifiers; fragments are never concatenated.
- Not in Figma: nothing; this is a code layout decision. The app keeps `.lproj` resources only for system-owned strings (`InfoPlist.strings`), added when the permission copy is localized.
- Impact: `_components`/screen docs unchanged; AGENTS gains the new file layout and the generator step.

### CR-44 · Smaller display and title type
Raised-by: product owner, 2026-10-27 — "có vẻ ui có title quá lớn. giảm đồng bộ được không"
Affects: TOK-26 type.display, TOK-28 type.title, `AppFont.swift`, Figma `Type/Display`, `Type/Title`
Status: accepted
Decided: 2026-10-27 — product owner asked for every title to shrink together

- Taken: type.display 40 / 44 → 32 / 36; type.title 28 / 32 → 24 / 28. type.numeral (the timer and hero reading) stays 40 / 44. Both still scale with Dynamic Type.
- Figma: `Type/Display` 32/36 and `Type/Title` 24/28 updated; new style `Type/Numeral` 40/44 now carries the 28 numeral texts that used `Type/Display`.
- Impact: 02-design-direction 1.3 is `review`.

### CR-45 · Settings rows simplified, one type size per row
Raised-by: product owner, 2026-10-27 — "Màn hình setting đang khá rối. làm nó gọn gàng hơn"; "đồng bộ lại font chữ, cỡ chữ … học theo màn home"
Affects: SCR-18 Settings, `SettingsRow`, ReminderSection, GoalSection, DataSection, PlanHelpSection
Status: accepted
Decided: 2026-10-27 — product owner asked for a tidier screen in the Today type rhythm

- Taken: row titles use type.body as Today's week rows do (was callout); the weekly-goal heading follows. Row icons removed (only two rows carried one). The data summary row becomes a footnote under YOUR DATA ("48 entries · range · last export"). Delete everything drops its trash glyph and subtitle; Replay the intro drops its subtitle. Copy is unchanged.
- Figma: every Settings frame (SCR-18 states, light mode, FBK-09/10/17) redrawn the same way; the summary is a `Type/Footnote` line aligned with the group title.
- Impact: SCR-18 0.4 is `review`. Keys `settings.data.subtitle.delete`, `settings.plan.subtitle.replay`, `settings.data.empty.title` are no longer shown.

### CR-46 · History week goal on two rows
Raised-by: product owner, 2026-10-27 — "Phần tuần này … khó nhìn do độ dài chữ và độ dài nốt chấm. có thể thành 2 hàng"
Affects: SCR-12.B04 Week goal, `WeekGoalBlock`
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: "This week N of M" sits on the first row and the goal dots on a second row under it; the chevron stays at the trailing edge. The block becomes a card (radius/card) instead of a capsule, with 12 pt vertical padding, so the two rows fit every width and the long Vietnamese line wraps without pushing the dots off.
- Figma: all nine SCR-12.B04 instances redrawn the same way (a vertical `Stack` holding Label and Dots).
- Impact: SCR-12 version bumped, `review`.

### CR-47 · Recap link is a raised card and a Plus feature
Raised-by: product owner, 2026-10-27 — "Tôi muốn nút này làm nổi bật hơn 1 chút. làm chức năng cần mua premium"
Affects: FR-068, SCR-12.B03, `RecapLink`, `PaywallSource.recap`
Status: accepted
Decided: 2026-10-27 — product owner decides what Plus covers

- Taken: the text link becomes a raised card (surface/raised, radius/card, 56 pt) with a yellow sparkle, the line "See the October recap" in type.headline, a yellow "Plus" badge on Free, and a chevron. Plus opens the recap; Free opens the paywall with the new `recap` source. The link still shows only for an ended month with at least three recorded days, on the month range.
- The recap screen itself (SCR-20, PH-44) is not built yet; Plus users reach the pending screen until it is.
- Figma: the six SCR-12 recap-link instances replaced with the card.
- Impact: FR-history and SCR-12 bumped, `review`; FR-068.AC4 added.

### CR-48 · Paywall hero no longer widens the screen; restore reads; recap listed
Raised-by: product owner, 2026-10-27 — "màn PW đang lỗi UI … đẩy sang 2 bên"; "Sửa đi. theo cách tốt nhất"
Affects: SCR-19, `PaywallView`
Status: accepted
Decided: 2026-10-27 — product owner

- Found while: the hero image used `scaledToFill` at a fixed height, so its natural width was wider than the screen and the `ZStack` widened every row past both edges.
- Taken: the hero is drawn as an overlay of a screen-wide frame of the hero height, so it fills and clips without taking width. "Restore purchase" gets a raised capsule (surface/raised, 44 pt, space/16 sides) like the close button, so it stays readable over the rays. The Plus additions list "A recap of every month" second, following CR-47.
- Figma: nine SCR-19 frames updated (restore capsule, added line).
- Impact: SCR-19 bumped, `review`.

### CR-49 · History week goal is display-only
Raised-by: product owner, 2026-10-27 — "Tại sao chỗ này lại ra cài đặt?"; "Vậy tạm bỏ nó"
Affects: FR-067.AC3, SCR-12.B04, `WeekGoalBlock`
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: the week-goal block no longer opens Settings; the chevron is gone and the block only shows the count and the dots. The target is still changed in Settings › Weekly goal.
- Figma: the "Button · Change goal" removed from all nine SCR-12.B04 blocks.
- Impact: FR-history `review`; FR-067.AC3 retitled.

### CR-50 · Compare is Plus, shown blurred
Raised-by: product owner, 2026-10-27 — "Tôi cần 1 lớp phủ blur bên trên chart. Đây là chức năng premium 90 day không khóa riêng"; "Mô tả bên dưới màn đó cũng vậy thêm lớp mờ"; "Sửa ổ khóa thành vương miện"
Affects: FR-084 (all ACs), SCR-13.B01, DD-07, `CompareCalculator`, `CompareView`, `PeriodBlock`, new `PlusLockOverlay`
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: Free computes all three periods; the comparison card and the difference sentence are blurred under one crown pill "DUOMOOD PLUS"; a tap opens the paywall (source locked range). The per-period 90-day lock, its "—"/"Plus"/"with Plus" copy and the 30-day Free basis are gone; the sentence always uses the 90-day basis.
- Figma: `101:14773` overlays `102:17153` (with pill) and `102:17156`; 90-day bar `102:17141`. The pill's crown is drawn as an outline in Figma; the app uses SF Symbol `crown.fill` (filled) — accepted drift.
- Impact: FR-insight 0.5 `review`; SCR-13 1.0 `review`; registry FR-084 titles; `compare.period.value.plus` and `compare.period.value.locked` are no longer used.

### CR-51 · Monetization: paywall by source, quiet window, free-week offer
Raised-by: product owner, 2026-10-27 — "đề xuất 5 kịch bản kiếm tiền"; "OK vẽ tất cả kịch bản đề xuất sau đó tạo plan và thực hiện code luôn"
Affects: new FR-271, FR-272, FR-273; SCR-19 copy; `PaywallSource` (+ analysis, aiRead); new `UpsellGate`, `StreakOfferRule`, `StreakOfferTrigger`, StreakOffer sheet
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: scenarios 5.5 (paywall titled by source, leading addition, one-time as months of Monthly) and 5.4 (free week after 5 days in a row or a second badge) are built; FR-272 forbids any self-shown offer within 10 minutes of a Heavy/Unsettled check-in or while a support card shows. Scenarios 5.1, 5.2, 5.3 are drawn (Figma 103:19577, 103:19827, 103:19919) and wait for the analysis screens and Recap (plan 17).
- Price anchor: a per-month figure for One-time ($4.17) is higher than Monthly, so the anchor is expressed as months of Monthly instead.
- Figma: M-01 103:19387, M-02 103:19461, M-04 103:19715 (row "MONETIZE · FL-11", 103:19926).

### CR-52 · Yearly plan replaces the one-time unlock
Raised-by: product owner, 2026-10-27 — "Tôi muốn sửa lại pw, gói One-time unlock chuyển thành năm giá chỉ $19.9"
Affects: FR-116.AC4, FR-117, FR-119.AC2/AC3/AC5, FR-271; SCR-19.B01, B04; `PlusPlan`, `AppConfig.ProductID`, `DUOMOOD.storekit`, `PaywallViewModel`, `PlanRows`, `PaywallReceiptSheet`, `SettingsViewModel`
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: the second plan is an auto-renewing Yearly subscription `vn.simpleverse.feelie.plus.yearly` at $19.99 (the App Store tier nearest "$19.9"; the shown price always comes from StoreKit), in the same subscription group as Monthly. The non-consumable is removed.
- Price anchor: "$19.99 / year · ≈ $1.67/month" (price / 12, formatted in the product's locale), replacing "months of Monthly" from CR-51.
- Yearly copy for chosen, active, trial and receipt states mirrors Monthly with "/year" (not drawn in Figma): "Subscribe for $19.99 / year", "$19.99/year from today. Cancel anytime.", "Free for 7 days, then $19.99/year. Cancel anytime.", "$19.99/year · renews 29 Oct", "Free until 3 Nov 2026 · then $19.99/year", Settings "Yearly · renews 29 Oct". "Terms" (EULA) now shows for Yearly too.
- Figma: `101:13517`, `103:19387` (Yearly row). Frame "SCR-19 · Paywall · One-time chosen" keeps its name.
- Impact: FR-settings 0.7 `review`; SCR-19 0.7 `review`; SCR-18 0.6 `review`. A cached entitlement with the old plan "oneTime" decodes as Free until the next refresh. App Store Connect needs the yearly product.

### CR-53 · Pixels widget as built
Raised-by: product owner, 2026-10-27 — "Phần Các widget này tôi chưa thấy xuất hiện trên widget? … Cần mở nó ra cho người dùng chọn"
Affects: FR-141, SCR-24.B03; `PixelsMonth`, `PixelsProvider`, `PixelsWidget`, `PixelsField`
Status: accepted
Decided: 2026-10-27 — lead (appearance follows Figma, CR-13)

- Taken: the Pixels widget (plan 14 slice 2) is registered in `DuomoodWidgetsBundle` for systemSmall, systemMedium, systemLarge, accessoryRectangular and accessoryInline, built from Figma `101:15226`.
- Counts: Figma draws them as rows with level dots (medium) and one row (large), not one text line; FR-141 follows Figma, VoiceOver keeps the single line.
- Undrawn states: 0 days in medium/large read "0 days recorded"; "Couldn’t load" replaces the count line in the other families; an empty today cell gets the ring without dashes.
- Figma slips followed loosely: the States row mixes `text/on-block` and `text/secondary` dashed strokes; the build uses `text/secondary` everywhere.
- Not built (no copy in Figma or spec): "time of the last update" and "open the app once" lines from the SCR-24 edge cases; widget gallery name and description.
- Impact: FR-surfaces 0.3 `review`; SCR-24 0.6 `review`.

### CR-54 · Check-in intent as built
Raised-by: product owner, 2026-10-27 — "Đọc xem phần này đã tích hợp trên app chưa? nếu chưa lên kế hoạch sửa luôn"; "Làm đi"; "chúng ta có bản dịch tiếng anh và việt"
Affects: SCR-26.B01…B03, FR-143…FR-146, FR-191; `CheckInIntent`, `OpenCheckInIntent`, `CheckInIntentSnippet`, `DuomoodShortcuts`, `Levels+AppEnum`
Status: accepted
Decided: 2026-10-27 — lead (behaviour follows the spec, appearance follows Figma `101:15742`)

- Taken: plan 14 slice 3 is built. `CheckInIntent` (phrases "Log my mood in DUOMOOD", "Log my mood in DUOMOOD as <mood>", "Check in with DUOMOOD") saves once with source `intent`; `OpenCheckInIntent` ("Do a full check-in in DUOMOOD") opens SCR-10 prefilled and writes nothing. The Shortcuts action carries "Open full check-in" (default Off), as Figma draws it.
- Hand-off from `CheckInIntent` uses the system's continue-in-app prompt (iOS 18); the system asks the user to confirm before the app opens.
- Ambiguous words: no synonyms are defined (none in the spec), so Siri asks for the mood among the four levels; nothing is saved before the answer (FR-143.AC3). Figma's ambiguous column draws two choices; the build follows the spec.
- Snippet: the app header and platter in Figma are the host's chrome and are not redrawn. The failed snippet draws a dimmed Steady face as Figma does (likely a copy-paste slip, flagged). The spoken failure dialog is the title only; body and "Open DUOMOOD" are in the snippet. "Open for a full check-in" buttons exist on iOS 26+ only.
- Localization: all intent copy has English and Vietnamese (`checkIn.intent.*`); App Shortcut phrases have Vietnamese in `AppShortcuts.xcstrings` (shown in Shortcuts and Spotlight; Siri voice has no Vietnamese); mood, energy and stress names in Shortcuts now use the `common.*` level keys so they read in Vietnamese.
- Open: the Shortcuts tile symbol `face.smiling` has no source in Figma or the spec.
- Figma: utterance labels updated per CR-15 (`101:15749`, `101:15833`, `101:15882`, `9:1819`, `55:17179`, `55:17235`).

### CR-55 · Mood, Energy and Stress analysis screens
Raised-by: product owner, 2026-10-27 — "2 nút này tôi cần thêm 2 màn nữa … phân tích riêng, so sánh tuần, hằng ngày"; "day sẽ là biểu đồ line theo giờ"; "Tất cả chart đều làm mờ, premium"; "Các thẻ phía trên cũng được làm mờ"; "3 nút chuyển màn mới chưa chuyển được"; "ok"
Affects: SCR-17 (Mood, Energy, Stress cards gain a chevron and open analysis); new analysis screen (plan 17 slice 3); `AppRoute.analysis`, `MetricAnalysisCalculator`, `MetricAnalysisViewModel`, `MetricAnalysisView`; `PaywallSource.analysis`
Status: accepted
Decided: 2026-10-27 — product owner (screens, Plus lock); lead (rules below)

- Taken: tapping the day card, Energy card or Stress card on SCR-17 pushes the analysis of that metric for that day, Day tab first, switch order "Day | Week". Figma: Week `102:17465` / `102:17225` / `102:17345`, Day `102:18946` / `102:18756` / `102:18852`, one entry `102:19214`, chevrons `102:19208` / `102:19210` / `102:19212`. Cards do nothing while SCR-17 is editing.
- Week: calendar week of the day; day value = mean of the metric; average over recorded days; "▲/▼ N vs last week" (rounded 0.1, hidden when last week is empty or the delta is 0); best/lowest day (Stress: calmest = lowest), ties to the later day; 7 bars, best day ringed, empty day dashed with "—".
- Day: one point per entry at its time on a 00–24 h line; average; "vs this week"; VS <weekday> = mean of the same weekday over the previous 8 weeks (hidden below 2 days); VS YESTERDAY ("No entry yesterday" when empty); Tags today; one entry → single point and "One check-in so far. Add another later to see how the day moves."
- Moves with: tags and habits (removed habits excluded) over 30 days, ≥ 2 days with and ≥ 2 without, largest |difference| ≥ 0.3, else hidden. The sentence is not Figma's: "On days with Walk, energy was 0.8 higher." (one template per metric and direction). Figma's energy-level factor for Mood ("Days with Mild or High energy…") is not built: its words do not match the energy levels.
- Plus: Free sees the chart (both tabs, with the pill) and the summary card (no pill) blurred; a tap opens the paywall titled "See what moves your mood". Switch, Patterns, Moves with, Tags today and the next step stay clear.
- Next step: Mood "Write about today" / "Write about this week" → Journal (still a pending screen); Energy "Try a breathing reset" → Breathe; Stress "Start a 2-minute reset" → Tools tab.
- Not built (no rule in the spec): the line under VS YESTERDAY ("Steadier today"), the several-entry Tags today sentences, AI read cards (slice 4). Level words on the chart follow the app's vocabulary (Charged/Drained, Overloaded/Calm), not Figma's drawn words ("Mild", "High", "Very tense"). Error state reuses the Insight error copy.
- Copy: 37 `insight.analysis.*` keys in English and Vietnamese.
- Spec debt: the FR group and screen doc for the analysis screen are still to be written (plan 17 slice 3).

### CR-56 · Analysis deviations closed and written into the spec
Raised-by: product owner, 2026-10-27 — "omp sửa và viết tất cả lệch trong spec"
Affects: `MetricAnalysisCalculator`, `MetricAnalysisViewModel`, `MetricAnalysisView`, `AnalysisFormat`, `insight.analysis.*` keys, SCR-28, FR-analysis
Status: accepted
Decided: 2026-10-27 — product owner (rules below are the build); lead (spec write-up)

- Taken: Moves with carries the factor kind (`tag`, `habit`, `energyLevel`). Tags and habits keep the CR-55 window (30 days ending on the day, ≥ 2 recorded days with and ≥ 2 without, largest |difference| ≥ 0.3, ties to the first name); the view model marks names from habit ticks as `habit`, names from entry tags as `tag`, and a name that is both as `habit`.
- Taken, Mood only: an energy-level factor competes with tags and habits. "With" days average energy ≥ 2.5 (Steady or Charged), "without" days average below 2.5 (Drained or Low); days with no energy value sit in neither group. Same 2+2 minimum and 0.3 threshold; its name is empty so the card shows the sentence with no title.
- Taken: Moves with sentences are three families, not CR-55's one template. Energy: "Days with Steady or Charged energy were 3.0 steadier than Drained or Low ones." / "Days with Steady or Charged energy were 3.0 heavier than Drained or Low ones." Habit: "On days you ticked Walk, mood was 1.7 higher." (metric word "mood", "energy" or "stress", then "higher" or "lower"). Tag: "Days tagged Work were 1.2 steadier." / "heavier." for Mood, "higher in energy." / "lower in energy." for Energy, "more tense." / "calmer." for Stress. The `insight.analysis.body.{mood,energy,stress}{Higher,Lower}` keys are removed.
- Taken: the line under VS YESTERDAY. Δ = day average − yesterday, rounded to 0.1; |Δ| < 0.3 reads "About the same"; Mood "Steadier today" / "Heavier today", Energy "More energy today" / "Less energy today", Stress "A little more tense" / "A little calmer". "No entry yesterday" stays when yesterday is empty.
- Taken: Tags today with 2 or more entries. Entries sort by `createdAt`; a tag on every entry wins first ("Both entries were tagged Work.", "All 3 entries were tagged Exercise."). Otherwise the first and last entries with a value decide: Mood "Your mood lifted from Unsettled in the morning to Light by evening." / "Your mood dipped from Light earlier to Heavy later.", Energy "Your energy rose from Low in the morning to Charged by evening." / "Your energy dropped from Charged in the morning to Drained later.", Stress "Stress rose from Calm in the morning to Overloaded later." / "Stress eased from Tense earlier to Mild later.", same level "Your mood stayed Steady through the day." First entry before 12:00 reads "in the morning", else "earlier"; last entry at or after 17:00 reads "by evening", else "later"; fewer than 2 values leaves no sentence. The card shows with 2 or more entries and no tags whenever the sentence exists; the one-entry sentence is unchanged.
- Kept, not built: the Day chart keeps the app vocabulary (Charged/Drained, Overloaded/Calm), not Figma's drawn words ("Mild", "High", "Very tense") — behaviour follows the spec (CR-13 rule 2).
- Kept, not Figma's: Figma's energy factor reads "Mild or High energy … Low ones". The app has no "Mild" or "High" energy levels, so the sentence uses the app words Steady, Charged, Drained and Low above.
- Remaining differences from Figma: the error state reuses the Insight error copy ("This week couldn’t be read"); Journal is still a pending screen, so the Mood next step opens a sheet over the analysis; AI read cards are slice 4 and are not built.
- Copy: 37 new `insight.analysis.*` keys in English and Vietnamese (14 Moves with, 12 Tags today, 7 yesterday lines, 4 time phrases); the 6 generic body keys are removed.
- Spec debt paid: SCR-28 and FR-analysis (FR-274…FR-282) written; this CR closes CR-55's spec debt.

### CR-58 · Entry detail timeline; an entry is edited in the check-in sheet
Raised-by: product owner, 2026-10-27 — "màn này tôi gặp 1 vấn đề về UX kém. Việc sửa xóa. hiển thị ghi chú khó theo dõi của 1 ngày" · "Làm theo đề xuất để có ux tốt nhất"
Affects: SCR-17.B02, SCR-17.B04, SCR-17.B05, SCR-10.B05, SCR-10.B06, FR-071, FR-072, FR-075; `EntryDetailViewModel`, `EntryDetailView`, `EntryRow`, `CheckInViewModel`, `CheckInView`, `TagsNoteStage`, `SheetDialog` (new), `AppSheet.editCheckIn`; plan 20
Status: accepted
Decided: 2026-10-27 — product owner (direction A+B+C+D); lead (rules below). Figma first: E-01 `106:20203`, E-02 `106:20345`, E-03 `106:20443`, E-04 `107:20598`, E-05 `107:20685` on the flow map `101:13833`.

- Replaces CR-08 #15 and CR-20: the in-place edit mode of SCR-17 ("Edit day", "Edit Wed 21 Oct", per-row chips, "Couldn’t save your changes") is removed with its keys.
- Taken: entries are a vertical timeline, newest first; each card carries its face, time, words, tags and its own note cut to two lines; a tap opens the full note in place. Check-in notes are no longer separate cards at the bottom of the day, so a note is always read with its time.
- Taken: each card has "•••" (and a hold) with "Edit" and "Delete"; the "•••" is a 44 pt `surface` circle so it is easy to hit (product owner, 2026-10-27: "nút ... có vẻ nhỏ quá khó nhấn"); a left swipe reveals a coral "Delete" (80 pt).
- Taken: the rail runs through the whole timeline — a line above a dot when a newer entry sits above, below it when an older one sits below, and through the gap between cards (product owner, 2026-10-27); Figma E-01/E-02 rails redrawn. All three deletes use the existing undo toast (FBK-03).
- Taken: "Edit" opens SCR-10 filled with the entry on its last step, title "Edit 21:05", hint "Wed 21 Oct · tap a value to change it", "Save changes", "Delete check-in". The save writes onto the same id and keeps time and creation date; an unchanged save writes nothing. Tapping an answer chip reopens that scale and returns to the last step. No draft is kept for an edit.
- Taken: closing with unsaved changes shows `CMP-R21` KeepDiscard with the envelope art (AST-253, exported to `Assets.xcassets/Dialogs/dialog-envelope`): "Discard changes?", "Your edits to the 21:05 check-in will be lost.", "Keep editing", "Discard"; the sheet cannot be swiped away while changes are unsaved. The dialog copy was written for this CR and drawn in Figma first.
- Taken: the bottom action is "Add a check-in" and opens SCR-10 for the day; on a past day the entry is saved at 12:00 (the rule FR-075 already held for the removed "add a reading"). The no-reading line now reads "This day’s only check-in was deleted. The note and habits stay; add one with Add a check-in."
- Taken: the navigation bar carries no "•••" (no day action exists in the PRD); Share day and Delete day are out of scope.
- Kept for v1.1: the journal block (prompt and photo) sits after the timeline under "JOURNAL" once JournalPage ships; the app draws nothing there today.
- Known limit: a scale skipped when the entry was saved has no chip, so it cannot be added from the edit sheet; Figma draws no chip for an empty scale.
- Accessibility (not drawn): each card reads time, levels, tags and note, with "Edit" and "Delete" as actions; the "•••" reads "Options for the 21:05 check-in"; answer chips carry the hint "Changes this answer"; the sheet's close reads "Close" (it used the Replay key before).
- Copy: 13 new keys (`checkIn.edit.*`, `checkIn.discard.*`, `checkIn.sheet.a11yLabel.close`, `checkIn.details.a11yHint.change`, `entryDetail.entries.action.{add,edit}`, `entryDetail.entries.a11yLabel.more`) in English and Vietnamese; 5 `entryDetail.edit.*` / `entryDetail.day.title.edit` keys removed.

### CR-57 · Plus card at the end of Today
Raised-by: product owner, 2026-10-27 — thẻ Plus cuối màn Today (Figma `107:20905` in frame `107:20775`)
Affects: SCR-09.B06 (new), FR-283 (new), `PaywallSource.today`, `TodayPlusCard`, `TodayViewModel.plusCard`, `PlusCard`, AST-281, `today.plusCard.*` keys
Status: accepted
Decided: 2026-10-27 — product owner (copy and placement); lead (rules below)

- Taken: the last block of Today's scroll on Free is a violet card (`block/violet`, `radius/card`, 20 pt padding, 16 pt gaps): banner `today-plus-banner` (321:181, `radius/control`, 2 pt inside stroke in `text/on-block`, decorative), kicker "Plus", title "More from your record", three additions ("• Charts and AI reads for mood, energy and stress", "• Compare every period", "• Monthly recap and export"), cream `PrimaryPill` "Plus free for 7 days" and centred fine print "Free for 7 days, then $3.99/month. Cancel anytime.". Tapping the pill or the card opens SCR-19 with source `.today`, which behaves exactly like `.settings` (title "More from your record", usual addition order).
- Taken: the card shows only when all hold — Free (`!entitlement.isPlus`), Today's state `.loaded`, Monthly carries `trialDays > 0`, and `UpsellGate.allowsProactiveUpsell` passes (FR-272: quiet 10 minutes after a Heavy/Unsettled check-in via `StorageKey.lastLowCheckInAt`; `isShowingSafety` is false, Today draws no support card). Re-evaluated on every `load()` and when the entitlement changes (buying Plus removes the card).
- Taken: no-trial Monthly draws no card and no replacement — the no-trial pill and price lines are not drawn on Figma, so there is no copy to build (recorded, not designed).
- Taken: the card carries no dismiss button — not drawn on Figma; it returns whenever its conditions hold again.
- Accessibility (not drawn): the card is one button element (children combined), its label reads the title with the three additions, it keeps the 44 pt minimum target and its text wraps at the largest size.
- Copy: 5 new `today.plusCard.*` keys in English and Vietnamese; the 7-day/`$3.99` figures follow the Monthly offer through format strings, the Figma copy is the 7-day case.
- Spec: SCR-09 0.9 `review` (new B06, copy as built), FR-settings 0.8 `review` (new FR-283), _assets 0.5 `review` (new AST-281, generated with gemini from the CMP-R24 Steady mascot, Figma `107:20911`).

### CR-59 · A chosen word stays long enough to read its meaning
Raised-by: product owner, 2026-10-27 — "khi người dùng chọn 1 mục -> hiện description thì phải 1, 2 giây sau mới được chuyển. người dùng làm sao đọc được nhanh được"
Affects: SCR-10.B01, SCR-10.B02, FR-048.AC4; `CheckInViewModel` (`readingDwell`, `pendingAdvance`)
Status: accepted
Decided: 2026-10-27 — product owner (1–2 s); lead (1.5 s and the rules below)

- Taken: after a word is tapped on the mood, energy or stress step, the row shows the word's meaning and the sheet moves to the next step 1.5 s later (was 0.28 s, which hid the meaning before it could be read).
- Taken: tapping another word in that time marks it and restarts the 1.5 s; tapping the marked word again moves on at once, so a quick user is not slowed; "Not now — leave it empty" moves on at once (it has no meaning to read).
- Taken: in the edit sheet (CR-58) a scale reopened from its chip follows the same rule and returns to the tags and note step.
- Not drawn: Figma draws no countdown or "tap again" hint; none is added.

### CR-60 · One font, sentence-case titles
Raised-by: product owner, 2026-10-27 — "font chữ title IN HOA khó đọc quá. chuyển về 1 font và cân đối lại cỡ chữ cho chuẩn"
Affects: 02-design-direction (TOK-26, TOK-27, TOK-28, text styles), every screen title, pill label and big number; `AppTextStyle`, `SurfaceTextStyle`, Pixels widget heading, History share image; Figma text styles `Type/Display`, `Type/Title`, `Type/Numeral` and 239 layers that used Big Shoulders directly
Status: accepted
Decided: 2026-10-27 — product owner (one font, no uppercase titles); lead (sizes from the iOS type ramp)

- Taken: SF Pro is the only font. `Type/Display` SF Pro Bold 28/34 (iOS Title 1), `Type/Numeral` SF Pro Bold 34/41 with tabular figures (Large Title), `Type/Title` SF Pro Semibold 20/25 (Title 3); all three in sentence case, scaled with Dynamic Type as `title`, `largeTitle` and `title3`. Widget and watch surfaces: display Large Title Bold, title Title 2 Bold.
- Taken: layers that used Big Shoulders without a style were mapped by size (≥ 36 → Bold 34, 30–35 → Bold 28, 26–29 → Bold 22, 22–25 → Semibold 20, 18–21 → Semibold 17, smaller → Semibold size − 2) and set to sentence case.
- Kept (superseded by CR-61): small section labels ("ENTRIES · 2", "TAGS", "PLUS") stay uppercase in `Type/Label` (13 pt, tracked); they are labels, not titles. The DUOMOOD wordmark on Splash follows `Type/Display` (SF Pro Bold); the logo page is untouched.
- Kept for now (removed by CR-61): the Big Shoulders font files and their `UIAppFonts` entries stay in the app and widget bundles, unused by text styles, because removing them needs a hand edit of `project.pbxproj` membership exceptions.
- Replaces CR-38's two-font rule.

### CR-61 · Sentence-case labels, Big Shoulders removed
Raised-by: product owner, 2026-10-27 — "Sửa đi" (answering the two points CR-60 left open: uppercase section labels, unused font files)
Affects: every section label, eyebrow and widget/watch label (`Type/Label` and surface labels); `localization/{en,vi}.strings` (42 keys each); `.uppercased()` in Analysis, Insight threshold rule, onboarding check-in/receipt/reset, `SurfaceFormat.weekdayDayMonth`, `WatchComplicationText.stressCaps` (removed), `PlusCard`; four `Info.plist` files, `project.pbxproj` font exceptions; Figma (429 text layers); 35 spec files quoting the labels
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: labels are sentence case per " · " segment ("Entries · 2", "Tags", "This week · Average", "Earned · 5", "Vs yesterday", "Thu 22 Oct", "Breathe · 30 s"); acronyms and the wordmark keep their case ("DUOMOOD Plus", AI, CSV, PDF, EULA). Vietnamese follows the same rule ("Bản ghi · 2", "Thẻ", "5 ngày liên tiếp").
- Taken: Big Shoulders Display (Bold, ExtraBold, OFL licence) is removed from the bundle; the `UIAppFonts` keys are dropped from the app, widget, watch and watch-widget `Info.plist`, and the three `project.pbxproj` membership exceptions that listed the files are removed (hand edit approved by the product owner).
- Replaces CR-60's "Kept" items.

### CR-62 · Tips: Replay works at once, paced, never pointing off screen
Raised-by: product owner, 2026-10-27 — "Cố gắng cập nhật tip còn thiếu nếu cần. Phần tip UI phía dưới tôi thấy bị trống nhiều. Cứ làm theo đề xuất sau đó đồng bộ" (after the TipKit review)
Affects: FR-261…FR-270 (AC3, edge cases, pacing), FR-264.AC2 (as built), FR-115.AC3, `_inventory.md` tips note, `CMP-R30` (component note and Figma description `41:7340`); code `RetroTipStyle`, `TipSpotlight`, `TipGeneration`, `LaunchGate`, `SettingsViewModel.replayIntro`, `MonthField`, the ten tip types, `StorageKey.tipsGeneration` (replaces `tipsResetPending`)
Status: accepted
Decided: 2026-10-27 — product owner

- Fixed (appearance, Figma `41:7326`): the action row is 24 pt as drawn (bubble padding 16/12/12/16); the 44 pt touch area of "Got it" now extends outside the row instead of growing it, which left a band of empty cream under the action.
- Fixed (FR-264.AC2): holding a recorded day in the field marks TIP-04 seen; before, only "Got it" and ✕ did.
- Changed (FR-261…FR-270 AC3): "Replay the intro" brings the tips back at once, with no relaunch. TipKit cannot clear its datastore once configured, so each tip's id carries a replay generation (`DayGlanceTip`, then `DayGlanceTip.1`, …); generation 0 keeps the old ids, so tips already seen stay seen.
- Taken (pacing): a new tip on a tab's root screen (TIP-01…TIP-04) shows at most once an hour (`displayFrequency(.hourly)`); tips inside a flow the user started (TIP-05…TIP-10: Insight, the breathing session, the check-in sheet) ignore the pacing and show when their block appears. Right after onboarding the user meets one tip on Today instead of three in a row.
- Taken: a tip waits until its target is fully on screen (a target taller than the screen needs its top on screen); the scrim never points at a block below the fold that it also stops the user scrolling to.
- Taken (accessibility): the spotlight is a modal for VoiceOver, so nothing behind the scrim can be reached while a tip is open.
- Kept: the seen rule of CR-15 (no display-count limit; leaving the screen does not count as seen). No new tip is added: the remaining hidden gestures have a visible twin (chevrons beside the month swipe, the "•••" menu beside swipe-to-delete) or are standard iOS.
- Copy: TIP-06 body uses the typographic apostrophe, "We’ll remember your choice.", as quoted in the inventory.

### CR-63 · Onboarding introduces widgets and Apple Watch
Raised-by: product owner, 2026-10-27 — "Tôi cần vẽ thêm onboard. Ứng dụng của tôi có hỗ trợ watchOS và widget, cần được giới thiệu ra bên ngoài" (placement "after Reminder", "two separate screens")
Affects: SCR-29 (new, B01…B03), SCR-30 (new, B01…B03), WF-SCR-29, WF-SCR-30 (new), FR-284…FR-288 (new), FR-005.AC3, FR-028.AC3, FR-029.AC1, FR-030, FR-213.AC3; FL-01.E12, FL-01.E13, FL-01.E18…E20 (new); `_inventory.md` onboarding rows and progress, `_components.md` CMP-R25, SCR-02…SCR-08 and WF-SCR-02…WF-SCR-08 step counts; AST-282, AST-283 (new); Figma frames `114:20933`, `114:20959` in section `9:4365`; code `OnboardingViewModel` (`widgets`, `watch` steps, `hasPairedWatch`), `DeviceSteps`, `onboarding.widgets.*` and `onboarding.watch.*` keys
Status: accepted
Decided: 2026-10-27 — product owner (two screens, after Reminder); lead (routing, back paths and the rules below)

- Taken: onboarding is ten screens and 15 sub-steps: Welcome → Goal → Context → First check-in (mood · energy · stress · All set?) → Receipt → Reminder → **Widgets** (`SCR-29`, sub-step 10) → **Apple Watch** (`SCR-30`, sub-step 11) → Reset (pick · session · done, 12–14) → Free & paid (15). The progress track fills n/15 (was n/13).
- Taken: every way out of `SCR-06` ("Continue", "Continue anyway", "Not now — turn it on later in Settings") now pushes `SCR-29` instead of `SCR-07`; "Skip the rest" on `SCR-05` still goes to `SCR-06`.
- Taken: `SCR-29` is informational — no permission and no system API, because iOS cannot add a widget for the user. Its one action "Continue" pushes `SCR-30` when an Apple Watch is paired with the iPhone (the WatchConnectivity session is activated and `isPaired`), otherwise `SCR-07` (Pick). Back returns to `SCR-06`.
- Taken: `SCR-30` is shown only when a watch is paired and never otherwise; its one action "Continue" pushes `SCR-07`; back returns to `SCR-29`. Back from `SCR-07` Pick returns to `SCR-30` when a watch is paired, else to `SCR-29`.
- Taken: neither screen returns after onboarding, and neither is part of "Replay the intro" (CR-25 replays only the explanation steps of Welcome and Free).
- Taken (art): the heroes are exported from Figma as images, not rebuilt — AST-282 `onboarding-widgets` (node `114:20941`, 353 × 170) and AST-283 `onboarding-watch` (node `114:20967`, 353 × 186), PNG at 1x/2x/3x, one English image serves every language: the product owner chose not to draw a Vietnamese variant ("Bỏ qua tiếng Việt trên Figma", 2026-10-27). Both are decorative (hidden from VoiceOver; the screen text carries the meaning) and scale to the available width on narrow phones.
- Taken (layout, from Figma): the onboarding scaffold of `SCR-06` — top bar with back and the progress track, hero art, heading (`Type/Display` title, `Type/Body` secondary subtitle), one raised card (`surface/raised`, `radius/card`, padding 20, gap 12) holding a `Type/Title` heading and three numbered lines (number in `Type/Subhead Strong` in an 18 pt column, then `Type/Body` text), and a footer with only the `PrimaryPill` "Continue".
- Not drawn: Figma draws one default column per screen (no light, largest-text or error column); no state is added.
- Copy: `SCR-29` "Check in without opening the app." · "Add the widget to your Home Screen or Lock Screen." · "Add it in three steps" · "Touch and hold an empty spot on the Home Screen" · "Tap Edit, then Add Widget" · "Search for DUOMOOD and pick a size" · "Continue"; `SCR-30` "Check in from your wrist." · "Three taps on Apple Watch, even when your iPhone is out of reach." · "Find it on your watch" · "Open DUOMOOD from your watch’s app list" · "Add it to your watch face to keep it one tap away" · "Not there? Install it in the Watch app on iPhone" · "Continue".
- Spec: SCR-29 0.1 and SCR-30 0.1 `review` (new), WF-SCR-29 0.1 and WF-SCR-30 0.1 `review` (new), `_inventory` 0.9, `_components` 0.4 (CMP-R25 counts 15), SCR-02…SCR-08 and WF-SCR-02…WF-SCR-08 bumped by 0.1 (step of ten, n/15), 05-flows 0.3, FR-onboarding 0.5 (FR-284…FR-288), FR-feedback 0.5 (FR-213.AC3), COVERAGE range text, `_assets` 0.6 (AST-282, AST-283).

### CR-64 · Settings drops three lines and hides export; paywall preselects Monthly
Raised-by: product owner, 2026-10-27 — "xóa '48 entries · 3 Sep – 22 Oct 2026 · last export never' trên app và figma", "xóa 'Free · see what Plus adds' trên app và figma", "Xóa 'Replay the intro' trên app và figma", "Tạm ẩn 'Export all entries'", "tag 7 day trial và best value không được đẩy lên ra mép như figma", "Luôn chọn gói month khi vào pw"
Affects: FR-113.AC1, FR-113.AC3, FR-114.AC3, FR-115 (title), FR-115.AC3, FR-116.AC1, FR-117 (title), FR-117.AC1, FR-117.AC3 (title), FR-239.AC1, FR-239.AC2, FR-240.AC1, FR-261…FR-270, FR-285, FR-288; SCR-18, SCR-19; WF-SCR-18, WF-SCR-19; 01-prd; 07-roadmap PH-20.T01; Figma SCR-18 frames and FBK-09/10/17
Status: accepted
Decided: 2026-10-27 — product owner (all five changes)

- Taken: the YOUR DATA footnote is removed entirely — no count, no range, no last-export line. The delete confirm keeps "48 entries · 3 Sep – 22 Oct 2026" (FR-114, FR-209 unchanged). The export date is still stored on each completed export, only no longer printed.
- Taken: the Plan row on Free prints the value "Free" with no note; the Plus notes ("Monthly · renews 29 Nov", "Yearly · renews 29 Oct") are unchanged.
- Taken: the "Replay the intro" row is removed from PLAN & HELP. `replayIntro` and the `introReplay` route stay in code without a Settings entry point; FR-115.AC3 and the FR-261…FR-270 givens now read "the replay route is presented".
- Taken (temporary): the "Export all entries" row and its adjacent divider are hidden behind an `ExportVisibility` flag in `DataSection`; the export flow, its tests and its keys are untouched so the row returns by flipping the flag. FR-113 describes the row when visible.
- Taken: SCR-19 preselects Monthly on load for non-Plus (Yearly fallback when Monthly is unavailable); the "Nothing chosen" state is retired in the app. Figma paywall frames are untouched in this change — the "Nothing chosen" column is now stale and waits for a Figma pass.
- Fixed (appearance, app follows Figma): the plan tag ("7-day trial", "Best value") straddles the card's top edge with a 12 pt overhang (`PlanOptionRow.tagOverhang`), matching the Figma Note frame at y −12; the `alignmentGuide` inside the overlay did not move the tag.
- Figma: 8 Summary nodes, 8 "Free · see what Plus adds" subs and 9 "Row · Replay" frames (+ dividers) deleted across the SCR-18 and FBK frames; 9 "Row · Export" frames (+ dividers) hidden with `visible = false`.
- Spec: FR-settings 0.11, FR-states 0.5, SCR-18 0.8, SCR-19 0.9, WF-SCR-18 0.7, WF-SCR-19 0.6, 01-prd 0.5, 07-roadmap 0.4, FR-tips 0.6, FR-onboarding 0.6, _inventory 1.0.

### CR-65 · Onboarding widgets and watch steps become a heading and one hero
Raised-by: product owner, 2026-10-27 — "Đọc màn hình onboard watchapp và widget. Chúng ta đang làm nó hơi rối. Tôi cần 1 hero image + title + description thôi. Giới thiệu tượng trưng", "title và description ở trên", "Ảnh căn giữa không gian còn lại", then "k ổn. ảnh căn trên"
Affects: SCR-29.B01, SCR-29.B02 (deprecated), SCR-30.B01, SCR-30.B02 (deprecated); WF-SCR-29, WF-SCR-30; FR-285, FR-285.AC1, FR-288, FR-288.AC1; AST-282, AST-283; `_inventory` SCR-29/SCR-30 rows; Figma frames `114:20933`, `114:20959`, hero frames `114:20941`, `114:20967`, images `122:13117`, `122:13118`; code `DeviceSteps`, `onboarding.widgets.*` and `onboarding.watch.*` step keys (en, vi)
Status: accepted
Decided: 2026-10-27 — product owner (heading and one symbolic hero, heading on top, hero top-aligned); lead (art style, sizes and the rules below)

- Taken: `SCR-29` and `SCR-30` show only the title and subtitle at the top, one symbolic hero directly below them, and the footer "Continue". The numbered-steps cards `SCR-29.B02` "Add it in three steps" and `SCR-30.B02` "Find it on your watch" are removed with their copy; both blocks are `deprecated` so their IDs still resolve.
- Removed copy: "Add it in three steps", "Touch and hold an empty spot on the Home Screen", "Tap Edit, then Add Widget", "Search for DUOMOOD and pick a size", "Find it on your watch", "Open DUOMOOD from your watch’s app list", "Add it to your watch face to keep it one tap away", "Not there? Install it in the Watch app on iPhone"; the eight step keys are deleted from en and vi `Localizable.strings`. Titles, subtitles and "Continue" are unchanged.
- Taken (layout, from Figma): Body (gap 20, hug) = Question (Title `Type/Display`, Hint `Type/Body` in `text/secondary`, gap 8), then the hero frame (hug) holding the 320 × 300 image centred horizontally; the empty space falls between the hero and the footer. The footer is unchanged. A variant with the hero centred in the remaining height was built and rejected by the product owner ("k ổn. ảnh căn trên").
- Taken (art): AST-282 `onboarding-widgets` and AST-283 `onboarding-watch` are new hand-drawn retro illustrations generated with Gemini (gemini-image-mcp) from the reference `onboarding-hero@3x`, white background removed, no text — a cream widget card with the smiling yellow mood face, a violet "+" button, coral and sky app tiles and a gloved hand tapping it; an Apple Watch with a coral strap and a violet screen showing the face, tapped by a gloved finger. Both are placed in Figma as image rectangles 320 × 300 (FIT), `122:13117` in `114:20941` (renamed "SCR-29.B01 · Hero") and `122:13118` in `114:20967`, and exported from there at 1x/2x/3x (@3x 960 × 900) into the existing imagesets. One image serves every language; prompts are recorded in `_assets.md`.
- Taken (behaviour, unchanged): the art is decorative and hidden from VoiceOver; reading order title → subtitle → "Continue"; at the largest text size the screen scrolls and the hero keeps 300 pt; routing, back paths and "no permission" are as in CR-63.
- Fixed (art, product owner: "Phải sửa lại ảnh do vị trí các nút bấm trên watch sai"): the first AST-283 drew buttons on both sides of the case; it was regenerated from the owner's Apple Watch Ultra photo so the Digital Crown sits upper right and the side button below it on the same edge, with nothing on the left.
- Figma: the steps cards are deleted from `114:20933` and `114:20959`; the old Vietnamese art frames `114:21124` and `114:21146` are deleted.
- Not drawn: still one default column per screen (no light or largest-text column), as in CR-63.
- Spec: SCR-29 0.2, SCR-30 0.2, WF-SCR-29 0.2, WF-SCR-30 0.2, FR-onboarding 0.7, `_assets` 0.7, `_inventory` 1.1.

### CR-66 · Check-in reading time is 1.2 s
Raised-by: product owner, 2026-10-27 — "Trong app. thời gian delay sau khi chọn trong 3 step là bao lâu? 2 giây à", then "giảm xuống 1.2"
Affects: SCR-10.B01, SCR-10.B02, FR-048.AC4; `CheckInViewModel.readingDwell`
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: after a word is tapped on the mood, energy or stress step, the sheet moves to the next step 1.2 s later (was 1.5 s, CR-59). Tapping another word restarts the 1.2 s; tapping the marked word again and "Not now — leave it empty" still move on at once.
- Unchanged: the onboarding first check-in (`SCR-04`) keeps its 0.32 s select beat.
- Spec: FR-capture 0.6, SCR-10 1.3.

### CR-67 · The check-in note field is visible and lets the keyboard go
Raised-by: product owner, 2026-10-27 — "Tôi cần cập nhật lại UI phần nhập note cuối cùng check in. UI phần đó khó dùng, cần chạm ra ngoài để tắt bàn phím và vùng có thẻ nhập cần rõ ràng"
Affects: SCR-10.B04, FR-289 (new); WF-SCR-10 (note-field, interactions, state 13); Figma `6:4372`, `55:19313`, `6:4673` and every other `note-field`; new frame `122:13119`; code `TagsNoteStage`, `CheckInView`; key `checkIn.details.placeholder.note` (en, vi)
Status: accepted
Decided: 2026-10-27 — product owner (tap outside dismisses, the field must read as a field); lead (boundary widths, placeholder copy)

- Taken (appearance, Figma first): every `note-field` gets a 1 pt inside stroke bound to `color/border/subtle`; the new column "SCR-10 · Check-in · Tags & note · Writing (Retro Dark)" (`122:13119`) draws the focused empty field with a 2 pt `color/text/primary` stroke, the placeholder "Write a few words…" in `color/text/secondary` and the counter "0 / 500".
- Taken (behaviour): a tap anywhere inside the field's boundary starts writing (before, only the text line took the tap); a tap anywhere else on the sheet, or a scroll of the sheet, puts the keyboard away; buttons and chips keep their own taps.
- Copy: placeholder "Write a few words…" (vi "Viết vài dòng…").
- Not changed: the dictation control drawn in Figma is still not built (the keyboard's own dictation is used).
- Spec: SCR-10 1.4, WF-SCR-10 0.6, FR-capture 0.7 (FR-289 added).

### CR-68 · Shared images can be saved to Photos
Raised-by: product owner, 2026-10-27 — "Phần Share your month, tại sao sharesheet không có nút save photo nhỉ"
Affects: SCR-12 (share sheet), the badge share in `BadgeSheet` too; `duomood/Info.plist`; `en.lproj` and `vi.lproj` `InfoPlist.strings`
Status: accepted
Decided: 2026-10-27 — lead (a platform requirement, no product choice)

- Cause: iOS leaves "Save Image" out of the share sheet when the app does not declare `NSPhotoLibraryAddUsageDescription`.
- Taken: the key is declared with add-only wording — en "DUOMOOD saves the month or year image you share to your Photos. Nothing is read from your library.", vi "DUOMOOD lưu ảnh tháng hoặc năm bạn chia sẻ vào Ảnh. App không đọc gì từ thư viện của bạn." iOS shows it once, the first time the user saves.
- Not taken: no full library access and no in-app save button; the system sheet carries the action.
- Spec: SCR-12 0.11.

### CR-69 · The share image is the field, larger, with no summary line
Raised-by: product owner, 2026-10-27 — "Phần chia sẻ tôi muốn bỏ Steady 9 · Light 4 · Unsettled 4 · Heavy 2 · 19 of 22 days vùng chữ này. Làm cái phần tháng hoặc năm to hơn, rộng hơn"
Affects: SCR-12.B05, FR-069, FR-069.AC1, FR-070.AC2; WF-SCR-12 share-preview; Figma `9:3751` (preview `9:3943`, field `9:3971`, sheet `9:3970`); code `HistoryShareImage`, `HistoryShareModel`, `HistoryView`; key `history.share.value.days` removed (en, vi)
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: the summary line under the field is removed from the share image and the preview; the image now holds the period title, "DUOMOOD", the field, and the notes and tags only when their toggles are on.
- Taken: the month or year field spans the image's inner width (321 pt in a 353 pt image with 16 pt padding; was 157 pt). Figma: the summary text deleted, the field rescaled to 321 wide, the sheet moved up so "Share image" stays on screen.
- Spec: FR-history 0.6, SCR-12 0.12, WF-SCR-12 0.4.

### CR-70 · The year of colours and sharing move to Plus
Raised-by: product owner, 2026-10-27 — "UI pixel năm cần được làm mờ. Chia sẻ tháng và năm cần phải mua", then "Tôi đang sửa để có thể kiếm tiền. Hãy làm theo ý tôi và sửa lại tài liệu"
Affects: 01-prd F-08 (free/paid split, MVP check); SCR-08.B01, SCR-08.B02, FR-038, FR-039; SCR-12.B01, SCR-12.B05, FR-290 (new), FR-291 (new); SCR-19.B01, SCR-19.B02, FR-118; FR-212.AC2; WF-SCR-08, WF-SCR-12, WF-SCR-19; Figma SCR-08, SCR-19, FBK-11, FBK-12 and the flow map text, new frame `122:13221`; code `PaywallSource.year`, `.share`, `PaywallPerk.year`, `.share`, `HistoryView`, `FreeStep`; keys (en, vi)
Status: accepted
Decided: 2026-10-27 — product owner (scope: the year and sharing are paid); lead (lock pattern, copy)

- Taken (scope): Free keeps the check-in on every device and the month of colours; the year of colours and sharing the month or the year as an image move to Plus. This reverses the PRD promise "the month and the year of colours" on Free.
- Taken (year): on Free the year field is blurred with the existing Plus lock (`plusLocked`, blur 6, "DUOMOOD Plus" pill, as on Compare and Analysis); a tap opens the paywall from the year. The period title, range control and counts stay readable.
- Taken (share, product owner: "Vẫn cho nhấn vào chia sẻ. Khi nhấn nút bottom sheet mới chặn"): on Free the share preview still opens with the image; "Share image" closes the preview and opens the paywall from the share, and nothing is sent.
- Taken (paywall): new sources `year` ("See your whole year", leads with "Your year of colours") and `share` ("Share your month and year", leads with "Share your month and year as an image"); "Your year of colours" heads the default additions list.
- Copy (en / vi): "Your month of colours" / "Tháng đầy màu sắc của bạn" (key renamed `onboarding.free.body.month`); "Your check-ins and your month never sit behind a paywall." / "Check-in và tháng của bạn không bao giờ bị khóa trả phí."; "Check-in and month stay free" / "Check-in và tháng vẫn miễn phí"; "Nothing can be bought until plans load. Your check-in and month stay free." / "Chưa thể mua gì cho đến khi tải được các gói. Check-in và tháng của bạn vẫn miễn phí."; "Your year of colours" / "Năm đầy màu sắc của bạn"; "Share your month and year as an image" / "Chia sẻ tháng và năm thành ảnh"; "See your whole year" / "Xem trọn cả năm của bạn"; "Share your month and year" / "Chia sẻ tháng và năm của bạn".
- SCR-08 "Plus adds" now lists "Your year of colours", "Share your month and year as an image", "Comparisons over longer periods" (export and resets stay on the paywall).
- Figma: 17 text nodes updated, 4 "Plus adds" cards rewritten, "Your year of colours" row added to 6 additions lists, new column "SCR-12 · History · Year · Locked (Free) (Retro Dark)" (`122:13221`). Light and largest-text variants of the locked year are not drawn.
- Spec: 01-prd 0.6, FR-onboarding 0.8, FR-settings 0.12, FR-feedback 0.6, FR-history 0.7, SCR-08 0.7, SCR-12 0.13, SCR-19 0.11, WF-SCR-08 0.7, WF-SCR-12 0.5, WF-SCR-19 0.7.

### CR-71 · The year's share preview is blurred on Free
Raised-by: product owner, 2026-10-27 — "Phần bottom sheet chia sẻ năm. Bên trong đó có bảng năm, cần làm mờ nó"
Affects: SCR-12.B05, FR-291, FR-291.AC3 (new); Figma new frame `122:13740`; code `HistoryShareSheet`
Status: accepted
Decided: 2026-10-27 — product owner

- Taken: on Free the year field inside the share preview is blurred with the same Plus lock as the year screen (`plusLocked`, blur 6, "DUOMOOD Plus" pill); a tap on it closes the preview and opens the paywall from the share, like "Share image". The month preview is not blurred.
- Figma: new column "SCR-12 · History · Share preview · Year · Locked (Free) (Retro Dark)" (`122:13740`), cloned from `9:3751` with the locked year field `122:14014`.
- Spec: FR-history 0.8, SCR-12 0.14.

### CR-72 · The paywall leads with "Unlock every Plus feature" and drops export and reset tools
Raised-by: product owner, 2026-10-27 — "Paywall bỏ export, backup, bỏ reset tool, thiếu phần mở khóa tháng và năm hoặc từ nào đó nói đến mở các tính năng cao cấp"
Affects: SCR-19.B02, FR-118.AC2; WF-SCR-19; Figma additions lists `101:13884`, `103:19399`, `55:22293`, `9:5917`, `9:5994`, `55:20955`; code `PaywallPerk`, `PaywallViewModel.orderedPerks`, `.leadingPerk`, `PaywallView`; keys `paywall.additions.body.unlockAll` (new), `paywall.additions.body.export` and `.resets` (removed)
Status: accepted
Decided: 2026-10-27 — product owner (copy "Unlock every Plus feature"; export stays a Plus feature but is not listed)

- Taken: the additions list is "Unlock every Plus feature" (en) / "Mở khóa mọi tính năng Plus" (vi), set in the leading style, then "Your year of colours", "Share your month and year as an image", "Comparisons over 90 days and a year", "A recap of every month", "Charts and AI reads for mood, energy and stress". The source's own line moves up to sit right after the first line.
- Taken: "Export & backup" and "More reset tools" leave the paywall. Export in Settings still opens the paywall on Free with its own title "Keep your record safe"; no line leads for the export and reset sources.
- Spec: FR-settings 0.13, SCR-19 0.12, WF-SCR-19 0.8.

