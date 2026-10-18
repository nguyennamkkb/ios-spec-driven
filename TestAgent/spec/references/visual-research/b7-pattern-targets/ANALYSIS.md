# ANALYSIS · b7-pattern-targets

Functional cards read from `images/contact_sheet.png` on 2026-10-18. These study **how a screen does its job**, not its style; no layout, value or colour is taken from them.

## KEEP 02 — b7_02_The_inline_widget_is_probably_the_most_m.jpg — https://www.pinterest.com/pin/1055179387718032617/ — collected 2026-10-18
Serves: SCR-12 widget, SCR-15 watch glance
Job pattern: state one fact in words next to a value
Blocks: worded fact; the value it belongs to
Interaction: tap to open the surface it describes
States shown: current, stale
Steal: a fact phrased in words rather than a bare number
Avoid: a numeral without a label (the direction's anti-goal)
Fits direction: yes — DD-05, DD-06

## KEEP 03 — b7_03_Iphone_wallpaper_widget_pack_phone_wallp.jpg — https://www.pinterest.com/pin/4594023538294902528/ — collected 2026-10-18
Serves: SCR-15 watch glance
Job pattern: one dominant reading plus a tiny caption on a watch face
Blocks: dominant reading; caption
Interaction: none on the face (tap opens the app)
States shown: current, dimmed
Steal: one dominant element with everything else at caption size
Avoid: two equal elements competing
Fits direction: yes — DD-06 (one reading per view)

## MAYBE 04 — b7_04_637822366008184094.jpg — https://www.pinterest.com/pin/637822366008184094/ — collected 2026-10-18
Serves: SCR-12 widget
Job pattern: a gallery sheet presenting the families together
Blocks: family previews
Interaction: tap a family
States shown: default
Steal: how families are compared before adding one
Avoid: previews without labels
Fits direction: partly — DD-05 wants the label to survive the preview

## KEEP 11 — b7_11_4608730614543549504.jpg — https://www.pinterest.com/pin/4608730614543549504/ — collected 2026-10-18
Serves: SCR-13 Live Activity
Job pattern: the activity is designed as four presentations of the same event
Blocks: Lock Screen presentation; Dynamic Island compact; minimal; expanded
Interaction: tap to open the app; the event updates on its own
States shown: active, ending, ended
Steal: design every presentation, not just the Lock Screen one
Avoid: leaving the activity hanging after the window
Fits direction: yes — supports F-06 and DD-07 (nothing to fail)

## KEEP 17 — b7_17_Best_Practices_for_Using_Live_Activities.jpg — https://www.pinterest.com/pin/574279390008644509/ — collected 2026-10-18
Serves: SCR-12 widget
Job pattern: a control acts inside the widget without opening the app
Blocks: control; the state it changes
Interaction: tap the control; the state changes in place
States shown: idle, changed
Steal: one in-place action with immediate feedback
Avoid: an action that silently fails
Fits direction: yes — DD-03, DD-02 (the accent sits on that single control)

## KEEP 21 — b7_21_911908624531431872.jpg — https://www.pinterest.com/pin/911908624531431872/ — collected 2026-10-18
Serves: SCR-12 widget family
Job pattern: each widget in the family holds one metric and a small trend, sharing one shape
Blocks: metric; small trend mark
Interaction: tap to open the related screen
States shown: fresh, stale
Steal: a family that stays one-idea per widget
Avoid: adding a second metric to the small size
Fits direction: yes — DD-06

## KEEP 24 — b7_24_CaWat_WatchOS_Design_Your_App.jpg — https://www.pinterest.com/pin/1083326885406140271/ — collected 2026-10-18
Serves: SCR-12 widget
Job pattern: a dot-matrix of recent days with a short title
Blocks: title; dot matrix
Interaction: tap to open history
States shown: full, partial
Steal: the dot matrix as the widget's content
Avoid: a chart in a widget
Fits direction: yes — DD-06; the pattern behind the seven-day dot row

## MAYBE 26 — b7_26_Apple_Watch_OS_-_UI_Screens.jpg — https://www.pinterest.com/pin/28288303898760489/ — collected 2026-10-18
Serves: SCR-12 widget
Job pattern: micro forms: ring, bar and gauge as one-value widgets
Blocks: one value per micro form
Interaction: tap to open
States shown: default, updated
Steal: small forms for one value
Avoid: a gauge without its label
Fits direction: partly — the label is the condition

## KEEP 30 — b7_30_106749453660222470.jpg — https://www.pinterest.com/pin/106749453660222470/ — collected 2026-10-18
Serves: SCR-15 watch glance
Job pattern: a watch face built around one mark, everything else quiet
Blocks: one mark; miniature caption
Interaction: none on the face
States shown: current, dimmed
Steal: the watch face as a single glance object
Avoid: a busy face with several readings
Fits direction: yes — DD-06, and watch token TOK-34

## KEEP 36 — b7_36_873909502683770204.jpg — https://www.pinterest.com/pin/873909502683770204/ — collected 2026-10-18
Serves: SCR-15 watch glance
Job pattern: complications show labelled values, legible at the smallest size
Blocks: up to three labelled values
Interaction: tap a complication to open the app
States shown: current, dimmed
Steal: a label with every value, always
Avoid: values distinguished by colour only
Fits direction: yes — DD-05, TOK-34

## MAYBE 40 — b7_40_Regarder_Minimal_2_Watch_Face.jpg — https://www.pinterest.com/pin/1137440449694621458/ — collected 2026-10-18
Serves: SCR-15 watch glance
Job pattern: a single dial as the face's whole identity
Blocks: dial; miniature caption
Interaction: none
States shown: current, dimmed
Steal: one dial, one caption
Avoid: a dial that needs a legend
Fits direction: yes — as the lower bound of watch density

## GROUPING — 3 groups
- **Group A "One idea, stated in words, acted on in place"** (members 17, 21, 24, 02) — thesis: a widget holds one idea, states it in words beside its value, and can act in place.
- **Group B "One dominant object"** (members 03, 30, 40) — thesis: a watch face or glance carries one dominant object with everything else at caption size.
- **Group C "Labelled at the smallest size"** (members 36, 26, 04) — thesis: every value keeps its label, and complications or micro widgets are legible at the smallest family and in the dimmed state.
Verdict: take **Group A** for SCR-12 (one idea per widget kind, in-place one-tap log, the dot-matrix week) and SCR-16's return string, **Group B** for SCR-15 (the glance composition) and **Group C** for SCR-14/SCR-15 legibility (a label with every value, checked in the dimmed state). Nothing archived; 04 and 26 are kept as conditions rather than patterns.
