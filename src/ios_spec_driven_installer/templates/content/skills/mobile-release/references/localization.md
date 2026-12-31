# Twelve languages

## Rules

- **Keys, not sentences.** Every string is `area.screen.element`, read through one helper. English is the source; Vietnamese is a translation like the others.
- **One source of truth.** Either String Catalogs, or `.strings` tables, or `.strings` files that a script turns into tables. Keep what the project uses; never run two systems for the same text.
- **Everything the user reads:** app, widget, watch app, share extension, `InfoPlist.strings` (every `NS…UsageDescription`), notification texts, App Shortcuts phrases, paywall lines, alerts, accessibility labels.
- **Ship no dead keys.** When a screen is removed, delete its strings. Otherwise the languages added later miss hundreds of keys and nobody can tell a real gap from an old one.

## Adding the languages

1. Freeze the English copy first. Translating while copy changes costs a second round in 11 languages.
2. Ask the user to add the regions in Xcode (Project › Info › Localizations) when they are missing from `knownRegions`.
3. Translate from English with a brief that contains: what the app is, the tone, words never translated (brand, plan name, device names), the glossary of product words (the PRD's `## 8. Value vocabulary`), and length limits for buttons and tabs.
4. Keep every format specifier (`%@`, `%d`, `%1$@`). When word order changes, use positional ones.
5. Run `release_check.py l10n .`: same keys, same specifiers, nothing empty, 12 languages in every table.
6. Say in the report that the translation is by machine and unread by native speakers until someone has read it.

## Language inside the app

When the app has its own language screen:

- List each language by its own name (日本語, Deutsch, Português (Brasil)), plus "Same as iPhone", which falls back to English.
- Apply it without a restart: store the choice, resolve strings from that language's bundle, set `\.locale`, and rebuild the root view with `.id(language)`.
- Dates, numbers and weekday names use the chosen language's locale, not the device's.
- Widgets, watch and extensions read the choice from the App Group. Pending notifications are rewritten when the language changes.
- Match by script, not by the first two letters: `zh-TW`, `zh-HK`, `zh-MO` → `zh-Hant`; other `zh` → `zh-Hans`; every `pt` → `pt-BR`.

## Layout and type

- Check that the brand font has the glyphs. Decorative Latin fonts usually lack Japanese, Korean, Chinese and often Vietnamese diacritics; use the system font, or a second font for that language, and test the title style, not only the body.
- German and Dutch are the width test; Japanese and Chinese the line-break test; Vietnamese the line-height test (stacked accents get clipped).
- Look at home, paywall, settings and onboarding in `de`, `ja` and `vi` at the default and the largest text size. The user decides whether a simulator is run.
