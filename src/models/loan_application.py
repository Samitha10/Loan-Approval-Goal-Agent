"""
Core domain models representing the structured data extracted from the
ME Bank Business Loan Application PDF (or any equivalent form).

In a real system these would be populated by:
- PDF form field extraction, or
- Vision / OCR + LLM structured extraction, or
- Document AI pipeline
"""

from __future__ import annotations

import datetime
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, Field


class ApplicantType(str, Enum):
    PROPRIETARY_COMPANY = "proprietary_company"
    PUBLIC_COMPANY = "public_company"
    SOLE_TRADER = "sole_trader"
    TRUST = "trust"
    PARTNERSHIP = "partnership"
    INDIVIDUAL = "individual"
    INCORPORATED_ASSOCIATION = "incorporated_association"
    UNION = "union"


class EmploymentStatus(str, Enum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"
    CONTRACT = "contract"
    SELF_EMPLOYED = "self_employed"
    UNEMPLOYED = "unemployed"


class PersonDetails(BaseModel):
    """Section 2 – Individual / Director / Partner / Trustee details."""

    title: str | None = None
    surname: str
    given_names: str
    date_of_birth: datetime.date | None = None
    gender: str | None = None
    residential_address: str | None = None
    postal_address: str | None = None
    home_phone: str | None = None
    work_phone: str | None = None
    mobile: str | None = None
    email: str | None = None
    driver_licence: str | None = None
    occupation: str | None = None
    employer_name: str | None = None
    employment_duration_years: float | None = None
    employment_status: EmploymentStatus | None = None
    is_permanent_resident: bool | None = None
    number_of_dependants: int | None = None
    relationship_to_applicant: str | None = None  # Director, Partner, etc.
    mother_maiden_name: str | None = None  # for verification only


class FinancialAsset(BaseModel):
    description: str
    value: Decimal
    institution: str | None = None


class FinancialLiability(BaseModel):
    description: str
    amount_owing: Decimal
    monthly_payment: Decimal | None = None
    lender: str | None = None
    limit: Decimal | None = None  # for credit cards


class StatementOfFinancialPosition(BaseModel):
    """Section 6 / Page 4 & 10."""

    real_estate: list[FinancialAsset] = Field(default_factory=list)
    bank_accounts: list[FinancialAsset] = Field(default_factory=list)
    investment_accounts: list[FinancialAsset] = Field(default_factory=list)
    superannuation: list[FinancialAsset] = Field(default_factory=list)
    other_assets: list[FinancialAsset] = Field(default_factory=list)
    total_assets: Decimal | None = None

    existing_mortgages: list[FinancialLiability] = Field(default_factory=list)
    personal_loans: list[FinancialLiability] = Field(default_factory=list)
    credit_cards: list[FinancialLiability] = Field(default_factory=list)
    other_liabilities: list[FinancialLiability] = Field(default_factory=list)
    contingent_liabilities: Decimal | None = None
    total_liabilities: Decimal | None = None


class LoanFacility(BaseModel):
    """One of the up-to-4 facilities in Section 7."""

    facility_number: int
    loan_type: str | None = None
    purpose: str | None = None
    amount: Decimal
    repayment_type: str | None = None  # Interest only / P&I / etc.
    interest_only_period_years: float | None = None
    pi_period_years: float | None = None
    total_term_years: float | None = None
    rate_type: str | None = None  # Variable / Fixed
    fixed_rate_period_years: float | None = None


class SecurityProperty(BaseModel):
    address: str
    state: str | None = None
    postcode: str | None = None
    legal_owners: list[str] = Field(default_factory=list)
    estimated_value: Decimal
    property_type: str | None = None  # Residential / Commercial


class LoanApplication(BaseModel):
    """
    Top-level structured representation of a complete business loan application.
    This is the primary input the agent receives.
    """

    # Section 1
    applicant_type: ApplicantType
    full_legal_name: str
    abn: str | None = None
    acn: str | None = None
    registered_business_name: str | None = None
    registered_office_address: str | None = None
    principal_place_of_business: str | None = None
    postal_address: str | None = None
    country_of_incorporation: str | None = None
    business_phone: str | None = None
    business_super_fund: str | None = None

    # Section 2 – people
    persons: list[PersonDetails] = Field(default_factory=list)

    # Section 6
    financial_position: StatementOfFinancialPosition = Field(
        default_factory=StatementOfFinancialPosition
    )

    # Section 7
    facilities: list[LoanFacility] = Field(default_factory=list)
    total_loan_amount: Decimal | None = None
    security_properties: list[SecurityProperty] = Field(default_factory=list)

    # Supporting / external data that would be enriched later
    bank_transaction_history: dict | None = None  # placeholder for cash-flow data
    credit_bureau_report: dict | None = None
    previous_bank_relationship: dict | None = None  # for policy exceptions
    business_plan_document: str | None = None  # text or summary
    valuation_reports: list[dict] | None = None

    application_received_at: datetime.datetime = Field(
        default_factory=datetime.datetime.now()
    )
    application_id: str | None = None
