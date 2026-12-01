---
name: policy-exceptions
description: >
  Evaluate whether any policy exceptions are justified based on the
  applicant’s historical relationship with the bank, previous conduct and
  overall risk profile. Returns PolicyExceptionResult.
---

# Policy Exception Skill

## Purpose
Banks have credit policies with hard and soft limits. Long-standing good
customers, high-value relationships or strong compensating factors can
justify limited exceptions. This skill surfaces those considerations in a
structured way for the credit officer.

## Tools provided

### `check_policy_exceptions`
**Description**  
Looks at the applicant’s history with the bank (length of relationship,
previous facilities, repayment conduct, product holdings) and compares the
current application against standard policy thresholds. Suggests whether an
exception is reasonable and at what level.

**Inputs**
- `application: LoanApplication`
- `previous_bank_relationship: dict | None`
- `policy_thresholds: dict` (LVR limits, DSCR floors, etc.)

**Returns**  
`PolicyExceptionResult` with:
- exception_requested (bool)
- historical_relationship_score
- previous_exceptions
- recommended_exception_level (“none”, “minor”, “material”)
- supporting rationale

### `score_customer_relationship`
**Description**  
Produces a simple relationship strength score from tenure, product depth
and historical arrears.

## Guidance
- First-time customer + policy breach → almost never grant exception.
- 7+ year clean relationship + strong cash flow → modest LVR or DSCR
  exception may be acceptable.
- Always record the exact policy rule being considered for exception so
  the decision is auditable.
