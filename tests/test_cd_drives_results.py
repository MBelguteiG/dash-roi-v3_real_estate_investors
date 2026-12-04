"""
Closing, refinance and selling costs come from the same line items as the
Closing costs tab (Dec 4, 2026). These tests tie the engine to the tab.
"""
import pytest
from engine.analyze import analyze_deal
from engine.closing import purchase_cd, refinance_cd, sale_cd

R = dict(model="Rental", state="Illinois", property_type="Townhouse", scenario="Base",
         price=296000, down_pct=.25, annual_rate=.07875, rehab=0, base_rent=2400, exit_year=5,
         target_irr=.10, location="Schaumburg")
B = dict(model="BRRR", state="Illinois", property_type="Townhouse", scenario="Base",
         price=250000, rehab=50000, arv=390000, base_rent=2500, exit_year=9, target_irr=.10,
         hm_ltv=.75, hm_rate=.14, refi_month=6, refi_ltv=.75, post_refi_rate=.079,
         refi_type="Cash-Out", location="Chicago")
F = dict(model="Flip", state="California", property_type="SFH", scenario="Base",
         price=200000, rehab=40000, arv=300000, hm_ltv=.8, hm_rate=.12, hold_months=6,
         points_pct=.02, monthly_utilities=200, monthly_maint_security=100,
         target_margin=.15, location="Sacramento")


def test_rental_matches_tab():
    r = analyze_deal(**R)
    buy = purchase_cd("Illinois", "Schaumburg", 296000, 222000, .07875, escrow=False)
    assert r["closing_costs"] == pytest.approx(buy["closing_costs"])        # $7,496.56
    assert buy["closing_costs"] == pytest.approx(7496.56)
    last = r["cash_flow_table"][-1]
    sale = sale_cd("Illinois", "Schaumburg", last["sale_price"], 5.0, last["loan_balance"],
                   5, r["inflation"])
    assert last["selling_cost"] == pytest.approx(sale["total"])


def test_brrr_matches_tab():
    r = analyze_deal(**B)
    buy = purchase_cd("Illinois", "Chicago", 250000, 187500, .14, 2.0, escrow=False,
                      short_term=True)
    assert r["closing_costs"] == pytest.approx(buy["closing_costs"])        # incl. 2% points
    refi = refinance_cd("Illinois", "Chicago", 390000, 292500, .079, escrow=False)
    assert r["refi_cost"] == pytest.approx(refi["closing_costs"])
    sale = sale_cd("Illinois", "Chicago", r["sale_price"], 5.0, 1.0, 9, r["inflation"])
    sell = r["sale_price"] - r["net_sale_proceeds"] - r["remaining_balance"]
    assert sell == pytest.approx(sale["total"])


def test_rate_term_loan_pays_its_own_line_items():
    r = analyze_deal(**{**B, "refi_type": "Rate/Term"})
    refi = refinance_cd("Illinois", "Chicago", 390000, r["refi_loan"], .079, escrow=False)
    assert r["refi_loan"] == pytest.approx(187500 + refi["closing_costs"], abs=0.01)
    assert r["cash_pulled_out"] == pytest.approx(0, abs=0.01)


def test_flip_matches_tab():
    r = analyze_deal(**F)
    buy = purchase_cd("California", "Sacramento", 200000, 160000, .12, 0.0, escrow=False,
                      short_term=True)
    assert r["closing_costs"] == pytest.approx(buy["closing_costs"])        # points apart
    sale = sale_cd("California", "Sacramento", 300000, 5.0, 160000, 0.5, r["inflation"])
    assert r["selling_cost"] == pytest.approx(sale["total"])


def test_inputs_move_the_results():
    base = analyze_deal(**R)
    fees = analyze_deal(**R, lender_fees=3000)              # typed: replaces the $1,690 sample
    assert fees["closing_costs"] - base["closing_costs"] == pytest.approx(3000 - 1690)
    title = analyze_deal(**R, title_total=3500)             # replaces section C ($4,243)
    assert title["closing_costs"] - base["closing_costs"] == pytest.approx(3500 - 4243)
    low = analyze_deal(**R, commission_pct=4.0)
    s = low["cash_flow_table"][-1]["sale_price"]
    assert (base["cash_flow_table"][-1]["selling_cost"] - low["cash_flow_table"][-1]["selling_cost"]
            == pytest.approx(s * 0.01))
    nopts = analyze_deal(**B, st_points=0)
    assert analyze_deal(**B)["closing_costs"] - nopts["closing_costs"] == pytest.approx(187500 * .02)


def test_sale_flat_fees_grow_with_inflation():
    # Deal 3 check (Dec 4): year-9 sale of a $390,000-after-repairs BRRR, Illinois
    r = analyze_deal(**{**B, "location": "Other Illinois", "price": 250000, "rehab": 50000,
                        "arv": 390000, "refi_ltv": .80, "refi_type": "Rate/Term"})
    sp, g = r["sale_price"], (1 + r["inflation"]) ** 9
    import math
    hand = (sp * .05 + math.ceil(sp / 500) * .75 + 107 * g + 550 * g + 580 * sp / 296000)
    sell = r["sale_price"] - r["net_sale_proceeds"] - r["remaining_balance"]
    assert sell == pytest.approx(hand, abs=0.02)
