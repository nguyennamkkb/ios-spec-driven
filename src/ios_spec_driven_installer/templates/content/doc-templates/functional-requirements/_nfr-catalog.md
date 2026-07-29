# Non-Functional Requirements Catalog

> **Canonical vocabulary** for all NFR definitions across every domain.
> Every NFR-XXX in any `functional-requirements/0N-*.md` file MUST cite a §X.Y reference from this catalog.
> NFRs are **cross-cutting** — they apply app-wide, not per-domain — so they live here, not in domain files.

This catalog is the single source of truth for app-wide quality attributes. Five NFR categories:

1. **§1 Performance** — speed, latency, throughput
2. **§2 Security & Privacy** — encryption, auth, compliance
3. **§3 Reliability** — crash-free, sync, data integrity
4. **§4 Usability & Accessibility** — VoiceOver, Dynamic Type, localization
5. **§5 Scalability & Operations** — concurrency, rate limits, observability

Every NFR must be **measurable** — no "fast", "secure", "reliable". Numbers, percentages, milliseconds, device names.

---

## §1 Performance

| ID | NFR | Measurement target template | When to use |
|----|-----|------------------------------|-------------|
| 1.1 | **App launch time** | Cold start from tap icon to first interactive screen ≤ [X] seconds on [device], [iOS version] | Every app |
| 1.2 | **API response time** | p95 ≤ [X] ms for [endpoint class] under [concurrent users] load | Any app with backend |
| 1.3 | **Screen render time** | First contentful paint ≤ [X] ms on [device]; 60fps scroll on lists ≥ [N] items | Every app |
| 1.4 | **Image load time** | Image visible ≤ [X] ms after cell appears (cached / uncached separately) | Image-heavy apps |
| 1.5 | **Search response** | Search returns results ≤ [X] ms for [N] item corpus | Search feature |
| 1.6 | **Offline action queue** | Offline actions sync within [X] s of reconnect | Apps with offline mode |

**Citing**: `[NFR §1.1 App launch time]` in FR tables.

---

## §2 Security & Privacy

| ID | NFR | Measurement target template | When to use |
|----|-----|------------------------------|-------------|
| 2.1 | **Data at rest** | All sensitive data encrypted via iOS Data Protection API; Keychain for tokens/secrets | Any app handling PII |
| 2.2 | **Data in transit** | TLS [version] minimum for all network calls; cert pinning for [endpoints] | Any app with backend |
| 2.3 | **Authentication** | Biometric (Face/Touch ID) OR passcode for sensitive actions; session expiry [X] min | Apps with accounts |
| 2.4 | **Authorization** | RBAC enforced server-side; client tokens have [scope] | Multi-role apps |
| 2.5 | **Password storage** | bcrypt cost [X] OR Argon2id; never logged or stored client-side | Apps with login |
| 2.6 | **PII handling** | No PII in logs; PII redacted in analytics; user can export/delete per GDPR/CCPA | Any app handling PII |
| 2.7 | **Compliance** | [HIPAA / PCI-DSS / GDPR / SOC2] controls implemented per [audit checklist] | Regulated domains |
| 2.8 | **Secure input** | Password manager integration; paste allowed; autocomplete attributes set | Login/forms |

**Citing**: `[NFR §2.1 Data at rest]`.

---

## §3 Reliability

| ID | NFR | Measurement target template | When to use |
|----|-----|------------------------------|-------------|
| 3.1 | **Crash-free rate** | ≥ [X]% crash-free sessions over [period]; measured by [Firebase Crashlytics / Sentry] | Every app |
| 3.2 | **ANR / hang rate** | ≤ [X]% main-thread blocks > [N] s | Android (skip on iOS) |
| 3.3 | **Data sync integrity** | Conflict resolution deterministic; zero data loss on app kill mid-sync | Apps with sync |
| 3.4 | **Offline support** | Core features [list] work offline; degraded UX banner shown | Offline-capable apps |
| 3.5 | **Retry strategy** | Transient errors auto-retry [N] times with exponential backoff [base] ms | Any app with API |
| 3.6 | **Backup & restore** | User data backed up via iCloud / server; restore tested per [release] | Apps with user data |
| 3.7 | **Error budget** | [X]% error budget on critical APIs; alert at [Y]% consumed | Production apps |

**Citing**: `[NFR §3.1 Crash-free rate]`.

---

## §4 Usability & Accessibility

| ID | NFR | Measurement target template | When to use |
|----|-----|------------------------------|-------------|
| 4.1 | **VoiceOver** | All interactive elements have accessibilityLabel; navigation order logical; 100% on critical flows | Every app |
| 4.2 | **Dynamic Type** | All text scales from [XS] to [AX5] without truncation; manual test on [N] sample texts | Every app |
| 4.3 | **Color contrast** | WCAG AA minimum (4.5:1 text, 3:1 large text); verified per [token system] | Every app |
| 4.4 | **Reduce Motion** | Respects `UIAccessibility.isReduceMotionEnabled`; non-essential animations disabled | Every app |
| 4.5 | **Localization** | Strings externalized; supports [N] languages; pseudo-loc tested | Multi-language apps |
| 4.6 | **Time to first action** | New user reaches first valuable action ≤ [X] minutes (measured by [analytics]) | Every app |
| 4.7 | **Error message clarity** | All user-facing errors explain WHAT happened + HOW to recover; copy reviewed by [PM] | Every app |
| 4.8 | **Touch target size** | All interactive elements ≥ 44pt × 44pt | Every app |

**Citing**: `[NFR §4.1 VoiceOver]`.

---

## §5 Scalability & Operations

| ID | NFR | Measurement target template | When to use |
|----|-----|------------------------------|-------------|
| 5.1 | **Concurrent users** | Supports ≥ [N] concurrent active users on backend | Backend apps |
| 5.2 | **API rate limits** | Client respects [N] req/s per endpoint; 429 handled with backoff | Backend apps |
| 5.3 | **Data volume** | Client handles [N] records without UI degradation; pagination / lazy load | Data-heavy apps |
| 5.4 | **App size** | Install size ≤ [X] MB; download size ≤ [Y] MB | App Store constraints |
| 5.5 | **Memory** | Peak memory ≤ [X] MB on [device]; no leaks detected per [tool] | Every app |
| 5.6 | **Battery** | Background drain ≤ [X]% per hour; foreground thermal neutral | Every app |
| 5.7 | **Observability** | All critical actions logged; PII scrubbed; dashboards for [N] key metrics | Production apps |
| 5.8 | **Build & deploy** | CI pipeline [time]; release to App Store ≤ [X] min from tag | Every app |

**Citing**: `[NFR §5.4 App size]`.

---

## Usage Rules

1. **Cite by ID**. Every NFR-XXX in any FR file references its category here: `[NFR §1.1 App launch time]`.
2. **One NFR ID, many FRs**. A single NFR (e.g., §1.2 API response time) applies to many FRs. Each FR cites the NFR it must satisfy; the NFR itself lives only here.
3. **Never redefine**. If you need a new NFR not in this catalog, add it here with explicit justification before citing it.
4. **Measurable or rejected**. NFRs without numbers fail the Quality Check. "Fast" → "p95 ≤ 200ms on iPhone 13".
5. **Per-app selection**. Not every NFR applies to every app. Pick the ones that match the app type and PRD scope; cite only what you use.

---

## Selection by App Type

| App type | Minimum NFRs to cite |
|----------|----------------------|
| **Generic** | §1.1, §1.3, §2.1, §2.2, §3.1, §4.1, §4.2, §4.3, §4.8 |
| **E-commerce / Fintech** | + §2.3, §2.5, §2.7 (PCI-DSS), §3.3, §3.6, §5.1, §5.2 |
| **Health / Fitness** | + §2.6, §2.7 (HIPAA), §3.3, §3.4, §4.1, §4.2 |
| **Social** | + §1.4, §2.3, §2.4, §2.6, §3.1, §4.1, §4.5, §5.3 |
| **SaaS / Productivity** | + §1.2, §2.3, §2.4, §3.1, §3.5, §5.1, §5.2, §5.7 |
| **Media / Streaming** | + §1.4, §1.5, §1.6, §3.4, §5.3, §5.5, §5.6 |
| **Game** | + §1.3, §3.1, §5.4, §5.5, §5.6 |

---

**Catalog Version**: 1.0
**Last Updated**: 2026
**Owner**: Tech lead (shared across all domains)

---

## Catalog Extension Log (NEW — v2.0)

> Track every entry added beyond the template base. Required for audit + validator acceptance.

| Date | Author | New Entry ID | Section | Justification | Project |
|------|--------|--------------|---------|---------------|---------|
| _none_ | _none_ | _none_ | _none_ | _Template starts empty; Tech Leads add entries here when a project's FRs require an NFR measurement not in the base._ | _none_ |

**Rule**: The `## Quality Check` section in `functional-requirements/_fr-skeleton.md` (catalog discipline check) rejects any FR's "NFRs Satisfied" field that cites a `§X.Y` not found in either the base catalog (this file's sections §1–§5) OR this Extension Log.

**Adding new entries**:
- DO NOT edit the base catalog (this template).
- Append a row here with: date, author name, new entry ID, target section, one-line justification, project name.
- The validator will then accept citations to extended entries.
- New NFR must specify a measurable target (numbers, percentages, milliseconds) — never "fast" or "secure".