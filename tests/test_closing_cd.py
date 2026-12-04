"""
Closing costs line by line (Dec 1, 2026). The defaults must reproduce BDash's
two real Closing Disclosures, and the taxes must match the law.
"""
from datetime import date
import pytest
from engine.closing import (purchase_cd, refinance_cd, sale_cd, transfer_taxes,
                            initial_escrow, il_lender_title)


def amounts(cd, sec):
    return {l["key"]: l["amount"] for l in cd["sections"][sec]}


def test_illinois_cd_nov_2024():
    # Schaumburg: $296,000 price, $222,000 loan, 7.875%, closed 11/18/2024
    cd = purchase_cd("Illinois", "Schaumburg", 296000, 222000, .07875,
                     ins_yr=158.58 * 12, tax_yr=442.10 * 12, close=date(2024, 11, 18))
    t = cd["totals"]
    assert t["A"] == 1690.00 and t["B"] == 799.56 and t["C"] == 4243.00
    assert t["E"] == 214.00                         # Cook: deed $107 + mortgage $107
    g = amounts(cd, "G")                            # Reg X aggregate escrow
    assert g == {"cd_esc_ins": 475.74, "cd_esc_tax": 3094.70, "cd_esc_adj": -917.84}
    assert t["G"] == 2652.60
    f = cd["sections"]["F"][1]                      # 365-day year (BDash, Dec 1)
    assert (f["per_day"], f["days"]) == (47.90, 13) and f["amount"] == 622.70
    assert cd["first_payment"] == date(2025, 1, 1)
    assert cd["proration"] == pytest.approx(-296000 * 0 - 442.10 * 12 / 365 * 322, abs=.01)


def test_illinois_seller_taxes():
    s = amounts(sale_cd("Illinois", "Schaumburg", 296000, commission_pct=3.0), "E")
    assert s["cd_tt_state"] == 296.00 and s["cd_tt_county"] == 148.00   # matches the CD
    assert s["cd_tt_city"] == 296.00                # Schaumburg $1 per $1,000, seller


def test_chicago_rounds_up_per_500():
    # chicago.gov example: $212,900 / 500 = 425.8 -> 426 steps
    tt = {k: (b, s) for k, b, s in transfer_taxes(212900, "Chicago")}
    assert tt["cd_tt_city"] == (426 * 3.75, 426 * 1.50)
    assert tt["cd_tt_state"] == (0, 426 * 0.50) and tt["cd_tt_county"] == (0, 426 * 0.25)


def test_california_cd_may_2026():
    # Folsom: $694,358 price, $484,163 loan, 6.125%, closed 5/22/2026, no escrow
    cd = purchase_cd("California", "Folsom", 694358, 484163, .06125, ins_yr=782,
                     escrow=False, close=date(2026, 5, 22))
    assert cd["totals"]["B"] == 876.37
    c = amounts(cd, "C")
    assert c["cd_title_lender"] == 390.60
    assert (c["cd_notary"], c["cd_courier"], c["cd_rec_service"]) == (325, 150, 31)
    f = cd["sections"]["F"][1]
    assert (f["per_day"], f["days"], f["amount"]) == (81.25, 10, 812.50)    # = the CD
    # county transfer tax on the CD: 1,389 steps x $0.55
    assert amounts(sale_cd("California", "Folsom", 694358), "E")["cd_tt_county"] == 763.95
    # Sacramento custom: seller pays escrow and owner's title on a resale
    assert "cd_escrow_fee" not in c and cd["totals"]["H"] == 0


def test_california_refinance_pays_sb2():
    r = refinance_cd("California", "Sacramento", 400000, 300000, .07, escrow=False,
                     close=date(2026, 6, 15))
    assert amounts(r, "E")["cd_sb2"] == 75.00       # no transfer tax -> SB2 applies


def test_sacramento_city_tax_split():
    tt = {k: (b, s) for k, b, s in transfer_taxes(500000, "Sacramento")}
    assert tt["cd_tt_city"] == (687.50, 687.50)     # $2.75 per $1,000, split


def test_il_lender_title_steps():
    assert il_lender_title(222000) == 2055
    assert il_lender_title(232000) == 2075          # +$20 per $10,000


def test_california_proration_by_half():
    from engine.closing import tax_proration
    pay, a, b = tax_proration(date(2026, 5, 22), 3650, "California")    # 2nd half paid
    assert pay == 400.00 and b == date(2026, 7, 1)                       # 40 days x $10
    cr, a, b = tax_proration(date(2026, 9, 15), 3650, "California")     # 1st half not due
    assert cr == -760.00 and a == date(2026, 7, 1)                       # 76 days x $10


def test_title_quote_replaces_section_c():
    cd = purchase_cd("Illinois", "Schaumburg", 296000, 222000, .07875, ins_yr=1902.96,
                     tax_yr=5305.20, close=date(2024, 11, 18), title_total=3500)
    assert amounts(cd, "C") == {"cd_title_total": 3500}
    assert cd["closing_costs"] == pytest.approx(1690 + 799.56 + 3500 + 214 + 550)


def test_refinance_escrow_uses_the_policy_renewal_month():
    # bought Dec 4, 2026 (insurance starts then), refinanced Jun 4, 2027
    r = refinance_cd("Illinois", "Other Illinois", 325000, 243750, .078, tax_yr=6825,
                     ins_yr=1700, close=date(2027, 6, 4), ins_renewal_month=12)
    e = r["escrow"]
    # first payment Aug 1, 2027; tax paid Feb and Jul, insurance renews in Dec (month 5)
    # insurance: 4 deposits (Aug-Nov) before the $1,700 bill + 2-month cushion -> 9 months
    assert (e["ins_months"], e["ins"]) == (9, 1275.03)
    assert (e["tax_months"], e["tax"]) == (2, 1137.50)
    assert e["adjustment"] == -852.09 and r["totals"]["G"] == 1560.44
