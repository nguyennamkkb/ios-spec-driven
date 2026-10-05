# FR ↔ UC Traceability

> **Cross-cutting matrix** maintained by `project-docs-fr` agent.
> Bidirectional check: every FR traces to a UC; every UC produces at least one FR.
> Read this file once per session — gives whole-project view without loading every domain file.

> **Maintenance rule**: Every domain Tech Lead updates their rows when adding/changing FRs. The orchestrator re-aggregates this file as the last step.

---

## §1 UC → FR Coverage

| UC ID | UC Name | Domain (UC) | FRs Produced | Domain (FR) | Coverage |
|-------|---------|-------------|---------------|--------------|----------|
| UC-001 | Log daily emotion | PRD.md §5 | FR-001 | functional-requirements/01-check-in-and-logging.md | ✓ |
| UC-002 | Log energy level | PRD.md §5 | FR-002 | functional-requirements/01-check-in-and-logging.md | ✓ |
| UC-003 | Attach tags and note | PRD.md §5 | FR-003 | functional-requirements/01-check-in-and-logging.md | ✓ |
| UC-004 | Edit entry | PRD.md §5 | FR-004 | functional-requirements/01-check-in-and-logging.md | ✓ |
| UC-005 | Delete entry | PRD.md §5 | FR-005 | functional-requirements/01-check-in-and-logging.md | ✓ |
| UC-006 | Browse timeline | PRD.md §5 | FR-006 | functional-requirements/02-history-and-journal.md | ✓ |
| UC-007 | Calendar heat view | PRD.md §5 | FR-007 | functional-requirements/02-history-and-journal.md | ✓ |
| UC-008 | Search and filter | PRD.md §5 | FR-008 | functional-requirements/02-history-and-journal.md | ✓ |
| UC-009 | Entry detail | PRD.md §5 | FR-009 | functional-requirements/02-history-and-journal.md | ✓ |
| UC-010 | Mood trend chart | PRD.md §5 | FR-010 | functional-requirements/03-insights-and-charts.md | ✓ |
| UC-011 | Emotion distribution | PRD.md §5 | FR-011 | functional-requirements/03-insights-and-charts.md | ✓ |
| UC-012 | Energy correlation | PRD.md §5 | FR-012 | functional-requirements/03-insights-and-charts.md | ✓ |
| UC-013 | Tag impact ranking | PRD.md §5 | FR-013 | functional-requirements/03-insights-and-charts.md | ✓ |
| UC-014 | Weekly report | PRD.md §5 | FR-014 | functional-requirements/03-insights-and-charts.md | ✓ |
| UC-015 | AI weekly insight | PRD.md §5 | FR-015 | functional-requirements/04-ai-guidance.md | ✓ |
| UC-016 | Ask-AI chat | PRD.md §5 | FR-016 | functional-requirements/04-ai-guidance.md | ✓ |
| UC-017 | Pattern alerts | PRD.md §5 | FR-017 | functional-requirements/04-ai-guidance.md | ✓ |
| UC-018 | Personalized tips | PRD.md §5 | FR-018 | functional-requirements/04-ai-guidance.md | ✓ |
| UC-019 | Smart reminders | PRD.md §5 | FR-019 | functional-requirements/05-engagement-and-habit.md | ✓ |
| UC-020 | Streaks and milestones | PRD.md §5 | FR-020 | functional-requirements/05-engagement-and-habit.md | ✓ |
| UC-021 | Widgets | PRD.md §5 | FR-021 | functional-requirements/05-engagement-and-habit.md | ✓ |
| UC-022 | Onboarding | PRD.md §5 | FR-022 | functional-requirements/06-account-and-growth.md | ✓ |
| UC-023 | Subscription | PRD.md §5 | FR-023 | functional-requirements/06-account-and-growth.md | ✓ |
| UC-024 | Settings export delete | PRD.md §5 | FR-024 | functional-requirements/06-account-and-growth.md | ✓ |
| UC-025 | HealthKit sync | PRD.md §5 | FR-025 | functional-requirements/06-account-and-growth.md | ✓ |

**Rules:**
- Every UC must produce ≥1 FR.
- "partial" is allowed only if at least 1 FR exists; the note explains what's deferred.
- Rows where the PRD §5 group and FR domain share the same `0N-[slug]` are the common case.

---

## §2 FR → UC Trace

| FR ID | FR Name | Source UC | Domain (FR) | Priority | Status |
|-------|---------|-----------|-------------|----------|--------|
| FR-001 | Log daily emotion | UC-001 | functional-requirements/01-check-in-and-logging.md | High | Planned |
| FR-002 | Log energy level | UC-002 | functional-requirements/01-check-in-and-logging.md | High | Planned |
| FR-003 | Attach tags and note | UC-003 | functional-requirements/01-check-in-and-logging.md | High | Planned |
| FR-004 | Edit entry within window | UC-004 | functional-requirements/01-check-in-and-logging.md | Medium | Planned |
| FR-005 | Soft-delete entry with restore | UC-005 | functional-requirements/01-check-in-and-logging.md | Medium | Planned |
| FR-006 | Browse day-grouped timeline | UC-006 | functional-requirements/02-history-and-journal.md | High | Planned |
| FR-007 | Render calendar density view | UC-007 | functional-requirements/02-history-and-journal.md | High | Planned |
| FR-008 | Combined search and filter | UC-008 | functional-requirements/02-history-and-journal.md | High | Planned |
| FR-009 | Open entry detail with provenance | UC-009 | functional-requirements/02-history-and-journal.md | High | Planned |
| FR-010 | Compute mood trend per range | UC-010 | functional-requirements/03-insights-and-charts.md | High | Planned |
| FR-011 | Compute emotion distribution | UC-011 | functional-requirements/03-insights-and-charts.md | High | Planned |
| FR-012 | Compute energy linkage | UC-012 | functional-requirements/03-insights-and-charts.md | High | Planned |
| FR-013 | Rank tag impacts | UC-013 | functional-requirements/03-insights-and-charts.md | Medium | Planned |
| FR-014 | Generate weekly report | UC-014 | functional-requirements/03-insights-and-charts.md | Medium | Planned |
| FR-015 | Generate cited weekly insight | UC-015 | functional-requirements/04-ai-guidance.md | High | Planned |
| FR-016 | Answer cited questions over entries | UC-016 | functional-requirements/04-ai-guidance.md | Medium | Planned |
| FR-017 | Fire single dip alert with silence | UC-017 | functional-requirements/04-ai-guidance.md | Medium | Planned |
| FR-018 | Order tips by user impacts | UC-018 | functional-requirements/04-ai-guidance.md | Medium | Planned |
| FR-019 | Schedule one silent-when-logged reminder | UC-019 | functional-requirements/05-engagement-and-habit.md | High | Planned |
| FR-020 | Count streaks with kind misses | UC-020 | functional-requirements/05-engagement-and-habit.md | High | Planned |
| FR-021 | Serve glanceable widget timelines | UC-021 | functional-requirements/05-engagement-and-habit.md | Medium | Planned |
| FR-022 | Complete onboarding in 60 seconds | UC-022 | functional-requirements/06-account-and-growth.md | High | Planned |
| FR-023 | Sell and restore one subscription | UC-023 | functional-requirements/06-account-and-growth.md | High | Planned |
| FR-024 | Export fast and wipe totally | UC-024 | functional-requirements/06-account-and-growth.md | Medium | Planned |
| FR-025 | Sync both ways with HealthKit | UC-025 | functional-requirements/06-account-and-growth.md | Medium | Planned |

**Rules:**
- Every FR has exactly one Source UC field (verbatim from the FR file).
- Orphan FRs (no UC source) fail the Quality Check.
- ACs are carried forward verbatim from UC; this matrix links to those.

---

## §3 Domain Map (FR ↔ UC alignment)

| Domain slug | UC file | FR file | UCs | FRs | ACs (carried forward) |
|-------------|---------|---------|-----|-----|------------------------|
| check-in-and-logging | PRD.md §5 | functional-requirements/01-check-in-and-logging.md | 5 | 5 | 8 |
| history-and-journal | PRD.md §5 | functional-requirements/02-history-and-journal.md | 4 | 4 | 5 |
| insights-and-charts | PRD.md §5 | functional-requirements/03-insights-and-charts.md | 5 | 5 | 6 |
| ai-guidance | PRD.md §5 | functional-requirements/04-ai-guidance.md | 4 | 4 | 9 |
| engagement-and-habit | PRD.md §5 | functional-requirements/05-engagement-and-habit.md | 3 | 3 | 5 |
| account-and-growth | PRD.md §5 | functional-requirements/06-account-and-growth.md | 4 | 4 | 8 |

**Rules:**
- Slug MUST match 1:1 between the PRD §5 group and FR domain file.
- Mismatched slug fails the gate.
- If a domain has many UCs but few FRs (or vice versa), investigate.

---

## §4 NFR Coverage Map

> Which NFRs (from `_nfr-catalog.md`) apply to which domain? NFRs are cross-cutting, so most appear in multiple domains.

| NFR (cite _nfr-catalog.md) | Domains that satisfy it | Test approach | Owner |
|----------------------------|--------------------------|---------------|-------|
| `[NFR §1.1 App launch time]` | account-and-growth | Cold start probe to onboarding under 1.5 seconds | Tech Lead |
| `[NFR §1.2 API response time]` | ai-guidance, account-and-growth | p95 latency probe on insight and purchase | Tech Lead |
| `[NFR §1.3 Screen render time]` | check-in-and-logging, history-and-journal, insights-and-charts, ai-guidance, engagement-and-habit, account-and-growth | First-paint and recompute probes per domain | Tech Lead |
| `[NFR §1.5 Search response]` | history-and-journal | Timed query over 2-year corpus | Tech Lead |
| `[NFR §1.6 Offline action queue]` | ai-guidance, account-and-growth | Offline queue then reconnect test | Tech Lead |
| `[NFR §2.1 Data at rest]` | all six domains | Protection-class audit | Security |
| `[NFR §2.2 Data in transit]` | ai-guidance, account-and-growth | TLS version check | Security |
| `[NFR §2.3 Authentication]` | account-and-growth | Sign in with Apple plus biometric wipe test | Security |
| `[NFR §2.6 PII handling]` | check-in-and-logging, ai-guidance, engagement-and-habit, account-and-growth | Egress and payload inspection | Security |
| `[NFR §2.7 Compliance]` | ai-guidance, account-and-growth | GDPR drill plus no-diagnosis review | Security |
| `[NFR §3.1 Crash-free rate]` | check-in-and-logging, engagement-and-habit | Crash dashboard plus notification audit | Mobile Lead |
| `[NFR §3.3 Data sync integrity]` | check-in-and-logging, ai-guidance, account-and-growth | Kill-mid-write and mid-wipe tests | Mobile Lead |
| `[NFR §3.4 Offline support]` | check-in-and-logging, history-and-journal, insights-and-charts | Airplane-mode passes per domain | Mobile Lead |
| `[NFR §3.5 Retry strategy]` | insights-and-charts, ai-guidance, account-and-growth | Forced-failure retry tests | Mobile Lead |
| `[NFR §3.6 Backup & restore]` | engagement-and-habit, account-and-growth | New-device restore test | Mobile Lead |
| `[NFR §4.1 VoiceOver]` | check-in-and-logging, history-and-journal, insights-and-charts | Rotor walkthroughs | A11y |
| `[NFR §4.2 Dynamic Type]` | history-and-journal | AX5 rendering pass | A11y |
| `[NFR §4.3 Color contrast]` | insights-and-charts | AA audit of chart palette | A11y |
| `[NFR §4.6 Time to first action]` | check-in-and-logging, account-and-growth | Funnel analytics plus timed onboarding | PM |
| `[NFR §4.7 Error message clarity]` | check-in-and-logging, ai-guidance | Copy review of error messages | PM |
| `[NFR §4.8 Touch target size]` | check-in-and-logging, engagement-and-habit | Layout audit at 390pt width | A11y |
| `[NFR §5.3 Data volume]` | history-and-journal, insights-and-charts | 1,500-entry stress test | Tech Lead |
| `[NFR §5.5 Memory]` | insights-and-charts | Peak-memory probe on 90-day range | Tech Lead |
| `[NFR §5.6 Battery]` | engagement-and-habit | Background drain measurement | Tech Lead |
| `[NFR §5.7 Observability]` | ai-guidance | Cost and latency dashboard | Tech Lead |

---

## §5 FR Priorities (consolidated)

### §5.1 Must-Have (MVP)

| FR ID | Name | Priority | Complexity | Source UC | Domain File |
|-------|------|----------|------------|-----------|-------------|
| FR-001 | Log daily emotion | High | Low | UC-001 | functional-requirements/01-check-in-and-logging.md |
| FR-002 | Log energy level | High | Low | UC-002 | functional-requirements/01-check-in-and-logging.md |
| FR-003 | Attach tags and note | High | Medium | UC-003 | functional-requirements/01-check-in-and-logging.md |
| FR-006 | Browse day-grouped timeline | High | Medium | UC-006 | functional-requirements/02-history-and-journal.md |
| FR-007 | Render calendar density view | High | Medium | UC-007 | functional-requirements/02-history-and-journal.md |
| FR-008 | Combined search and filter | High | Medium | UC-008 | functional-requirements/02-history-and-journal.md |
| FR-009 | Open entry detail with provenance | High | Low | UC-009 | functional-requirements/02-history-and-journal.md |
| FR-010 | Compute mood trend per range | High | Medium | UC-010 | functional-requirements/03-insights-and-charts.md |
| FR-011 | Compute emotion distribution | High | Medium | UC-011 | functional-requirements/03-insights-and-charts.md |
| FR-012 | Compute energy linkage | High | Medium | UC-012 | functional-requirements/03-insights-and-charts.md |
| FR-015 | Generate cited weekly insight | High | High | UC-015 | functional-requirements/04-ai-guidance.md |
| FR-019 | Schedule one silent-when-logged reminder | High | Low | UC-019 | functional-requirements/05-engagement-and-habit.md |
| FR-020 | Count streaks with kind misses | High | Low | UC-020 | functional-requirements/05-engagement-and-habit.md |
| FR-022 | Complete onboarding in 60 seconds | High | Low | UC-022 | functional-requirements/06-account-and-growth.md |
| FR-023 | Sell and restore one subscription | High | Medium | UC-023 | functional-requirements/06-account-and-growth.md |

### §5.2 Should-Have (Post-MVP)

| FR ID | Name | Priority | Complexity | Source UC | Domain File |
|-------|------|----------|------------|-----------|-------------|
| FR-004 | Edit entry within window | Medium | Medium | UC-004 | functional-requirements/01-check-in-and-logging.md |
| FR-005 | Soft-delete entry with restore | Medium | Low | UC-005 | functional-requirements/01-check-in-and-logging.md |
| FR-013 | Rank tag impacts | Medium | Medium | UC-013 | functional-requirements/03-insights-and-charts.md |
| FR-014 | Generate weekly report | Medium | Medium | UC-014 | functional-requirements/03-insights-and-charts.md |
| FR-016 | Answer cited questions over entries | Medium | High | UC-016 | functional-requirements/04-ai-guidance.md |
| FR-017 | Fire single dip alert with silence | Medium | Medium | UC-017 | functional-requirements/04-ai-guidance.md |
| FR-018 | Order tips by user impacts | Medium | Low | UC-018 | functional-requirements/04-ai-guidance.md |
| FR-021 | Serve glanceable widget timelines | Medium | Medium | UC-021 | functional-requirements/05-engagement-and-habit.md |
| FR-024 | Export fast and wipe totally | Medium | Medium | UC-024 | functional-requirements/06-account-and-growth.md |
| FR-025 | Sync both ways with HealthKit | Medium | Medium | UC-025 | functional-requirements/06-account-and-growth.md |

### §5.3 Nice-to-Have (Future)

| FR ID | Name | Priority | Complexity | Source UC | Domain File |
|-------|------|----------|------------|-----------|-------------|
| — | No Nice-to-Have FRs in MVP scope | — | — | — | — |

---

## §6 AC Carry-Forward Verification

> After all FRs are written, the agent must verify every UC AC-XXX.Y appears verbatim in the corresponding FR's Acceptance Criteria.

| UC ID | AC ID | UC text (source) | FR ID | FR text (mirror) | Match? |
|-------|-------|------------------|-------|-------------------|--------|
| UC-001 | AC-001.1 | 5 emotions + 5-point energy submitted with 3 taps or fewer | FR-001 | 5 emotions + 5-point energy submitted with 3 taps or fewer | ✓ |
| UC-001 | AC-001.2 | Completion median under 10 seconds in analytics | FR-001 | Completion median under 10 seconds in analytics | ✓ |
| UC-002 | AC-002.1 | WHEN emotion is picked THEN a 1-5 energy scale is offered | FR-002 | WHEN emotion is picked THEN a 1-5 energy scale is offered | ✓ |
| UC-002 | AC-002.2 | IF skipped THEN entry saves with energy null and charts exclude it | FR-002 | IF skipped THEN entry saves with energy null and charts exclude it | ✓ |
| UC-003 | AC-003.1 | At least 1 tag or 140-character note attachable per entry | FR-003 | At least 1 tag or 140-character note attachable per entry | ✓ |
| UC-004 | AC-004.1 | WHEN the user edits an entry within 7 days THEN emotion, energy, tags, note update and charts recompute | FR-004 | WHEN the user edits an entry within 7 days THEN emotion, energy, tags, note update and charts recompute | ✓ |
| UC-004 | AC-004.2 | IF older than 7 days THEN fields lock except note append | FR-004 | IF older than 7 days THEN fields lock except note append | ✓ |
| UC-005 | AC-005.1 | WHEN the user deletes THEN the entry is soft-deleted 30 days, charts exclude it immediately, restore is possible | FR-005 | WHEN the user deletes THEN the entry is soft-deleted 30 days, charts exclude it immediately, restore is possible | ✓ |
| UC-006 | AC-006.1 | Timeline scrolls 12 months of entries without reload stalls | FR-006 | Timeline scrolls 12 months of entries without reload stalls | ✓ |
| UC-007 | AC-007.1 | WHEN calendar opens THEN each logged day shows the day-average emotion color | FR-007 | WHEN calendar opens THEN each logged day shows the day-average emotion color | ✓ |
| UC-007 | AC-007.2 | IF a day has no entry THEN it stays blank, never zero-filled | FR-007 | IF a day has no entry THEN it stays blank, never zero-filled | ✓ |
| UC-008 | AC-008.1 | Search by tag, emotion, or note keyword returns results in under 1 second | FR-008 | Search by tag, emotion, or note keyword returns results in under 1 second | ✓ |
| UC-009 | AC-009.1 | WHEN an entry opens THEN full context, edit, delete, and Health-sync status show | FR-009 | WHEN an entry opens THEN full context, edit, delete, and Health-sync status show | ✓ |
| UC-010 | AC-010.1 | 7/30/90-day trend renders from local data | FR-010 | 7/30/90-day trend renders from local data | ✓ |
| UC-011 | AC-011.1 | WHEN distribution opens THEN share per emotion shows with entry counts, minimum 5 entries required | FR-011 | WHEN distribution opens THEN share per emotion shows with entry counts, minimum 5 entries required | ✓ |
| UC-012 | AC-012.1 | WHEN energy view opens THEN mood-by-energy scatter shows with a plain-language linkage sentence | FR-012 | WHEN energy view opens THEN mood-by-energy scatter shows with a plain-language linkage sentence | ✓ |
| UC-013 | AC-013.1 | Tag-impact ranking shows minimum 3 tags with entry counts | FR-013 | Tag-impact ranking shows minimum 3 tags with entry counts | ✓ |
| UC-013 | AC-013.2 | tags under 3 entries are marked low-confidence | FR-013 | tags under 3 entries are marked low-confidence | ✓ |
| UC-014 | AC-014.1 | WHEN Monday 08:00 arrives with 4+ logged days THEN a report generates: averages, best/worst day, top tag, streak | FR-014 | WHEN Monday 08:00 arrives with 4+ logged days THEN a report generates: averages, best/worst day, top tag, streak | ✓ |
| UC-015 | AC-015.1 | Insight cites at least 2 logged entries | FR-015 | Insight cites at least 2 logged entries | ✓ |
| UC-015 | AC-015.2 | Insight generates in under 8 seconds on Wi-Fi | FR-015 | Insight generates in under 8 seconds on Wi-Fi | ✓ |
| UC-015 | AC-015.3 | IF fewer days THEN the card states the shortfall instead of inventing | FR-015 | IF fewer days THEN the card states the shortfall instead of inventing | ✓ |
| UC-016 | AC-016.1 | Answer cites the entries it used | FR-016 | Answer cites the entries it used | ✓ |
| UC-016 | AC-016.2 | IF fewer than 10 entries exist THEN it says so and gives generic guidance labeled as such | FR-016 | IF fewer than 10 entries exist THEN it says so and gives generic guidance labeled as such | ✓ |
| UC-017 | AC-017.1 | Alert fires only after 3+ declining days with 5+ entries | FR-017 | Alert fires only after 3+ declining days with 5+ entries | ✓ |
| UC-017 | AC-017.2 | IF dismissed THEN no repeat for 7 days | FR-017 | IF dismissed THEN no repeat for 7 days | ✓ |
| UC-018 | AC-018.1 | WHEN tips open THEN tips order by the user's top tag impacts | FR-018 | WHEN tips open THEN tips order by the user's top tag impacts | ✓ |
| UC-018 | AC-018.2 | each tip links to the chart that produced it | FR-018 | each tip links to the chart that produced it | ✓ |
| UC-019 | AC-019.1 | Reminder fires within 5 minutes of set time | FR-019 | Reminder fires within 5 minutes of set time | ✓ |
| UC-019 | AC-019.2 | IF today is logged THEN the reminder stays silent | FR-019 | IF today is logged THEN the reminder stays silent | ✓ |
| UC-020 | AC-020.1 | Streak increments only on days with at least 1 entry | FR-020 | Streak increments only on days with at least 1 entry | ✓ |
| UC-020 | AC-020.2 | milestones celebrate at 7/30/100/365 | FR-020 | milestones celebrate at 7/30/100/365 | ✓ |
| UC-021 | AC-021.1 | WHEN a widget is added THEN it shows today state or streak and deep-links to check-in | FR-021 | WHEN a widget is added THEN it shows today state or streak and deep-links to check-in | ✓ |
| UC-022 | AC-022.1 | WHEN first launched THEN 4 slides (promise, two-axis demo, privacy, reminder opt-in) complete in under 60 seconds with skip always visible | FR-022 | WHEN first launched THEN 4 slides (promise, two-axis demo, privacy, reminder opt-in) complete in under 60 seconds with skip always visible | ✓ |
| UC-023 | AC-023.1 | Purchase activates premium in under 5 seconds | FR-023 | Purchase activates premium in under 5 seconds | ✓ |
| UC-023 | AC-023.2 | Restore recovers premium on a new device | FR-023 | Restore recovers premium on a new device | ✓ |
| UC-023 | AC-023.3 | IF declined THEN no re-prompt for 14 days | FR-023 | IF declined THEN no re-prompt for 14 days | ✓ |
| UC-024 | AC-024.1 | Export completes for 2 years of data in under 15 seconds | FR-024 | Export completes for 2 years of data in under 15 seconds | ✓ |
| UC-024 | AC-024.2 | WHEN deletion requested THEN double-confirmed wipe removes local, iCloud, and HealthKit-written data the app created | FR-024 | WHEN deletion requested THEN double-confirmed wipe removes local, iCloud, and HealthKit-written data the app created | ✓ |
| UC-025 | AC-025.1 | Entry writes HKStateOfMind within 60 seconds when permission granted | FR-025 | Entry writes HKStateOfMind within 60 seconds when permission granted | ✓ |
| UC-025 | AC-025.2 | IF denied THEN the screen explains manual logging still works | FR-025 | IF denied THEN the screen explains manual logging still works | ✓ |

**Rules:**
- Text must be **character-identical** including WHEN/IF/THEN keywords.
- Mismatches fail the Quality Check — fix the FR, do NOT edit the UC.

---

## §7 Sub-Spec Splitting (if needed)

> Per `project-docs-contract`: any FR domain with **>5 high-priority FRs** OR **>15 total FRs** should be split into a dedicated sub-spec folder.

No domain triggered the rule. Maximums observed: 4 High-priority FRs (domain 02), 5 total FRs (domains 01, 03), largest file under 500 lines. All domains stay flat.

- The main file becomes an index linking to sub-specs.
- IDs stay globally unique across all sub-specs.
- `_fr-uc-traceability.md §3` is updated to reflect the new structure.

---

**File Version**: 1.0
**Last Updated**: 2026-10-04
**Maintainer**: `project-docs-fr` orchestrator + each domain Tech Lead

---

## Checklist

> Self-verify AFTER aggregating all FR domain files. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### §1 UC → FR Coverage
- [x] **[REQUIRED]** Every UC in `PRD.md §5` has a row here (NO missing UCs) (§1)
- [x] **[REQUIRED]** Every UC produces ≥ 1 FR (no orphan UCs) (§1)
- [x] **[REQUIRED]** "partial" coverage rows have explicit note explaining what's deferred (§1)
- [x] **[REQUIRED]** Domain (FR) column references the file where the FRs live (§1)

#### §2 FR → UC Trace
- [x] **[REQUIRED]** Every FR across `functional-requirements/0N-*.md §B` has a row here (NO missing FRs) (§2)
- [x] **[REQUIRED]** Every FR has exactly ONE Source UC (no orphan FRs) (§2)
- [x] **[REQUIRED]** Source UC matches the `Source UC:` field in the FR file (verbatim) (§2)
- [x] **[REQUIRED]** Priority column matches FR's Priority declaration (§2)

#### §3 Domain Map (1:1 Alignment — critical invariant)
- [x] **[REQUIRED]** Every row has matching `0N-[slug]` between the PRD §5 group and FR file (§3)
- [x] **[REQUIRED]** Slugs identical (lowercase, hyphenated, same index number) (§3)
- [x] **[REQUIRED]** UCs count per domain matches `PRD.md §5` (§3)
- [x] **[REQUIRED]** FRs count per domain matches `functional-requirements/0N-[slug].md` (§3)
- [x] **[REQUIRED]** ACs count per domain matches both (carry forward invariant) (§3)

#### §4 NFR Coverage Map
- [x] **[REQUIRED]** Every selected NFR (from `Functional_Requirements.md §6`) has a row (§4)
- [x] **[REQUIRED]** Each NFR lists which domains contribute to it (§4)
- [x] **[REQUIRED]** Each NFR has a test approach (§4)
- [x] **[REQUIRED]** Cross-cutting NFRs (Performance, Security, etc.) appear in multiple domains (§4)

#### §5 FR Priorities (consolidated)
- [x] **[REQUIRED]** Every FR appears in §5.1 / §5.2 / §5.3 (Must / Should / Nice-to-Have) (§5)
- [x] **[REQUIRED]** Source UC + Domain File columns populated (§5)

#### §6 AC Carry-Forward Verification (critical — most important)
- [x] **[REQUIRED]** Every UC AC-XXX.Y has a row here (§6)
- [x] **[REQUIRED]** Every row's "FR text (mirror)" is **character-identical** to "UC text (source)" (§6)
- [x] **[REQUIRED]** WHEN / IF / THEN / WHERE keywords preserved verbatim (§6)
- [x] **[REQUIRED]** Match column shows ✓ for all rows (✗ = fix FR, do NOT edit UC) (§6)
- [x] **[REQUIRED]** AC counts match: total UC ACs == total FR ACs (NO additions, NO omissions) (§6)

#### §7 Sub-Spec Splitting
- [x] **[REQUIRED]** If any FR domain has >5 High FRs OR >15 total FRs, sub-spec rule applied (§7)
- [x] **[REQUIRED]** The new sub-spec folder structure recorded here (§7)
- [x] **[REQUIRED]** `_fr-uc-traceability.md §3` updated to reflect sub-spec structure (§7)
- [x] **[REQUIRED]** Sub-spec IDs (FR-XXX) globally unique across all sub-specs (§7)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** No FR appears in multiple priority buckets
- [x] **[OPTIONAL]** Status column populated for each FR (Planned / In Progress / Completed / Deferred)

### Cross-Document (consistency invariants)
- [x] **[REQUIRED]** Slug 1:1 alignment between UC and FR (critical invariant for traceability chain) (§Cross-Document)
- [x] **[REQUIRED]** Wireframes (Step 6) will use this for Source FR cite (§Cross-Document)
- [x] **[REQUIRED]** Roadmap (Step 8) will use this for FR → Spec Covers (§Cross-Document)
