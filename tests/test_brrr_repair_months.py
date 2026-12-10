"""
BRRR repair months (Dec 10, 2026): the repairs can finish before the
refinance. Months 1..repair_months are empty (costs, no rent); from the next
month the property is rented while you still pay the short-term loan
interest. Leaving it out keeps the Nov 2026 method (empty until the refi).
"""
import pytest
from engine.analyze import analyze_deal
from engine.brrr import build_brrr_monthly_stream
from tests.test_brrr_empty_until_refi import CONDO

STREAM = dict(purchase_price=200000, rehab=25000, hm_ltv=0.80, hm_rate=0.12,
              refi_ltv=0.75, refi_month=12, post_refi_rate=0.0655, arv=300000,
              appreciation_rate=0.03, exit_year=4, selling_pct=0.08,
              cash_invested_amt=72500, base_rent=2100, vacancy_rate=0.05,
              tax_rate=0.02, annual_insurance=1000, hoa=250, base_maint=2100 * 0.08,
              mgmt_rate=0.08, capex_rate=0.05, rent_growth=0.025, tax_growth=0.03,
              inflation=0.027, return_rows=True)


def test_rent_starts_after_repairs_not_the_refi():
    stream, rows = build_brrr_monthly_stream(**STREAM, repair_months=4)
    carry = 200000 * 0.02 / 12 + 1000 / 12 + 250
    for m in range(1, 5):                      # months 1-4: empty
        assert stream[m] == pytest.approx(-carry - 1600, abs=1e-9)
    for m in range(5, 13):                     # months 5-12: rented, still on the short-term loan
        r = rows[m - 1]
        assert r["noi"] > 0 and r["capex_reserve"] == pytest.approx(2100 * 0.05)
        assert r["debt_service"] == pytest.approx(1600)
    assert stream[5] == pytest.approx(rows[4]["noi"] - 2100 * 0.05 - 1600, abs=1e-9)


def test_rented_month_matches_the_v2_rented_month():
    # a rented month before the refi earns the same NOI as the v2 method,
    # which has rent from month 1 (checked to the penny against v2)
    _, rows = build_brrr_monthly_stream(**STREAM, repair_months=4)
    _, v2 = build_brrr_monthly_stream(**STREAM, rent_during_rehab=True)
    for m in range(5, 13):
        assert rows[m - 1]["noi"] == pytest.approx(v2[m - 1]["noi"], abs=1e-9)
        assert rows[m - 1]["cash_flow"] == pytest.approx(v2[m - 1]["cash_flow"], abs=1e-9)


def test_none_and_equal_to_refi_match_the_old_method():
    old = analyze_deal(**CONDO)
    assert analyze_deal(**CONDO, repair_months=6)["irr"] == pytest.approx(old["irr"], abs=1e-12)
    assert old["repair_months"] == 6 and old["wait_interest"] == 0 and old["wait_rent"] == 0


def test_earlier_rent_lifts_the_return():
    deal = {**CONDO, "refi_month": 12}
    irrs = [analyze_deal(**deal, repair_months=k)["irr"] for k in (12, 8, 4, 0)]
    assert irrs == sorted(irrs)
    assert irrs[0] < irrs[-1]


def test_breakdown_pieces_add_up():
    r = analyze_deal(**{**CONDO, "refi_month": 12}, repair_months=4)
    # months 5-12 interest: 160,000 x 12% / 12 x 8
    assert r["wait_interest"] == pytest.approx(1600 * 8)
    assert r["rehab_interest"] == pytest.approx(1600 * 4)
    assert r["wait_rent"] > 0


def test_cash_back_and_lender_view_do_not_change():
    a = analyze_deal(**{**CONDO, "refi_month": 12})
    b = analyze_deal(**{**CONDO, "refi_month": 12}, repair_months=4)
    for k in ("cash_pulled_out", "cash_left", "dscr", "refi_loan", "post_refi_cash_flow"):
        assert a[k] == pytest.approx(b[k])


@pytest.mark.parametrize("bad", [7, -1, 2.5])
def test_guard(bad):
    with pytest.raises(ValueError):
        analyze_deal(**CONDO, repair_months=bad)
