---
name: business-plan
description: >
  Evaluate the feasibility of the stated purpose of the loan and any
  accompanying business plan or financial projections. Checks realism of
  assumptions, market opportunity and management capability.
---

# Business Plan Feasibility Skill

## Purpose
Many business loans are for expansion, equipment or working capital. The
agent must judge whether the underlying business case is credible, not just
whether the numbers on the application form add up.

## Tools provided

### `assess_business_plan_feasibility`
**Description**  
Analyses the loan purpose, any free-text business plan, projected revenue/
cost figures and the track record of the management team. Produces a
feasibility score and highlights optimistic assumptions.

**Inputs**
- `application: LoanApplication`
- `business_plan_text: str | None`
- `industry_benchmarks: dict | None`

**Returns**  
`BusinessPlanFeasibilityResult` with:
- market_assessment
- financial_projections_realistic
- management_capability_score
- key findings and risk flags

### `compare_projections_to_benchmarks`
**Description**  
Optional helper that compares the applicant’s growth / margin assumptions
against industry averages.

## Guidance
- “Working capital” or “refinance” with no growth story → lower scrutiny.
- Aggressive growth claims without supporting evidence → flag for review.
- Management experience in the same industry is a strong positive.
