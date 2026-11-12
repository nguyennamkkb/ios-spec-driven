# Choosing a navigation style

What each value becomes on a platform: `profiles/<platform>.md` section 9.

| Nav | Use when | Do not use when | Constraint |
|---|---|---|---|
| `push` | Drilling into detail within the same context; the user can go back | Independent tasks that need a clear finish or cancel | Needs a `pop` edge back |
| `modal` | Short, self-contained tasks (create, edit, pick) | Long multi-step tasks, or the main content of the app | Needs a `dismiss` edge out; a very short task may use a partial-height layer |
| `modal-full` | Immersive experiences (onboarding, camera, app lock) | Only because you want it "bigger" | Must have a `dismiss` or `replace` edge out |
| `tab` | Switching between peer areas | Going to a detail screen | Each tab keeps its own stack (`tab-navigation`) |
| `replace` | Swapping the UI root (onboarding done → main app) | Ordinary navigation | Changes the root, so no `pop` back |
| `pop` | Going back to the previous screen in the stack | | The system Back action |
| `dismiss` | Closing a `modal` / `modal-full` | | Returns to the screen below |
| `open-app` | A widget, extension or watch screen hands off to the phone app | Navigation inside one surface | Carries a `handoff-payload` |

## Rules

- Do not nest more than one level of sheet. If you need more, push inside the sheet.
- Deep links and notifications must put the user in **the right stack** with a sensible Back path — write down how the stack is built in the `ENTRY:` edge.
- Every edge records **the data passed along** (record ID, date, create/edit mode) — this is input for FR and DM in the logic step.

## Surfaces

### phone

The full toolbox above. Settle `tab-navigation` vs single `stack-navigation` first, then global sheets/`modal-full`.

### watch

- Root is entered from `ENTRY:wearable-launch` (also complications and watch notifications, recorded as their own `ENTRY:` edges when the PRD mentions them).
- Use a `stack-navigation` with at most two levels of `push`, or vertical paging (`tab-navigation` as vertical pages) for peer pages. Avoid `modal-full`; short `modal` confirmations are fine.
- Sessions are seconds long: the most common task should be one tap from the root.
- Handing off to the phone (editing long text, setup) is an edge `Nav: open-app` with the `handoff-payload` type and payload.

### widget (incl. `ongoing-activity` surfaces)

- A widget screen is a root: the system shows it, so it has no incoming edge. It has no internal navigation.
- Each tap target is an edge `From: SCR-<widget>` `Nav: open-app` to the app screen it opens. State the deep-link URL (`widgetURL` or `Link`) and the stack the app builds, e.g. `myapp://checkin?date=today` → Today root, then Check-in sheet.
- Interactive widget buttons (`quick-action`) that do not open the app are not edges; they belong to the logic step.
- If the widget has no SCR of its own, use `From: ENTRY:widget` or `From: ENTRY:ongoing-activity` instead.

### extension (`extension:<kind>`)

- One screen presented by the host app (share sheet, action menu, notification content, keyboard, Safari). It is a root: the checker needs no incoming edge for it.
- Record how the host presents it as an edge `From: ENTRY:extension` `To: SCR-<extension>` `Nav: modal`, naming the host and the activation rule (accepted content types) in the trigger.
- It ends in one of two ways: completes in place (write `Way back: completeRequest returns to the host` on its entry edge — the host is not an SCR, so there is no `dismiss` edge to draw) or opens the app (an edge `Nav: open-app` with the URL or `shared-storage` key carrying the payload).
- No stacks inside an extension; a second step is at most a `push` inside its own `stack-navigation`, and memory limits argue against even that.
- Shared data (the item being shared, the draft) travels through the `shared-storage`; name the key in the edge.

## Figma

Tool parameters: the `figma-agent-tools` skill. Flow board layout: the `figma-ui-flow` skill, `references/file-standards.md` §5.1.

| `Nav:` | `set_interactions` action | Destination |
|---|---|---|
| `push`, `tab`, `replace`, `open-app` | `NAVIGATE` | the `To` screen's `Default` frame (first appearance) |
| `modal` | `OVERLAY` | the `To` screen's `Default` frame (first appearance) |
| `modal-full` | `NAVIGATE` | the `To` screen's `Default` frame (first appearance) |
| `pop` | `BACK` | — |
| `dismiss` | `CLOSE` | — |

- The reaction sits on the control named in the edge's trigger: its instance node comes from the wireframe's `## Figma index` (region → `CMP` → node). A tap on the whole frame only when the trigger is the whole screen (a splash timer, a widget family).
- Transition duration and easing come from the motion `TOK`s (`{var: …}`), never typed numbers.
- When the edge's condition lands on a state that has a frame (`Error`, `Empty`), the destination is that state's frame instead of `Default`.
- `ENTRY:` edges are not reactions: each `FL` gets one `flowStart` on the frame its first edge opens, named `FL-NN · <flow name>`.
- `open-app` edges join two surfaces; the reaction goes on the widget, watch or extension frame and navigates to the app frame the deep link opens.
- The flow board `00 · Flow · Overall map` shows the same nodes and arrows as `## 4. Overall map`; label each arrow with its `FL.E` ID and `Nav:`. A screen added by a later edit gets its frame on the board in the same pass.

## Edge example

``markdown
#### FL-01.E02 · Open a day's detail
From: SCR-04
To: SCR-05
Nav: push
Status: active

- Trigger: tap a day in the calendar slot (WF-SCR-04, R2)
- Condition: the day has at least one entry
- Data: the selected date
- Way back: pop to SCR-04, keeping the scroll position
``

## Cross-surface edge example

``markdown
#### FL-03.E01 · Widget opens today's check-in
From: SCR-09
To: SCR-02
Nav: open-app
Status: active

- Trigger: tap the "Log mood" area of the home-screen widget (WF-SCR-09, R1)
- Condition: none
- Data: deep link `moodapp://checkin?date=today`
- Stack built: SCR-01 Today as root, SCR-02 presented as a sheet
- Way back: dismiss to SCR-01
``

## Mermaid example

``mermaid
flowchart LR
  launch((launch)) --> SCR01["SCR-01 Today"]
  SCR01 -- sheet --> SCR02["SCR-02 Check-in"]
  SCR02 -- dismiss --> SCR01
  subgraph widget
    SCR09["SCR-09 Mood widget"]
  end
  SCR09 -- open-app --> SCR02
``
