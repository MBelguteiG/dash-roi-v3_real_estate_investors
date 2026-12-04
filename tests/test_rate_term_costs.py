"""
Rate/term refinance pays the refinance closing costs and points from the new
loan (Dec 1, 2026; Fannie Mae Selling Guide B2-1.3-02, limited cash-out
refinance). Costs are a % of the new loan, so loan = payoff / (1 - share).
Hand-checked separately.
"""
import pytest
from functools import partial
from engine.analyze import analyze_deal as _analyze_deal
# flat % closing costs: results checked before the Dec 4, 2026 line-item change
analyze_deal = partial(_analyze_deal, cd_costs=False)

D = dict(model="BRRR", state="Illinois", property_type="Townhouse", scenario="Base",
         price=250000, rehab=50000, arv=390000, base_rent=2500, exit_year=9,
         target_irr=.10, hm_ltv=.75, hm_rate=.14, refi_month=6, refi_ltv=.80,
         post_refi_rate=.079, refi_type="Rate/Term")


def test_loan_pays_off_and_covers_costs():
    r = analyze_deal(**D)
    loan = 187500 / (1 - .045)                       # 196,335.08
    assert r["refi_loan"] == pytest.approx(loan)
    assert r["refi_cost"] == pytest.approx(loan * .045)          # 8,835.08
    assert r["cash_pulled_out"] == 0                 # nothing back, nothing paid
    assert r["cash_left"] == pytest.approx(r["cash_invested"])   # 121,875
    m = .079 / 12
    pi = loan * m / (1 - (1 + m) ** -360)
    assert r["pitia"] == pytest.approx(pi + 390000 * .021 / 12 + 1700 / 12 + 200)
    assert r["dscr"] == pytest.approx(2500 / r["pitia"])


def test_points_are_financed_too():
    r = analyze_deal(**D, points=1)
    assert r["refi_loan"] == pytest.approx(187500 / (1 - .055))
    assert r["cash_pulled_out"] == 0
    assert str(r["cash_pulled_out"]) == "0.0"          # never shows as "-0"


def test_lender_cap_you_pay_the_rest():
    r = analyze_deal(**{**D, "refi_ltv": .49})       # max loan 191,100
    assert r["refi_loan"] == pytest.approx(191100)
    assert r["cash_pulled_out"] == pytest.approx(191100 - 187500 - 191100 * .045)


def test_old_way_still_available():
    r = analyze_deal(**D, rt_finance_costs=False)
    assert r["refi_loan"] == pytest.approx(187500)
    assert r["cash_pulled_out"] == pytest.approx(-8437.5)
