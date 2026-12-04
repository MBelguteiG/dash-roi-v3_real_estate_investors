"""Property tax growth follows state law (Nov 29, 2026):
  California - Prop 13 (Cal. Const. art. XIII A; BOE): base-year value grows by
               the lower of CPI or 2% a year  -> min(inflation, 2%)
  Illinois   - PTELL (35 ILCS 200/18-185): district levies grow by the lesser of
               5% or CPI                       -> min(inflation, 5%)
Inflation = the scenario's Inflation Annual in Assumption.csv (stands in for CPI)."""
import pandas as pd
import pytest
from functools import partial
from engine.analyze import analyze_deal as _analyze_deal
# flat % closing costs: results checked before the Dec 4, 2026 line-item change
analyze_deal = partial(_analyze_deal, cd_costs=False)

CAP = {"California": 0.02, "Illinois": 0.05}


def pct(s):
    return float(str(s).strip().rstrip("%")) / 100


def test_every_row_follows_the_law():
    d = pd.read_csv("Assumption.csv").dropna(subset=["State"])
    for _, r in d.iterrows():
        assert pct(r["Tax Growth "]) == pytest.approx(
            min(pct(r["Inflation Annual"]), CAP[r["State"]]), abs=1e-9), r.to_dict()


def test_users_townhouse_by_hand():
    # IL townhouse, Conservative (inflation 3.2% -> tax grows 3.2%):
    # tax 5,880 / 6,068 / 6,262 / 6,463. IRR hand-checked with scipy brentq.
    r = analyze_deal(model="Rental", state="Illinois", property_type="Townhouse",
                     scenario="Conservative", price=280000, down_pct=0.20,
                     annual_rate=0.079, rehab=0, base_rent=2500, exit_year=4,
                     target_irr=0.10, points=3)
    assert [round(y["tax"]) for y in r["cash_flow_table"]] == [5880, 6068, 6262, 6463]
    assert r["irr"] == pytest.approx(-0.134456, abs=5e-7)
