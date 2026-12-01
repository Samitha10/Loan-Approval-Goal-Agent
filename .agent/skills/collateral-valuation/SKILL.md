---
name: collateral-valuation
description: >
  Assess the quality, value and enforceability of the security offered.
  Calculates Loan-to-Value ratio, checks valuation currency and property
  type suitability. Returns CollateralValuationResult.
---

# Collateral Valuation Skill

## Purpose
Determine how well the proposed security covers the loan and how reliable
the stated values are. Commercial property, specialised assets and related-
party valuations need extra scrutiny.

## Tools provided

### `valuate_collateral`
**Description**  
Aggregates all security properties, applies any available external valuation
data, computes LVR, and flags issues (outdated valuation, high LVR,
specialised property, incomplete ownership).

**Inputs**
- `security_properties: list[SecurityProperty]`
- `requested_loan_amount: Decimal`
- `valuation_reports: list[dict] | None`

**Returns**  
`CollateralValuationResult` containing:
- total_security_value
- loan_to_value_ratio
- valuation_confidence (“full”, “desk”, “applicant_estimate”, “outdated”)
- risk flags (e.g. “LVR > 80 %”, “no independent valuation”)
- score

### `check_security_enforceability`
**Description**  
Basic checks on legal ownership, existing mortgages and any caveats that
could affect the bank’s security position.

## Typical thresholds (configurable)
- LVR ≤ 70 % commercial → usually acceptable
- LVR > 80 % → requires strong cash flow or additional security
- Valuation older than 6–12 months → recommend update
