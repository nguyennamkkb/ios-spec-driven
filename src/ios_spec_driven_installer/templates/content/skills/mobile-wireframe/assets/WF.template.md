---
spec: 04-wireframes/WF-SCR-NN-slug
version: 0.1
status: draft
built_from:
  - 02-design-direction@X.Y
  - 02-components@X.Y
  - 03-screens/SCR-NN-slug@X.Y
updated: YYYY-MM-DD
---

# WF-SCR-NN · Wireframe <screen name>
Trace: SCR-NN, DD-01
Status: active

## References

- Screen: SCR-NN — <goal, one line>
- Surface: phone | watch | widget | extension:<kind> (from the screen file)
- Governing principles: DD-01 <why>
- Option chosen in step 3: <option name, one line>

## Layout regions

<!-- Only the screen the launch screen must resemble has R0. See references/onboarding-wireframes.md section 1. -->
### R0 · Launch screen
- Keeps: <background TOK-.., navigation bar / tab bar if any>
- Drops: all text and dynamic content
- Matches: light/dark, orientation

### R1 · <region name>
- Blocks: SCR-NN.B01
- Priority: primary | secondary | tertiary — <reason>
- Surface: L0 none | L1 tonal | L2 primary | L3 elevated | L4 expressive — <reason: grouping / interaction / emphasis / state / hierarchy / focus / navigation / readability / brand>
- Relation: <to other regions, visibility conditions>
- Principle: DD-01
- Built from: <CMP-NN, or new — reason>

<!-- Widget: one region group per supported family, family in the title, e.g. "R1 · <name> (small)".
     `ongoing-activity`: per presentation (compact leading/trailing, minimal, expanded, lock screen).
     Watch: exactly one primary glance region. Extension: name the host chrome, keep own regions minimal.
     See references/surface-wireframes.md. Delete this comment for phone screens. -->

## Content slots

- **<slot name>** · <kind> · source: <data> · copy: <key from the screen's ## Copy> · <realistic length / value range> · type TOK-.. · color TOK-.. · overflow: <behaviour>
- **<image slot>** · image · AST-NN · <role> · <placement: full-bleed | inset | spot | background> · <aspect> · surface: <code from mobile-app-imagery surfaces.md> · concept: <one line> · pattern: <V1–V9 or in-app> · coverage: <e.g. spans 90 % width / bleeds past top and sides> · <what the text/CTA zone leaves free> · native layers: <chips, bubbles, cards over it, or none> · alt: <what it shows, or `decorative`>

## Interactions

| Control | Gesture | Result | Feedback | Intent | Interaction rule |
|---|---|---|---|---|---|
| <slot> | tap | <→ SCR-NN | → FBK-NN | → data: … | → S-<state>; widget: deep-link intent → SCR-NN and state> | TOK-.. | <why, DD-..> | <tappable text / dismissal / lock / —> |

## States

<!-- One state per row of the screen's ## States table (both appearances share one WF.S). -->

### WF-SCR-NN.S-default · Default
- <short description>

### WF-SCR-NN.S-empty · No data yet
- Caused by: <the edge case in the screen file>
- Regions that change:
- Replacement content: <copy keys>
- Way out: <control → result>

<!-- Widget surfaces: WF-SCR-NN.S-placeholder (redacted/placeholder content) is required. -->

## Adaptivity

<!-- phone items below. Widget / watch: replace with tinted/accented rendering, always-on / luminance reduced,
     smallest family or case size, largest `text-scaling`, `screen-reader`. Extension: host size limits, dark mode,
     `text-scaling`, `screen-reader`. -->
- Largest `text-scaling`: <which regions reflow, which slots shorten, what is never truncated>
- Smallest supported screen: <which region to keep first>
- Dark mode: <notes beyond tokens>
- `screen-reader`: reading order <R1 → R2 …>; labels for controls without text
- `reduced-motion`: <which motion is replaced by what>

## Figma index

<!-- Filled by step 4d from find_nodes: the section, every state frame, and region → CMP → instance node id. -->

| Item | CMP | Node |
|---|---|---|
| Section `SCR-NN · <Name>` | — | <node id> |
| Frame `SCR-NN · <Name> · Default · Dark` | — | <node id> |
| R1 · <region name> | CMP-NN | <node id> |

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | <concrete: which region / slot / interaction follows it> |

- Anti-goals respected: <each anti-goal of the chosen direction — measured here>
- Signature motifs used: <which region carries which motif>
- Interaction rules used: <which, where>
- Vocabulary: PRD §8 words only — <scales shown in slots>
- Anti-slop scan (style vocabulary section 5): <none found | found and fixed: …>
- Review: brief `ux-review.md` §2, §3, §6 and `mobile-ui-master` mode=review target=lowfi · Figma 4c (`audit_design`, `stress_test`, mode=review target=highfi) — <BLOCKER/HIGH findings fixed>
- Largest text (AX5): <pass / what was fixed> — checked on a temporary clone of Default, clone deleted
- Verdict: <on direction | drift found and fixed: …>

## Self-check

- ⬜ Traces to the right SCR-NN and at least one DD; every region names its CMP or "new" with a reason
- ⬜ (Splash/onboarding/first screen) Meets section 6 of onboarding-wireframes.md; R0 only on the screen the launch screen resembles
- ⬜ Every SCR-NN.Bxx block sits in exactly one region; no element outside a block
- ⬜ Every region has a visual priority, a surface level with a reason, and a governing DD
- ⬜ One WF.S per row of the screen's ## States, each with its cause and way out; slots cite copy keys from ## Copy
- ⬜ Every action of the screen's blocks is an Interactions row whose Result names → SCR-NN, → FBK-NN, → data or → S-<state>
- ⬜ Direction check cites the governing DDs, every anti-goal, the interaction rules, the motifs, the anti-slop scan and the reviews; verdict "on direction"
- ⬜ Color, type, spacing, motion and haptics referenced only by TOK ID
- ⬜ Adaptivity complete for the surface (phone: `text-scaling`, small screen, both appearances, `screen-reader`, `reduced-motion`)
- ⬜ Figma: one frame per ## States row with the standard name; the user's drawn screen kept as Default; audit_design and stress_test clean
- ⬜ Sync: the screen file's Figma: and Node column filled; ## Figma index complete; 00-figma-todo.md up to date
- ⬜ (Widget) Regions per supported family or `ongoing-activity` presentation; slots sized to real data; S-placeholder present; every tap target names its deep-link intent; tinted/accented rendering and smallest family covered
- ⬜ (Watch) One primary glance region; Digital Crown/scroll interactions; short-session states; always-on and smallest case covered
- ⬜ (Extension) Host chrome named and not redrawn; minimal regions; hand-off described
- ⬜ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
