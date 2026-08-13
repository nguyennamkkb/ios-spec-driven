# MoodTracker Reference Seed

Reference asset:

```text
assets/reference-moodtracker.png
```

This seed records the design language inferred from the supplied screenshot.

It is deliberately approximate because the screenshot is scaled and should not be treated as a source of fake pixel precision.

# Visual DNA

```text
Personality:
calm, approachable, lightweight, modern mobile

Density:
compact but not dense; small controls with clear section separation

Canvas:
very light warm/neutral gray

Primary accent:
bright clean blue

Selected surfaces:
pale blue/lavender tint

Positive semantics:
soft green/mint

Warning/neutral mood:
orange/amber used sparingly

Text:
near-black primary
mid-gray secondary
light-gray tertiary

Surfaces:
white or near-white
subtle borders
very restrained shadow

Shape:
soft rounded rectangles
moderate radius
pill only for chips/filter-like controls

Typography:
neutral system-sans
semibold headings
regular body
small compact metadata

Charts:
simple
flat
low-noise
semantic colors
thin grid/axis treatment

Navigation:
minimal iOS-like top bar / bottom tab treatment
```

# Suggested seed palette

Treat these as **starting hypotheses**, not exact sampled truth.

```text
neutral.0      #FFFFFF
neutral.25     #FAFAFB
neutral.50     #F5F5F7
neutral.100    #ECEEF2
neutral.200    #DDE1E8
neutral.400    #A0A6B0
neutral.500    #737983
neutral.700    #373B43
neutral.900    #14161A

brand.50       #EEF5FF
brand.100      #DCEBFF
brand.300      #8DBBFF
brand.500      #2F80FF
brand.600      #1F6FE8
brand.700      #1859BC

success.50     #ECFAF3
success.100    #D6F5E5
success.500    #45C985
success.600    #2EAD6D

warning.50     #FFF7E8
warning.500    #F4A62A

danger.50      #FFF0F2
danger.500     #E95D6A

lavender.50    #F2F1FF
lavender.200   #DAD7FF
```

# Suggested semantic mapping

```text
background.canvas        neutral.50
background.surface       neutral.0
background.subtle        neutral.25
background.selected      brand.50

text.primary             neutral.900
text.secondary           neutral.500
text.tertiary            neutral.400

border.subtle            neutral.100
border.default           neutral.200
border.focus             brand.500

action.primary.background brand.500
action.primary.foreground neutral.0
action.primary.pressed    brand.600

state.success            success.500
state.warning            warning.500
state.danger             danger.500
state.selected           brand.500
```

# Shape seed

```text
radius.xs   6
radius.sm   8
radius.md  12
radius.lg  16
radius.xl  20
radius.full 999
```

Refine after component-board screenshot review.

# Spacing seed

```text
4
8
12
16
20
24
32
40
48
```

# Reference improvements

Do not inherit these weaknesses from the screenshot if present:

- very small metadata text
- tiny compact chips with insufficient tap area
- excessive card/border usage
- page-specific spacing inconsistencies

The new system should feel inspired by the reference but more systematic and production-ready.
