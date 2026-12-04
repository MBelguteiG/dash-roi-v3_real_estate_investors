"""
Property tax on the value after repairs (Dec 1, 2026).
Illinois reassesses finished improvements (35 ILCS 200/9-180); California
only for new construction / major rehabilitation (Rev. & Tax. Code 70),
so CA is off unless the user ticks major_rehab. Hand-checked separately.
"""
import pytest
from functools import partial
from engine.analyze import analyze_deal as _analyze_deal
# flat % closing costs: results checked before the Dec 4, 2026 line-item change
analyze_deal = partial(_analyze_deal, cd_costs=False)
from engine.assumptions import get_assumptions

D = dict(model="BRRR", state="Illinois", property_type="Townhouse", scenario="Base",
         price=240000, rehab=25000, arv=325000, base_rent=2800, exit_year=5,
         target_irr=0.10, hm_ltv=0.80, hm_rate=0.12, refi_month=6, refi_ltv=0.75,
         post_refi_rate=0.078, refi_type="Cash-Out")
R = dict(model="Rental", state="Illinois", property_type="Townhouse", scenario="Base",
         price=240000, down_pct=.25, annual_rate=.078, rehab=20000, base_rent=2400,
         exit_year=5, target_irr=.10)


def test_brrr_il_tax_on_arv_after_refi():
    a = get_assumptions("Illinois", "Townhouse", "BRRR", "Base")
    rate, tg = a["PropertyTaxRate Annual"], a["Tax Growth"]
    old = analyze_deal(**D, tax_reassess=False)
    new = analyze_deal(**D)
    assert new["tax_reassessed"] is True
    assert new["tax_after_refi_yr"] == pytest.approx(325000 * rate)      # 6,825
    # extra tax each year = (ARV - price) x rate / 12 for months 7.. , grown yearly
    for y, (o, n) in enumerate(zip(old["cash_flow_table"], new["cash_flow_table"]), 1):
        months = range(max(7, 12 * y - 11), 12 * y + 1)
        extra = sum(85000 * rate / 12 * (1 + tg) ** ((m - 1) // 12) for m in months)
        assert o["cash_flow"] - n["cash_flow"] == pytest.approx(extra, abs=0.01)
    # lender payment carries tax on the ARV
    assert new["pitia"] - old["pitia"] == pytest.approx(85000 * rate / 12)
    assert new["dscr"] == pytest.approx(2800 / new["pitia"])
    assert new["cash_left"] == old["cash_left"]                   # cash unaffected


def test_brrr_ca_only_with_major_rehab_box():
    ca = {**D, "state": "California"}
    assert analyze_deal(**ca)["tax_reassessed"] is False
    on = analyze_deal(**ca, major_rehab=True)
    assert on["tax_reassessed"] is True
    a = get_assumptions("California", "Townhouse", "BRRR", "Base")
    assert on["tax_after_refi_yr"] == pytest.approx(325000 * a["PropertyTaxRate Annual"])


def test_rental_il_tax_on_price_plus_repairs():
    a = get_assumptions("Illinois", "Townhouse", "Rental", "Base")
    n = analyze_deal(**R)
    assert n["cash_flow_table"][0]["tax"] == pytest.approx(260000 * a["PropertyTaxRate Annual"])
    o = analyze_deal(**R, tax_reassess=False)
    assert o["cash_flow_table"][0]["tax"] == pytest.approx(240000 * a["PropertyTaxRate Annual"])
    # no repairs -> nothing changes
    z = analyze_deal(**{**R, "rehab": 0})
    assert z["cash_flow_table"][0]["tax"] == pytest.approx(240000 * a["PropertyTaxRate Annual"])


def test_profit_split_adds_up():
    from engine.split import profit_split
    r = analyze_deal(**D)
    s = profit_split(r)
    t = r["cash_flow_table"]
    assert s["cash_flow"] == pytest.approx(sum(y["cash_flow"] for y in t))
    assert s["sale_part"] == pytest.approx(40781.25 + t[-1]["sale_proceeds"] - 82000)
    assert s["total"] == pytest.approx(r["total_profit"])
    assert s["all_negative"] is True
    q = analyze_deal(**R)
    assert profit_split(q)["total"] == pytest.approx(q["total_profit"])
    good = analyze_deal(**{**R, "base_rent": 3200})
    assert profit_split(good)["all_negative"] is False
