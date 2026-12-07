"""
Structured output models used by the Loan Analysis Agent.
Every criterion produces an intermediate CriterionResult.
The final answer is a LoanRiskAssessment that a human banker can review.
"""

from __future__ import annotations

import datetime
from decimal import Decimal
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"
    UNKNOWN = "unknown"


class CriterionResult(BaseModel):
    """
    Standard result returned by every analysis skill / tool.
    Designed so a human banker can quickly understand the finding.
    """

    criterion_id: str
    criterion_name: str
    score: float = Field(
        ..., ge=0, le=100, description="0 = highest risk, 100 = lowest risk / strongest"
    )
    risk_level: RiskLevel
    confidence: float = Field(
        ..., ge=0, le=1, description="Model / tool confidence in this assessment"
    )
    key_findings: list[str] = Field(default_factory=list)
    positive_factors: list[str] = Field(default_factory=list)
    risk_flags: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    data_used: list[str] = Field(
        default_factory=list, description="Which fields / sources were used"
    )
    raw_details: dict[str, Any] | None = None  # optional deeper diagnostics
    requires_human_review: bool = False
    human_review_reason: str | None = None


class CashFlowAnalysisResult(CriterionResult):
    seasonality_detected: bool = False
    peak_months: list[str] = Field(default_factory=list)
    trough_months: list[str] = Field(default_factory=list)
    volatility_score: float | None = None
    projected_dscr: float | None = None  # Debt Service Coverage Ratio


class RepaymentCapacityResult(CriterionResult):
    estimated_monthly_surplus: Decimal | None = None
    debt_service_coverage_ratio: float | None = None
    stress_test_pass: bool | None = None  # e.g. +2% rate / -20% income


class CareerStabilityResult(CriterionResult):
    recent_promotion_detected: bool = False
    employment_stability_years: float | None = None
    industry_risk: str | None = None


class CreditAnomalyResult(CriterionResult):
    anomaly_type: str | None = (
        None  # "medical", "emergency", "lifestyle", "fraud_suspected"
    )
    explanation: str | None = None
    is_explainable: bool | None = None


class CollateralValuationResult(CriterionResult):
    total_security_value: Decimal | None = None
    loan_to_value_ratio: float | None = None
    valuation_confidence: str | None = None  # "desk", "full", "outdated"


class BusinessPlanFeasibilityResult(CriterionResult):
    market_assessment: str | None = None
    financial_projections_realistic: bool | None = None
    management_capability_score: float | None = None


class PolicyExceptionResult(CriterionResult):
    exception_requested: bool = False
    historical_relationship_score: float | None = None
    previous_exceptions: list[str] = Field(default_factory=list)
    recommended_exception_level: str | None = None


class LoanRiskAssessment(BaseModel):
    """
    Final structured output of the agent.
    This is what is shown to (or stored for) the human banker.
    """

    application_id: str | None = None
    applicant_name: str
    requested_amount: Decimal
    analysis_timestamp: datetime.datetime = Field(
        default_factory=datetime.datetime.now()
    )

    # Individual criterion results
    cash_flow: CashFlowAnalysisResult | None = None
    repayment_capacity: RepaymentCapacityResult | None = None
    career_stability: CareerStabilityResult | None = None
    credit_anomalies: CreditAnomalyResult | None = None
    collateral: CollateralValuationResult | None = None
    business_plan: BusinessPlanFeasibilityResult | None = None
    policy_exceptions: PolicyExceptionResult | None = None

    # Aggregated view
    overall_score: float = Field(..., ge=0, le=100)
    overall_risk_level: RiskLevel
    recommendation: str  # "Approve", "Approve with conditions", "Refer", "Decline"
    conditions: list[str] = Field(default_factory=list)
    key_risks_for_banker: list[str] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)

    # Human review flags
    requires_senior_review: bool = False
    review_reasons: list[str] = Field(default_factory=list)

    # Full audit trail of tool calls / reasoning steps (optional but recommended)
    analysis_steps: list[str] = Field(default_factory=list)
