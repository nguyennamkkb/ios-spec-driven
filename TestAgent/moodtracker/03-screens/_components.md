---
spec: 03-screens/_components
version: 0.4
status: review
built_from:
  - 02-design-direction@1.0
updated: 2026-10-27
---

# Component catalogue · DUOMOOD

Read from the Figma file **namnl**, page 🧩 Components, on 2026-10-23 (CR-13). A screen file names a component by this `CMP` id; the anatomy, the states and the props live here, once. Colour and type are always the tokens in `02-design-direction.md`, never a value repeated here.

## How to read a row

- **Props** are the Figma variant properties; a screen states which combination it uses (for example `CMP-R05 State=Default, Theme=Dark`).
- **Theme** is `Dark` or `Light` where the set declares it; the two themes are the same component, so a screen only names the theme when it pins one. The sets without a Theme property are `CMP-R16`, `CMP-R19`, `CMP-R20`, `CMP-R21`, `CMP-R22`, `CMP-R23`, `CMP-R30`, `CMP-R35`, `CMP-R43`.
- Sizes are the master frame in the file; an instance may scale, never restyle.

## Component sets (42)

| Component | Master | Properties | What it is |
|---|---|---|---|
| `CMP-I Icon` | 600×264 | Name: chevron.left · arrow.right · checkmark · sparkle · pause · gear · plus · arrow.up.right · arrow.clockwise · xmark · mic · exclamationmark.circle · chevron.right · pencil · play · trash · book · briefcase · circles.overlap · battery.0 · battery.1 · battery.2 · battery.3 · wave.0 · wave.1 · wave.2 · wave.3 · square.and.arrow.up · slider.horizontal · rosette · ellipsis |  |
| `CMP-R00 RetroFace` | 386×98 | Mood: Rough · Low · Okay · Good · Great | Retro rubber-hose mood faces (art inside this set). Same Mood API as CMP-000 Emoji. Use 24–40pt in charts and chips, 96pt+ as hero. |
| `CMP-R45 RetroFace Paper` | 386×98 | Mood: Rough · Low · Okay · Good · Great | Retro faces recoloured to the Retro Paper palette (saturation rises with mood). Source the art in this set, recoloured in Lab space. |
| `CMP-R01 StateBand` | 1644×871 | State: Steady · Heavy · Light · Unsettled · Empty · Loading · Error; Theme: Dark · Light; Size: Default · Largest text | Today hero (SCR-09.B01). Colour = the day mood token; Big Shoulders day word + Retro/Title value; meta "n check-ins · last hh:mm"; delta sentence; ↗ opens the day (SCR-17); mascot breaks out 8pt below the band. Empty/Loa |
| `CMP-R44 WeekCell` | 687×148 | State: Logged · Today · Upcoming · Empty; Theme: Dark · Light |  |
| `CMP-R02 WeekStrip` | 1243×536 | Theme: Dark · Light; Size: Default · Largest text | Today · This week (SCR-09.B05). Quiet surface card; seven CMP-R44 WeekCell instances carry the colour; header link "n of 7 days ↗" opens SCR-14. Largest text = stacked header + day initials. |
| `CMP-R03 IconButton` | 428×124 | Style: Raised · Cream · Plain; Theme: Dark · Light |  |
| `CMP-R04 TabBar` | 2406×144 | Active: Today · History · Tools; Theme: Dark · Light |  |
| `CMP-R05 PrimaryPill` | 433×400 | State: Default · Disabled · Ink; Theme: Dark · Light |  |
| `CMP-R06 HabitChip` | 900×124 | State: Not done · Done; Theme: Dark · Light |  |
| `CMP-R07 LevelOption` | 1652×164 | State: Default · Selected; Theme: Dark · Light |  |
| `CMP-R08 ScaleOption` | 900×156 | State: Default · Selected; Theme: Dark |  |
| `CMP-R09 TagChip` | 900×128 | State: On · Off; Theme: Dark |  |
| `CMP-R46 ChoiceOption` | 900×160 | State: Default · Selected; Theme: Dark |  |
| `CMP-R10 TimeOption` | 900×154 | State: Default · Selected; Theme: Dark |  |
| `CMP-R11 DayCell` | 997×124 | State: Logged · Not recorded · Today · Upcoming; Size: Default · Mini; Theme: Dark · Light | History month grid day. Logged = mood tile with RetroFace (swap mood); Today adds the ring; Not recorded = dashed; Upcoming = date number. Mini = 22pt for the share preview. |
| `CMP-R14 ResetOption` | 1668×148 | Layout: Option · Row; State: Selected · Default; Theme: Dark · Light |  |
| `CMP-R16 PlanOption` | 866×148 | State: Default · Selected |  |
| `CMP-R18 BadgeRow` | 794×542 | State: Earned · Locked; Size: Default · Largest text |  |
| `CMP-R19 Badge` | 1000×280 | Badge: First check-in · First week · 25 check-ins · 100 check-ins · First reset · Ten resets · Five light days · A full month; State: Earned · Locked | Retro badge set (art inside this set). Earned = full colour art; Locked = same art desaturated at 45% with a cream lock chip. 96pt master; scale the instance (art and chip scale/pin). Never show a locked badge as a loss (DD-07). |
| `CMP-R20 Toast` | 425×428 | Type: Success · Undo · Error · Info · Badge | Bottom toast 16pt above the tab bar. Success/Info 4 s, Undo/Error/Badge 6 s, swipe down to dismiss. Haptic: success / warning / error. Reduce Motion: fade only. VoiceOver announces Title + Sub. |
| `CMP-R21 Sheet dialog` | 1339×523 | Type: Confirm · Destructive · KeepDiscard | Bottom sheet for decisions, replaces the centered dialog. Slides up over a 55% scrim, swipe-down or Secondary dismisses (except Destructive: only Cancel). One illustration per type sets the tone (art inside this set). Primary 56 |
| `CMP-R22 Popover` | 430×136 | Kind: Word · Day | Shown while a word, day or chip is held (or on the 5th tag tap). Tail points at the source. Dismisses on release; VoiceOver reads it as the element hint. |
| `CMP-R23 Inline banner` | 425×512 | Kind: Notifications off · Photos off · Dictation failed · Plans unavailable | Inline, in the flow of the screen (not floating). For permission and recoverable errors; always names the way out. Status colour never carries the meaning alone: icon + words. |
| `CMP-R24 Mascot` | 800×224 | Mood: Light · Steady · Unsettled · Heavy | Mood-aware mascot for the Today hero (art inside this set). Pick the pose from the day word: Light jumping, Steady watering, Unsettled under an umbrella, Heavy sitting under a small rain cloud. Before the first entry use Steady  |
| `CMP-R26 TextButton` | 540×124 | Layout: Full · Inline | Text action. Its text is always underlined (CR-37) in the text's own colour, so a text-only control reads as tappable; `Full` fills the width and centres the text, `Inline` hugs its text. |
| `CMP-R27 SecondaryPill` | 760×200 | Style: Outline · Filled · Ink · OnBlock; Theme: Dark · Light | Secondary actions inside cards and sheets (44pt). Outline on dark surfaces · Filled cream for a recover action · Ink on colour blocks for the chosen option · OnBlock outline on colour blocks. One PrimaryPill per screen;  |
| `CMP-R28 LevelMark` | 568×216 | Scale: Energy · Stress; Level: 1 · Drained · 2 · Low · 3 · Steady · 4 · Charged · 1 · Calm · 2 · Mild · 3 · Tense · 4 · Overloaded; Style: Disc · Ink · Cream | Level glyph for the Energy (battery) and Stress (wave) scales. Disc = 40pt cream disc for option rows and answer tiles; Ink / Cream = bare 24pt glyph, resizable, for compact surfaces (entry detail, watch, widgets). The w |
| `CMP-R30 Tip (TipKit)` | 1243×253 | Style: Inline · Popover · arrow top · Popover · arrow bottom | Maps to Apple TipKit through a custom spotlight: ink scrim 62 % with a hole round the target, the bubble above or below it with a 24×10 arrow. Bubble: block/cream, radius 20, padding 16/12/12/16, gap 12; content row = mascot 44 · title (Headline) over message (Callout 75 %) · ✕ 16; 1 pt divider; action row 24 pt indented 56 with “Got it” (Subhead Strong), its 44 pt touch area reaching outside the row (CR-62). Order via TipGroup(.ordered); seen on Got it, ✕ or using the target, no display-count limit (CR-15, CR-62). |
| `CMP-R31 Switch` | 400×112 | State: Off · On; Theme: Dark · Light | Toggle 52×32 (44pt hit area comes from its row). |
| `CMP-R32 SegmentItem` | 518×124 | State: Active · Default; Theme: Dark · Light | One segment of a segmented control (44pt). Active = cream pill; width follows its label (instance width override). |
| `CMP-R33 SheetProgress` | 788×112 | Step: 1 · 2 · 3 · Done; Theme: Dark · Light | Check-in sheet progress: label + three segments; segment fills mark the step. Done = "Done · add more?". |
| `CMP-R34 Avatar` | 400×120 | Theme: Dark · Light |  |
| `CMP-R35 GoalOption` | 400×124 | State: Default · Selected | Weekly goal 44pt circle (3–7) or None pill. |
| `CMP-R36 LevelCount` | 400×116 | Theme: Dark · Light | History legend chip: RetroFace + "Word n". Swap the face per mood. |
| `CMP-R37 StressChip` | 472×128 | State: Default · Selected | After-session stress pick (48pt, two per row). |
| `CMP-R38 AnswerChip` | 400×124 | Kind: With face · Word | Check-in summary chip on the Tags & note step. |
| `CMP-R41 ResetOffer` | 882×240 | Theme: Dark · Light; Size: Default · Largest text | Today · reset offered after a Tense/Overloaded save (SCR-09.B03): sentence · Start (SecondaryPill Outline) · dismiss ✕. Hidden when stress is Calm/Mild/not recorded. |
| `CMP-R42 TodaysCare` | 882×316 | Theme: Dark · Light; Size: Default · Largest text | Today · habits row (SCR-09.B04): Headline title + "n of 4" + CMP-R06 HabitChip × up to 5 (state per chip). |
| `CMP-R43 StateMessage` | 1227×387 | Kind: Empty · Error · Info | Empty / Error / Info (threshold) message that replaces a content block: mascot pose · Headline · one Callout sentence · one SecondaryPill action. Error adds a 1.5pt status/error edge. Keep the screen chrome (header, segm |
| `CMP-S01 StatusBar` | 898×134 | Theme: Dark · Light |  |
| `CMP-S02 HomeIndicator` | 380×85 | Theme: Dark · Light |  |

## Single components (6)

| Component | Master | What it is |
|---|---|---|
| `CMP-R12 EntryRow` | 361×84 |  |
| `CMP-R13 LiftRow` | 361×60 |  |
| `CMP-R25 ProgressBar` | 188×4 | Onboarding progress, one continuous bar across 15 sub-screens (CR-63). Override Fill width = 188 × step / 15. |
| `CMP-R39 NavBar` | 361×44 | Screen top bar: leading IconButton · title · trailing IconButton (swap or hide). |
| `CMP-R40 DictationButton` | 44×44 |  |
| `CMP-S03 Grabber` | 353×5 |  |

## Layers that are not components

- `LockChip` — the lock chip inside `CMP-R19 Badge` State=Locked (cream chip, ink lock). `CR-08` calls it "LockChip (from CMP-R19)"; it has no component of its own yet.
- `LOAD-01 Loader` — the half-ring on the splash and in a receiving sheet (360° / 1 s linear, `TOK-70`). It is drawn as a frame in section 01, not as a component set; it carries no `CMP` id because `CMP-R11` is DayCell.

## Ids renamed on 2026-10-23 (applied in the file)

| Was | Now | Why |
|---|---|---|
| `CMP-R00 RetroFace · Paper` | `CMP-R45 RetroFace Paper` | the id `CMP-R00` was used by two sets |
| `CMP-R02 WeekCell` | `CMP-R44 WeekCell` | the id `CMP-R02` was used by two sets |
| `CMP-R10 ChoiceOption` | `CMP-R46 ChoiceOption` | the id `CMP-R10` was used by two sets |

Every instance keeps working: only the set name changed, so this is a rename, not a re-parent.

`CMP-R15`, `CMP-R17` and `CMP-R29` remain unused numbers. `CMP-R28 LevelMark` keeps one `Level` property that lists both scales (Drained…Charged and Calm…Overloaded); an instance pairs `Scale` with the matching four options, so the other four combinations exist but are never placed. Kept as the file draws it — splitting the set would break the instances of the variants it dropped.

## Mapping to what the spec already said

| Spec reference | Component here | Note |
|---|---|---|
| `CMP-R02 WeekStrip` (Size=Largest text) | `CMP-R02 WeekStrip` + `CMP-R44 WeekCell` | the large-text variant becomes seven day rows |
| `CMP-R16 PlanOption` (`Show note` badge) | `CMP-R16 PlanOption` State=Default / Selected | the badge is drawn text inside each variant ("Best value" on Default, "7-day trial" on Selected), not a variant property |
| `CMP-R18 BadgeRow` (Size=Largest text) | `CMP-R18 BadgeRow` State × Size | stacks name, reason and count at large text |
| `CMP-R19` ("LockChip") | `CMP-R19 Badge` Badge × State | the lock chip is a layer inside State=Locked |
| `CMP-R21 Sheet dialog` | `CMP-R21 Sheet dialog` Confirm / Destructive / KeepDiscard | the earned-badge sheet is Confirm |
| `CMP-R22 Popover` | `CMP-R22 Popover` Kind=Word / Day | Kind=Limit was retired by `CR-08` |
| `CMP-R26 TextButton` | `CMP-R26 TextButton` Layout=Full / Inline | |
| `CMP-R28 LevelMark` | `CMP-R28 LevelMark` Scale × Level × Style | `Level` mixes both scales in one property; split it (S to F) |

## Every component a screen may use

`CMP-R00`, `CMP-R45` RetroFace Paper, `CMP-R01` StateBand, `CMP-R02` WeekStrip/`CMP-R44` WeekCell, `CMP-R03` IconButton, `CMP-R04` TabBar, `CMP-R05` PrimaryPill, `CMP-R06` HabitChip, `CMP-R07` LevelOption, `CMP-R08` ScaleOption, `CMP-R09` TagChip, `CMP-R10` TimeOption/`CMP-R46` ChoiceOption, `CMP-R11` DayCell, `CMP-R12` EntryRow, `CMP-R13` LiftRow, `CMP-R14` ResetOption, `CMP-R16` PlanOption, `CMP-R18` BadgeRow, `CMP-R19` Badge, `CMP-R20` Toast, `CMP-R21` Sheet dialog, `CMP-R22` Popover, `CMP-R23` Inline banner, `CMP-R24` Mascot, `CMP-R25` ProgressBar, `CMP-R26` TextButton, `CMP-R27` SecondaryPill, `CMP-R28` LevelMark, `CMP-R30` Tip, `CMP-R31` Switch, `CMP-R32` SegmentItem, `CMP-R33` SheetProgress, `CMP-R34` Avatar, `CMP-R35` GoalOption, `CMP-R36` LevelCount, `CMP-R37` StressChip, `CMP-R38` AnswerChip, `CMP-R39` NavBar, `CMP-R40` DictationButton, `CMP-R41` ResetOffer, `CMP-R42` TodaysCare, `CMP-R43` StateMessage, `CMP-I` Icon, `CMP-S01` StatusBar, `CMP-S02` HomeIndicator, `CMP-S03` Grabber.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First reading of the 🧩 Components page | CMP-* |
| 0.2 | 2026-10-25 | CR-37: every text-only action is underlined; CMP-R26 anatomy stated | CMP-R26 |
| 0.3 | 2026-10-27 | CR-62: CMP-R30 note matches the built spotlight and the 24 pt action row | CMP-R30 |
| 0.4 | 2026-10-27 | CR-63: CMP-R25 counts 15 sub-screens | CMP-R25 |
