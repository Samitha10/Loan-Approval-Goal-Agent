"""
Loan Analysis Agent – Pydantic AI style.

This is the orchestrator. It receives a fully structured LoanApplication
and systematically evaluates the seven key criteria by calling the plain
tools defined in tools.py. It then aggregates the results into a single
LoanRiskAssessment that a human banker can review.
"""

from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel
from pydantic_ai import Agent, RunContext
from pydantic_ai_harness import Skills

# In a real project these would be proper imports
from models.assessment import (
    LoanRiskAssessment,
)
from models.loan_application import LoanApplication
from src.tools import (
    analyze_cash_flow_seasonality,
    assess_business_plan_feasibility,
    assess_repayment_capacity,
    check_policy_exceptions,
    evaluate_career_transitions,
    interpret_credit_anomalies,
    valuate_collateral,
)

# ---------------------------------------------------------------------------
# Dependencies that the agent can access
# ---------------------------------------------------------------------------


class AnalysisDeps(BaseModel):
    """Injected dependencies / context for the agent run."""

    application: LoanApplication
    # Future: credit_bureau_client, valuation_service, etc.


# ---------------------------------------------------------------------------
# The Agent
# ---------------------------------------------------------------------------

loan_agent = Agent(
    model="openai:gpt-4o",
    deps_type=AnalysisDeps,
    output_type=LoanRiskAssessment,
    capabilities=[Skills(".agent/skills")],
    system_prompt="""You are a senior credit analyst AI working for a retail/business bank.Your job is to evaluate a structured business loan application against
the bank’s key risk criteria and produce a clear, auditable recommendation for a human banker.

You have access to specialized tools for:
1. Cash-flow & seasonality analysis
2. True repayment capacity
3. Career / employment stability
4. Credit anomaly interpretation
5. Collateral valuation
6. Business plan feasibility
7. Policy exception assessment

Process:
- Call the relevant tools (you may call several in parallel).
- Weigh the results. Cash flow, repayment capacity and collateral usually
  carry the highest weight.
- Produce an overall score (0–100) and a clear recommendation:
  “Approve”, “Approve with conditions”, “Refer to senior credit”, or “Decline”.
- Always list the key risks and strengths that a human banker should focus on.
- Flag any criterion that requires human review.
- Be conservative: when data is missing or confidence is low, prefer referral
  over automatic approval.""",
)


# Register the plain tools so the agent can call them
@loan_agent.tool
async def tool_analyze_cash_flow(ctx: RunContext[AnalysisDeps]) -> dict:
    """Analyse cash flow seasonality and stress-test debt service coverage."""
    result = analyze_cash_flow_seasonality(ctx.deps.application)
    return result.model_dump()


@loan_agent.tool
async def tool_assess_repayment_capacity(ctx: RunContext[AnalysisDeps]) -> dict:
    """Calculate true repayment capacity and run stress tests."""
    result = assess_repayment_capacity(ctx.deps.application)
    return result.model_dump()


@loan_agent.tool
async def tool_evaluate_career_stability(ctx: RunContext[AnalysisDeps]) -> dict:
    """Evaluate employment tenure, promotions and career risk of key people."""
    result = evaluate_career_transitions(
        ctx.deps.application.persons, ctx.deps.application
    )
    return result.model_dump()


@loan_agent.tool
async def tool_interpret_credit_anomalies(ctx: RunContext[AnalysisDeps]) -> dict:
    """Interpret credit bureau anomalies and classify their severity."""
    result = interpret_credit_anomalies(
        credit_bureau_report=ctx.deps.application.credit_bureau_report,
        persons=ctx.deps.application.persons,
    )
    return result.model_dump()


@loan_agent.tool
async def tool_valuate_collateral(ctx: RunContext[AnalysisDeps]) -> dict:
    """Value the offered security and compute Loan-to-Value ratio."""
    amount = ctx.deps.application.total_loan_amount or Decimal(0)
    result = valuate_collateral(
        security_properties=ctx.deps.application.security_properties,
        requested_loan_amount=amount,
        valuation_reports=ctx.deps.application.valuation_reports,
    )
    return result.model_dump()


@loan_agent.tool
async def tool_assess_business_plan(ctx: RunContext[AnalysisDeps]) -> dict:
    """Assess feasibility of the loan purpose and any business plan."""
    result = assess_business_plan_feasibility(
        application=ctx.deps.application,
        business_plan_text=ctx.deps.application.business_plan_document,
    )
    return result.model_dump()


@loan_agent.tool
async def tool_check_policy_exceptions(ctx: RunContext[AnalysisDeps]) -> dict:
    """Check whether policy exceptions are justified by customer history."""
    result = check_policy_exceptions(
        application=ctx.deps.application,
        previous_bank_relationship=ctx.deps.application.previous_bank_relationship,
    )
    return result.model_dump()


# ---------------------------------------------------------------------------
# Convenience runner (for demo / tests)
# ---------------------------------------------------------------------------


async def analyse_loan_application(application: LoanApplication) -> LoanRiskAssessment:
    """
    Entry point used by the demo or by an API layer.
    """
    deps = AnalysisDeps(application=application)
    result = await loan_agent.run(
        "Please perform a full credit analysis of this business loan application "
        "and return a structured LoanRiskAssessment.",
        deps=deps,
    )
    return result.output
