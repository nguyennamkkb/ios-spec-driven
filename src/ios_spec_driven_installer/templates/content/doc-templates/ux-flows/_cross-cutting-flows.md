# Cross-Cutting Flows (Multi-Domain Journeys)

> **Multi-domain journeys** that span 2+ domains. NOT owned by any single per-domain file.
> Each domain references the journeys touching it via `§D Cross-Domain Flows IN` and `§E Cross-Domain Flows OUT`.
> Per-domain files do NOT duplicate these journeys.
> **Sample journeys below are illustrative.** Replace every WF/GF/UC ID with this project's allocated IDs; shipping `WF-001 Splash`-style sample IDs fails review.

---

## How to use this file

When a user journey crosses domain boundaries (e.g., Login → Browse → Checkout), the diagram lives here, not in any per-domain file. Each per-domain file references the journey by ID in its §D/§E.

Example cross-reference in `ux-flows/01-auth.md` §E:
> Journey-001 (Onboarding→Home): see `_cross-cutting-flows.md §Journey-001`

---

## Journey-001: New User Onboarding (auth → home)

**Spans domains**: 01-auth → system → 02-browse
**Touches screens**: WF-002 (Onboarding) → WF-001 (Splash) → WF-004 (Home)
**User goal**: First-time user reaches the home screen

**Trigger**: App first launch (no auth token in Keychain)

**Success path**:
1. WF-001 Splash → check Keychain for token
2. No token → WF-002 Onboarding
3. User taps "Get Started" → permission requests (notifications, location)
4. WF-002 → WF-004 Home (Browse)
5. WF-004 displays welcome empty state + onboarding tour overlay

**Alternative paths**:
- User taps "Skip" → skip tour, go straight to WF-004
- User dismisses permissions → WF-004 with partial permissions (graceful)
- Network error → cite `_app-wide-patterns.md §1.1` (retry)

```mermaid
flowchart TD
    A[App Launch] --> B{WF-001 Splash}
    B -->|has token| C[WF-004 Home]
    B -->|no token| D[WF-002 Onboarding]
    D -->|Get Started| E[Permission Requests]
    D -->|Skip| C
    E -->|all granted| C
    E -->|some denied| C
    style B fill:#87CEEB
    style C fill:#90EE90
    style D fill:#87CEEB
    style E fill:#FFE4B5
```

**Domain references**:
- `ux-flows/01-auth.md` §E.1 (hands off to WF-004)
- `ux-flows/02-browse.md` §D.1 (receives from WF-002)
- `wireframes/0N-auth.md §B.2 Onboarding (WF-002)` — source of entry point
- `PRD.md §5` (Onboarding UC-XXX) — Onboarding use case
- `PRD.md §5` (Onboarding UC-XXX) — Onboarding primary screen

---

## Journey-002: Authenticated Browse to Detail (browse → product)

**Spans domains**: 02-browse → 03-product
**Touches screens**: WF-004 (Home) → WF-006 (Search) → WF-005 (Product Detail)
**User goal**: User finds and views a product

**Trigger**: User authenticates and reaches WF-004

**Success path**:
1. WF-004 Home → user scrolls feed
2. User taps product card → WF-005 Product Detail
3. WF-005 loads product info, displays gallery, price, reviews
4. User can scroll through images, view variants

**Alternative paths**:
- User taps search icon → WF-006 Search
- WF-006 query → WF-005 Product Detail (for any result)
- Product not found → empty state with "Browse all" CTA

```mermaid
flowchart TD
    A[WF-004 Home] -->|tap card| B[WF-005 Product Detail]
    A -->|tap search| C[WF-006 Search]
    C -->|tap result| B
    B -->|not found| D[Empty State]
    style A fill:#87CEEB
    style B fill:#90EE90
    style C fill:#87CEEB
    style D fill:#FFB6C1
```

**Domain references**:
- `ux-flows/02-browse.md` §E.1 (hands off to WF-005)
- `ux-flows/03-product.md` §D.1 (receives from WF-004/WF-006)

---

## Journey-003: Purchase Flow (product → cart → checkout)

**Spans domains**: 03-product → 04-cart → 04-cart (intra-cart) → 04-cart (checkout)
**Touches screens**: WF-005 (Product Detail) → WF-008 (Cart) → WF-009 (Checkout) → WF-010 (Confirmation)
**User goal**: User completes a purchase

**Trigger**: User taps "Add to cart" on WF-005

**Success path**:
1. WF-005 → tap "Add to cart" → haptic + animate badge → toast confirm
2. User taps cart icon → WF-008 Cart
3. WF-008 → review items, adjust quantity → tap "Proceed to checkout"
4. WF-009 Checkout → enter shipping, payment → tap "Confirm"
5. WF-010 Order Confirmation → success state, haptic, order ID

**Alternative paths**:
- Out of stock → `[Alert §1.1]` + retry CTA
- Payment declined → `[Alert §1.1]` + alternative payment method
- Network timeout during payment → retain entered data + retry per `[NFR §3.5]`

```mermaid
flowchart TD
    A[WF-005 Product Detail] -->|Add to cart| B[WF-008 Cart]
    B -->|Proceed| C[WF-009 Checkout]
    C -->|Confirm| D[WF-010 Confirmation]
    C -->|declined| E[Alert: Try different method]
    B -->|out of stock| F[Alert: Out of stock]
    style A fill:#87CEEB
    style B fill:#87CEEB
    style C fill:#87CEEB
    style D fill:#90EE90
    style E fill:#FFB6C1
    style F fill:#FFB6C1
```

**Domain references**:
- `ux-flows/03-product.md` §E.1 (hands off to WF-008)
- `ux-flows/04-cart.md` §D.1 + §D.2 (receives from WF-005, hands off to WF-009 → WF-010)

---

## Journey-004: Settings Update (settings → relevant domain)

**Spans domains**: 08-settings → various
**Touches screens**: WF-014 (Settings) → WF-015 (Profile Edit) → WF-004 (Home) [for theme change]
**User goal**: User updates profile / preferences

**Trigger**: User taps settings icon from any tab

**Success path**:
1. WF-014 Settings → user scrolls, taps "Edit Profile"
2. WF-015 Profile Edit → user changes name, avatar, etc.
3. Tap "Save" → API call → success toast → back to WF-014
4. Theme change in WF-014 → instant apply → return to WF-004

**Alternative paths**:
- Save error → inline error + retry
- Discard changes → confirm dialog

**Domain references**:
- `ux-flows/08-settings.md` §E.1 (hands off to relevant domain for theme change propagation)

---

## Journey-005: Auth Recovery (any → auth → return)

**Spans domains**: any → 01-auth → original
**Touches screens**: WF-XXX (any) → WF-002 (Login) → WF-XXX (original)
**User goal**: User is logged out, re-authenticates, returns

**Trigger**: API returns 401 Unauthorized

**Success path**:
1. Any screen → API call → 401 response
2. App detects expired session → redirect to WF-002 Login
3. User logs in → token saved → redirect back to original screen
4. Original screen's previous data restored (if cached)

**Alternative paths**:
- Login fails → WF-002 shows error, user can retry
- User taps "Cancel" → back to WF-001 (splash) → home as guest

```mermaid
flowchart TD
    A[WF-XXX Any Screen] -->|401 response| B[WF-002 Login]
    B -->|success| A
    B -->|cancel| C[WF-001 Splash → Guest]
    B -->|fail| B
    style A fill:#87CEEB
    style B fill:#FFE4B5
    style C fill:#87CEEB
```

**Domain references**:
- Every domain's `§D Cross-Domain Flows IN` references Journey-005 (auth recovery can come from any domain)
- `ux-flows/01-auth.md` §B.1 has the Login screen's internal flow

---

## Journey-006: First-Time User Content Discovery

**Spans domains**: 02-browse (first visit) → 03-product (evaluation)
**Touches screens**: WF-004 (Home empty state) → WF-005 (first product)
**User goal**: New user discovers content without prior preferences

**Trigger**: First-time user on WF-004 with empty/no recommendation data

**Success path**:
1. WF-004 displays onboarding cards instead of personalized feed
2. "Discover your taste" CTA → opens category selection sheet
3. User selects categories → WF-004 updates with curated content
4. User taps first recommendation → WF-005

**Alternative paths**:
- User dismisses onboarding cards → standard empty state
- Network error loading curated content → empty state with retry

**Domain references**:
- `ux-flows/02-browse.md` §B.1 (Home first-time variant) + §F (empty state error path)
- `PRD.md §5` Home first-visit state variation

---

## Journey-007: Notification → Deep Link → Screen

**Spans domains**: system → relevant domain
**Touches screens**: (push notification) → WF-XXX
**User goal**: User taps notification, lands on relevant screen

**Trigger**: Push notification received (foreground or background)

**Success path**:
1. User taps notification → app routes to deep-link target
2. If logged in → WF-XXX (e.g., notification about new message → WF-XXX Messages)
3. If not logged in → WF-002 Login → after login → WF-XXX

**Alternative paths**:
- Deep link invalid → fallback to WF-004 Home
- Network failure to load resource → empty state + retry

**Domain references**:
- Each domain's `§B` (Screen Navigation Flows) declares which deep links arrive at its screens

---

## Journey-008: Search-Driven Flow

**Spans domains**: 02-browse (search) → 03-product (result) → 04-cart (purchase)
**Touches screens**: WF-006 (Search) → WF-005 (Product) → WF-008 (Cart)
**User goal**: User searches for a specific product, evaluates, purchases

**Trigger**: User taps search icon

**Success path**:
1. WF-006 Search → type query → see results
2. Filter / sort results
3. Tap result → WF-005 Product Detail
4. Add to cart → WF-008
5. Purchase flow continues as Journey-003

**Alternative paths**:
- No results → empty state with suggestions
- Search API error → retry CTA
- Filter combination returns 0 results → "Adjust filters" prompt

**Domain references**:
- `ux-flows/02-browse.md` §B (Search screen) + §C (filter enhancement)
- `ux-flows/03-product.md` §B (receives search result)

---

## How to add a new cross-cutting journey

When you discover a journey that spans 2+ domains:

1. Add a new `## Journey-XXX: [Name]` section here
2. List spans, screens, success path, alternative paths, Mermaid diagram
3. Update each affected per-domain file's §D or §E to reference this Journey-XXX
4. Do NOT duplicate the diagram in per-domain files — only reference by Journey ID

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: `project-docs-flows` agent (with Designer review)

---

## Checklist

> Self-verify AFTER populating all journeys. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Per-Journey Structure (every Journey-XXX)
- [ ] **[REQUIRED]** Spans domains (≥ 2 domains specified) (§Per-Journey Structure)
- [ ] **[REQUIRED]** Touches screens (specific WF-XXX list) (§Per-Journey Structure)
- [ ] **[REQUIRED]** No sample-app residue — every Journey uses project-allocated WF/GF/UC IDs, never the illustrative `WF-001 Splash`-style IDs (§Per-Journey Structure)
- [ ] **[REQUIRED]** User goal stated (§Per-Journey Structure)
- [ ] **[REQUIRED]** Trigger condition stated (§Per-Journey Structure)
- [ ] **[REQUIRED]** Success path (numbered steps with transitions) (§Per-Journey Structure)
- [ ] **[REQUIRED]** Alternative paths (with reaction citations to `_app-wide-patterns.md` or `_actions-catalog.md`) (§Per-Journey Structure)
- [ ] **[REQUIRED]** Mermaid diagram with `flowchart TD` or `flowchart LR` header (§Per-Journey Structure)
- [ ] **[REQUIRED]** Mermaid color coding uses ONLY canonical hex (§Per-Journey Structure):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [ ] **[REQUIRED]** Domain references section cites specific per-domain file paths + section names (§Per-Journey Structure)

#### Cross-Domain Dedup (critical — most important)
- [ ] **[REQUIRED]** NO multi-domain journey appears in any `ux-flows/0N-*.md §B` file (§Dedup)
- [ ] **[REQUIRED]** Every multi-domain journey lives ONLY in this file (§Dedup)
- [ ] **[REQUIRED]** Per-domain `§D Cross-Domain Flows IN` references Journey IDs by `§Journey-XXX` format (§Dedup)
- [ ] **[REQUIRED]** Per-domain `§E Cross-Domain Flows OUT` references Journey IDs by `§Journey-XXX` format (§Dedup)
- [ ] **[REQUIRED]** Verify manually: scan all per-domain §B Mermaid diagrams for any with ≥ 2 slug prefixes (§Dedup)

#### Journey Coverage (verify with grep)
- [ ] **[REQUIRED]** Total journeys: __ (§Coverage)
- [ ] **[REQUIRED]** Every per-domain file has ≥ 1 reference to a Journey-XXX in this file (§Coverage)
- [ ] **[REQUIRED]** Critical journeys included: auth recovery (401 flow), purchase (cart→checkout), notification deep link, search-driven flow (§Coverage)

#### Screen References
- [ ] **[REQUIRED]** Every WF-XXX referenced in journeys exists in `wireframes/0N-*.md §B` (§Screen References)
- [ ] **[REQUIRED]** No phantom screen IDs (every WF-XXX is real) (§Screen References)

### Suggested checks (non-blocking)

- [ ] **[OPTIONAL]** High-Level Journeys count matches project size: Small 2-3 / Medium 3-5 / Large 5+
- [ ] **[OPTIONAL]** Domain references section cites actual per-domain file paths
- [ ] **[OPTIONAL]** References match the actual section structure of per-domain files

### Cross-Document
- [ ] **[REQUIRED]** Per-domain files correctly cross-reference Journey IDs (§Cross-Document)
- [ ] **[REQUIRED]** Roadmap (Step 8) will reference Journey-XXX in spec Covers field — leave UNCHECKED until Step 8 Roadmap is approved; ticking it now fails this checklist (§Cross-Document)