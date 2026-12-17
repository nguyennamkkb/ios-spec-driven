# Personalization map

The map proves that every question earns its screen. It lives in `03-wireframes/_inventory.md` under `## Splash and onboarding`, and every onboarding SCR file repeats its own row.

## Template

| Screen | Archetype | Question / input | Options (PRD §8 words when a scale) | Default when skipped | Changes later (screen · element · how) | Stored as |
|---|---|---|---|---|---|---|
| SCR-02 | A2 Goal | "What brings you here?" | Understand my mood · Sleep better · Track stress | Understand my mood | SCR-11 insight wording · Home first card · paywall headline | `profile.goal` |

## Rules

1. **No row, no question.** An input that changes nothing is removed, or moved to settings.
2. **Changes are concrete.** Name the screen and the element ("Home's first card shows the goal's first step"), not "personalises the experience".
3. **Defaults are honest.** Skipping a question uses the stated default and the later screens say so where it matters.
4. **Scales use PRD §8.** A question that asks for a mood, level or rating uses exactly the PRD's words and count (conventions 10.9).
5. **Data is minimal.** Ask only what the product uses; health or sensitive answers follow the PRD's data-protection NFRs.
6. **Analytics-only inputs say so.** Attribution (A5) is marked "analytics only" so nobody pretends it personalises.

## Good and bad rows

Good: "A4 Available time — 2 / 5 / 10 min — default 5 — the plan (A11) sets session length; Home shows that length on the start control."

Bad: "A3 How do you feel about technology? — personalises the experience." (No screen, no element, no change → remove.)
