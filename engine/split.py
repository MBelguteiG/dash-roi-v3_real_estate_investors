"""
Where the profit comes from (Dec 1, 2026): yearly cash flow vs the sale.
total_profit = sum of yearly cash flow + (sale proceeds + refinance cash - cash in)
"""


def profit_split(result):
    t = result.get("cash_flow_table") or []
    if not t:
        return None
    cash_flow = sum(y["cash_flow"] for y in t)
    refi_cash = sum(y.get("cash_out_at_refi", 0) for y in t)
    sale = sum(y.get("sale_proceeds", 0) for y in t)
    cash_in = result.get("cash_invested", result.get("cash_in", 0))
    return {
        "cash_flow": cash_flow,
        "sale_part": sale + refi_cash - cash_in,
        "total": cash_flow + sale + refi_cash - cash_in,
        "all_negative": all(y["cash_flow"] < 0 for y in t),
    }
