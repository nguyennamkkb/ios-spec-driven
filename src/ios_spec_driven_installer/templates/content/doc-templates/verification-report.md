# Verification Report: [feature-name]

## Executive Summary
- Status: [PASS / PASS_WITH_WARNINGS / FAIL]
- Critical Issues: N
- Warnings: M
- Notes: K

## Completeness

| Category | Result | Details |
|----------|--------|---------|
| Requirements Coverage | ✅/⚠️/❌ N/M | [summary] |
| Tasks Completion | ✅/⚠️/❌ N/M | [summary] |
| Code Files | ✅/⚠️/❌ N/M | [summary] |

### Requirements Mapping
| Requirement | ACs | Implemented | Tested | Status |
|-------------|-----|-------------|--------|--------|
| [R1] | [AC1, AC2] | ✅ | ✅ | PASS |
| [R2] | [AC3] | ⚠️ | ❌ | WARN |

## Correctness

| Category | Result | Details |
|----------|--------|---------|
| Behavioral | ✅/⚠️/❌ | [summary] |
| Technical | ✅/⚠️/❌ | [summary] |
| Tests | ✅/⚠️/❌ | [summary] |

### Build Verification
- Build status: [PASS/FAIL]
- Warnings: [count]
- Errors: [count]

## Coherence

| Category | Result | Details |
|----------|--------|---------|
| Architecture | ✅/⚠️/❌ | [summary] |
| Naming | ✅/⚠️/❌ | [summary] |
| Quality | ✅/⚠️/❌ | [summary] |

### Design Alignment
- Architecture pattern: [followed/not followed]
- Component boundaries: [respected/violated]
- Data flow: [matches design/deviates]

## Traceability Matrix

| Req | AC | Design | Task | Implementation | Test |
|-----|----|--------|------|----------------|------|
| R1 | AC1 | D1.1 | T1.1 | ✅ | ✅ |
| R1 | AC2 | D1.2 | T1.2 | ✅ | ⚠️ |
| R2 | AC3 | D2.1 | T2.1 | ❌ | ❌ |

## Critical Issues
<!-- Block completion. Must fix before proceeding. -->

1. **[CRITICAL]** [description]
   - Location: [file:line]
   - Requirement: [R-ID] "[requirement text]"
   - Fix: [specific fix]

## Warnings
<!-- Should fix. Not blocking but recommended. -->

1. **[WARNING]** [description]
   - Current: [current state]
   - Recommended: [recommended fix]

## Recommendations
<!-- Optional improvements. -->

1. [recommendation]

## Next Steps
- [ ] Fix critical issues
- [ ] Address high-priority warnings
- [ ] Re-run verification
- [ ] Archive feature

---
*Generated during verification*