"""
Cash-out refinance waiting periods for BRRR (Dec 9, 2026).

Standard (Fannie Mae / Freddie Mac) rules for a cash-out refinance:
- At least one borrower on title for 6 months before the new loan
  (Fannie Mae Selling Guide B2-1.3-03, 12/10/2025; Freddie Mac Guide 4301.5).
- If an existing first mortgage is paid off, it must be at least 12 months old,
  note date of the old loan to note date of the new loan (same sections).
- Delayed financing exception (B2-1.3-03): a property bought with no mortgage
  financing can be cash-out refinanced within 6 months; the new loan is capped
  at the documented initial investment plus financed closing costs, prepaids
  and points.
A Rate/Term (limited cash-out) refinance has no waiting period in B2-1.3-02
(10/08/2025); cash back is capped at the greater of 1% of the new loan or $2,000.

The app counts the refinance month from the purchase, and the short-term loan
closes with the purchase, so both clocks start at month 0.
"""

TITLE_MONTHS = 6       # on title before a cash-out refinance
LIEN_MONTHS = 12       # age of the first mortgage paid off by a cash-out refinance


def cash_out_wait(refi_type, refi_month, short_term_loan):
    """Return None when the standard rules allow the refinance at refi_month,
    otherwise a dict with the rule that applies and the earliest month.

    rule "lien12": a short-term loan is paid off -> wait 12 months.
    rule "cash6":  bought with no loan -> 6 months, unless delayed financing.
    """
    if refi_type != "Cash-Out":
        return None
    if short_term_loan > 0:
        earliest = max(TITLE_MONTHS, LIEN_MONTHS)
        rule = "lien12"
    else:
        earliest = TITLE_MONTHS
        rule = "cash6"
    if refi_month >= earliest:
        return None
    return {"rule": rule, "earliest": earliest, "refi_month": refi_month}
