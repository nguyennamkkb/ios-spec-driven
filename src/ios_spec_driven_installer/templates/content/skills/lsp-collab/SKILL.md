---
name: lsp-collab
description: Coordinate peer-to-peer communication and structured consultations in Herdr. Guides when to use a 60-second direct message for low-impact facts versus a durable consultation request (blocking/non-blocking) routed through Lead.
---

# SLP COLLAB: SAFE PEER COMMUNICATION & CONSULTATIONS

## 1. Authority Boundaries & Strict Invariants
- **Lead is the SOLE task scheduler:** Only Lead may assign tasks, delegate consultations, or resolve dependency conflicts.
- **PEERS STRICTLY FORBIDDEN FROM (ĐIỀU CẤM KỴ TUYỆT ĐỐI):**
  - ❌ Self-delegating child tasks or commanding another peer to perform code changes.
  - ❌ Mutating files outside their own assigned `Owned scope`.
  - ❌ Modifying another peer's `status.json` or registry entry.
  - ❌ Creating circular peer-to-peer wait loops (Deadlock).
- **Parent Accountability:** The peer holding the original assignment remains accountable for integrating consultation outputs into the final Handback.

Detailed consultation specifications and templates: [Consultation Spec](references/CONSULTATION_SPEC.md).

---

## 2. Communication Triage Matrix

| Need | Channel | Durable Artifact? | Timeout / Gate |
| :--- | :--- | :--- | :--- |
| **1 factual clarification** (zero/low impact, e.g. "Which enum case is used for dark mode?") | **Direct Message** | No (cite fact in final handback) | **60 seconds hard timeout** |
| **Evidence, code review, architectural choice, or scope change** | **Consultation** (routed via Lead) | Yes (`NNN-consultation-*.md` + consultant answer) | If `Blocking: true`, parent MUST stay `busy` |
| **Independent new feature / module** | **Child Task** | Yes (Assignment Envelope + Handback) | Lead creates separate task |

*CRITICAL RULE: Never use a Direct Message for decisions affecting architecture, security, API contracts, database schemas, or code mutations!*

---

## 3. Direct Message Protocol (60s Low-Impact)

Direct messages are permitted ONLY between live Tier 1 agents for single factual lookups.

### 3.1 Send Envelope
```text
[QUESTION] parent=<owner>/<NNN> impact=<none|low>
Need: <single answerable fact>
Reply-to-pane: <sender pane ID>
Reply: [REPLY] parent=<owner>/<NNN> fact=<answer> evidence=<file:line|none>
```

### 3.2 Execution & Response via `herdr pane run`
1. Sender fires message:
   ```bash
   herdr pane run "<TARGET_PANE>" "[QUESTION] parent=<owner>/<NNN> Need: <fact>. Reply by running: herdr pane run \"<SENDER_PANE>\" \"[REPLY] parent=<owner>/<NNN> fact=<answer>\""
   ```
2. Recipient answers back immediately via `herdr pane run "<SENDER_PANE>" "[REPLY] ..."`.
3. **If no reply received within 60s:**
   - ⛔ DO NOT guess or assume.
   - ✅ Escalate to a Consultation request for Lead.

---

## 4. Consultation Protocol (Medium / High Impact)

When a peer requires review, architectural clarification, or specialized judgment:

### 4.1 Parent Creates Consultation Request
Write `herdr-context/<owner>/<NNN>-consultation-YYYY-MM-DD-<topic>.md`:

```markdown
# Consultation — <topic>
**Parent Task:** <owner>/<NNN>
**Requested Role:** <Reviewer | Architect | Security Specialist>
**Impact:** <medium | high>
**Blocking:** <true | false>

## Question
<Precise technical decision or evidence needed>

## Context & References
- <Relevant files and line numbers>

## Required Output
- <Decision / verified finding with file:line evidence>
- <Residual risks or unverified assumptions>
```
*(See full templates: [references/CONSULTATION_SPEC.md](references/CONSULTATION_SPEC.md))*

### 4.2 Lead Delegation & Routing
1. Parent notifies Lead via `herdr pane run "<LEAD_PANE>" "[CONSULT_REQUEST] <consultation-path>"`.
2. Lead delegates to an idle consultant via `herdr pane run "<CONSULTANT_PANE>" "Read <path>, answer with no-write, reply to Lead."`.
3. Consultant hands back answer to Lead.
4. Lead notifies Parent: `herdr pane run "<PARENT_PANE>" "[CONSULT_RESOLVED] <answer-path>"`.

### 4.3 Completion Gate Invariant (BẮT BUỘC)
- For **`Blocking: true`**:
  - The parent peer **MUST remain in `state: "busy"`**.
  - The parent peer **MUST NOT publish its Handback file or transition to `state: "idle"`** until it receives the consultant's answer and incorporates its findings.
