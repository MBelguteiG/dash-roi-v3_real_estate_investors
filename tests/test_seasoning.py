"""Cash-out refinance waiting periods (Dec 9, 2026).
Fannie Mae Selling Guide B2-1.3-03 (12/10/2025); Freddie Mac Guide 4301.5."""
from engine.seasoning import cash_out_wait


def test_short_term_loan_needs_12_months():
    for m in range(1, 12):
        w = cash_out_wait("Cash-Out", m, 204000)
        assert w == {"rule": "lien12", "earliest": 12, "refi_month": m}
    assert cash_out_wait("Cash-Out", 12, 204000) is None
    assert cash_out_wait("Cash-Out", 18, 204000) is None


def test_bought_with_cash_needs_6_months():
    for m in range(1, 6):
        assert cash_out_wait("Cash-Out", m, 0)["rule"] == "cash6"
    assert cash_out_wait("Cash-Out", 6, 0) is None


def test_rate_term_has_no_wait():
    for m in (1, 3, 6, 11):
        assert cash_out_wait("Rate/Term", m, 204000) is None
