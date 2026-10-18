# Surface selection & strategy

> Sources: Apple (WidgetKit/ActivityKit/Controls, Smart Stack), Android/Material (widgets, tiles),
> HIG.

## 1. Quick-selection table

| Purpose | Surface |
|---|---|
| Information all day, updated by schedule/context | **Widget / Tile** |
| Progress with a **start–end** | **Live Activity** |
| **Action** in one tap | **Control / Tile action** |
| 1 data point on the **watch face** | **Complication** |
| Update outside the app that needs attention | **Notification** |

> Primary purpose: **action → control** · **information → widget** · **progress → live activity**.

## 2. When NOT to use

- Widget for work that needs frequent action ⇒ **control**.
- Live Activity for static content ⇒ wastes budget, creates noise.
- Control for displaying long information ⇒ **widget**.
- Notification as a replacement for the app's main screen.
- Complication for complex content ⇒ **relevant widgets** (multiple cards).

## 3. Update strategy

```
ON A SCHEDULE (weather, calendar) -> timeline + reload policy
CHANGES INSTANTLY (prices, scores) -> push (APNs / watch connectivity) / invalidate from app
BY CONTEXT (time/place)           -> relevance (RelevanceKit / equivalent)
Has start–end                     -> Live Activity (realtime + clear ending)
```

## 4. Interaction limits

| Surface | Scroll | Input | Actions |
|---|---|---|---|
| Widget/Tile | ❌ | ❌ | App Intent (limited) |
| Live Activity | ❌ | ❌ | App Intent / tap deep link |
| Control | ❌ | ❌ | 1 tap |
| Complication | ❌ | ❌ | Tap opens app |

## 5. General design rules

- **One primary use case**; details open in the app.
- No scrolling; layout is **responsive** to size.
- Large type; never color alone; theme-aware.
- Deep link to the **right screen**; simple actions get status feedback.
- Respect the **budget**; show the **stale** state when needed.

## 6. Checklist

- [ ] Identify the primary purpose.
- [ ] Pick the right surface (§1) and avoid the anti-patterns (§2).
- [ ] Pick the right update path (§3).
- [ ] Keep interaction within limits (§4); deep link correctly.
- [ ] Budget + stale state; private when locked.
