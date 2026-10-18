---
name: ios-prd
description: Step 1/7 of the iOS SwiftUI spec set — optional market research (spec/00-market.md with competitor insights MKT, business model and business metrics KPI) followed by the PRD (spec/01-prd.md) focused on building the product: target platforms (iPhone plus optional watchOS, widget, app extensions), personas PER, prioritised features F with releases, NFRs and a release plan, every item carrying a traceable ID. Use whenever the user wants to start a new iOS app from an idea, research competitors, write or edit a PRD, plan releases, or calls /ios-prd — even when they only say "I have an app idea…" without mentioning a PRD.
---

# ios-prd — Market research and PRD

Position in the chain: **step 1/7** · Writes `spec/00-market.md` (optional) and `spec/01-prd.md` · Next step: `ios-design-direction`.

The PRD is the root of the chain: every screen, wireframe, requirement and phase later must trace back to an `F` here. A feature without grounds at this step drags a dozen wrong items into later steps, so this step is slow and evidence-based.

Two files, two jobs:

| File | Holds | Never holds |
|---|---|---|
| `00-market.md` | Competitors, market insights `MKT`, business model, business metrics `KPI` | Features, personas, release plan |
| `01-prd.md` | Target platforms, personas `PER`, features `F`, `NFR`, release plan, out of scope | Competitor write-ups, revenue numbers, market sizing |

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` — shared rules for the whole set (IDs, fields, frontmatter, gates, staying on course). When it disagrees with this file, it wins.
3. Read `SKILL_DIR/references/research-method.md` — competitor research, source freshness, business metrics and RICE scoring.
4. If `spec/01-prd.md` or `spec/00-market.md` already exists, this is an **edit**, not a new write: read the file, keep every ID, edit in place, bump `version` and add a `## Changelog` row (conventions section 8). Get new IDs with `python3 SKILL_DIR/scripts/trace.py next-id F` instead of counting.

## Step 0 — Short interview

Ask at most 6 questions in a single turn, then **stop and wait for the answers**:

- Who is the main user and what problem do they have?
- What makes this app different from the apps that already exist?
- Constraints: timeline, budget, monetization, minimum iOS version, backend or not.
- Competitors or reference apps they already know?
- **Targets:** iPhone is always built. Do they also want an Apple Watch app, widgets (including Live Activities), or app extensions (share, action, notification, intents, keyboard, safari)?
- **Market research:** run it now (recommended when the user cannot name competitors, or plans to charge money), or skip it?

Skip any question already answered in the request. The answers go into `## 1. Overview` and the `targets:` / `market:` frontmatter of `01-prd.md`.

## Step A — Market research → `00-market.md` (only when the user wants research)

1. **Find sources.** Use your web search tool if the agent has one. Otherwise run the bundled fallback `bash SKILL_DIR/scripts/ddg.sh "query"` (prints `URL | title` per line) and open the results with your fetch tool or `curl -sL <url>`. If neither works, tell the user and ask them to paste material; mark every claim as `Assumption:`.
2. **Competitors** (`## 1. Competitors`): 3–5 direct, 1–2 indirect, 1 platform (what Apple already ships). Table: name, type, App Store link, price model, strengths, weaknesses from reviews. Keep the weaknesses column concrete — `ios-design-direction` reads it.
3. **Insights `MKT`** (`## 2. Market insights`): each `MKT` is one finding with product consequences (a pain point recurring in reviews, a gap nobody covers, a platform trend), not a description of a competitor. `Source:` is a link you **actually opened**; `Collected:` is the date you read it. No link, no MKT.
4. **Business model** (`## 3. Business model`): `Monetization:` line (free, paid, freemium, subscription, IAP, ads), price points benchmarked against competitors (cite `MKT`), cost drivers, rough break-even. Mark guesses as `Assumption:`.
5. **Business metrics `KPI`** (`## 4. Business metrics`): 3–6 measurable targets (activation, D1/D7/D30 retention, conversion to paid, crash-free sessions…), each with a number, a measurement window and `Trace:` to the `MKT` that justifies the target. Also list the analytics events needed to measure them.
6. Copy `SKILL_DIR/assets/00-market.template.md` to `spec/00-market.md` and fill it. Frontmatter: `spec: 00-market`, `built_from: []`.
7. Set `status: review`, run `python3 SKILL_DIR/scripts/trace.py scan --layer 1` and fix every error in `00-market.md` (the `[kpi] … not measured by any F` warnings are expected until the PRD exists).
8. Present: competitors, MKT count, monetization, KPI list, open questions. **Stop and ask the user to approve.** Only after approval set `status: approved` and continue to step B.

When the user skips research: write no `00-market.md`, set `market: skipped` in `01-prd.md`, and record competitor or market claims in the PRD as `Assumption:` lines.

## Step B — PRD → `01-prd.md`

Gate first when research was run: `python3 SKILL_DIR/scripts/trace.py gate 00-market`. Not `approved` → stop and name the blocking file.

1. **Overview** (`## 1. Overview`): idea, problem, core differentiator (cite `MKT` when researched), constraints.
2. **Target platforms** (`## 2. Target platforms`): set `targets:` in the frontmatter — `iphone` always first, then the optional targets the user chose (`watch`, `widget`, `extension:<type>`). For each target write one short subsection: what job it does for the user, which features use it, platform limits that shape scope (widget timeline refresh budget, watch session length, extension memory limits). No layout.
3. **Personas `PER`** (`## 3. Personas`): 2–3 personas, each tracing to the `MKT` that proves they exist (no trace needed when `market: skipped`). Write them around **moments of use** (when, where, which mood) because screen design needs exactly that.
4. **Features `F`** (`## 4. Features`): each `F` has `Trace:` (`MKT` or `PER`), `Priority:` (Must/Should/Could/Won't), `Release:` (`MVP`, `v1.1`… — `none` for Won't), `Target:` when it is not iPhone-only, optional `KPI:`. State the user value, the **difference from a named competitor**, and a RICE score (see `research-method.md`).
   - Keep the MVP small: at most 6–8 `Must`. More than that → ask the user what to cut. A bloated MVP is the main reason a roadmap never finishes.
   - Every `Must` ships in `MVP`. A feature that only copies a competitor with no difference drops to Could or goes.
   - Each optional target needs at least one feature with that `Target:`.
5. **NFR** (`## 5. Non-functional requirements`): at minimum the minimum iOS version, data storage (local / synced), privacy, offline behaviour, accessibility (Dynamic Type, VoiceOver), performance with numbers. Sensitive data (health, mood, finance) needs its own data-protection NFR. Per optional target: minimum watchOS version for `watch`; data sharing between app and widget/extension (App Group) for `widget` and `extension:*`. **Lock state:** whenever a widget, Live Activity, extension or watch surface reads or writes user data, state the file-protection class of the shared store and what each surface can do while the device is locked — the strictest class (complete protection) makes the store unreadable while locked, so a Lock Screen check-in needs a different class or a separate write path. Never leave this implicit.
6. **Release plan** (`## 6. Release plan`): one row per release — features (`F` IDs), targets, exit criteria a tester can check. `MVP` holds every Must. `ios-roadmap` orders its phases by this table.
7. **Out of scope** (`## 7. Out of scope`): what this version will **not** do and why. This section stops later steps from adding features.
8. **Value vocabulary** (`## 8. Value vocabulary`): every user-facing scale the product records or shows (mood, energy, ratings, levels, quick entries such as a "rough day"): its words in order with one plain line each, the count, the stored value of each word, and how a skipped or quick entry is stored and shown. Every later file uses exactly these words (conventions 10.9) — define the scale once, here, before anyone draws it.

**Examples must be buildable.** Any example in a feature or insight ("your best days were the days you slept over 7 h") may only use data the same release collects; if the data arrives in a later release (HealthKit sleep in v1.1), use an example from the MVP's own data.

## Output

Copy `SKILL_DIR/assets/01-prd.template.md` to `spec/01-prd.md` and fill it. Keep the template's `##` headings exactly — the script checks them. Frontmatter: `spec: 01-prd`, `market: researched|skipped`, `targets: iphone[, …]`, `built_from: [00-market@<version>]` when researched, otherwise `built_from: []`.

## Self-check (already in the templates — turn ⬜ into ✅/❌)

`00-market.md`:
- Every `MKT` has a `Source:` you opened and a `Collected:` date.
- Competitor weaknesses come from reviews, not guesses.
- `Monetization:` is set; price points cite an `MKT` or are marked `Assumption:`.
- Every `KPI` has a number, a window and a `Trace:` to an `MKT`.
- No vague words without evidence (conventions 10.7).

`01-prd.md`:
- `targets:` starts with `iphone`; each optional target has a subsection, a feature and an NFR.
- `market:` matches whether `00-market.md` exists.
- Every `PER` and `F` has a valid `Trace:`.
- Every `F` has `Priority:`, `Release:` and a concrete difference; every Must ships in `MVP`.
- At most 8 `Must`, or the user agreed to more.
- NFRs cover minimum iOS, storage, privacy, accessibility; when widget/extension/watch surfaces exist, the lock-state data-protection NFR says what each surface can do while locked.
- `## 8. Value vocabulary` defines every scale once (words, count, stored value, skipped/quick entry).
- Every example uses data the same release collects.
- The release plan lists every non-Won't feature exactly once.
- Every assumption is an `Assumption:` line (at most 3, otherwise the user was asked).
- No vague words without evidence (conventions 10.7).

## End of step (gate)

1. Set `status: review` (never set `approved` yourself).
2. Run `python3 SKILL_DIR/scripts/trace.py scan`. Fix every ❌ in your files.
3. Present to the user: targets, PER/F/NFR counts, features by Priority and Release, `Assumption:` lines, open questions, scan result.
4. Stop. Ask the user to approve. Only when they agree set `status: approved` and name the next step: `ios-design-direction`.

## Common traps

- **Invented numbers or competitors.** No opened source → `Assumption:` or drop it.
- **Market content in the PRD.** Competitor write-ups, revenue and market size belong in `00-market.md`; the PRD cites `MKT`/`KPI` IDs only.
- **Generic PRD** that fits another app after renaming → every F names a specific competitor and insight.
- **UI in the PRD** ("big button in the middle") → that is steps 3–4. The PRD states *value*, not *layout*.
- **Two vocabularies.** A mood scale written as five words in one feature and four in another → define it once in §8.
- **Protection vs Lock Screen.** "Complete" file protection plus a Lock Screen check-in is a contradiction; decide the class per surface.
- **Targets without substance.** Declaring `watch` with no watch feature, no watch NFR and no reason in the persona's moment of use → drop the target or ask the user.
