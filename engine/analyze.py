
"""
Deal orchestrator for Dash ROI v3.
Single entry point (analyze_deal) routes Rental / BRRR / Flip to each model's
own orchestrator, which pulls scenario assumptions from the lookup, runs that
model's engine, and returns all outputs in one dict. This is what the UI
(Phase 5) will call.
"""

from engine.guards import validate_inputs
from engine.assumptions import get_assumptions
from engine.projection import project
from engine.amortization import annual_debt_service
from engine.deal import build_stream, build_cash_flow_table, cash_on_cash
from engine.irr import irr, deflate
from engine.verdict import (required_rent, rental_verdict, verdict, DSCR_LENDER_MIN,
                            pitia, lender_dscr, lender_dscr_by_year, required_rent_lender)

from engine.brrr import (hard_money_loan, hard_money_interest, refi_loan, cash_pulled_out,
                         cash_invested as brrr_cash_invested, cash_left_in_deal,
                         post_refi_dscr, post_refi_dscr_with_reserves,
                         build_brrr_schedule, build_brrr_monthly_stream, brrr_irr,
                         years_held_post_refi, sale_price_at_exit,
                         brrr_selling_cost, brrr_net_sale_proceeds,
                        brrr_selling_cost, brrr_net_sale_proceeds, is_all_cash_out, rate_term_ltv,brrr_yearly_table)

from engine.apr import estimated_apr
from engine.closing import buy_costs, refi_costs, sell_costs, FEES
from engine.flip import (hm_points, buying_closing_costs, monthly_holding_cost,
                         total_holding_cost, selling_cost, total_project_cost,
                         net_flip_profit, cash_invested as flip_cash_invested,
                         roi_on_cash, annualized_roi, profit_margin,
                         max_offer_mao, max_offer_seventy_pct, over_under_max_offer)



def reassess_after_rehab(state, major_rehab, tax_reassess):
    """
    Is property tax reassessed on the value after repairs? (Dec 1, 2026)
    Illinois: yes - finished improvements are added to the assessment
      (35 ILCS 200/9-180, pro-rata from completion) and property is assessed
      at market value.
    California: only for "new construction" - additions or a major
      rehabilitation (Rev. & Tax. Code 70; Rule 463). Normal repairs are not
      reassessed, so it is off unless the user ticks major_rehab.
    """
    if tax_reassess is not None:
        return tax_reassess
    return state == "Illinois" or bool(major_rehab)


def analyze_rental(state, property_type, scenario,
                 price, down_pct, annual_rate, rehab, base_rent,
                 exit_year, target_irr, overrides=None,hoa_override=None,
                 points=0.0, point_rate_cut=0.0025, dscr_min=DSCR_LENDER_MIN,
                 tax_override=None, insurance_override=None, v2_method=False,
                 major_rehab=False, tax_reassess=None, cd=None):

    """
    Run the full Rental analysis for one deal.
    Deal-specific inputs are passed in; scenario assumptions come from the
    Assumption_DB lookup. Returns a dict of all outputs.
    """


    # --- scenario assumptions from the lookup (the dynamic source) ---
    a = get_assumptions(state, property_type, "Rental", scenario)
    if overrides:
        unknown = set(overrides) - set(a)
        if unknown:
            raise ValueError(f"Unknown assumption(s): {sorted(unknown)}")
        a = {**a, **overrides}
    vacancy_rate = a["VacancyRate% Annual"]
    maint_rate = a["Maintenance% Annual"]
    mgmt_rate = a["Management Fee"]
    capex_rate = a["CapEx% Annual"]
    tax_rate = a["PropertyTaxRate Annual"]
    closing_pct = a["Closing Cost Buying"]
    selling_pct = a["SellingCost% Annual"]
    annual_insurance = a["Insurance Yearly"]
    hoa = a["HOA Monthly"]
    if hoa_override is not None:
        hoa = hoa_override
    if tax_override is not None:         # exact $/yr -> same rate-on-price shape
        tax_rate = tax_override / price
    # Rental with a repair budget: the value after repairs (price + repairs)
    # is taxed from year 1 where the state reassesses improvements.
    reassessed = (not v2_method and rehab > 0
                  and reassess_after_rehab(state, major_rehab, tax_reassess))
    if reassessed:
        tax_rate = tax_rate * (price + rehab) / price
    if insurance_override is not None:
        annual_insurance = insurance_override
    rent_growth = a["RentGrowth Annual"]
    tax_growth = a["Tax Growth"]
    inflation = a["Inflation Annual"]
    appreciation = a["Appreciation Annual"]
    # Closing and selling costs from the line items (Dec 4, 2026): the same
    # lines as the Closing costs tab, turned into the % the formulas use.
    if cd and not v2_method:
        loan0 = price - price * down_pct
        closing_pct = buy_costs(state, cd["location"], price, loan0, annual_rate, 0.0,
                                cd["lender_fees"], cd["title_total"]) / price
        sale0 = price * (1 + appreciation) ** exit_year
        selling_pct = sell_costs(state, cd["location"], sale0, cd["commission"],
                                 loan0, exit_year, inflation) / sale0

    loan = price - price * down_pct
    if points < 0:
        raise ValueError("Points cannot be negative")
    base_debt = annual_debt_service(loan, annual_rate)
    points_cost = loan * points / 100
    annual_rate = annual_rate - points * point_rate_cut
    if annual_rate <= 0:
        raise ValueError("Too many points: the rate would drop to zero")
    debt = annual_debt_service(loan, annual_rate)
    monthly_saving = (base_debt - debt) / 12
    

    # base Year-1 monthly expense dollars for the stream
    base_maint = base_rent * maint_rate

    # --- cash-flow stream + return metrics ---
    stream = build_stream(
        price=price, down_pct=down_pct, rehab=rehab, closing_pct=closing_pct,
        annual_rate=annual_rate, exit_year=exit_year,
        base_rent=base_rent, vacancy_rate=vacancy_rate, tax_rate=tax_rate,
        base_annual_insurance=annual_insurance, base_hoa=hoa,
        base_maint=base_maint, mgmt_rate=mgmt_rate, capex_rate = capex_rate,
        rent_growth=rent_growth, tax_growth=tax_growth,
        inflation=inflation, appreciation=appreciation,selling_pct=selling_pct,
        v2_method=v2_method,
    )
    table = build_cash_flow_table(
        price=price, down_pct=down_pct, rehab=rehab, closing_pct=closing_pct,
        annual_rate=annual_rate, exit_year=exit_year,
        base_rent=base_rent, vacancy_rate=vacancy_rate, tax_rate=tax_rate,
        base_annual_insurance=annual_insurance, base_hoa=hoa,
        base_maint=base_maint, mgmt_rate=mgmt_rate, capex_rate=capex_rate,
        rent_growth=rent_growth, tax_growth=tax_growth,
        inflation=inflation, appreciation=appreciation, selling_pct=selling_pct,
        v2_method=v2_method,
    )

    stream[0] -= points_cost   # points are paid up front, with the down payment

    
    irr_value = irr(stream)
    real_stream = deflate(stream, inflation)
    real_irr = irr(real_stream)
    coc = cash_on_cash(stream)

    # --- DSCR + verdict ---
    years = project(exit_year, base_rent, vacancy_rate, price, tax_rate,
                    annual_insurance, hoa, base_maint, mgmt_rate,
                    rent_growth, tax_growth, inflation)
    noi_by_year = [y["noi_annual"] for y in years]
    dscrs = lender_dscr_by_year(years, debt)      # rent / PITIA, each year
    # lenders measure DSCR at closing (year 1); P&I is flat while rent grows,
    # so year 1 is also the lowest year. Key kept as "min_dscr" for the solver/UI.
    min_d = dscrs[0]
    y1 = years[0]
    pitia_y1 = pitia(debt, y1["property_tax"], y1["insurance"], y1["hoa"])
    capex_y1 = base_rent * 12 * capex_rate
    dscr_res = post_refi_dscr_with_reserves(noi_by_year[0], capex_y1, loan, annual_rate)

    req_rent = required_rent(debt, tax_rate, price, annual_insurance, hoa,
                             vacancy_rate, maint_rate, mgmt_rate, capex_rate)
    # the rent a DSCR lender needs to see: minimum x PITIA
    req_rent_lender = required_rent_lender(pitia_y1, dscr_min)
    cushion = base_rent - req_rent
    v = rental_verdict(irr_value, min_d, target_irr, rent_cushion=cushion,
                       dscr_min=dscr_min)
    

    return {
        "irr": irr_value,
        "cash_on_cash": coc,
        "dscr_by_year": dscrs,
        "min_dscr": min_d,
        "dscr_min": dscr_min,
        "pitia": pitia_y1,
        "pi_monthly": debt / 12,
        "tax_monthly": y1["property_tax"],
        "insurance_monthly": y1["insurance"],
        "hoa_monthly": y1["hoa"],
        "required_rent": req_rent,
        "required_rent_lender": req_rent_lender,
        "rent_cushion":  cushion,
        "verdict": v,
        "loan_amount": loan,
        "ltv": loan / price,
        "noi_y1": noi_by_year[0],
        "annual_debt_service": debt,
        "dscr_with_reserves": dscr_res,
        "cash_flow_table": table,
        "total_profit": sum(stream),
        "real_irr": real_irr,
        "real_total_profit": sum(real_stream),
        "inflation": inflation,
        "points_cost": points_cost,
        "rate_used": annual_rate,
        "monthly_saving": monthly_saving,
        "breakeven_months": points_cost / monthly_saving if monthly_saving > 0 else None,
        # cash you put in at the start = down payment + closing + repairs + points
        "down_payment": price * down_pct,
        "closing_costs": price * closing_pct,
        "rehab": rehab,
        "cash_in": -stream[0],
        # rates shown in the cost breakdown
        "closing_pct": closing_pct, "vacancy_rate": vacancy_rate,
        "maint_rate": maint_rate, "mgmt_rate": mgmt_rate, "capex_rate": capex_rate,
        "appreciation": appreciation, "selling_pct": selling_pct, "exit_year": exit_year,
    }




def analyze_brrr(state, property_type, scenario,
                 price, rehab, base_rent, exit_year, target_irr,
                 arv, hm_ltv, hm_rate, refi_ltv, refi_month, post_refi_rate, refi_type="Cash-Out",hoa_override=None,points=0.0, point_rate_cut=0.0025,
                 dscr_min=DSCR_LENDER_MIN, tax_override=None, insurance_override=None,
                 rent_during_rehab=False, refi_closing=None, tax_growth_override=None,
                 major_rehab=False, tax_reassess=None, rt_finance_costs=None, cd=None,
                 repair_months=None):
    """
    Run the full BRRR analysis for one deal. Uses only the BRRR engine
    (brrr.py) - never retrofits Rental. Monthly stream + annualized IRR
    mirrors v2 Property_inputs B38.
    """
    a = get_assumptions(state, property_type, "BRRR", scenario)
    if tax_growth_override is not None:
        a = {**a, "Tax Growth": tax_growth_override}
    vacancy_rate = a["VacancyRate% Annual"]
    maint_rate = a["Maintenance% Annual"]
    mgmt_rate = a["Management Fee"]
    capex_rate = a["CapEx% Annual"]
    tax_rate = a["PropertyTaxRate Annual"]
    closing_pct = a["Closing Cost Buying"]
    selling_pct = a["SellingCost% Annual"]
    annual_insurance = a["Insurance Yearly"]
    hoa = a["HOA Monthly"]
    # Refinance closing costs (title, appraisal, recording, lender origination and
    # underwriting): Freddie Mac says 3%-6% of the new loan principal
    # (myhome.freddiemac.com/refinancing/costs-of-refinancing). By scenario:
    # Conservative 6%, Base 4.5% (midpoint), Aggressive 3%. They come out of the
    # cash at the refinance. The v2 method (rent_during_rehab=True) leaves them out
    # unless refi_closing is set, so the v2 parity checks still match.
    if refi_closing is None:
        refi_closing = not rent_during_rehab
    refi_cost_pct = a["Refi Closing Cost"] if refi_closing else 0.0
    if hoa_override is not None:
        hoa = hoa_override
    if tax_override is not None:         # exact $/yr -> same rate-on-price shape
        tax_rate = tax_override / price
    # After the refinance the repairs are done: where the state reassesses
    # improvements, tax is on the value after repairs (same rate, new base).
    reassessed = (not rent_during_rehab
                  and reassess_after_rehab(state, major_rehab, tax_reassess))
    tax_rate_after = tax_rate * arv / price if reassessed else tax_rate
    if insurance_override is not None:
        annual_insurance = insurance_override
    rent_growth = a["RentGrowth Annual"]
    tax_growth = a["Tax Growth"]
    inflation = a["Inflation Annual"]
    appreciation = a["Appreciation Annual"]
    base_maint = base_rent * maint_rate
    # Closing, refinance and selling costs from the line items (Dec 4, 2026)
    if cd and not rent_during_rehab:
        loc = cd["location"]
        closing_pct = buy_costs(state, loc, price, hard_money_loan(price, hm_ltv), hm_rate,
                                cd["st_points"], None, None, short_term=True) / price

        def _refi_pct(loan):
            return refi_costs(state, loc, arv, loan, post_refi_rate, cd["lender_fees"],
                              cd["title_total"]) / loan
        if refi_closing:
            if refi_type == "Rate/Term" and rt_finance_costs is not False:
                # the loan pays its own costs: solve loan = payoff + costs(loan)
                pct = refi_cost_pct
                for _ in range(50):
                    ltv_rt = rate_term_ltv(arv, refi_ltv, price, hm_ltv, pct + max(points, 0) / 100)
                    new = _refi_pct(arv * ltv_rt)
                    if abs(new - pct) < 1e-12:
                        break
                    pct = new
                refi_cost_pct = new
            else:
                refi_cost_pct = _refi_pct(arv * refi_ltv)
        sale0 = sale_price_at_exit(arv, appreciation, years_held_post_refi(exit_year, refi_month))
        selling_pct = sell_costs(state, loc, sale0, cd["commission"], 1.0,
                                 exit_year, inflation) / sale0

    if refi_type not in ("Cash-Out", "Rate/Term"):
        raise ValueError(f"Unknown refi type: {refi_type}")
    if refi_type == "Rate/Term":
        # Rate/term: the new loan also pays the refinance costs and points
        # (Fannie Mae B2-1.3-02). Off on the v2 path so v2 parity still matches.
        if rt_finance_costs is None:
            rt_finance_costs = not rent_during_rehab
        share = refi_cost_pct + max(points, 0) / 100 if rt_finance_costs else 0.0
        refi_ltv = rate_term_ltv(arv, refi_ltv, price, hm_ltv, share)

    # --- loans + cash (v2 method: the stream already carries HM interest) ---
    hm = hard_money_loan(price, hm_ltv)
    rl = refi_loan(arv, refi_ltv)
    closing = price * closing_pct
    ci = brrr_cash_invested(price, rehab, closing, hm_ltv, hm, 0, 0, 0,
                            include_carrying=False)
    pulled = cash_pulled_out(arv, refi_ltv, price, hm_ltv)
    if points < 0:
        raise ValueError("Points cannot be negative")
    base_refi_debt = annual_debt_service(rl, post_refi_rate)
    points_cost = rl * points / 100
    post_refi_rate = post_refi_rate - points * point_rate_cut
    if post_refi_rate <= 0:
        raise ValueError("Too many points: the rate would drop to zero")
    monthly_saving = (base_refi_debt - annual_debt_service(rl, post_refi_rate)) / 12
    refi_cost = rl * refi_cost_pct
    pulled -= points_cost   # points are paid out of the refinance cash
    pulled -= refi_cost     # so are the refinance closing costs
    pulled = round(pulled, 2) + 0.0   # rate/term nets to exactly $0 (not 1e-11 or -0)
    left = cash_left_in_deal(ci, pulled)

    # --- monthly stream + IRR ---
    monthly,mrows = build_brrr_monthly_stream(
        purchase_price=price, rehab=rehab, hm_ltv=hm_ltv, hm_rate=hm_rate,
        refi_ltv=refi_ltv, refi_month=refi_month, post_refi_rate=post_refi_rate,
        arv=arv, appreciation_rate=appreciation, exit_year=exit_year,
        selling_pct=selling_pct, cash_invested_amt=ci, base_rent=base_rent,
        vacancy_rate=vacancy_rate, tax_rate=tax_rate,
        annual_insurance=annual_insurance, hoa=hoa, base_maint=base_maint,
        mgmt_rate=mgmt_rate, capex_rate=capex_rate, rent_growth=rent_growth,
        tax_growth=tax_growth, inflation=inflation,return_rows=True,
        rent_during_rehab=rent_during_rehab, tax_rate_after_refi=tax_rate_after,
        repair_months=repair_months,
    )
    monthly[refi_month] -= points_cost + refi_cost   # paid at the refinance
    for row in mrows:
        if row["month"] == refi_month:
            row["cash_out_at_refi"] -= points_cost + refi_cost
    # Months 1..repair_months: cash paid each month while repairing (Nov 24, 2026).
    # Short-term loan interest, and (empty property) tax + insurance + HOA.
    rm = refi_month if repair_months is None else repair_months
    repair_rows = [r for r in mrows if r["month"] <= rm]
    rehab_interest = sum(r["debt_service"] for r in repair_rows)
    rehab_carry = 0.0 if rent_during_rehab else -sum(r["noi"] for r in repair_rows)
    # Months repair_months+1..refi_month (Dec 10, 2026): rented, still on the
    # short-term loan. Rent after costs and the CapEx reserve, minus interest.
    wait_rows = [r for r in mrows if rm < r["month"] <= refi_month]
    wait_interest = sum(r["debt_service"] for r in wait_rows)
    wait_rent = sum(r["noi"] - r["capex_reserve"] for r in wait_rows)

    irr_value = brrr_irr(monthly)
    real_monthly = deflate(monthly, inflation, periods_per_year=12)
    real_irr = brrr_irr(real_monthly)
    post_refi_cf = sum(monthly[refi_month + 1: refi_month + 13])
    coc = post_refi_cf / left if left > 0 else None   # all cash out: no denominator

    # --- lender view: post-refi DSCR on Year-1 NOI (v2 B39 / B40) ---
    years = project(exit_year, base_rent, vacancy_rate, price, tax_rate_after,
                    annual_insurance, hoa, base_maint, mgmt_rate,
                    rent_growth, tax_growth, inflation)
    noi_y1 = years[0]["noi_annual"]
    y1 = years[0]
    capex_y1 = base_rent * 12 * capex_rate
    refi_pitia = pitia(annual_debt_service(rl, post_refi_rate),
                       y1["property_tax"], y1["insurance"], y1["hoa"])
    dscr = lender_dscr(base_rent, refi_pitia)     # rent / PITIA on the new loan
    dscr_res = post_refi_dscr_with_reserves(noi_y1, capex_y1, rl, post_refi_rate)

    # --- required rent on POST-REFI debt (v2 B35 wrongly uses purchase mortgage) ---
    refi_debt = annual_debt_service(rl, post_refi_rate)
    req_rent = required_rent(refi_debt, tax_rate_after, price, annual_insurance, hoa,
                             vacancy_rate, maint_rate, mgmt_rate, capex_rate)
    req_rent_lender = required_rent_lender(refi_pitia, dscr_min)
    cushion = base_rent - req_rent

    # --- exit ---
    sale = sale_price_at_exit(arv, appreciation,
                              years_held_post_refi(exit_year, refi_month))
    sched = build_brrr_schedule(hm, hm_rate, refi_month, rl, post_refi_rate,
                                exit_year * 12)
    balance = sched[-1]["balance"]
    net_sale = brrr_net_sale_proceeds(sale, brrr_selling_cost(sale, selling_pct),
                                      balance)

    v = verdict("BRRR", raw_irr=irr_value, cash_left=left, dscr=dscr,
                target_irr=target_irr, rent_cushion=cushion, dscr_min=dscr_min)

    return {
        "irr": irr_value,
        "cash_invested": ci,
        "cash_pulled_out": pulled,
        "cash_left": left,
        "post_refi_cash_flow": post_refi_cf,
        "cash_on_cash": coc,
        "dscr": dscr,
        "dscr_min": dscr_min,
        "pitia": refi_pitia,
        "pi_monthly": annual_debt_service(rl, post_refi_rate) / 12,
        "tax_monthly": y1["property_tax"],
        "insurance_monthly": y1["insurance"],
        "hoa_monthly": y1["hoa"],
        "dscr_with_reserves": dscr_res,
        "refi_type": refi_type,
        "refi_loan": rl,
        "refi_ltv_effective": refi_ltv,
        "required_rent": req_rent,
        "required_rent_lender": req_rent_lender,
        "rent_cushion": cushion,
        "sale_price": sale,
        "remaining_balance": balance,
        "net_sale_proceeds": net_sale,
        "equity_at_exit": sale - balance,
        "all_cash_out": is_all_cash_out(irr_value, left),
        "verdict": v,
        "cash_flow_table": brrr_yearly_table(mrows),
        "total_profit": sum(monthly),
        "real_irr": real_irr,
        "real_total_profit": sum(real_monthly),
        "inflation": inflation,
        "points_cost": points_cost,
        "refi_cost": refi_cost,
        "refi_cost_pct": refi_cost_pct,
        "price": price, "appreciation": appreciation,
        # pieces for the cost breakdown
        "hm_loan": hm,
        "down_payment": price - hm,
        "closing_costs": closing,
        "closing_pct": closing_pct,
        "rehab": rehab,
        "refi_month": refi_month,
        "rehab_interest": rehab_interest,
        "rehab_carry": rehab_carry,
        "repair_months": rm,
        "wait_interest": wait_interest,
        "wait_rent": wait_rent,
        "tax_reassessed": reassessed,
        "tax_after_refi_yr": price * tax_rate_after,
        # equity after the refi = value - new loan = cash left + value created
        "arv": arv,
        "equity_after_refi": arv - rl,
        "value_created": arv - (price + rehab + closing + refi_cost + points_cost),
        "rate_used": post_refi_rate,
        "monthly_saving": monthly_saving,
        "breakeven_months": points_cost / monthly_saving if monthly_saving > 0 else None,
    }

def analyze_flip(state, property_type, scenario,
                 price, rehab, arv, hm_ltv, hm_rate, hold_months, points_pct,
                 monthly_utilities, monthly_maint_security, target_margin,hoa_override=None,
                 tax_override=None, insurance_override=None, v2_method=False, cd=None):
    """
    Run the full Flip analysis for one deal. Uses only the Flip engine
    (flip.py) - single-exit model: no cash-flow stream, no DSCR, no IRR.
    """
    a = get_assumptions(state, property_type, "Flip", scenario)
    tax_rate = a["PropertyTaxRate Annual"]
    annual_insurance = a["Insurance Yearly"]
    monthly_hoa = a["HOA Monthly"]
    if hoa_override is not None:
        monthly_hoa = hoa_override
    if tax_override is not None:
        tax_rate = tax_override / price
    if insurance_override is not None:
        annual_insurance = insurance_override
    closing_pct = a["Closing Cost Buying"]
    selling_pct = a["SellingCost% Annual"]
    # Closing and selling costs from the line items (Dec 4, 2026); the short-term
    # loan's points stay on their own line, as before.
    if cd and not v2_method:
        hm0 = hard_money_loan(price, hm_ltv)
        closing_pct = buy_costs(state, cd["location"], price, hm0, hm_rate, 0.0, None, None,
                                short_term=True) / price
        selling_pct = sell_costs(state, cd["location"], arv, cd["commission"], hm0,
                                 hold_months / 12, a["Inflation Annual"]) / arv

    # --- project costs ---
    hm = hard_money_loan(price, hm_ltv)
    hm_int = hard_money_interest(hm, hm_rate, hold_months)
    points = hm_points(hm, points_pct)
    closing = buying_closing_costs(price, closing_pct)
    mhc = monthly_holding_cost(price, tax_rate, annual_insurance,
                               monthly_utilities, monthly_hoa, monthly_maint_security)
    thc = total_holding_cost(mhc, hold_months)
    sell = selling_cost(arv, selling_pct)
    tpc = total_project_cost(price, rehab, hm_int, points, closing, thc, sell)

    # --- returns ---
    profit = net_flip_profit(arv, tpc)
    # Cash you put in (Nov 25, 2026 fix): selling costs are paid out of the sale
    # money at closing, like the loan payoff, not from your pocket - so they are
    # left out. v2 (v2_method=True) counted them: total cost - loan.
    ci = flip_cash_invested(tpc, hm) if v2_method else flip_cash_invested(tpc - sell, hm)
    roi = roi_on_cash(profit, ci)
    aroi = annualized_roi(roi, hold_months)
    margin = profit_margin(profit, arv)

    # --- max offer ---
    mao = max_offer_mao(arv, target_margin, sell, rehab, thc, hm_int, points, closing)
    mao_70 = max_offer_seventy_pct(arv, rehab)

    v = verdict("Flip", net_profit=profit, margin=margin, target_margin=target_margin)

    return {
        "hm_loan": hm,
        "hm_interest": hm_int,
        "hm_points": points,
        "closing_costs": closing,
        "monthly_holding": mhc,
        "total_holding": thc,
        "selling_cost": sell,
        "total_project_cost": tpc,
        "net_profit": profit,
        "cash_invested": ci,
        "roi_on_cash": roi,
        "annualized_roi": aroi,
        "profit_margin": margin,
        "max_offer_mao": mao,
        "max_offer_70pct": mao_70,
        "over_under_mao": over_under_max_offer(price, mao),
        "verdict": v,
        # pieces for the cost breakdown
        "down_payment": price - hm,
        "tax_monthly": price * tax_rate / 12,
        "insurance_monthly": annual_insurance / 12,
        "hoa_monthly": monthly_hoa,
        "utilities_monthly": monthly_utilities,
        "upkeep_monthly": monthly_maint_security,
        "closing_pct": closing_pct, "selling_pct": selling_pct,
        "inflation": a["Inflation Annual"],
        "cash_back_at_sale": arv - sell - hm,
    }


def _add_apr(result, loan, lender_fees):
    """Estimated APR on the long-term loan (Rental: purchase loan; BRRR: the
    refinance loan). Display only - returns already count lender fees inside
    the closing cost estimate, so nothing here changes the cash flows."""
    result["lender_fees"] = lender_fees
    result["apr"] = estimated_apr(loan, result["rate_used"],
                                  result["points_cost"] + lender_fees)
    return result


def analyze_deal(model, **inputs):
    """
    Single entry point for the UI. Routes to each model's own orchestrator -
    inputs differ by model, so each analyze_* function declares its own.
    """

    if model not in ("Rental", "BRRR", "Flip"):
        raise ValueError(f"Unknown model: {model}")
    overrides = inputs.pop("overrides", None)
    # Pin property-tax growth (used to keep results checked before the Nov 29,
    # 2026 change, when tax growth became the state-law formula).
    if model == "Flip":     # Flip: tax stays on the purchase price while fixing
        inputs.pop("tax_reassess", None)
        inputs.pop("major_rehab", None)
    tg = inputs.pop("tax_growth_override", None)
    if tg is not None:
        if model == "BRRR":
            inputs["tax_growth_override"] = tg
        elif model == "Rental":
            overrides = {**(overrides or {}), "Tax Growth": tg}
    hoa_override = inputs.pop("hoa_override", None)
    if hoa_override is not None and hoa_override < 0:
        raise ValueError("HOA override cannot be negative")
    extra = {}
    for key, label in (("tax_override", "Property tax / yr"),
                       ("insurance_override", "Insurance / yr")):
        v = inputs.pop(key, None)
        if v is not None:
            if v < 0:
                raise ValueError(f"{label} can't be negative.")
            extra[key] = v
    if model in ("Rental", "BRRR"):
        dscr_min = inputs.pop("dscr_min", DSCR_LENDER_MIN)
        if dscr_min <= 0:
            raise ValueError("Minimum DSCR must be more than 0.")
        extra["dscr_min"] = dscr_min
    else:
        inputs.pop("dscr_min", None)
    typed_fees = inputs.pop("lender_fees", None)
    if typed_fees is not None and typed_fees < 0:
        raise ValueError("Lender fees can't be negative.")
    # Line-item closing costs (Dec 4, 2026); cd_costs=False keeps the flat %
    # (used to pin results checked before this change).
    cd = None
    if inputs.pop("cd_costs", True):
        cd = dict(location=inputs.pop("location", None),
                  commission=inputs.pop("commission_pct", 5.0),
                  title_total=inputs.pop("title_total", None),
                  st_points=inputs.pop("st_points", 2.0),
                  lender_fees=typed_fees)
        for k, v in (("commission", cd["commission"]), ("title_total", cd["title_total"] or 0),
                     ("st_points", cd["st_points"])):
            if v < 0:
                raise ValueError(f"{k} can't be negative.")
    else:
        for k in ("location", "commission_pct", "title_total", "st_points"):
            inputs.pop(k, None)
    # APR counts the lender's fees: typed, else the sample fee when line items are on
    if typed_fees is not None:
        lender_fees = typed_fees
    elif cd:
        lender_fees = FEES[inputs["state"]]["lender_fees"]
    else:
        lender_fees = 0.0
    if overrides and model != "Rental":
        raise ValueError("Assumption overrides are Rental-only for now")
    validate_inputs(model, inputs)


    if model == "Rental":
        r = analyze_rental(**inputs, overrides=overrides,hoa_override=hoa_override, cd=cd, **extra)
        return _add_apr(r, r["loan_amount"], lender_fees)
    if model == "BRRR":
        r = analyze_brrr(**inputs,hoa_override=hoa_override, cd=cd, **extra)
        return _add_apr(r, r["refi_loan"], lender_fees)
    if model == "Flip":
        return analyze_flip(**inputs,hoa_override=hoa_override, cd=cd, **extra)
    raise ValueError(f"Unknown model: {model}")

# --- Full Rental parity check against the v2 reference deal ---
if __name__ == "__main__":
    result = analyze_deal(
        state="Illinois", property_type="Townhouse",
        model="Rental", scenario="Conservative",
        price=250000, down_pct=0.30, annual_rate=0.078, rehab=28000,
        base_rent=2750, exit_year=5, target_irr=0.15,
    )   
    print("=== FULL RENTAL PARITY CHECK (Illinois/Townhouse/Rental/Conservative) ===\n")
    print(f"IRR:            {result['irr']*100:>8.2f}%    (v2: -5.14%; v3 -5.39% w/ documented upgrades)")
    print(f"Cash-on-cash:   {result['cash_on_cash']*100:>8.2f}%    (v2: -0.04%)")
    print(f"Min DSCR:       {result['min_dscr']:>8.2f}     (v2: 1.05)")
    print(f"Required rent:  ${result['required_rent']:>10,.2f} (v2: $3,296.52)")
    print(f"Rent cushion:   ${result['rent_cushion']:>10,.2f} (v2: -$546.52)")
    print(f"Verdict:        {result['verdict']:>10}   (v2: REJECT)")


        # --- Bad model must fail loudly ---
    try:
        analyze_deal(model="Condo")
        print("\nROUTER FAILED: unknown model accepted")
    except ValueError as e:
        print(f"\nBad model caught: {e}")


        # --- BRRR parity check (CA/Townhouse/BRRR/Base, $650K/$800K) ---
    b = analyze_deal(model="BRRR", state="California", property_type="Townhouse",
                     scenario="Base", price=650000, rehab=25000, base_rent=4500,
                     exit_year=5, target_irr=0.13, arv=800000, hm_ltv=0.85,
                     hm_rate=0.12, refi_ltv=0.75, refi_month=6, post_refi_rate=0.09)
    print("\n=== FULL BRRR PARITY CHECK (California/Townhouse/BRRR/Base) ===\n")
    print(f"IRR:              {b['irr']*100:.2f}%   (v2: 7.42%; v3 7.40% documented)")
    print(f"Cash invested:    ${b['cash_invested']:,.2f}   (v2: $140,375.00)")
    print(f"Cash pulled out:  ${b['cash_pulled_out']:,.2f}   (v2: $47,500.00)")
    print(f"Cash left:        ${b['cash_left']:,.2f}   (v2: $92,875.00)")
    print(f"Post-refi CF:     ${b['post_refi_cash_flow']:,.2f}   (v2: -$29,850.95; v3 -$29,937.35 documented)")
    print(f"Cash-on-cash:     {b['cash_on_cash']*100:.2f}%   (v2: -32.14%; v3 -32.23% documented)")
    print(f"DSCR:             {b['dscr']:.3f}   (v2: 0.528)")
    print(f"DSCR w/ reserves: {b['dscr_with_reserves']:.3f}   (v2: 0.472)")
    print(f"Required rent:    ${b['required_rent']:,.2f}   (v2: $7,420.79 - v2 uses purchase loan)")
    print(f"Rent cushion:     ${b['rent_cushion']:,.2f}")
    print(f"Sale price:       ${b['sale_price']:,.2f}   (v2: $954,421.06)")
    print(f"Equity at exit:   ${b['equity_at_exit']:,.2f}   (v2: $375,653.71; v3 $376,140.69 B34 fix)")
    print(f"Verdict:          {b['verdict']}   (v2: HARD REJECT)")


    # --- Flip parity check (CA/Townhouse/Flip/Base, $650K/$800K) ---
    f = analyze_deal(model="Flip", state="California", property_type="Townhouse",
                     scenario="Base", price=650000, rehab=25000, arv=800000,
                     hm_ltv=0.85, hm_rate=0.12, hold_months=5, points_pct=0.02,
                     monthly_utilities=150.00, monthly_maint_security=150.00,
                     target_margin=0.13)
    print("\n=== FULL FLIP PARITY CHECK (California/Townhouse/Flip/Base) ===\n")
    print(f"HM loan:          ${f['hm_loan']:,.2f}   (v2: $552,500.00)")
    print(f"HM interest:      ${f['hm_interest']:,.2f}   (v2: $27,625.00)")
    print(f"HM points:        ${f['hm_points']:,.2f}   (v2: $11,050.00)")
    print(f"Closing costs:    ${f['closing_costs']:,.2f}   (v2: $17,875.00)")
    print(f"Monthly holding:  ${f['monthly_holding']:,.2f}   (v2: $1,347.92)")
    print(f"Total holding:    ${f['total_holding']:,.2f}   (v2: $6,739.58)")
    print(f"Selling cost:     ${f['selling_cost']:,.2f}   (v2: $52,000.00)")
    print(f"Total cost:       ${f['total_project_cost']:,.2f}   (v2: $790,289.58)")
    print(f"Net profit:       ${f['net_profit']:,.2f}   (v2: $9,710.42)")
    print(f"Cash invested:    ${f['cash_invested']:,.2f}   (v2: $237,789.58)")
    print(f"ROI on cash:      {f['roi_on_cash']:.2%}   (v2: 4.08%)")
    print(f"Annualized ROI:   {f['annualized_roi']:.2%}   (v2: 9.80%)")
    print(f"Profit margin:    {f['profit_margin']:.2%}   (v2: 1.21%)")
    print(f"Max Offer (MAO):  ${f['max_offer_mao']:,.2f}   (v2: $555,710.42)")
    print(f"Max Offer (70%):  ${f['max_offer_70pct']:,.2f}   (v2: $535,000.00)")
    print(f"Over/(Under):     ${f['over_under_mao']:,.2f}   (v2: $94,289.58)")
    print(f"Verdict:          {f['verdict']}   (v2: REJECT)")