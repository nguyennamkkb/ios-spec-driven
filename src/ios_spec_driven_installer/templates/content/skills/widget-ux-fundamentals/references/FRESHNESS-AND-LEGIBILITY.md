# Freshness, sizing & legibility

> Sources: Apple (HIG Widgets/Live Activities, WWDC25 widgets, WWDC26 WidgetKit foundations),
> Android/Material (widget sizing, style/theme).

## 1. Freshness

| Mechanism | When to use | Notes |
|---|---|---|
| Timeline + reload policy | Scheduled data | Has an **expiration** ⇒ guarantees a refresh after it |
| Invalidate from app | New data available | Reload immediately |
| Push (APNs) | Server-driven | Use for news/prices |
| Push from phone → watch | Watch connectivity | Keeps both devices in sync |
| Relevance | Contextually right content | Time/place/activity |

**Budget (Apple):** watch face ~**15–20 minutes** while in use; Smart Stack by **view frequency**;
Live Activity has its own budget. **Never** update continuously; **never** leave data silently stale.

## 2. Sizing & scaling

- **Apple:** family `systemSmall/Medium/Large/ExtraLarge` + accessory (circular/rectangular/inline/corner);
  widget templates survive **75%–125%**.
- **Android:** estimate by cell: 1 cell ≈ **40 dp**, n ≈ **70×n − 30 dp**; declare `minWidth/minHeight`
  cautiously; `minResize` for unusable thresholds; responsive/exact-size layouts.
- **Larger ⇒ add context along the axis**, don't just enlarge the type.

## 3. Legibility

- Type **≥ 11 pt** (Apple); weight **≥ medium** for primary information.
- Build hierarchy with **size / weight / line-height / letter-spacing** (type scale with 5 roles: display→body).
- Primary value is **largest**; secondary content smaller and sparse.
- **Concentric margins** with the corner radius; 16 pt standard (11 pt when grouping).
- **System radius** (Android); Apple follows the container.

## 4. Theme & tinted

- Use **color tokens / dynamic color** ⇒ matches the device theme; supports **light/dark** + contrast.
- **Tinted** (Apple): `widgetAccentable`, `widgetAccentedRenderingMode` (primary/accent/desaturated).
- **Never communicate with color alone**; check both tinted and Always-On dim.

## 5. Placeholder & states

- Placeholders **keep the layout stable** (avoid shifts when data arrives).
- Show **stale / last connected** when data may be old.
- Live Activity: end on time; never leave it "orphaned".

## 6. Checklist

- [ ] Pick the right update path; respect the budget.
- [ ] Stable stale/placeholder state present.
- [ ] Scales across 75–125% / multiple cell sizes without breaking.
- [ ] Type ≥ 11 pt; clear hierarchy.
- [ ] Concentric margins; system radius.
- [ ] Readable in light/dark/tinted/dim; never color alone.
