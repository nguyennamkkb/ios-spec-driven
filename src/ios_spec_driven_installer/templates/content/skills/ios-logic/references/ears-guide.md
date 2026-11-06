# EARS and acceptance criteria

EARS (Easy Approach to Requirements Syntax) forces every requirement into a fixed structure, so it is less ambiguous and easy to turn into tests. Keywords are written in capitals.

## The 5 patterns

| Pattern | Syntax | Use when |
|---|---|---|
| Ubiquitous | `THE SYSTEM SHALL <behaviour>` | Always true |
| Event-driven | `WHEN <event> THE SYSTEM SHALL <behaviour>` | Responding to an event |
| State-driven | `WHILE <state> THE SYSTEM SHALL <behaviour>` | True for the whole of a state |
| Optional feature | `WHERE <feature/setting is enabled> THE SYSTEM SHALL <behaviour>` | Depends on a setting |
| Unwanted behaviour | `IF <bad condition> THEN THE SYSTEM SHALL <behaviour>` | Errors, exceptions |

Patterns can be combined: `WHILE <state>, WHEN <event> THE SYSTEM SHALL …`.

## Example FR

```markdown
### FR-004 · Save a mood entry with one tap
Trace: SCR-02.B01
Status: active

WHEN the user picks a mood level THE SYSTEM SHALL save a new entry with that level and the current time, without a confirmation step.

#### FR-004.AC1 · Saved immediately
Status: active

- Given no entry exists for today
- When the user picks level 4
- Then exactly 1 new entry exists with level 4, its time is within 1 second of the device clock, and haptic feedback fires within ≤ 100 ms

#### FR-004.AC2 · No data loss when leaving the app at once
Status: active

- Given the user has just picked a level
- When the app is sent to the background within 1 second
- Then the entry is still there when the app is reopened
```

## Example state FR

```markdown
### FR-009 · Show the empty history
Trace: SCR-04.B01
Status: active

WHILE no mood entry exists THE SYSTEM SHALL show WF-SCR-04.S-empty with the copy `screen.history.emptyTitle` and `screen.history.emptyAction`.

#### FR-009.AC1 · Empty until the first entry
Status: active

- Given 0 entries
- When the user opens History
- Then WF-SCR-04.S-empty is shown with both copy keys, and tapping `screen.history.emptyAction` opens SCR-02 (FL-01.E03)
```

## Example cross-target FR (widget)

```markdown
### FR-021 · Reload the widget after a new entry
Trace: SCR-02.B01
Status: active

WHEN a new mood entry is saved THE SYSTEM SHALL write today's latest entry to the shared App Group store and request a widget timeline reload.

#### FR-021.AC1 · Widget shows the new level
Status: active

- Given the home-screen widget shows level 2
- When the user saves level 4 in the app
- Then the widget shows level 4 within ≤ 5 seconds of returning to the home screen
```

## Rules for ACs

- Given/When/Then, one line each.
- Then must be **observable** and carry a **value**: a count, a time, content, a state.
- Each FR: at least one happy-path AC; an FR that can fail gets one more AC for the failure path.

## State machine table

```markdown
| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| streak.active(n) | save entry on a new day | consecutive day | streak.active(n+1) | FR-010 |
| streak.active(n) | day rolls over | no entry yesterday | streak.broken | FR-011 |
```
