---
name: repayment-capacity
description: >
  Calculate the applicant’s true ability to repay the proposed loan.
  Combines surplus income, existing debt obligations, living expenses and
  stress testing. Returns a structured RepaymentCapacityResult.
---

# True Repayment Capacity Skill

## Purpose
Move beyond simple serviceability calculators. Produce a realistic view of
whether the borrower can comfortably meet the new loan repayments after
existing commitments and a reasonable buffer.

## Tools provided

### `assess_repayment_capacity`
**Description**  
Calculates monthly surplus, Debt Service Coverage Ratio (DSCR), and runs
standard bank stress tests (higher interest rate, lower income, higher
expenses). Uses both declared financial position and any verified income
data.

**Inputs**
- `application: LoanApplication`
- `proposed_repayment_monthly: Decimal` (or derived from facilities)
- `stress_scenarios: list[str] = ["rate_up_2pct", "income_down_20pct"]`

**Returns**  
`RepaymentCapacityResult` containing:
- estimated_monthly_surplus
- debt_service_coverage_ratio
- stress_test_pass (bool)
- score, risk flags, recommendations

### `calculate_dscr`
**Description**  
Pure calculation helper that returns DSCR under different assumptions.

## Key considerations
- Include all declared liabilities + estimated living costs for individuals.
- For companies, prefer EBITDA-based serviceability where available.
- Always apply at least one downside scenario.
- Flag if the only way the loan works is by assuming optimistic growth.

## Output expectations
Score 0–100. Anything below 60 should normally trigger conditions or
referral. Explicitly state the buffer (months of surplus) the applicant has.
