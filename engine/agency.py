"""
Fannie Mae / Freddie Mac (agency) view of a 1-4 unit investment property
(Nov 29, 2026). Agency lenders qualify the BORROWER, not just the property:

Rental income (Fannie Selling Guide B3-3.1-08 / B3-3.8-02; Freddie Guide 5306.1):
    net rental income = 75% x gross monthly rent - PITIA
    positive -> added to the borrower's monthly income
    negative -> added to the borrower's monthly obligations
    (the property's own PITIA is not counted again as a debt)

Maximum LTV for investment properties (Fannie Eligibility Matrix; Freddie
Guide Chapter 4203):
    purchase / limited cash-out (rate-term):  1 unit 85% (rate-term 75%),
                                               2-4 units 75%
    cash-out refinance:                        1 unit 75%, 2-4 units 70%

DTI (Fannie Selling Guide B3-6-02): 36% manual; up to 45% manual with the
credit score and reserves in the Eligibility Matrix; 50% for DU loan casefiles.
"""

QUALIFYING_SHARE = 0.75
DTI_MANUAL, DTI_MANUAL_MAX, DTI_DU = 0.36, 0.45, 0.50


def net_rental_income(monthly_rent, monthly_pitia):
    """75% of gross rent minus the property's full PITIA (monthly)."""
    return QUALIFYING_SHARE * monthly_rent - monthly_pitia


def max_ltv(units, purpose):
    """purpose: 'purchase', 'rate_term' or 'cash_out'."""
    one = units == 1
    if purpose == "purchase":
        return 0.85 if one else 0.75
    if purpose == "rate_term":
        return 0.75
    if purpose == "cash_out":
        return 0.75 if one else 0.70
    raise ValueError(f"Unknown purpose: {purpose}")


def dti(monthly_income, other_monthly_debts, net_rental):
    """
    Back-end DTI. other_monthly_debts must include the borrower's own housing
    payment (Fannie: the full PITIA or rent of the principal residence).
    """
    if monthly_income is None or monthly_income + max(net_rental, 0) <= 0:
        raise ValueError("Monthly income must be more than 0.")
    income = monthly_income + max(net_rental, 0)
    debts = other_monthly_debts + max(-net_rental, 0)
    return debts / income


def dti_band(ratio):
    """Which Fannie limit the DTI fits under."""
    if ratio <= DTI_MANUAL:
        return "OK36"
    if ratio <= DTI_MANUAL_MAX:
        return "OK45"
    if ratio <= DTI_DU:
        return "OK50"
    return "OVER"
