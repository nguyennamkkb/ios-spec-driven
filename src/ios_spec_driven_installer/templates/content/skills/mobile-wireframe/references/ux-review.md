# UX review before drawing

A screen is cheapest to fix while it is still a line in the inventory, then a line in the inventory, then a wireframe document. This file is the UX yardstick used at those points — `mobile-wireframe` Phase A (journey walkthrough) and Phase B (options, heuristic pass and information grid on each document) — so that Figma draws structures that already work. The `mobile-ui-master` skill's review mode supplies the perceptual questions; this file supplies the task, heuristic and severity side.

Every finding answers three questions: **who** (the persona and moment of use from `01-prd`), **which job** (the core loop or core task it serves), and **what it costs** the user (steps, time, thinking, errors). A finding without evidence (the screen, block or region, and the rule it breaks) or without a concrete fix is not written. "Looks better" is not a reason; a fix ties to a task or a `KPI`.

## 0. Pre-flight questions

Long work drifts: by the tenth screen the persona, the direction and the fix made on the last screen have faded. Before each screen, ask yourself these questions and answer them from the upstream files (PER, F, DD, SCR, node ids, the journey walkthrough), not from memory. The answers are not written into the spec; they are the yardstick the finished file is checked against before it is marked done. An answer the upstream files do not give is never guessed — ask the user or raise a `CR`.

**Before a wireframe document** (`mobile-wireframe` Phase B):
1. Who uses this screen, when and in what mood? (PER, moment of use)
2. Which job or core-loop step does it serve, and what does "done" look like? (F, Goal metric)
3. What must win the First Glance, and what can wait?
4. Where does the user come from, where do they go next, and what is the way back? (journey walkthrough)
5. What already exists for it? (drawn frame or proof node id, `CMP`s)
6. Which DDs govern it, and which anti-goal is most at risk here?
7. What can go wrong (edge cases), and which PRD §8 scale does it show?
8. What did the review of the previous screen fix that must not repeat here?

**Before drawing** (`mobile-screens`, with the grid from the same document):
1. What are the Goal and First Glance in the screen file?
2. What is the primary action, where does it sit, and is it in the thumb zone?
3. Which regions, in priority order, and which `CMP` builds each?
4. Which states must be drawn (rows of `## States`)?
5. Which DDs, anti-goals and motifs apply?
6. What did the previous screen's Figma review (mobile-screens) fix that must not repeat here?

## 1. Journey walkthrough (Phase A, before the inventory is approved)

Walk the **core loop** (`01-prd` §1) and the 1–3 most important other tasks of the Must features through the inventory, from the entry point (app launch, notification, widget) to done — once as a **first-time user** and once as a user **returning after a week** (is the way in still obvious, is unfinished work kept?). Taps, screens and depth are signals, not limits: a deeper path with clear labels beats a short one with vague ones.

| Task | Path (entry → SCR → … → done) | Taps | Screens | Fields typed | Depth | Way back at each step | Findings |
|---|---|---|---|---|---|---|---|

At every step ask the four cognitive-walkthrough questions; each "no" is a finding:
1. **Want** — will the user try to do this here? Nothing (permission, login, paywall, setup) stands before the value it serves.
2. **See** — is the control visible, not only a gesture or buried in a menu?
3. **Link** — do its label and place match the goal in the user's words (information scent)?
4. **Progress** — after acting, does the user see the result and a way on or back, with nothing entered lost and no dead end?

Then run the `mobile-ui-master` skill with `mode=review target=prototype` on the same paths (state sequence per task). Fix BLOCKER and HIGH findings by changing the inventory — add, merge, remove or reorder screens — before asking for approval; show the table and the remaining findings with the inventory.

## 2. Heuristics (each wireframe document in Phase B)

Nielsen's ten heuristics, read for the selected platforms and for what the spec can already show:

| # | Heuristic | Check in the screen file / brief |
|---|---|---|
| H1 | Visibility of system status | Loading, saving and success are visible (a state, an `FBK` or a haptic); a multi-step task shows where the user is |
| H2 | Match the real world | Copy uses the persona's words and the PRD §8 vocabulary, not internal terms; actions are specific verbs ("Save entry", never "Learn more" or a vague "Continue"); dates, numbers and currency follow the locale |
| H3 | User control and freedom | Back or close on every pushed screen and sheet; undo or confirmation after a destructive action; a long task can be left and resumed |
| H4 | Consistency and standards | platform patterns (`primary-nav` for top-level areas, `top-bar`, `modal` layers for short independent tasks); the same action has the same `CMP`, icon and place on every screen |
| H5 | Error prevention | Inline validation, the right keyboard and `textContentType`, sensible defaults, a disabled action says why |
| H6 | Recognition over recall | Choices are shown (chips, pickers, recent values), not typed from memory; what the task needs is on the screen |
| H7 | Flexibility and efficiency | A shortcut for frequent users where the PRD supports it (swipe actions, long press, App Shortcuts, widget, quick entry) |
| H8 | Aesthetic and minimal design | One primary action per screen; secondary information disclosed progressively; no block without value (`mobile-ui-master` information budget) |
| H9 | Recover from errors | Each `error` state says what happened and how to fix it, keeps what was entered, and has a way out |
| H10 | Help in context | An empty state names the next action; help is a `TIP` at the moment of need, not a help page |

## 3. Mobile checks

- **Touch and gestures:** hit targets at least 44×44 px with at least 8 px between them; the primary action of a frequent task sits in the thumb zone (lower half) or a bottom bar; a destructive action sits away from it and looks different; a gesture is never the only way, and system edges are not overridden.
- **Navigation:** 3–5 tabs, each a top-level area; a sheet warns before closing with unsaved input; returning to a screen keeps its scroll position and filters.
- **Input:** ask only what the task needs now; pickers, chips and steppers for small sets; labels stay visible (a placeholder is not a label); the keyboard never covers the active field.
- **Attention (Von Restorff, Hick):** only the primary action stands out; a screen that asks for a quick decision shows few choices, one of them recommended.
- **Feedback (Doherty):** every tap answers within 400 ms; structured content loads with a placeholder layout, not a lone spinner; simple actions update at once and roll back on failure.
- **Progress and memory (Goal-gradient, Zeigarnik, Peak-End):** progress is visible and never resets; unfinished work is kept to resume; people judge the experience by its peak and its end, so delight moments sit at the core-loop reward and at task end.
- **Permissions and motion:** a priming screen before the system prompt and a path for "denied"; each animation guides, confirms or keeps context and never blocks input (values live in motion `TOK`).

Accessibility (contrast, `text-scaling`, `screen-reader`, colour not the only signal, `reduced-motion`) is checked by the direction's colour guide and the `mobile-screens` Figma review; here only flag what the structure already breaks (information carried only by colour, a control with no possible label).

## 4. Severity and priority

Use the `mobile-ui-master` severity words so every review speaks one scale:

| Severity | Means |
|---|---|
| BLOCKER | The user cannot finish the core loop or a core task, loses data or loses money |
| HIGH | Frequent errors or a large slow-down; many users would give up |
| MEDIUM | Annoying, with a workaround |
| LOW | Cosmetic or minor |

Priority = severity (BLOCKER 4 · HIGH 3 · MEDIUM 2 · LOW 1) × reach (1 few · 2 some · 3 most users) × core (2 on the core loop or a core task · 1 elsewhere). BLOCKER and HIGH are fixed before the file moves on; MEDIUM is fixed or listed with a reason under Open questions; LOW is fixed when cheap. A finding whose cause is upstream (a missing feature, a wrong scale, a wrong direction) is a `CR`, not a local workaround.

## 5. Choosing between options (Phase B step 4)

Score each viable option 1–5 on:

1. **Task efficiency** — steps, time, chance of error.
2. **Familiarity** — platform conventions and patterns users already know.
3. **Accessibility** — `text-scaling`, `screen-reader`, one-handed use.
4. **Space to grow** — holds more content and the PRD's later releases without a redesign.
5. **Build cost** — high score = cheap (platform feasibility, existing `CMP`).
6. **Risk** — what it breaks for habits the persona already has.

When two options score close, take the one with fewer steps and the more familiar pattern. Write the chosen option, the reason, and a **revisit condition** tied to a `KPI` or the screen's Goal metric ("if check-in completion stays under 60 % after two weeks, try option B").

## 6. Anti-patterns to flag

- Sign-up or login before the user has seen any value.
- Every permission asked at first launch.
- Core features hidden in a hamburger menu instead of a tab bar.
- A placeholder used as the only label.
- Generic errors ("Something went wrong") with no fix and no way out.
- Rating or upsell prompts that interrupt a task.
- Delete or cancel next to confirm, in the same style.
- Infinite scroll where the user needs to find one item again.
- Dark patterns: hidden cancel, pre-ticked consent, fake urgency.
