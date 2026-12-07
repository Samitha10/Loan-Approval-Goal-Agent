"""
Minimal demo showing how the agent would be invoked once structured data
has been extracted from the PDF (or any other source).
"""

import asyncio
from datetime import date
from decimal import Decimal

from models.loan_application import (
    ApplicantType,
    EmploymentStatus,
    FinancialAsset,
    FinancialLiability,
    LoanApplication,
    LoanFacility,
    PersonDetails,
    SecurityProperty,
    StatementOfFinancialPosition,
)
from src.loan_analysis_agent import analyse_loan_application


def build_sample_application() -> LoanApplication:
    """Re-create a realistic sample based on the filled ME Bank form."""
    return LoanApplication(
        applicant_type=ApplicantType.PROPRIETARY_COMPANY,
        full_legal_name="Apex Digital Solutions Pty Ltd",
        abn="12345678901",
        acn="123456789",
        registered_business_name="Apex Digital Solutions",
        registered_office_address="Level 5, 123 Collins Street, Melbourne VIC 3000",
        principal_place_of_business="Level 5, 123 Collins Street, Melbourne VIC 3000",
        business_phone="0391234567",
        persons=[
            PersonDetails(
                title="Mr",
                surname="Thompson",
                given_names="James Alexander",
                date_of_birth=date(1982, 3, 15),
                occupation="Managing Director",
                employer_name="Apex Digital Solutions Pty Ltd",
                employment_duration_years=8.0,
                employment_status=EmploymentStatus.FULL_TIME,
                is_permanent_resident=True,
                number_of_dependants=2,
                relationship_to_applicant="Director",
            ),
            PersonDetails(
                title="Ms",
                surname="Chen",
                given_names="Sarah Mei",
                date_of_birth=date(1985, 7, 22),
                occupation="Finance Director",
                employer_name="Apex Digital Solutions Pty Ltd",
                employment_duration_years=6.0,
                employment_status=EmploymentStatus.FULL_TIME,
                is_permanent_resident=True,
                number_of_dependants=1,
                relationship_to_applicant="Director",
            ),
        ],
        financial_position=StatementOfFinancialPosition(
            real_estate=[
                FinancialAsset(
                    description="123 Collins St, Melbourne", value=Decimal(2500000)
                ),
                FinancialAsset(
                    description="45 Harbour View Rd, South Yarra",
                    value=Decimal(1850000),
                ),
            ],
            bank_accounts=[
                FinancialAsset(description="ME Bank Business", value=Decimal(325000)),
                FinancialAsset(description="CBA Savings", value=Decimal(87500)),
            ],
            investment_accounts=[
                FinancialAsset(
                    description="Vanguard Diversified", value=Decimal(210000)
                ),
            ],
            superannuation=[
                FinancialAsset(description="Australian Super", value=Decimal(450000)),
                FinancialAsset(description="Hostplus", value=Decimal(185000)),
            ],
            other_assets=[
                FinancialAsset(description="Company vehicles", value=Decimal(95000)),
                FinancialAsset(
                    description="Office equipment & IT", value=Decimal(65000)
                ),
            ],
            total_assets=Decimal(5767500),
            existing_mortgages=[
                FinancialLiability(
                    description="ME Bank",
                    amount_owing=Decimal(1200000),
                    monthly_payment=Decimal(8500),
                    lender="ME Bank",
                ),
                FinancialLiability(
                    description="NAB",
                    amount_owing=Decimal(680000),
                    monthly_payment=Decimal(4200),
                    lender="NAB",
                ),
            ],
            personal_loans=[
                FinancialLiability(
                    description="ANZ Personal Loan",
                    amount_owing=Decimal(18500),
                    monthly_payment=Decimal(650),
                ),
            ],
            credit_cards=[
                FinancialLiability(
                    description="AMEX Business",
                    amount_owing=Decimal(12500),
                    limit=Decimal(50000),
                ),
                FinancialLiability(
                    description="Visa Platinum",
                    amount_owing=Decimal(3200),
                    limit=Decimal(25000),
                ),
            ],
            other_liabilities=[
                FinancialLiability(
                    description="Equipment finance",
                    amount_owing=Decimal(42000),
                    monthly_payment=Decimal(1800),
                ),
            ],
            total_liabilities=Decimal(1956200),
        ),
        facilities=[
            LoanFacility(
                facility_number=1,
                loan_type="Business Term Loan",
                purpose="Expansion of operations & equipment",
                amount=Decimal(500000),
                repayment_type="Principal & Interest",
                total_term_years=5.0,
                rate_type="Variable",
            )
        ],
        total_loan_amount=Decimal(500000),
        security_properties=[
            SecurityProperty(
                address="Level 5, 123 Collins Street, Melbourne",
                state="VIC",
                postcode="3000",
                legal_owners=["Apex Digital Solutions Pty Ltd"],
                estimated_value=Decimal(2500000),
                property_type="Commercial",
            )
        ],
        # Optional enrichments that would come from other systems
        bank_transaction_history={"months": 24, "has_data": True},
        previous_bank_relationship={
            "tenure_years": 6,
            "products": ["transaction", "term_deposit"],
            "arrears": False,
        },
        application_id="APP-2026-1125-001",
    )


async def main():
    app = build_sample_application()
    print("Running Loan Analysis Agent on sample application...\n")
    assessment = await analyse_loan_application(app)

    print("=" * 60)
    print(f"Applicant: {assessment.applicant_name}")
    print(f"Requested: ${assessment.requested_amount:,.0f}")
    print(
        f"Overall Score: {assessment.overall_score:.1f}/100  →  {assessment.overall_risk_level.value.upper()}"
    )
    print(f"Recommendation: {assessment.recommendation}")
    print("=" * 60)

    if assessment.key_risks_for_banker:
        print("\nKey risks for banker:")
        for r in assessment.key_risks_for_banker:
            print(f"  • {r}")

    if assessment.strengths:
        print("\nStrengths:")
        for s in assessment.strengths:
            print(f"  • {s}")

    if assessment.conditions:
        print("\nSuggested conditions:")
        for c in assessment.conditions:
            print(f"  • {c}")

    print("\n(Full structured assessment is available as assessment.model_dump())")


if __name__ == "__main__":
    asyncio.run(main())
