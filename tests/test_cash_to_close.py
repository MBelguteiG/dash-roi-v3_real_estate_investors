"""Cash at each closing (Dec 14, 2026): hand-checked against the CD lines."""
from datetime import date

import pytest

from engine.closing import cash_to_close, purchase_cd, refinance_cd, sale_cd
from i18n import TEXT, tr


def test_purchase_il_schaumburg():
    # $296k, $222k loan, 7%, Nov 15 2026 close, $1,200 insurance, $6,000 tax
    cd = purchase_cd("Illinois", "Schaumburg", 296000, 222000, 0.07, 0, None, 1200, 6000,
                     escrow=True, close=date(2026, 11, 15))
    rows, total = cash_to_close("buy", cd, 296000, 222000)
    assert dict(rows) == {"ctc_down": 74000, "ctc_costs": 7496.56,
                          "ctc_prepaids": 4881.28, "ctc_prorate_credit": -5227.40}
    # 74,000 + 7,496.56 + 4,881.28 - 5,227.40 (seller credits Jan 1 - Nov 15)
    assert total == pytest.approx(81150.44)


def test_purchase_ca_proration_is_paid_by_buyer():
    # CA close in May: the first half is paid, so the buyer repays the seller to Jul 1
    cd = purchase_cd("California", "Folsom", 694358, 484163, 0.065, 0, None, 1500, 7000,
                     escrow=True, close=date(2026, 5, 15))
    rows, total = cash_to_close("buy", cd, 694358, 484163)
    d = dict(rows)
    assert d["ctc_prorate_pay"] == cd["proration"] > 0
    assert total == pytest.approx(694358 - 484163 + cd["closing_costs"]
                                  + cd["cash_items"] + cd["proration"])


def test_refinance_cash_back():
    cd = refinance_cd("Illinois", "Buffalo Grove", 330000, 247500, 0.075, 0, None,
                      tax_yr=7000, ins_yr=1500, close=date(2027, 6, 15), ins_renewal_month=12)
    rows, total = cash_to_close("refi", cd, 0, 247500, 204000)
    assert dict(rows) == {"ctc_new_loan": 247500, "ctc_payoff": -204000,
                          "ctc_costs": -7006.56, "ctc_prepaids": -2272.09}
    assert total == pytest.approx(34221.35)


def test_refinance_can_need_cash():
    # a loan smaller than the payoff means you bring money (negative = you pay)
    cd = refinance_cd("Illinois", "Elgin", 200000, 150000, 0.07, close=date(2027, 3, 10),
                      tax_yr=4000, ins_yr=1200)
    _, total = cash_to_close("refi", cd, 0, 150000, 160000)
    assert total < 0


def test_sale_matches_net():
    cd = sale_cd("California", "Sacramento", 520000, 5.0, 323000, 0.5, 0.03)
    rows, total = cash_to_close("sale", cd, 520000, 0, 323000)
    assert total == cd["net"] == pytest.approx(167414.62)
    assert [k for k, _ in rows] == ["ctc_sale_price", "ctc_costs", "ctc_payoff"]


def test_sale_without_loan_has_no_payoff_row():
    cd = sale_cd("Illinois", "Chicago", 400000, 5.0)
    rows, total = cash_to_close("sale", cd, 400000)
    assert "ctc_payoff" not in dict(rows) and total == cd["net"]


def test_unknown_kind():
    with pytest.raises(ValueError):
        cash_to_close("swap", {}, 0)


def test_labels_in_both_languages():
    keys = [k for k in TEXT if k.startswith("ctc_")]
    assert len(keys) == 17
    for lang in ("en", "mn"):
        T = tr(lang)
        assert all(T(k) and T(k) != k for k in keys)
