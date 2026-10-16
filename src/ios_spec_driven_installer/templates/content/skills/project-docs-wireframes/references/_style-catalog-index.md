# Style Catalog — Index (Stage-5 prompt styling)

> Agent picks ONE card per `AST-XXX` brief and copies its lock lines verbatim.
> Rule: within one screen-flow (e.g. one onboarding chain) use at most TWO
> cards — hero + supporting. Never mix three or more cards in one flow.

| Card file | Idiom | Best for | Never for |
|---|---|---|---|
| `_style-flat-scenic.md` | Flat scenic with figure + blob | Onboarding heroes (value proof with a human actor) | Brand mark, app icon |
| `_style-flat-spot.md` | Minimalist spot, object only | Empty-state, payoff teaser, streak strip | Heroes needing a human story |
| `_style-flat-duo.md` | Duotone warm-paper editorial | Insight card, journal recap, premium surfaces | Splash, permission interstitial |
| `_style-flat-line.md` | Mono-line icon ✕ oversized | Splash brand mark, permission interstitial, settings | Emotional heroes (too cold) |
| `_style-flat-sticker.md` | Sticker badge, candy roundel | Achievement badge, rating seal, compact popup | Quiet editorial heroes |
| `_style-flat-workplace.md` | Workplace story, team flat scene | B2B/productivity onboarding, work vignette | Candy badges, abstract heroes |
| `_style-flat-doodle.md` | Doodle sketch, hand-ink idea | Learning/idea onboarding, problem-solving moment | Corporate-precise heroes, data surfaces |
| `_style-flat-editorial.md` | Warm editorial, paper reading mood | Reading/journal/lifestyle onboarding, cozy vignette | Neon, geometric-cold heroes |

Pick procedure:
1. Read the owning `FS-XXX` §3 `imagery` role + alt-intent.
2. `evidence` on an onboarding hero → `_style-flat-scenic.md` (default).
3. `empty-state` / abstract payoff → `_style-flat-spot.md`.
4. Insight/explainer carrying data → `_style-flat-duo.md` (or scenic if a human actor helps).
5. Brand/symbolic mark → `_style-flat-line.md`.
6. Copy that card's `Style lock override` lines to open `prompt:` verbatim,
   then write the subject in that card's composition language. The gate's
   `asset-style-drift` check passes when the prompt opens with the DD §5
   lock OR a catalog card lock cited as `style source: <card file> §Lock`.
