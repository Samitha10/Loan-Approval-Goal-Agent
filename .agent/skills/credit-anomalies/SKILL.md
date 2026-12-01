---
name: credit-anomalies
description: >
  Detect and interpret anomalies in credit bureau data or repayment history.
  Distinguishes between one-off emergency/health events and patterns that
  indicate higher structural risk. Returns CreditAnomalyResult.
---

# Credit Anomaly Interpretation Skill

## Purpose
Raw credit scores and defaults are not enough. A medical emergency, short
period of unemployment, or a one-time large expense that has since been
cleared should be treated differently from chronic late payments or recent
judgements.

## Tools provided

### `interpret_credit_anomalies`
**Description**  
Takes credit bureau summary / raw adverse events and attempts to classify
each anomaly (medical, emergency, lifestyle, fraud-suspected, structural).
Uses any free-text explanations supplied by the applicant plus historical
patterns.

**Inputs**
- `credit_bureau_report: dict`
- `applicant_explanations: list[str] | None`
- `persons: list[PersonDetails]`

**Returns**  
`CreditAnomalyResult` with:
- anomaly_type
- is_explainable
- explanation
- score adjustment recommendation
- whether human review is required

### `classify_adverse_event`
**Description**  
Helper that maps a single adverse event record into a risk category.

## Guidance
- Explainable one-off events that are now resolved → limited negative impact.
- Multiple recent defaults with no explanation → high risk.
- Always surface the original bureau data so the banker can verify.
