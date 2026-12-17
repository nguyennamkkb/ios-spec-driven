# Capability states — the states each pattern brings

A screen's states are not a generic list to pick from. They are derived: every block declares what it
needs (`Capability:`) and what pattern it is (list, search, camera capture, save…), and each of those
brings its own states — one `WF.S` per state, in the wireframe document (step 3). Step 4 draws exactly
those states; it never invents one. If drawing reveals a missing state, it goes back as a CR to step 3
or a row in `spec/00-figma-todo.md` — never a silent extra frame.

## The families

| Capability / pattern | States it brings | Notes |
|---|---|---|
| `camera` | `permission` (first ask, primed at the point of use), `camera-access-off` (already denied; way out to settings or a fallback), `camera-error` when the feed can fail, capture states (`capturing`, `camera-review`, retake) when the block captures | Permission is asked where the feature is used, never on launch. The denied state always has a way forward. |
| `photo-library` | `permission` (denied path: settings deep-link or another source) | Same priming rule as camera. |
| `network` | `offline`, `error` (load failure with retry) | Offline is distinct from error: cached content may still show stale data — say which. |
| `storage` (save / persist) | `saving`, `saved` (or the screen's `success` state), `save-error` (what failed + retry) | A save that can fail quietly is a bug design: the failure state names the retry and what happens to the unsaved work. Full-storage (`storage-full`) when the platform can run out. |
| search (pattern) | `default` with the query empty (recents/suggestions if any), `no-results` (query + the way out: clear, broaden, create) | Search-as-you-type may add a filtering/loading state; say which the block uses. |
| list / grid / collection / feed (pattern) | `loading` (first load), `empty` (no data yet, with its CTA), `error`; `loading-more` + `end-of-list` when it paginates or scrolls without bound; `refreshing` when pull-to-refresh exists | One region scrolls; pinned headers/footers are relations in the information grid, not extra states. |
| form / input (pattern) | `error` per field or a summary state, `submitting`, `submit-error` | Validation states name the copy keys of the messages. |
| widget surface | `placeholder` (required) plus the families above as they apply | The placeholder is the redacted state before data arrives (conventions 3.2). |
| paid lock (no capability — `Access: plus-locked`) | the `locked` treatment lives on the `default` state (what the free user sees); the tap result is `→ SCR-<paywall>` | The paywall screen itself has no locked state; it is the destination. |

## Composing families on one screen

States add up; they do not merge into one generic "loading/error" blob. Examples:

- **Photo-to-sketch** (photo-library + storage + network for enhancement): `default`, `permission`, `loading` (conversion running), `error` (conversion failed + retry), `saving`, `save-error`.
- **Trace with camera** (camera + storage): `permission`, `camera-access-off`, `camera-error`, capture/review states, `saving`, `save-error` — each drawn as its own frame in step 4.
- **Searchable gallery** (list pattern + search pattern): `loading`, `empty` (no items at all), `no-results` (items exist, none match), `error`, `loading-more`.
- **Splash** (no capability, no pattern): `loading` only, plus feature states from other capabilities that overlay it (e.g. an app-open ad). Nothing else — a trivial screen earns a trivial matrix.

## Naming

State names are lowercase-hyphen (conventions 3.2). Reuse the family names above verbatim
(`camera-access-off`, `save-error`, `loading-more`, `no-results`) so screens stay comparable and
trace.py can enforce the families. A genuinely screen-specific state keeps a plain name
(`heavy-day`, `tracking-lost`) and is declared by its `WF.S` heading in this document.
