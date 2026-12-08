"""
Year 0 in the Return analysis tab (Dec 8, 2026): the lines must add up to the
cash you put in that the results use. BDash's check: Rental, Illinois, Other
city, $250,000, 25% down -> $62,500 + $1,690 + $799.56 + $4,183 + $214 + $550
= $69,936.56.
"""
import pytest
from engine.analyze import analyze_deal
from engine.returns import year0_breakdown

R = dict(model="Rental", state="Illinois", property_type="Townhouse", scenario="Base",
         price=250000, down_pct=.25, annual_rate=.07875, rehab=0, base_rent=2500,
         exit_year=10, target_irr=.10)
B = dict(model="BRRR", state="Illinois", property_type="Townhouse", scenario="Base",
         price=240000, rehab=25000, arv=325000, base_rent=2800, exit_year=5, target_irr=.10,
         hm_ltv=.80, hm_rate=.12, refi_month=6, refi_ltv=.75, post_refi_rate=.078,
         refi_type="Cash-Out")
F = dict(model="Flip", state="California", property_type="SFH", scenario="Base",
         price=200000, rehab=40000, arv=300000, hm_ltv=.8, hm_rate=.12, hold_months=6,
         points_pct=.02, monthly_utilities=200, monthly_maint_security=100,
         target_margin=.15, location="Sacramento")


def run(d, **kw):
    r = analyze_deal(**d, **kw)
    rows, total, _ = year0_breakdown(d["model"], r, d["state"], d.get("location"), d["price"],
                                     d["rehab"], d.get("annual_rate", 0.0),
                                     lender_fees=kw.get("lender_fees"),
                                     title_total=kw.get("title_total"),
                                     hm_rate=d.get("hm_rate", 0.0),
                                     hold_months=d.get("hold_months", 0))
    return dict(rows), sum(v for _, v in rows), total


def test_rental_matches_bdash_hand_check():
    rows, s, total = run(R)
    assert rows == {"down": 62500, "sec_A": 1690, "sec_B": 799.56, "sec_C": 4183,
                    "sec_E": 214, "sec_H": 550}
    assert s == pytest.approx(total) == pytest.approx(69936.56)


@pytest.mark.parametrize("d", [B, F])
def test_brrr_and_flip_add_up(d):
    _, s, total = run(d)
    assert s == pytest.approx(total, abs=0.01)


def test_typed_fees_flow_into_year0():
    rows, s, total = run(R, lender_fees=3000, title_total=3500)
    assert rows["sec_A"] == 3000 and rows["sec_C"] == 3500
    assert s == pytest.approx(total)
