# SEARCH-BRIEF: Moodtracker b1-concept visual research

## 1. What to find
Moodtracker (PRD §5: Energy x Emotion 2-tap check-in under 15s, single-root "Today" stack, no tab bar; G1 onboarding/value-intro, G2 check-in, G3 insight engine, G6 energy-based plan) needs metaphor/mood references that feed Stage-3 concept directions + Identity + anti-default alternatives. iPhone, portrait, one-hand, calm, private, non-gamified (vs Finch/Daylio/Stoic overload). Pixels feed Phase A only (fence 2); never a behavior source (fence 3); reference != asset (fence 4).

Target platform (PRD §7.1): iPhone, iOS 26, portrait primary. Tokens must satisfy apple-design-iphone §2/§5/§13 + mobile-ux-fundamentals (44pt targets, thumb-zone green bottom, 1 primary/screen, idle/loading/empty/error/offline).

## 2. Queries
| # | Query | Limit | Serves |
|---|-------|-------|--------|
| Q1 | minimal mood tracker check-in UI | 12 | Concept-A single-verb Today card (G2 UC-006-UC-012) |
| Q2 | calm wellness app onboarding value intro | 12 | First-run value moment G1 UC-001-UC-005 (splash/onboarding redo) |
| Q3 | minimal health insight daily card UI | 12 | Concept-B/C insight-to-plan reading (G3/G6) |

## 3. Selection criteria (in order)
1. Brief fit: 15-second daily verb readable at a glance, calm, non-childish, non-gamified; single primary action visible.
2. Correct screen/pin type: real app UI screen or high-fidelity mock (onboarding, check-in, home card, insight card); no brand ads, no posters.
3. No watermark or ad overlay, no text-wall infographics.
4. Resolution: >20KB at 736x, legible type.
5. Dedupe: same pin_id or same content keeps one.

## 4. File conventions
- Home: `specs/Moodtracker/references/visual-research/b1-concept-checkin/`
- Pool dirs: `_pool_q1/`, `_pool_q2/`, `_pool_q3/` (deleted after merge).
- Merged: `candidates.json`; `images/` with prefix `b1c`; `SELECTION.md` with `informs:` + `trigger:` + `pin_url` + collected date; `ANALYSIS.md` with one STYLE-CARD per keep/maybe + closing GROUPING (2-4 groups + Verdict).
- English-only. trigger: `stage-3-hook + user request 2026-10-15`.
