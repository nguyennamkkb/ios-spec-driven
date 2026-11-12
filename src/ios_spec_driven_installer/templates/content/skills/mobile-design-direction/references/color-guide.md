# Colour guide

How step 2 checks the colours read from Figma and builds the ones the screens do not show. The user's colours win: this file finds problems and fills gaps, it never replaces a colour the user drew. A finding is shown at the confirmation (SKILL step 8) with the proposed fix; the user decides.

## 1. Roles

| Role | Count | Rule |
|---|---|---|
| primary | 1 hue | brand, main action, selected state; the most saturated thing on a screen |
| accent | 0–1 hue | highlights, rewards, badges; ≤ 10 % of a screen |
| neutral | 1 ramp | ground, surface, border, text; tinted 2–5 % toward the primary, never pure grey |
| status | success · warning · error · info | each with a strong (icon, text), a subtle (background) and a border shade |
| domain set | ≤ 8 | the PRD §8 scale colours (section 4) |

Checks — each failure is a finding:
- The primary never doubles as a status colour. A red or green primary → move error or success ±20° hue away and make it differ in lightness too.
- Info is a different shade from a blue primary; warning amber carries dark text.
- The brand colour is never the destructive action.
- Red and green states differ in lightness, not only hue (red–green colour blindness, about 8 % of men).

## 2. Building a missing colour — ramps, not new hues

1. Build a ramp 50 → 900 in OKLCH from each colour the user drew (primary, neutral, and any status colour they have); the drawn value sits at its natural step, usually 500–600. Lower the chroma toward both ends.
2. Step roles: 50–100 subtle fills · 200–300 borders and selected · 500–600 buttons and icons · 700–800 coloured text on light · 900+ strong text and dark grounds.
3. A missing colour (pressed, disabled, subtle status background, dark variant) is a step of an existing ramp. A new hue is added only for a role nothing covers (a missing status colour, a domain set) and is listed as new at the confirmation.
4. A contrast failure is fixed by moving to another step of the same ramp, never by inventing a hue.
5. Light primaries (yellow, lime, cyan) carry dark text.

## 3. Dark appearance

- Ground `#0F1115`–`#1C1C1E`, not pure black (pure black only for OLED-first media apps).
- Elevation is a lighter surface, not a shadow; layers may separate with a 6–10 % white border.
- Primary, accent and status lose 10–20 % saturation; accents use ramp step 300–400.
- Text about 87–92 % white for primary, about 60 % for secondary.
- Every pair is checked again in dark: a pass in light proves nothing in dark.

## 4. Domain set (PRD §8 scales)

- One colour per scale value, all in one chroma band, so no value looks "wrong".
- An ordered scale (intensity, level) reads by lightness too: a cool → hot or light → dark ramp.
- An emotional scale (mood, energy) never uses good = green / bad = red, and a low value never reuses the error colour.
- Every value is also carried by its PRD §8 word or an icon — colour is never the only signal.

## 5. Positioning check (SKILL step 3)

- Record the primary hue of the competitors named in `## 2` (up to 5).
- Within ±15° hue and similar lightness of the category leader → the palette is **Safe** (instant trust, little memorability). ≥ 30° away, or a different surface strategy (dark UI, warm neutral, monochrome + one accent) → **Distinct**. Write the label and the numbers; it informs the user, it does not change their colour.
- When the drawn screens have no dominant hue (grey wireframes), propose two directions — one Safe, one Distinct — each with primary, accent, surface strategy, one reference app and its main risk, and let the user pick at the confirmation.
- Market notes when the PRD targets them: in Vietnam red also means luck and celebration but stays the error colour in UI; gold reads as prosperity (a good reward accent); stock up/down is green/red in VN and the West, reversed in mainland China.

## 6. Anti-patterns (findings)

Rainbow UI with no dominant hue · three colours of equal weight · pure grey neutrals · white text on a light colour · neon on white · gradient behind body text · the brand colour on a destructive action · a status colour reused for brand or data.

## 7. Contrast

Text ≥ 4.5:1, large text ≥ 3:1, icons, borders, focus rings and chart marks ≥ 3:1, text on the primary button ≥ 4.5:1 — in light and dark. Write each pair in the Color palette `Against` / `Min` columns.
