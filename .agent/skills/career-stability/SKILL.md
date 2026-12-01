---
name: career-stability
description: >
  Evaluate employment and career trajectory of key individuals (directors,
  proprietors, guarantors). Detect promotions, job changes, industry risk
  and stability. Promotions and long tenure generally lower risk.
---

# Career & Employment Stability Skill

## Purpose
Assess the human capital risk behind the application. A recent promotion,
long tenure in the same industry, or movement to a more senior role is
usually a positive signal. Frequent short-term contracts or industry
downturns are negative.

## Tools provided

### `evaluate_career_transitions`
**Description**  
Analyses the employment history, occupation, employer and duration fields
of all persons linked to the application. Detects promotions, lateral moves,
industry switches and gaps.

**Inputs**
- `persons: list[PersonDetails]`
- `application_context: LoanApplication` (optional, for industry context)

**Returns**  
`CareerStabilityResult` with:
- recent_promotion_detected
- employment_stability_years (weighted average)
- industry_risk rating
- positive_factors / risk_flags
- score (promotions and long stable employment raise the score)

### `assess_industry_employment_risk`
**Description**  
Looks up or estimates the cyclical risk of the industry the key people work
in (e.g. construction vs healthcare).

## Interpretation guidance
- Promotion in last 12–24 months → positive factor, lower risk.
- Same employer > 5 years → strong stability signal.
- Multiple job changes in 3 years without clear progression → higher risk.
- Self-employed / contractor → treat income volatility separately (link to cash-flow skill).
