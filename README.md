# Loan Analysis Agent – Demo Architecture (Pydantic AI)

This is a complete, ready-to-extend skeleton for a **banking loan application analysis agent** built with the **Pydantic AI** framework.

It assumes the PDF (or any other document) has already been turned into a structured `LoanApplication` Pydantic model. The agent’s job is to apply credit judgement across seven key dimensions and produce an auditable `LoanRiskAssessment` for a human banker.

---

## Architecture at a glance

```mermaid
flowchart TD
    Agent["<b>Loan Analysis Agent</b><br/><i>Pydantic AI Orchestrator</i>"]

    subgraph Skills ["Skills (Modular Capabilities)"]
        direction LR
        S1[cash_flow]
        S2[repayment_capacity]
        S3[career_stability]
        S4[credit_anomalies]
        S5[collateral_valuation]
        S6[business_plan]
        S7[policy_exceptions]
    end

    subgraph Tools ["Plain Tools (Stubs today, real models tomorrow)"]
        direction LR
        T1[analyze_cash_flow_seasonality]
        T2[assess_repayment_capacity]
        T3[evaluate_career_transitions]
        T4[interpret_credit_anomalies]
        T5[valuate_collateral]
        T6[assess_business_plan_feasibility]
        T7[check_policy_exceptions]
    end

    Output(["<b>Structured Output: LoanRiskAssessment</b><br/>Scores + Findings + Flags for Human Review"])

    Agent -->|calls specialised tools| Skills
    Skills -->|each skill exposes plain tools| Tools
    Tools --> Output
```

### Why this design?

| Approach | Verdict for this use-case |
|----------|---------------------------|
| One giant agent with everything in the prompt | Hard to maintain, weak audit trail |
| Fully independent agents per criterion | Overkill, loses shared context |
| **Orchestrator + specialized skills/tools** | Best balance of modularity, context sharing and human reviewability |

### Plain Tools Defined

| Tool | Purpose |
| --- | --- |
| analyze_cash_flow_seasonality | Time-series / seasonality detection + stress DSCR |
| stress_test_cash_flow | Supporting stress scenarios |
| assess_repayment_capacity | True surplus + DSCR + stress tests |
| evaluate_career_transitions | Promotions, tenure, industry risk |
| interpret_credit_anomalies | Classify medical / emergency vs structural risk |
| valuate_collateral | LVR, valuation quality, enforceability |
| assess_business_plan_feasibility | Purpose + projections realism |
| check_policy_exceptions | Relationship history → exception justification |
---

## Project layout

```
├── .agent/skills/                   # One folder per capability
│   ├── cash_flow/SKILL.md
│   ├── repayment_capacity/SKILL.md
│   ├── career_stability/SKILL.md
│   ├── credit_anomalies/SKILL.md
│   ├── collateral_valuation/SKILL.md
│   ├── business_plan/SKILL.md
│   └── policy_exceptions/SKILL.md
src/
├── models/
│   ├── loan_application.py   # Input domain model (from PDF extraction)
│   └── assessment.py         # Output & intermediate result models
├── 
│── tools.py              # Plain tool implementations (stubs)
│── loan_analysis_agent.py # Pydantic AI agent definition
├── demo_run.py          # How to invoke the agent
└── README.md
```

---

## Key design decisions

1. **Skills as documentation + capability boundaries**  
   Each `SKILL.md` describes *when* to use the skill, *what tools* it provides, and *how* the output should be interpreted. This mirrors the skill pattern used by advanced agent platforms and makes onboarding new analysts easy.

2. **Plain tools only**  
   No real ML or external API calls are implemented. Every tool has a clear signature and returns a strongly-typed `CriterionResult` subclass. You can later replace the body with real models without changing the agent or the output schema.

3. **Structured intermediate + final results**  
   Every tool returns a `CriterionResult` (score, risk_level, findings, flags, confidence, requires_human_review). The orchestrator aggregates them into a single `LoanRiskAssessment`. This gives the banker both the detailed reasoning and a one-page summary.

4. **Human-in-the-loop first**  
   The models deliberately surface `requires_human_review` and `review_reasons`. The agent is instructed to be conservative when data is missing.

5. **Easy extension**  
   Want to add “ESG risk” or “Industry concentration”?  
   - Create a new skill folder + SKILL.md  
   - Add a plain tool  
   - Register it on the agent  
   - Extend `LoanRiskAssessment` if needed

---

## How a typical run works

1. PDF → structured `LoanApplication` (already done in your pipeline).
2. `analyse_loan_application(application)` is called.
3. The agent decides which tools to invoke (usually all of them).
4. Tools return typed results.
5. Agent synthesises an overall score, recommendation and the list of items the banker should focus on.
6. The full `LoanRiskAssessment` is returned (and can be stored, shown in a UI, or sent to a workflow engine).

---

## Next steps you can take

- Replace any tool body with a real model (Prophet / custom time-series for cash flow, internal credit-score service, valuation API, etc.).
- Add a lightweight ranking / weighting step so overall_score is a transparent weighted average.
- Persist every `CriterionResult` + the final assessment into an audit table.
- Expose the agent behind a FastAPI endpoint that accepts the structured JSON.
- Add a simple UI that shows the seven scores as a radar chart + the free-text findings for the banker.

---

## Running the demo

```bash
cd loan_agent
# (install pydantic-ai and your preferred model provider)
python demo_run.py
```

The demo constructs a realistic sample from the ME Bank form you filled earlier and prints a summary of the assessment.
