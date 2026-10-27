# L2 — Lite

For: 2–5 files, 1–3 decisions to settle, or new public types/functions. Max 30 lines, output in chat.

## Template

```
Level: L2 — <reason>

## Goal
<1–2 sentences>. Out of scope: <if any>

## Decisions
- <what is decided> — <reason, only if non-obvious>

## Signatures
// `Path/File.swift` (new | edit)
<declarations of new or changed types / public functions only, no bodies>

## Order
- [ ] 1. `Path/File.swift`: <what to do, 1 line>
- [ ] 2. ...

## Edge cases
- <case specific to this change> → <handling>

## Check
- <verifiable criterion>
```

Notes:
- A file already described in Signatures is not re-described in Order; just list the step.
- Reference files (if any) go inline in the step: `same as Services/CartStore.swift`.

## Example

```
Level: L2 — 4 files, adds one shared store

## Goal
Favorite/unfavorite products in list and detail, stored locally, in sync across both screens.
Out of scope: server sync, favorites list screen.

## Decisions
- Store `Set<String>` of ids in UserDefaults — small data, no SwiftData needed.
- `FavoriteStore` is the single source of truth, injected via `.environment`; ViewModels hold no favorite state.

## Signatures
// `Services/FavoriteStore.swift` (new)
@Observable @MainActor final class FavoriteStore
  private(set) var ids: Set<String>
  func isFavorite(_ id: String) -> Bool
  func toggle(_ id: String)
// `Components/FavoriteButton.swift` (new)
struct FavoriteButton: View { let productID: String }

## Order
- [ ] 1. `FavoriteStore`: same as `Services/CartStore.swift` (load in init, save in toggle)
- [ ] 2. `App/MyApp.swift`: create store, `.environment(favoriteStore)`
- [ ] 3. `FavoriteButton`: read store via `@Environment`
- [ ] 4. Add to `ProductRow` and `ProductDetailView`

## Check
- Favorite in list → detail shows favorited, and vice versa.
- Kill and relaunch app → state persists.
```
