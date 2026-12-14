"""
Estimated closing costs, line by line, in the Closing Disclosure layout (Dec 1, 2026).

Business-purpose investment loans are exempt from TRID, so lenders give these
borrowers a settlement statement, not an official CD. This module only borrows
the CD layout so every cost is visible:
  A Origination  B Services you cannot shop for  C Services you can shop for
  E Taxes and government fees  F Prepaids  G Initial escrow  H Other
Closing costs = A + B + C + E + H. F and G are cash at closing but not costs:
F is the first year's insurance and some interest (already in the cash flow),
G is your own money held for future tax and insurance bills.

Sources
- Transfer taxes: IL state $0.50/$500 (35 ILCS 200/31-10); IL county $0.25/$500
  (55 ILCS 5/5-1031); Chicago $3.75/$500 buyer + $1.50/$500 seller
  (chicago.gov, Real Property Transfer Tax 7551); other IL cities from the
  Chicago Title transfer tax list (Jul 1, 2026); CA county $0.55/$500
  (Rev. & Tax. Code 11911); CA cities from the Chicago Title 2026 California
  Customary Practices Guide. $500 / $1,000 steps round up.
- Recording: Cook County $107 per deed / mortgage / release (Cook County Clerk,
  fee schedule from Apr 1, 2024). CA: Sacramento County deed $41, deed of trust
  $122 (BDash's May 2026 CD); SB2 $75 per document, $225 cap, exempt when
  documentary transfer tax is paid (Gov. Code 27388.1).
- Initial escrow: aggregate method, 2-month cushion (Reg X, 12 CFR 1024.17).
  Reproduces BDash's Nov 2024 Illinois CD to the cent ($2,652.60).
- Lender, title and settlement fees are quotes, not law. Defaults come from
  BDash's two real CDs: Illinois (Schaumburg, Nov 2024, Old Republic Title) and
  California (Folsom, May 2026, First American Title).
- Prepaid interest: 365-day year (BDash, Dec 1, 2026).
"""
import math
from datetime import date

# ----------------------------------------------------------------------------
# Locations: city transfer tax and who pays by custom
#   rate per $1,000 unless "per500"; payer: buyer / seller / split
# ----------------------------------------------------------------------------
LOCATIONS = {
    # Illinois (Chicago Title transfer tax list, Jul 1, 2026)
    "Chicago":         dict(state="Illinois", county="Cook", city_buyer=7.50, city_seller=3.00),
    "Evanston":        dict(state="Illinois", county="Cook", city_seller=5.00),
    "Oak Park":        dict(state="Illinois", county="Cook", city_seller=8.00),
    "Skokie":          dict(state="Illinois", county="Cook", city_seller=3.00),
    "Schaumburg":      dict(state="Illinois", county="Cook", city_seller=1.00),
    "Buffalo Grove":   dict(state="Illinois", county="Cook/Lake", city_seller=3.00),
    "Aurora":          dict(state="Illinois", county="Kane", city_seller=3.00),
    "Naperville":      dict(state="Illinois", county="DuPage", city_buyer=3.00),
    "Joliet":          dict(state="Illinois", county="Will", city_seller=3.00),
    "Elgin":           dict(state="Illinois", county="Kane"),
    "Other Illinois":  dict(state="Illinois", county="Other"),
    # California (Chicago Title 2026 CA Customary Practices Guide)
    "Folsom":          dict(state="California", county="Sacramento", escrow="seller", owners="seller"),
    "Sacramento":      dict(state="California", county="Sacramento", city_split=2.75,
                            escrow="seller", owners="seller"),
    "San Jose":        dict(state="California", county="Santa Clara", city_split=3.30,
                            escrow="seller", owners="seller"),
    "Mountain View":   dict(state="California", county="Santa Clara", city_split=3.30,
                            escrow="seller", owners="seller"),
    "Palo Alto":       dict(state="California", county="Santa Clara", city_split=3.30,
                            escrow="seller", owners="seller"),
    "Alameda":         dict(state="California", county="Alameda", city_split=12.00,
                            escrow="buyer", owners="buyer"),
    "Berkeley":        dict(state="California", county="Alameda", city_split=15.00,
                            escrow="buyer", owners="buyer", city_max=1_500_000),
    "Other California": dict(state="California", county="Other", escrow="split", owners="seller"),
}


def locations_for(state):
    return [k for k, v in LOCATIONS.items() if v["state"] == state]


# ----------------------------------------------------------------------------
# Fee defaults from BDash's real CDs (quotes, not law)
# ----------------------------------------------------------------------------
FEES = {
    "Illinois": dict(
        lender_fees=1690.00,                 # processing 695 + underwriting 995
        cannot_shop=[("cd_appraisal", 625.00), ("cd_credit", 110.61), ("cd_flood", 7.00),
                     ("cd_mers", 24.95), ("cd_transcripts", 32.00)],
        settlement=900.00,
        title_other=1288.00,                 # chain, CPL, courier, e-doc, endorsements,
                                             # APLD, later date, rec. service, IL fee, wire
        attorney=550.00,                     # buyer and seller each hire one (IL custom)
        owners_seller=580.00,                # seller-paid owner's policy
        rec_deed=107.00, rec_mortgage=107.00, rec_release=107.00,
        tax_months=(2, 7),                   # Cook: lender pays tax in Feb and Jul (50/50)
    ),
    "California": dict(
        lender_fees=1545.00,                 # processing fee
        cannot_shop=[("cd_appraisal", 625.00), ("cd_credit", 164.12), ("cd_flood", 3.25),
                     ("cd_taxservice", 84.00)],
        notary=325.00, courier=150.00, rec_service=31.00,
        escrow_per_k=1953.00 / 694.358,      # escrow fee per $1,000 of price
        owners_per_k=911.40 / 694.358,       # owner's policy per $1,000
        lender_sim_per_k=390.60 / 484.163,   # lender's policy issued with owner's
        nhd=110.00,                          # natural hazard disclosure (seller duty)
        rec_deed=41.00, rec_mortgage=122.00, rec_release=41.00,
        sb2=75.00,
        tax_months=(11, 2),                  # CA installments due Nov 1 and Feb 1
    ),
}


def _steps(amount, step):
    return math.ceil(amount / step) if amount > 0 else 0


def transfer_taxes(price, location):
    """[(label key, buyer $, seller $)] for one sale."""
    loc = LOCATIONS[location]
    out = []
    if loc["state"] == "Illinois":
        n500 = _steps(price, 500)
        out.append(("cd_tt_state", 0.0, n500 * 0.50))
        out.append(("cd_tt_county", 0.0, n500 * 0.25))
        if location == "Chicago":            # per $500, buyer 3.75 / seller 1.50
            out.append(("cd_tt_city", n500 * 3.75, n500 * 1.50))
        else:
            n1000 = _steps(price, 1000)
            b, s = loc.get("city_buyer", 0), loc.get("city_seller", 0)
            if b or s:
                out.append(("cd_tt_city", n1000 * b, n1000 * s))
    else:
        out.append(("cd_tt_county", 0.0, _steps(price, 500) * 0.55))
        r = loc.get("city_split", 0)
        if r and price <= loc.get("city_max", float("inf")):
            t = _steps(price, 1000) * r
            out.append(("cd_tt_city", t / 2, t / 2))
    return out


def il_lender_title(loan):
    """$2,055 at $222,000 (BDash's 2024 CD), $20 per $10,000 step (Chicago Title)."""
    return max(0.0, 2055.00 + 20.00 * math.ceil((loan - 222_000) / 10_000))


# ----------------------------------------------------------------------------
# Escrow: Reg X aggregate analysis (12 CFR 1024.17)
# ----------------------------------------------------------------------------
def first_payment(close):
    """First payment is due on the 1st of the second month after closing."""
    m = close.month + 2
    return date(close.year + (m - 1) // 12, (m - 1) % 12 + 1, 1)


def _next_first(d):
    return date(d.year + (d.month == 12), d.month % 12 + 1, 1)


def _need(items, cushion=2):
    """Initial deposit so the lowest balance over 12 months equals the cushion."""
    dep = sum(m for m, _ in items)
    bal, low = 0.0, float("inf")
    for k in range(1, 13):
        bal += dep - sum(d.get(k, 0.0) for _, d in items)
        low = min(low, bal)
    return round(max(0.0, dep * cushion - low), 2)


def initial_escrow(close, tax_yr, ins_yr, tax_months, ins_renewal_month=None):
    """Months of tax, months of insurance and the aggregate adjustment."""
    fp = first_payment(close)
    idx = lambda cal_m: (cal_m - fp.month) % 12 + 1        # payment month 1..12
    tax_m, ins_m = round(tax_yr / 12, 2), round(ins_yr / 12, 2)
    tax = (tax_m, {idx(tax_months[0]): tax_m * 6, idx(tax_months[1]): tax_m * 6})
    # the policy renews in the month it started: the purchase month (for a
    # refinance that is not the refinance month)
    ins = (ins_m, {idx(ins_renewal_month or close.month): ins_m * 12})
    t, i, both = _need([tax]), _need([ins]), _need([tax, ins])
    return dict(tax_monthly=tax_m, ins_monthly=ins_m,
                tax_months=round(t / tax_m) if tax_m else 0,
                ins_months=round(i / ins_m) if ins_m else 0,
                tax=t, ins=i, adjustment=round(both - t - i, 2), total=both)


# ----------------------------------------------------------------------------
# Tax proration at closing
# ----------------------------------------------------------------------------
def tax_proration(close, tax_yr, state):
    """IL: taxes paid a year late -> seller credits buyer Jan 1 to closing.
    CA: taxes paid ahead (fiscal year Jul 1) -> buyer pays seller closing to
    Jul 1 (or to Jan 1 when only the first half is paid). Positive = buyer pays."""
    if state == "Illinois":
        days = (close - date(close.year, 1, 1)).days
        return -round(tax_yr / 365 * days, 2), date(close.year, 1, 1), close
    # CA halves: Jul-Dec due Nov 1 (late after Dec 10); Jan-Jun due Feb 1 (late
    # after Apr 10). Paid half -> buyer repays to the half's end; unpaid -> seller
    # credits from the half's start.
    m = close.month
    if m in (11, 12) or m in (4, 5, 6):
        end = date(close.year + (m >= 11), 1 if m >= 11 else 7, 1)
        return round(tax_yr / 365 * (end - close).days, 2), close, end
    start = date(close.year, 7 if m >= 7 else 1, 1)
    return -round(tax_yr / 365 * (close - start).days, 2), start, close


# ----------------------------------------------------------------------------
# One closing
# ----------------------------------------------------------------------------
def _line(key, amount, **kw):
    return dict(key=key, amount=round(amount, 2), **kw)


def purchase_cd(state, location, price, loan, rate, points_pct=0.0, lender_fees=None,
                ins_yr=0.0, tax_yr=0.0, escrow=True, close=None, short_term=False,
                title_total=None):
    """Buyer's side of a purchase (with a loan, or none if loan == 0)."""
    f, loc = FEES[state], LOCATIONS[location]
    close = close or date.today()
    S = {s: [] for s in "ABCEFGH"}
    if loan > 0:
        if points_pct:
            S["A"].append(_line("cd_points", loan * points_pct / 100, pct=points_pct))
        S["A"].append(_line("cd_lender_fees", f["lender_fees"] if lender_fees is None else lender_fees))
        S["B"] += [_line(k, v) for k, v in f["cannot_shop"]]
    if state == "Illinois":
        if loan > 0:
            S["C"].append(_line("cd_title_lender", il_lender_title(loan)))
        S["C"].append(_line("cd_settlement", f["settlement"]))
        S["C"].append(_line("cd_title_other", f["title_other"]))
        S["H"].append(_line("cd_attorney", f["attorney"]))
    else:
        esc = f["escrow_per_k"] * price / 1000
        share = {"buyer": 1.0, "seller": 0.0, "split": 0.5}[loc.get("escrow", "split")]
        if share:
            S["C"].append(_line("cd_escrow_fee", esc * share))
        if loan > 0:
            S["C"].append(_line("cd_title_lender", f["lender_sim_per_k"] * loan / 1000))
        S["C"] += [_line("cd_notary", f["notary"]), _line("cd_courier", f["courier"]),
                   _line("cd_rec_service", f["rec_service"])]
        if loc.get("owners", "seller") == "buyer":
            S["H"].append(_line("cd_title_owner", f["owners_per_k"] * price / 1000))
    S["E"].append(_line("cd_rec_deed", f["rec_deed"]))
    if loan > 0:
        S["E"].append(_line("cd_rec_mortgage", f["rec_mortgage"]))
    for key, buyer, _ in transfer_taxes(price, location):
        if buyer:
            S["E"].append(_line(key, buyer))
    # F prepaids
    if ins_yr:
        S["F"].append(_line("cd_prepaid_ins", ins_yr))
    fp = first_payment(close)
    if loan > 0:
        nxt = _next_first(close)               # interest runs to the 1st of next month
        days = (nxt - close).days
        per_day = round(loan * rate / 365, 2)  # per-diem rounded to the cent, as on a CD
        S["F"].append(_line("cd_prepaid_int", per_day * days, per_day=per_day, days=days))
    # G escrow
    esc = None
    if loan > 0 and escrow and not short_term:
        esc = initial_escrow(close, tax_yr, ins_yr, f["tax_months"])
        S["G"] += [_line("cd_esc_ins", esc["ins"], months=esc["ins_months"], monthly=esc["ins_monthly"]),
                   _line("cd_esc_tax", esc["tax"], months=esc["tax_months"], monthly=esc["tax_monthly"]),
                   _line("cd_esc_adj", esc["adjustment"])]
    pr, p_from, p_to = tax_proration(close, tax_yr, state)
    return _finish(S, extra=dict(proration=pr, proration_from=p_from, proration_to=p_to,
                                 close=close, first_payment=fp, escrow=esc),
                   title_total=title_total)


def refinance_cd(state, location, value, loan, rate, points_pct=0.0, lender_fees=None,
                 tax_yr=0.0, ins_yr=0.0, escrow=True, close=None, title_total=None,
                 ins_renewal_month=None):
    """Borrower's side of a refinance (no sale, no transfer tax)."""
    f = FEES[state]
    close = close or date.today()
    S = {s: [] for s in "ABCEFGH"}
    if points_pct:
        S["A"].append(_line("cd_points", loan * points_pct / 100, pct=points_pct))
    S["A"].append(_line("cd_lender_fees", f["lender_fees"] if lender_fees is None else lender_fees))
    S["B"] += [_line(k, v) for k, v in f["cannot_shop"]]
    if state == "Illinois":
        S["C"] += [_line("cd_title_lender", il_lender_title(loan)),
                   _line("cd_settlement", f["settlement"]),
                   _line("cd_title_other", f["title_other"])]
        S["E"].append(_line("cd_rec_mortgage", f["rec_mortgage"]))
        S["E"].append(_line("cd_rec_release", f["rec_release"]))
    else:
        # a lender's policy without an owner's policy is priced like an
        # owner's policy (estimate); escrow fee on the loan amount
        S["C"] += [_line("cd_escrow_fee", f["escrow_per_k"] * loan / 1000),
                   _line("cd_title_lender", f["owners_per_k"] * loan / 1000),
                   _line("cd_notary", f["notary"]), _line("cd_courier", f["courier"]),
                   _line("cd_rec_service", f["rec_service"])]
        S["E"].append(_line("cd_rec_mortgage", f["rec_mortgage"]))
        S["E"].append(_line("cd_sb2", f["sb2"]))          # no transfer tax on a refinance
    fp = first_payment(close)
    nxt = _next_first(close)
    days = (nxt - close).days
    per_day = round(loan * rate / 365, 2)
    S["F"].append(_line("cd_prepaid_int", per_day * days, per_day=per_day, days=days))
    esc = None
    if escrow:
        esc = initial_escrow(close, tax_yr, ins_yr, f["tax_months"], ins_renewal_month)
        S["G"] += [_line("cd_esc_ins", esc["ins"], months=esc["ins_months"], monthly=esc["ins_monthly"]),
                   _line("cd_esc_tax", esc["tax"], months=esc["tax_months"], monthly=esc["tax_monthly"]),
                   _line("cd_esc_adj", esc["adjustment"])]
    return _finish(S, extra=dict(close=close, first_payment=fp, escrow=esc),
                   title_total=title_total)


def sale_cd(state, location, price, commission_pct=5.0, payoff=0.0, years=0.0, inflation=0.0):
    """
    Seller's side of the sale. Flat fees (recording, attorney, hazard report)
    are today's prices, so they grow with inflation to the year of the sale;
    the owner's title policy grows with the sale price (Dec 4, 2026).
    """
    f, loc = FEES[state], LOCATIONS[location]
    grow = (1 + inflation) ** years
    S = {s: [] for s in "EH"}
    S["H"].append(_line("cd_commission", price * commission_pct / 100, pct=commission_pct))
    for key, _, seller in transfer_taxes(price, location):
        if seller:
            S["E"].append(_line(key, seller))
    if payoff > 0:
        S["E"].append(_line("cd_rec_release", f["rec_release"] * grow))
    if state == "Illinois":
        # $580 on a $296,000 sale (BDash's Nov 2024 CD), scaled to this price
        S["H"].append(_line("cd_title_owner", f["owners_seller"] * price / 296000))
        S["H"].append(_line("cd_attorney", f["attorney"] * grow))
    else:
        share = {"buyer": 0.0, "seller": 1.0, "split": 0.5}[loc.get("escrow", "split")]
        if share:
            S["H"].append(_line("cd_escrow_fee", f["escrow_per_k"] * price / 1000 * share))
        if loc.get("owners", "seller") == "seller":
            S["H"].append(_line("cd_title_owner", f["owners_per_k"] * price / 1000))
        S["H"].append(_line("cd_nhd", f["nhd"] * grow))
    total = sum(l["amount"] for s in S.values() for l in s)
    return dict(sections=S, total=round(total, 2), payoff=payoff,
                net=round(price - total - payoff, 2))


def _finish(S, extra, title_total=None):
    if title_total is not None:        # the user's own quote replaces section C
        S["C"] = [_line("cd_title_total", title_total)]
    tot = {s: round(sum(l["amount"] for l in S[s]), 2) for s in S}
    costs = round(sum(tot[s] for s in "ABCEH"), 2)
    return dict(sections=S, totals=tot, closing_costs=costs,
                cash_items=round(tot["F"] + tot["G"], 2), **extra)


# ----------------------------------------------------------------------------
# Line-item costs that drive the results (Dec 4, 2026)
# Closing costs only (A+B+C+E+H): prepaids and escrow are not costs, and
# points are added separately by each engine, so they are left out here.
# ----------------------------------------------------------------------------
def default_location(state):
    return "Other Illinois" if state == "Illinois" else "Other California"


def buy_costs(state, location, price, loan, rate, points_pct=0.0, lender_fees=None,
              title_total=None, short_term=False):
    cd = purchase_cd(state, location or default_location(state), price, loan, rate,
                     points_pct, lender_fees, escrow=False, short_term=short_term,
                     title_total=title_total)
    return cd["closing_costs"]


def refi_costs(state, location, value, loan, rate, lender_fees=None, title_total=None):
    cd = refinance_cd(state, location or default_location(state), value, loan, rate,
                      0.0, lender_fees, escrow=False, title_total=title_total)
    return cd["closing_costs"]


def sell_costs(state, location, sale_price, commission_pct=5.0, payoff=0.0, years=0.0,
               inflation=0.0):
    return sale_cd(state, location or default_location(state), sale_price,
                   commission_pct, payoff, years, inflation)["total"]


# ----------------------------------------------------------------------------
# Cash to close (Dec 14, 2026): the money that changes hands at one closing,
# the way page 3 of a Closing Disclosure adds it up.
# ----------------------------------------------------------------------------
def cash_to_close(kind, cd, price=0.0, loan=0.0, payoff=0.0):
    """
    Rows [(key, signed amount)] and the total, seen from your side.
      buy:  price - loan + closing costs + prepaids/escrow +/- tax proration
            = cash you bring (positive).
      refi: new loan - payoff - closing costs - prepaids/escrow
            = cash back to you (positive) or cash you bring (negative).
      sale: price - seller's closing costs - loan payoff
            = cash you receive.
    Repairs, the earnest money split and lender credits are left out:
    repairs are paid after the closing, earnest money is part of the down
    payment, and lender credits are a quote.
    """
    rows = []
    if kind == "buy":
        rows.append(("ctc_down", round(price - loan, 2)))
        rows.append(("ctc_costs", cd["closing_costs"]))
        if cd["cash_items"]:
            rows.append(("ctc_prepaids", cd["cash_items"]))
        if cd.get("proration"):
            rows.append(("ctc_prorate_credit" if cd["proration"] < 0 else "ctc_prorate_pay",
                         cd["proration"]))
    elif kind == "refi":
        rows.append(("ctc_new_loan", round(loan, 2)))
        rows.append(("ctc_payoff", -round(payoff, 2)))
        rows.append(("ctc_costs", -cd["closing_costs"]))
        if cd["cash_items"]:
            rows.append(("ctc_prepaids", -cd["cash_items"]))
    elif kind == "sale":
        rows.append(("ctc_sale_price", round(price, 2)))
        rows.append(("ctc_costs", -cd["total"]))
        if payoff > 0:
            rows.append(("ctc_payoff", -round(payoff, 2)))
    else:
        raise ValueError(f"unknown closing kind: {kind}")
    return rows, round(sum(v for _, v in rows), 2)
