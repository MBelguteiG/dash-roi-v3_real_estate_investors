"""
Return analysis and loan schedules for the app (Dec 4, 2026), in the spirit of
Dash ROI v2's 'Return Analysis', 'Amortization Schedule' and 'BRRR
Amortization' sheets. Built only from the engine's own results, so every
number here is the same one the results use.
"""
from engine.amortization import schedule
from engine.brrr import build_brrr_schedule


def _deflate(x, inflation, t):
    return x / (1 + inflation) ** t


def rental_returns(r, price):
    """Year 0 + one row per year: cash flow, today's dollars, value, loan, equity."""
    appr, infl = r["appreciation"], r["inflation"]
    sched = schedule(r["loan_amount"], r["rate_used"])
    rows = [dict(year=0, cash_flow=-r["cash_in"], real=-r["cash_in"], value=price,
                 balance=r["loan_amount"], equity=price - r["loan_amount"],
                 noi=None, debt=None, cover=None)]
    for y in r["cash_flow_table"]:
        t = y["year"]
        cf = y["cash_flow"] + y.get("sale_proceeds", 0.0)
        value = price * (1 + appr) ** t
        bal = sched[12 * t - 1]["balance"]
        rows.append(dict(year=t, cash_flow=cf, real=_deflate(cf, infl, t), value=value,
                         balance=bal, equity=value - bal, noi=y["noi"],
                         debt=y["debt_service"],
                         cover=y["noi"] / y["debt_service"] if y["debt_service"] else None))
    return rows


def brrr_returns(r, hm_rate):
    """Year 0 + one row per year. Value grows from the value after repairs once
    the repairs are done (the refinance month), as the sale price does."""
    appr, infl, arv, m = r["appreciation"], r["inflation"], r["arv"], r["refi_month"]
    sched = build_brrr_schedule(r["hm_loan"], hm_rate, m, r["refi_loan"], r["rate_used"],
                                12 * len(r["cash_flow_table"]))
    rows = [dict(year=0, cash_flow=-r["cash_invested"], real=-r["cash_invested"],
                 value=r["price"], balance=r["hm_loan"], equity=r["price"] - r["hm_loan"],
                 noi=None, debt=None, cover=None)]
    for y in r["cash_flow_table"]:
        t = y["year"]
        cf = y["cash_flow"] + y.get("cash_out_at_refi", 0.0) + y.get("sale_proceeds", 0.0)
        value = arv * (1 + appr) ** max(0.0, t - m / 12) if 12 * t >= m else r["price"]
        bal = sched[12 * t - 1]["balance"]
        rows.append(dict(year=t, cash_flow=cf, real=_deflate(cf, infl, t), value=value,
                         balance=bal, equity=value - bal, noi=y["noi"],
                         debt=y["debt_service"],
                         cover=y["noi"] / y["debt_service"] if y["debt_service"] else None))
    return rows


def rental_schedule(r):
    return [dict(month=s["month"], payment=s["interest"] + s["principal"],
                 interest=s["interest"], principal=s["principal"], balance=s["balance"],
                 phase="loan") for s in schedule(r["loan_amount"], r["rate_used"])]


def brrr_schedule(r, hm_rate):
    rows = build_brrr_schedule(r["hm_loan"], hm_rate, r["refi_month"], r["refi_loan"],
                               r["rate_used"], r["refi_month"] + 360)
    return [dict(month=s["month"], payment=s["payment"], interest=s["interest"],
                 principal=s["principal"], balance=s["balance"],
                 phase="short" if s["phase"] == "Hard Money" else "new") for s in rows]


def flip_schedule(r, hm_rate, hold_months):
    i = r["hm_loan"] * hm_rate / 12
    return [dict(month=k, payment=i, interest=i, principal=0.0, balance=r["hm_loan"],
                 phase="short") for k in range(1, hold_months + 1)]


def by_year(months):
    """Months -> yearly totals (payment, interest, principal) and year-end balance."""
    out = {}
    for s in months:
        y = (s["month"] - 1) // 12 + 1
        o = out.setdefault(y, dict(year=y, payment=0.0, interest=0.0, principal=0.0))
        for k in ("payment", "interest", "principal"):
            o[k] += s[k]
        o["balance"] = s["balance"]
    return list(out.values())


# ----------------------------------------------------------------------------
# Year 0: where the cash you put in comes from (Dec 8, 2026)
# Same closing lines as the Closing costs tab (sections A, B, C, E, H).
# Prepaids and escrow (F, G) are not in it: they are already in year 1.
# ----------------------------------------------------------------------------
def year0_breakdown(model, r, state, location, price, rehab, rate, lender_fees=None,
                    title_total=None, st_points=2.0, hm_rate=0.0, hold_months=0):
    from engine.closing import purchase_cd, default_location
    loc = location or default_location(state)
    rows = []
    box = {}

    def sections(cd):
        box["cd"] = cd
        for s in "ABCEH":
            if cd["totals"][s]:
                rows.append(("sec_" + s, cd["totals"][s]))

    if model == "Rental":
        loan = r["loan_amount"]
        rows.append(("down", price - loan))
        sections(purchase_cd(state, loc, price, loan, rate, 0.0, lender_fees,
                             escrow=False, title_total=title_total))
        if r["points_cost"]:
            rows.append(("points", r["points_cost"]))
        if rehab:
            rows.append(("repairs", rehab))
        total = r["cash_in"]
    elif model == "BRRR":
        rows.append(("price", price))
        rows.append(("st_loan", -r["hm_loan"]))
        sections(purchase_cd(state, loc, price, r["hm_loan"], hm_rate, st_points, None,
                             escrow=False, short_term=True))
        if rehab:
            rows.append(("repairs", rehab))
        total = r["cash_invested"]
    else:
        rows.append(("price", price))
        rows.append(("st_loan", -r["hm_loan"]))
        sections(purchase_cd(state, loc, price, r["hm_loan"], hm_rate, 0.0, None,
                             escrow=False, short_term=True))
        if r["hm_points"]:
            rows.append(("points", r["hm_points"]))
        if rehab:
            rows.append(("repairs", rehab))
        rows.append(("st_interest", r["hm_interest"]))
        rows.append(("holding", r["total_holding"]))
        total = r["cash_invested"]
    return rows, total, box["cd"]
