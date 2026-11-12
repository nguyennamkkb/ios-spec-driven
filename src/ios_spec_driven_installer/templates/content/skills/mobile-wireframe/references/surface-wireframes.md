# Watch, widget and extension surfaces — knowledge for step 4 (wireframe)

Read this file before wireframing any screen whose `Surface:` is not `phone`. These surfaces are ordered after every phone screen in the inventory (conventions section 12), so they are briefed and drawn last. Every rule of `wireframe-guide.md` still applies: no ASCII, no coordinates, no px/pt, no color codes — only regions, hierarchy, slots, interactions, states and adaptivity.

Platform grounds: the `platform-guidelines` of each selected platform for widgets and the `wearable`, read through the `mobile-ui-master` skill. When `02-design-direction.md` has `## 7. Platform targets`, use its target-specific DD/TOK in preference to the phone ones.

---

## 1. Widget (`Surface: widget`)

A widget answers one question at a glance. It is not a shrunken phone screen.

**Regions per supported family.** Write one region group per family the screen file says it supports, and name the family in the region title:

| Family | What it usually holds |
|---|---|
| small | One primary value or status; one tap target (the whole widget) |
| medium | The primary value plus one secondary context region or a short list; may hold a few tap targets |
| large | A short list or summary; still glanceable, never a full screen |
| accessory (lock screen: circular, rectangular, inline) | The primary value only, rendered in the system tint; inline is a single line of text |

Each family keeps the same `SCR-NN.Bxx` block assignment rule: every block appears in exactly one region **within each family**, or is explicitly marked "not shown in <family>" with the reason (for example "B02 not shown in small: no room for a second value without losing the primary").

**`ongoing-activity`** (also `Surface: widget`): regions per presentation — compact (leading and trailing), minimal, expanded, lock screen. Compact and minimal hold only the single most important live value; expanded and lock screen may add context and one action.

**Content slots.** Size every slot to real data at the smallest family: the longest realistic name, the largest number, the longest localized label. State what is truncated first and what is never truncated.

**Interactions.** Every tap target names the deep-link intent it opens: the phone screen (`SCR-NN`) and the state it lands in. Interactive buttons or toggles (`quick-action`) state the result and how the widget reflects it without opening the app.

**States.**
- `S-placeholder` is **required**: redacted/placeholder content shown in the widget gallery and before the first timeline entry. Describe which slots are redacted and which keep their shape.
- `S-default`, plus `S-empty` (no data yet — what invites the user into the app) and, when data comes from the network or needs a permission, `S-offline` / `S-permission`.
- Note how stale data is shown when the timeline has not refreshed.

**Adaptivity.** Tinted and accented rendering modes (which slots stay readable when color is removed), always-on / luminance-reduced display on the lock screen, the smallest family, the largest `text-scaling` the widget supports, `screen-reader` label for the whole widget and each tap target. Skip phone-only items such as orientation or scrolling.

## 2. Watch (`Surface: wearable`)

A watch session lasts a few seconds. The user raises the wrist, reads one thing, maybe taps once, lowers the wrist.

**Regions.** Exactly one glance region is `primary`: it holds the answer the user raised the wrist for and is fully visible without scrolling at the smallest case size. Other regions are `secondary` / `tertiary` and are reached by scrolling or the Digital Crown.

**Content slots.** Short labels and numbers; size them to real data at the smallest case. No paragraphs.

**Interactions.** Describe Digital Crown behaviour (scroll, adjust a value, and its haptic TOK), scroll behaviour, and taps. Prefer one primary action. Name hand-offs to the phone app when a task is too long for the wrist.

**States.** Short-session states: data still syncing from the phone (`S-loading` that never blocks the glance region when cached data exists), stale data, `S-offline` when the phone is not reachable, `S-success` confirming an action with a haptic TOK instead of a long message.

**Adaptivity.** Always-on / luminance-reduced display (what dims, what stays), tinted rendering where it applies, smallest case size, largest `text-scaling`, `screen-reader` reading order, `reduced-motion`.

## 3. Extensions (`Surface: extension:<kind>`)

The host app owns the frame. The extension does one job and returns.

**Regions.** Name the host-provided chrome (for example the share sheet's header or the keyboard's system row) as context, not as a region the app draws. Keep the app's own regions minimal — usually one `primary` region for the job and one for the confirming action.

**Interactions.** Describe the hand-off: what is returned to the host, what is handed off to the main app (`open-app`), and what happens on cancel.

**States.** `S-default`, `S-loading` when the job takes time, `S-error` with a way out, `S-success` that closes or returns to the host.

**Adaptivity.** Host size limits (the extension may get less height than a full screen), dark mode, `text-scaling`, `screen-reader`.

## 4. Additional self-check for surface wireframes

- Widget: one region group per supported family (or per `ongoing-activity` presentation); every block placed or marked "not shown" with a reason; slots sized to real data at the smallest family; `S-placeholder` present; every tap target names its deep-link intent; tinted/accented rendering and always-on covered.
- Watch: one primary glance region visible without scrolling at the smallest case; Digital Crown/scroll described; short-session states; always-on covered.
- Extension: host chrome named and not redrawn; regions minimal; hand-off and cancel described.
