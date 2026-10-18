# Glanceability on wearables

> Sources: Apple HIG *Designing for watchOS*, Wear OS *design principles*, Material 3 Expressive (watch).

## 1. Foundational principles

- **Apple:** prioritize **fast, glanceable, single-screen** interactions; reduce navigation depth; use the **Digital Crown**
  for scrolling/screen transitions; complications as entry points on the watch face; notifications for acting without opening the app.
- **Wear OS:** *critical tasks* (1–2 tasks) · *optimize for the wrist* (seconds) ·
  *better together* (split roles between watch/phone) · *always relevant* (time/place/activity) · *works offline*.
- **M3 Expressive (watch):** *embrace round* (use the full canvas), motion/springs, shape morphing,
  rich color (3 accents), variable font (Roboto Flex) for the round screen.

## 2. Design unit

- One **value** or **one state** per surface.
- **Icon + number** is the basic unit (e.g. "AAPL 121.96"); stacked text at most 2–3 lines.
- Gauges: **closed** = ratio; **open + range** = interval (with min/max labels).

## 3. The "few seconds" rule

- If it can't be understood in **≤ 3 seconds**, the design is wrong.
- No room for: paragraphs, tables, multiple columns, forms.
- Large/bold type for primary information; secondary at least 11 pt.

## 4. Offline & context

- Content must be **useful without connectivity** (workouts, beach trips).
- Update by **context** (time, place, activity) instead of staying fixed.
- **Stale/last-connected** state must be shown when data may be old.

## 5. Glanceability checklist

- [ ] 1 idea/surface; understood in ≤ 3 seconds.
- [ ] Large type, little text; labels ≤ 3 words.
- [ ] Gauge/graphics matched to the data type; labeled when needed.
- [ ] Legible when tinted/dimmed; never color alone.
- [ ] Offline has content; has a stale state.
- [ ] Contextual content (time/place/activity).
