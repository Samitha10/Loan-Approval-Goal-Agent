---
name: cash-flow
description: >
  Analyse historical and projected cash flow of the applicant business.
  Detect seasonal patterns, volatility, and stress-test repayment ability
  under different economic scenarios. Uses time-series / ML techniques
  (in production). Returns a structured CashFlowAnalysisResult.
---

# Cash Flow & Seasonality Skill

## Purpose
Determine whether the applicant’s cash flow is stable enough to service the
requested loan, taking into account seasonal fluctuations, industry cycles
and stress scenarios.

## When to use
- Always run for business loan applications that have transaction history
  or financial statements.
- Especially important for retail, tourism, agriculture, construction and
  any business with known seasonal peaks/troughs.

## Tools provided

### `analyze_cash_flow_seasonality`
**Description**  
Runs a time-series analysis (or ML seasonality detection) on the provided
bank transaction history / monthly revenue figures. Detects peak and trough
months, calculates volatility, and produces a seasonality-adjusted view of
cash flow.

**Inputs**
- `application: LoanApplication` (or a reduced cash-flow view)
- `lookback_months: int = 24`
- `include_projections: bool = True`

**Returns**  
`CashFlowAnalysisResult` with:
- seasonality_detected
- peak_months / trough_months
- volatility_score
- projected DSCR under base, mild stress and severe stress scenarios
- key findings & risk flags

### `stress_test_cash_flow`
**Description**  
Applies predefined stress scenarios (interest rate +2 %, revenue –15 %,
cost +10 %, etc.) and reports the resulting debt-service coverage.

## Output expectations
- Score 0–100 (higher = more robust cash flow)
- Explicit list of months or periods that are risky
- Clear statement whether the loan can be serviced in the lowest cash-flow
  quarter
- Flag for human review if data quality is poor or seasonality is extreme

## Integration notes
This skill is called by the main Loan Analysis Agent. The agent should
pass the full `LoanApplication` object (or at least the financial_position
+ any enriched transaction history). The result is stored under
`assessment.cash_flow`.
