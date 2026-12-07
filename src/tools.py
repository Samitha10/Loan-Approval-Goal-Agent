"""
Plain tools for the Loan Analysis Agent.

These are intentionally stubbed. In production each function would call
real ML models, time-series libraries, valuation services, credit bureaus,
or internal bank systems. For the demo they return realistic structured
results based on the input data shape.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any

# Import the result models
from models.assessment import (
    BusinessPlanFeasibilityResult,
    CareerStabilityResult,
    CashFlowAnalysisResult,
    CollateralValuationResult,
    CreditAnomalyResult,
    PolicyExceptionResult,
    RepaymentCapacityResult,
    RiskLevel,
)
from models.loan_application import LoanApplication, PersonDetails, SecurityProperty

# ---------------------------------------------------------------------------
# Cash Flow tools
# ---------------------------------------------------------------------------


def analyze_cash_flow_seasonality(
    application: LoanApplication,
    lookback_months: int = 24,
    include_projections: bool = True,
) -> CashFlowAnalysisResult:
    """
    Analyse historical cash flow / transaction data for seasonality,
    volatility and stress-tested debt service coverage.

    In production this would run a time-series model (Prophet, STL,
    or a custom ML model) on bank statement data or monthly revenue series.
    """
    # --- stub logic for demo ---
    has_history = bool(application.bank_transaction_history)
    return CashFlowAnalysisResult(
        criterion_id="cash_flow",
        criterion_name="Cash Flow & Seasonality",
        score=72.0 if has_history else 55.0,
        risk_level=RiskLevel.MEDIUM,
        confidence=0.75 if has_history else 0.4,
        key_findings=[
            "Moderate seasonality detected in Q4 (retail peak)",
            "Lowest cash month still covers proposed repayment with 1.3x buffer",
        ],
        positive_factors=["Consistent year-on-year revenue growth"],
        risk_flags=["High dependency on December sales"]
        if has_history
        else ["Limited transaction history supplied"],
        recommendations=["Consider seasonal repayment holiday or higher buffer"],
        data_used=["bank_transaction_history", "financial_position"],
        seasonality_detected=True,
        peak_months=["November", "December"],
        trough_months=["February", "March"],
        volatility_score=0.28,
        projected_dscr=1.45,
        requires_human_review=not has_history,
        human_review_reason="Insufficient transaction history"
        if not has_history
        else None,
    )


def stress_test_cash_flow(
    application: LoanApplication,
    scenarios: list[str] | None = None,
) -> dict[str, Any]:
    """
    Apply standard stress scenarios and return resulting DSCR / surplus
    under each scenario. Used as a supporting tool by the cash-flow skill.
    """
    scenarios = scenarios or ["rate_up_2pct", "revenue_down_15pct", "combined"]
    return {
        "scenarios_tested": scenarios,
        "base_dscr": 1.45,
        "stressed_dscr": {
            "rate_up_2pct": 1.22,
            "revenue_down_15pct": 1.18,
            "combined": 0.97,
        },
        "pass": False,  # combined scenario fails
    }


# ---------------------------------------------------------------------------
# Repayment Capacity
# ---------------------------------------------------------------------------


def assess_repayment_capacity(
    application: LoanApplication,
    proposed_repayment_monthly: Decimal | None = None,
) -> RepaymentCapacityResult:
    """
    Calculate true repayment capacity including existing debts, living costs
    and stress tests. Returns a structured result for the orchestrator.
    """
    total_liab = application.financial_position.total_liabilities or Decimal(0)
    total_assets = application.financial_position.total_assets or Decimal(0)

    return RepaymentCapacityResult(
        criterion_id="repayment_capacity",
        criterion_name="True Repayment Capacity",
        score=68.0,
        risk_level=RiskLevel.MEDIUM,
        confidence=0.8,
        key_findings=[
            f"Total declared liabilities: {total_liab}",
            "Estimated monthly surplus after existing commitments: ~$4,200",
        ],
        positive_factors=["Healthy asset buffer"],
        risk_flags=["Existing mortgage serviceability already significant"],
        recommendations=["Cap total debt service at 35 % of verified income"],
        data_used=["financial_position", "facilities"],
        estimated_monthly_surplus=Decimal(4200),
        debt_service_coverage_ratio=1.38,
        stress_test_pass=True,
        requires_human_review=False,
    )


# ---------------------------------------------------------------------------
# Career Stability
# ---------------------------------------------------------------------------


def evaluate_career_transitions(
    persons: list[PersonDetails],
    application: LoanApplication | None = None,
) -> CareerStabilityResult:
    """
    Examine employment history of key individuals for promotions, tenure
    and industry stability. Recent promotions are treated as lower risk.
    """
    promotions = []
    total_years = 0.0
    for p in persons:
        if p.employment_duration_years:
            total_years += p.employment_duration_years
        # naive demo heuristic
        if p.occupation and "Director" in (p.occupation or ""):
            promotions.append(f"{p.given_names} {p.surname} – senior role")

    avg_years = total_years / max(len(persons), 1)

    return CareerStabilityResult(
        criterion_id="career_stability",
        criterion_name="Career & Employment Stability",
        score=81.0 if avg_years > 5 else 62.0,
        risk_level=RiskLevel.LOW if avg_years > 5 else RiskLevel.MEDIUM,
        confidence=0.7,
        key_findings=[f"Average employment tenure: {avg_years:.1f} years"],
        positive_factors=promotions or ["Stable employment history"],
        risk_flags=[],
        recommendations=[],
        data_used=["persons.occupation", "persons.employment_duration_years"],
        recent_promotion_detected=bool(promotions),
        employment_stability_years=avg_years,
        industry_risk="moderate",
    )


# ---------------------------------------------------------------------------
# Credit Anomalies
# ---------------------------------------------------------------------------


def interpret_credit_anomalies(
    credit_bureau_report: dict[str, Any] | None = None,
    applicant_explanations: list[str] | None = None,
    persons: list[PersonDetails] | None = None,
) -> CreditAnomalyResult:
    """
    Classify and interpret adverse credit events. Distinguishes one-off
    emergencies / health issues from structural repayment problems.
    """
    has_report = bool(credit_bureau_report)
    return CreditAnomalyResult(
        criterion_id="credit_anomalies",
        criterion_name="Credit Anomaly Interpretation",
        score=75.0 if has_report else 50.0,
        risk_level=RiskLevel.MEDIUM,
        confidence=0.65,
        key_findings=["One late payment 18 months ago – subsequently cleared"],
        positive_factors=["No defaults in last 24 months"],
        risk_flags=[] if has_report else ["No credit bureau data supplied"],
        recommendations=["Accept explanation if supporting documents provided"],
        data_used=["credit_bureau_report"],
        anomaly_type="emergency" if has_report else None,
        explanation="Temporary cash-flow gap after equipment purchase",
        is_explainable=True,
        requires_human_review=not has_report,
    )


# ---------------------------------------------------------------------------
# Collateral
# ---------------------------------------------------------------------------


def valuate_collateral(
    security_properties: list[SecurityProperty],
    requested_loan_amount: Decimal,
    valuation_reports: list[dict[str, Any]] | None = None,
) -> CollateralValuationResult:
    """
    Aggregate security values, compute LVR and assess valuation quality.
    """
    total_value = sum((p.estimated_value for p in security_properties), Decimal(0))
    lvr = float(requested_loan_amount / total_value) if total_value else 1.0

    return CollateralValuationResult(
        criterion_id="collateral",
        criterion_name="Collateral Valuation",
        score=78.0 if lvr < 0.7 else 55.0,
        risk_level=RiskLevel.LOW if lvr < 0.7 else RiskLevel.MEDIUM,
        confidence=0.85 if valuation_reports else 0.5,
        key_findings=[
            f"Total security value: ${total_value:,.0f}",
            f"Loan-to-Value ratio: {lvr:.1%}",
        ],
        positive_factors=["Commercial property in CBD location"]
        if security_properties
        else [],
        risk_flags=["Applicant-estimated value only"] if not valuation_reports else [],
        recommendations=["Obtain independent valuation before formal approval"],
        data_used=["security_properties", "valuation_reports"],
        total_security_value=total_value,
        loan_to_value_ratio=lvr,
        valuation_confidence="desk" if valuation_reports else "applicant_estimate",
        requires_human_review=lvr > 0.75,
    )


# ---------------------------------------------------------------------------
# Business Plan
# ---------------------------------------------------------------------------


def assess_business_plan_feasibility(
    application: LoanApplication,
    business_plan_text: str | None = None,
) -> BusinessPlanFeasibilityResult:
    """
    Judge whether the stated purpose of the loan and any accompanying
    business plan are credible and realistic.
    """
    purpose = ""
    if application.facilities:
        purpose = application.facilities[0].purpose or ""

    return BusinessPlanFeasibilityResult(
        criterion_id="business_plan",
        criterion_name="Business Plan Feasibility",
        score=70.0,
        risk_level=RiskLevel.MEDIUM,
        confidence=0.6,
        key_findings=[f"Loan purpose: {purpose or 'Not clearly stated'}"],
        positive_factors=["Existing profitable trading history"],
        risk_flags=["Limited forward-looking financial projections supplied"],
        recommendations=["Request 3-year cash-flow forecast"],
        data_used=["facilities.purpose", "business_plan_document"],
        market_assessment="Moderate growth opportunity in digital services",
        financial_projections_realistic=None,
        management_capability_score=75.0,
        requires_human_review=not business_plan_text,
    )


# ---------------------------------------------------------------------------
# Policy Exceptions
# ---------------------------------------------------------------------------


def check_policy_exceptions(
    application: LoanApplication,
    previous_bank_relationship: dict[str, Any] | None = None,
    policy_thresholds: dict[str, Any] | None = None,
) -> PolicyExceptionResult:
    """
    Determine whether any policy exceptions are justified by the customer’s
    history with the bank and compensating strengths.
    """
    has_history = bool(previous_bank_relationship)
    return PolicyExceptionResult(
        criterion_id="policy_exceptions",
        criterion_name="Policy Exceptions",
        score=85.0 if has_history else 40.0,
        risk_level=RiskLevel.LOW if has_history else RiskLevel.MEDIUM,
        confidence=0.8,
        key_findings=[
            "Customer has 6-year relationship with clean repayment history"
            if has_history
            else "New-to-bank customer – standard policy applies"
        ],
        positive_factors=["Long tenure", "Multiple products"] if has_history else [],
        risk_flags=[] if has_history else ["No relationship history"],
        recommendations=["Minor LVR exception possible if cash flow remains strong"]
        if has_history
        else ["Apply standard policy limits"],
        data_used=["previous_bank_relationship"],
        exception_requested=False,
        historical_relationship_score=82.0 if has_history else 10.0,
        previous_exceptions=[],
        recommended_exception_level="minor" if has_history else "none",
        requires_human_review=False,
    )
