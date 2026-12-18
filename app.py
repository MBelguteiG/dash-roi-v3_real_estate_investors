import math
from datetime import date
import streamlit as st

from engine.analyze import analyze_deal
from engine.solvers import max_price_irr, max_price_dscr, max_price_all_cash_out
from engine.verdict import approval_likelihood
from engine.split import profit_split
from engine.returns import (rental_returns, brrr_returns, rental_schedule, brrr_schedule,
                            flip_schedule, by_year, year0_breakdown)
from engine.closing import (purchase_cd, refinance_cd, sale_cd, locations_for, FEES,
                            cash_to_close,
                            LOCATIONS)
from engine import agency
from engine.seasoning import cash_out_wait
import plotly.graph_objects as go
import pandas as pd
from engine.sensitivity import two_way_irr, tornado_irr, brrr_tornado_irr
from engine.assumptions import get_assumptions

from i18n import tr, LANG_NAMES, mn_ord
import share




st.set_page_config(page_title="Dash ROI Pro v3", layout="wide")

st.markdown(
    """<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    /* the hidden tap-helper frame for the ? pop-ups takes no space */
    .stElementContainer:has(iframe[srcdoc*="__dashTips"]) {display:none;}
    [data-testid="stAppViewContainer"] *:not([data-testid="stIconMaterial"]) {
            font-family: 'Inter', sans-serif !important;
    }
    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] * {
        white-space: normal !important;
        overflow: visible !important;
        text-overflow: clip !important;
    }
    /* Help (?) pop-ups: same font as the page, fit the screen (Nov 30, 2026) */
    [data-testid="stTooltipContent"], [data-testid="stTooltipContent"] * {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.85rem !important;
        line-height: 1.45 !important;
    }
    [data-testid="stTooltipContent"] {
        max-width: min(420px, 92vw) !important;
    }
    [data-testid="stTooltipHoverTarget"] { cursor: pointer; }
    /* the hidden helper frame for the script above takes no space */
    iframe[height="0"] { display: block; }
    [data-testid="stElementContainer"]:has(> iframe[height="0"]),
    .element-container:has(iframe[height="0"]) { display: none !important; }
    /* Phone layout (Nov 30, 2026): two boxes per row instead of one,
       smaller tiles, less empty space at the top */
    @media (max-width: 640px) {
        .block-container, [data-testid="stMainBlockContainer"] {
            padding: 1rem 0.75rem 2rem 0.75rem !important;
        }
        [data-testid="stHorizontalBlock"] {
            flex-wrap: wrap !important;
            gap: 0.5rem !important;
        }
        [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
            flex: 1 1 calc(50% - 0.25rem) !important;
            width: calc(50% - 0.25rem) !important;
            min-width: calc(50% - 0.25rem) !important;
        }
        /* Full width: the header (title, strategy, scenario, language),
           text sections, alerts and tables */
        [data-testid="stHorizontalBlock"]:has([data-testid="stButtonGroup"]) > [data-testid="stColumn"],
        [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:has(h1, h3, [data-testid="stAlert"], table) {
            flex: 1 1 100% !important;
            width: 100% !important;
            min-width: 100% !important;
        }
        [data-testid="stMetricValue"], [data-testid="stMetricValue"] * {
            font-size: 1.35rem !important;
        }
        [data-testid="stMetricLabel"] p { font-size: 0.8rem !important; }
        [data-testid="stCaptionContainer"] { font-size: 0.75rem !important; }
        [data-testid="stWidgetLabel"] p { font-size: 0.85rem !important; }
        [data-testid="stNumberInputField"] { font-size: 0.95rem !important; }
        /* On a phone you type numbers, so hide the - / + buttons to make room */
        [data-testid="stNumberInputStepDown"], [data-testid="stNumberInputStepUp"] {
            display: none !important;
        }
        h1 { font-size: 1.6rem !important; }
        h4 { font-size: 1.1rem !important; }
        [data-testid="stPopover"] button p { font-size: 0.8rem !important; }
    }
    /* loan schedule: the yearly table fills its half of the page */
    /* refinance waiting-period warning: smaller text, tighter lines */
    .st-key-refi_warn [data-testid="stAlert"] p,
    .st-key-refi_warn [data-testid="stAlert"] li {font-size: 0.875rem; line-height: 1.45;
        margin-bottom: 0.25rem;}
    .st-key-refi_warn [data-testid="stAlert"] ul {margin-bottom: 0;}
    .st-key-sch_year table, .st-key-ret_left table,
    .st-key-ret_right table {width: 100%;}
    /* closing costs: every table fills its column (Dec 10, 2026) */
    .st-key-cd_wrap table {width: 100%;}
    .cdt {width: 100%; border-collapse: collapse; font-size: 0.9rem; margin-bottom: 0.75rem;}
    .cdt td, .cdt th {padding: 6px 12px; border: none; border-bottom: 1px solid #e6e8eb;}
    .cdt th {font-weight: 600; text-align: right; background: #f4f6f9;}
    .cdt th:first-child {text-align: left;}
    .cdt td.n {text-align: right; white-space: nowrap; width: 1%;}
    .cdt tr.sec td {background: #f4f6f9; font-weight: 600;}
    .cdt tr.ln td:first-child {padding-left: 28px;}
    .cds {max-width: 900px;}
    .cds td.n {width: 18%;}
    .ctc tr.sec td {line-height: 1.35;}
    .cdt tr.tot td {font-weight: 700; border-top: 2px solid #31333f; border-bottom: none;}
    </style>""",
    unsafe_allow_html=True,
)


# Help (?) pop-ups on phones (Nov 30, 2026). Streamlit opens them on mouse
# hover, which iPhone Safari doesn't send on a tap. This small script opens the
# pop-up when a ? is tapped and closes it when you tap anywhere else.
st.iframe("""<script>
const d = window.parent.document;
if (!d.__dashTips) {
  d.__dashTips = true;
  const sel = '[data-testid="stTooltipHoverTarget"]';
  let open = null;
  const close = () => {
    if (open) {
      const o = {bubbles: true, relatedTarget: d.body, pointerType: 'mouse'};
      open.dispatchEvent(new PointerEvent('pointerout', o));
      open.dispatchEvent(new PointerEvent('pointerleave', {...o, bubbles: false}));
      open.dispatchEvent(new MouseEvent('mouseout', o));
      open.dispatchEvent(new MouseEvent('mouseleave', {...o, bubbles: false}));
      open = null;
    }
  };
  d.addEventListener('touchend', (e) => {
    const t = e.target.closest ? e.target.closest(sel) : null;
    if (!t) { close(); return; }
    e.preventDefault();
    if (open === t) { close(); return; }
    close();
    const o = {bubbles: true, relatedTarget: null, pointerType: 'mouse'};
    t.dispatchEvent(new PointerEvent('pointerover', o));
    t.dispatchEvent(new PointerEvent('pointerenter', {...o, bubbles: false}));
    t.dispatchEvent(new MouseEvent('mouseover', o));
    t.dispatchEvent(new MouseEvent('mouseenter', {...o, bubbles: false}));
    open = t;
  }, {passive: false});
}
</script>""", height="content")


def money(x):
    return f"-${abs(x):,.0f}" if x < 0 else f"${x:,.0f}"


def ratio(x):
    """DSCR shown cut (not rounded) to 3 decimals, so 0.9998 shows 0.999x,
    never 1.000x while the lender check says below 1.00."""
    return f"{math.floor(x * 1000 + 1e-9) / 1000:.3f}"


def rent_needed(x):
    """Rent the lender needs, rounded UP to the next dollar, so typing the
    shown amount always reaches the minimum."""
    return money(math.ceil(x - 1e-9))


def money2(x):
    return f"-${abs(x):,.2f}" if x < 0 else f"${x:,.2f}"


def verdict_tile(col, verdict, label, shown, reason=None):
    if "REJECT" in verdict:
        bg = "#8A1C12"
    elif verdict == "NEGOTIATE":
        bg = "#B45309"
    else:
        bg = "#1E7A4C"
    col.markdown(
        f'<div style="background:{bg};color:#FFFFFF;border-radius:10px;'
        f'padding:14px 18px"><div style="font-size:13px;letter-spacing:0.08em;'
        f'text-transform:uppercase">{label}</div>'
        f'<div style="font-size:24px;font-weight:700">{shown}</div>'
        + (f'<div style="font-size:13px;margin-top:4px;opacity:0.9">{reason}</div>'
           if reason else "") + '</div>',
        unsafe_allow_html=True)


def tile(col, label, value, caption):
    with col.container(border=True):
        st.metric(label, value)
        st.caption(caption.replace("$", "\\$"))


def check(text, ok):
    if ok:
        st.success(text)
    else:
        st.error(text)

def driver_note(rows, base, names):
    top = next((r for r in rows if not r.get("all_cash_out")), None)
    if top is None:
        return
    name = var_name(top["variable"]).lower()
    lo, hi = sorted((top["low"], top["high"]))
    st.markdown(T("s_driver", name=name, lo=f"{lo:.2%}", hi=f"{hi:.2%}", base=f"{base:.2%}"))

def pct_txt(v):
    """0.0675 -> '6.75%', 0.02 -> '2%'."""
    return f"{v * 100:.2f}".rstrip("0").rstrip(".") + "%"


def tested_txt(r, v):
    return money(v) if r["unit"] == "$" else pct_txt(v)


def tornado_chart(names, rows, base, height):
    """Each row is labelled with the input values tested (low - high), and the
    hover shows the exact value behind each bar end and its yearly return."""
    labels = [f"{n}<br><span style='font-size:11px;color:#6B7280'>"
              f"{tested_txt(r, r['low_value'])} – {tested_txt(r, r['high_value'])}</span>"
              for n, r in zip(names, rows)]
    fig = go.Figure()
    for label, pick, colour in ((T("s_helps"), max, "#2a78d6"),
                                (T("s_hurts"), min, "#A0AEC0")):
        values, data = [], []
        for n, r in zip(names, rows):
            v = pick(r["low"], r["high"])
            used = r["low_value"] if v == r["low"] else r["high_value"]
            values.append(v)
            data.append((v, tested_txt(r, used), n))
        fig.add_trace(go.Bar(
            name=label, y=labels, orientation="h",
            x=[v - base for v in values], base=[base] * len(values),
            marker_color=colour, customdata=data,
            hovertemplate=T("s_hover"),
        ))
    fig.add_vline(x=base, line_dash="dot", line_color="#4A5568",
                  annotation_text=T("s_line", base=f"{base:.2%}"),
                  annotation_position="top")
    fig.update_layout(
        title=T("s_title", base=f"{base:.2%}"),
        barmode="overlay", height=height,
        font={"family": "Inter, sans-serif"},   # same font the page uses, so labels fit
        xaxis={"title": T("t_return"), "tickformat": ".1%"},
        yaxis={"type": "category", "autorange": "reversed", "automargin": True},
        legend={"orientation": "h", "y": -0.22, "x": 0, "entrywidth": 190},
        margin={"t": 50, "l": 10, "r": 10, "b": 10},
        plot_bgcolor="#FFFFFF",
    )
    return fig


PLAIN = {"ARV": "Value after repairs", "Rehab": "Repair budget",
         "Refi LTV": "New loan % of value", "Post-refi rate": "New loan rate",
         "Rate": "Loan rate", "Interest rate": "Loan rate",
         "Vacancy": "Empty months", "Rent growth": "Rent increases",
         "Appreciation": "Home value growth",
         "Vacancy rate": "Empty months", "Rehab cost": "Repair budget"}


def var_name(v):
    """Chart row name: engine name -> plain English -> chosen language."""
    en = PLAIN.get(v, v)
    return T("var_" + en, default=en)

# Shared link (Dec 18, 2026): a link with the deal in the page address opens
# that deal. Read once per visit, before any box is drawn.
if "_link_read" not in st.session_state:
    st.session_state["_link_read"] = True
    got = share.decode(st.query_params, locations_for)
    m_ = got.get("model", "Rental")
    for k, name in (("model", "model"), ("scenario", "scenario"), ("lang", "lang"),
                    ("state_val", "state"), ("ptype_val", "ptype"),
                    ("refi_val", "refi"), ("major_val", "major")):
        if name in got:
            st.session_state[k] = got[name]
    if "location" in got:
        st.session_state["cdloc_" + got.get("state", "Illinois")] = got["location"]
    if "close" in got:
        st.session_state[f"{m_}_close_day"] = got["close"]
    for name, v in got["numbers"].items():
        st.session_state[f"{m_}_{name}"] = v

# Top bar: name, model, scenario, language
# (defaults sit in session state, so a shared link can set them without a warning)
st.session_state.setdefault("lang", "en")
st.session_state.setdefault("model", "Rental")
st.session_state.setdefault("scenario", "Base")
left, mid, right, lang_col = st.columns([2, 2, 3, 1.5])
lang = lang_col.segmented_control(
    "Language", ["en", "mn"], format_func=lambda k: LANG_NAMES[k],
    label_visibility="collapsed", key="lang") or "en"
T = tr(lang)
left.markdown("### Dash ROI Pro")
model = mid.segmented_control(
    T("strategy"), ["Rental", "BRRR", "Flip"], format_func=lambda m: T("model_" + m),
    key="model") or "Rental"
scenario = right.segmented_control(
    T("scenario"), ["Conservative", "Base", "Aggressive"], format_func=lambda s: T("sc_" + s),
    key="scenario") or "Base"
qs_col, share_col = st.columns([5, 1])
with qs_col.expander(T("quick_start")):
    st.markdown(T("quick_body"))


def K(name):
    """Widget key per model, so values survive a language switch."""
    return f"{model}_{name}"


# Input strip. Every deal box starts EMPTY (RESPA: no pre-filled example deal);
# the numbers appear once the user has typed all of them.
REQ = []


def num(col, label, **kw):
    """Deal input that starts empty and must be filled in."""
    v = col.number_input(T(label), value=None, placeholder="0", **kw)
    REQ.append((T(label), v))
    return v


def missing():
    return [label for label, v in REQ if v is None]


opt = {}
with st.container(border=True):
    cols = st.columns(9)
    c = [cols[0]] + cols[2:]     # cols[1] is the city, right after the state
    STATES = ["Illinois", "California"]
    TYPES = ["SFH", "Condo", "Townhouse", "Duplex"]
    state = c[0].selectbox(T("state"), STATES,
                           index=STATES.index(st.session_state.get("state_val", "Illinois")),
                           format_func=lambda s: T("st_" + s), key=f"state_{lang}")
    property_type = c[1].selectbox(T("type"), TYPES,
                                   index=TYPES.index(st.session_state.get("ptype_val", "SFH")),
                                   format_func=lambda p: T("pt_" + p), key=f"ptype_{lang}")
    st.session_state["state_val"] = state
    # City (Dec 1, 2026): sets city transfer tax and local custom for closing costs
    locs = locations_for(state)
    loc_key = f"cdloc_{state}"
    location = cols[1].selectbox(
        T("cd_location"), locs, index=locs.index(st.session_state.get(loc_key, locs[-1])),
        format_func=lambda k: T("cd_loc_other") if k.startswith("Other") else k,
        help=T("h_cd_location"), key=f"{loc_key}_{lang}")
    st.session_state[loc_key] = location
    st.session_state["ptype_val"] = property_type
    if model == "Rental":
        price = num(c[2], "price", step=5000,
                                  help=T("h_price"), key=K("price"))
        down_pct = num(c[3], "down", step=1.0,
                                     help=T("h_down"), key=K("down"))
        rate = num(c[4], "rate", step=0.125, format="%.3f",
                                 help=T("h_rate"), key=K("rate"))
        rent = num(c[5], "rent", step=50,
                                 help=T("h_rent"), key=K("rent"))
        exit_year = num(c[6], "years", min_value=1, step=1,
                                      help=T("h_years"), key=K("years"))
        target = num(c[7], "goal", step=0.5,
                                   help=T("h_goal"), key=K("goal"))
        deal = None if missing() else dict(model="Rental", state=state, property_type=property_type,
                    scenario=scenario, price=price, down_pct=down_pct / 100,
                    annual_rate=rate / 100, rehab=0, base_rent=rent,
                    exit_year=exit_year, target_irr=target / 100)
    elif model == "BRRR":
        price = num(c[2], "price", step=5000,
                                  help=T("h_price_before"), key=K("price"))
        rehab = num(c[3], "rehab", step=1000,
                                  help=T("h_rehab"), key=K("rehab"))
        arv = num(c[4], "arv", step=5000,
                                help=T("h_arv"), key=K("arv"))
        rent = num(c[5], "rent", step=50,
                                 help=T("h_rent_brrr"), key=K("rent"))
        exit_year = num(c[6], "years", min_value=1, step=1,
                                      help=T("h_years"), key=K("years"))
        target = num(c[7], "goal", step=0.5,
                                   help=T("h_goal"), key=K("goal"))
        d = st.columns([1, 1, 1, 1, 1, 1, 1, 2])
        hm_ltv = num(d[0], "hm_ltv", step=1.0,
                                   help=T("h_hm_ltv"), key=K("hm_ltv"))
        hm_rate = num(d[1], "hm_rate", step=0.25,
                                    help=T("h_hm_rate"), key=K("hm_rate"))
        # Repair months (Dec 10, 2026): rent starts when repairs finish, which
        # can be before the refinance (e.g. repairs 4 months, refinance at 12).
        repair_months = num(d[2], "repair_months", min_value=0, step=1,
                            help=T("h_repair_months"), key=K("repair_months"))
        refi_month = num(d[3], "refi_month", min_value=1, step=1,
                                       help=T("h_refi_month"), key=K("refi_month"))
        refi_ltv = num(d[4], "refi_ltv", step=1.0,
                                     help=T("h_refi_ltv"), key=K("refi_ltv"))
        post_rate = num(d[5], "post_rate", step=0.125,
                                      help=T("h_post_rate"), key=K("post_rate"))
        REFI = ["Cash-Out", "Rate/Term"]
        refi_type = d[6].selectbox(T("refi_type"), REFI,
                                   index=REFI.index(st.session_state.get("refi_val", "Cash-Out")),
                                   format_func=lambda r: T("rt_" + r),
                                   help=T("h_refi_type"), key=f"refi_{lang}")
        st.session_state["refi_val"] = refi_type
        if state == "California":
            major_rehab = d[7].checkbox(T("major_rehab"), help=T("h_major_rehab"),
                                        key=f"{K('major')}_{lang}",
                                        value=st.session_state.get("major_val", False))
            st.session_state["major_val"] = major_rehab
        else:
            major_rehab = False
            d[7].caption(T("il_reassess"))
        deal = None if missing() else dict(model="BRRR", state=state, property_type=property_type,
                    scenario=scenario, price=price, rehab=rehab,
                    base_rent=rent, exit_year=exit_year,
                    target_irr=target / 100, arv=arv, hm_ltv=hm_ltv / 100,
                    hm_rate=hm_rate / 100, refi_ltv=refi_ltv / 100,
                    refi_month=refi_month, post_refi_rate=post_rate / 100,
                    refi_type=refi_type, major_rehab=major_rehab,
                    repair_months=repair_months)
    else:
        price = num(c[2], "price", step=5000,
                                  help=T("h_price_before"), key=K("price"))
        rehab = num(c[3], "rehab", step=1000,
                                  help=T("h_rehab"), key=K("rehab"))
        arv = num(c[4], "arv_flip", step=5000,
                                help=T("h_arv_flip"), key=K("arv"))
        hold = num(c[5], "hold", min_value=1, step=1,
                                 help=T("h_hold"), key=K("hold"))
        target = num(c[6], "profit_goal", step=0.5,
                                   help=T("h_profit_goal"), key=K("goal"))
        d = st.columns([1, 1, 1, 1, 1, 3])
        hm_ltv = num(d[0], "hm_ltv", step=1.0,
                                   help=T("h_hm_ltv"), key=K("hm_ltv"))
        hm_rate = num(d[1], "hm_rate", step=0.25,
                                    help=T("h_hm_rate"), key=K("hm_rate"))
        points = num(d[2], "lender_fee", step=0.25,
                                   help=T("h_lender_fee"), key=K("lender_fee"))
        utilities = num(d[3], "utilities", step=25,
                                      help=T("h_utilities"), key=K("utilities"))
        maint = num(d[4], "upkeep", step=25,
                                  help=T("h_upkeep"), key=K("upkeep"))
        deal = None if missing() else dict(model="Flip", state=state, property_type=property_type,
                    scenario=scenario, price=price, rehab=rehab, arv=arv,
                    hm_ltv=hm_ltv / 100, hm_rate=hm_rate / 100,
                    hold_months=hold, points_pct=points / 100,
                    monthly_utilities=utilities,
                    monthly_maint_security=maint,
                    target_margin=target / 100)
    defaults = get_assumptions(state, property_type, model, scenario)
    default_hoa = defaults["HOA Monthly"]
    h = st.columns([1, 1, 1, 1, 1, 1, 2])
    hoa_in = h[0].number_input(
        T("hoa"), value=None, min_value=0.0, step=25.0,
        placeholder=T("hoa_default", x=money(default_hoa)),
        help=T("h_hoa"), key=K("hoa"))
    if hoa_in is not None:
        opt["hoa_override"] = hoa_in
    tax_in = h[2].number_input(
        T("tax_yr"), value=None, min_value=0.0, step=100.0,
        placeholder=money((price or 0) * defaults["PropertyTaxRate Annual"]),
        help=T("h_tax_yr"), key=K("tax_yr"))
    if tax_in is not None:
        opt["tax_override"] = tax_in
    ins_in = h[3].number_input(
        T("ins_yr"), value=None, min_value=0.0, step=100.0,
        placeholder=money(defaults["Insurance Yearly"]),
        help=T("h_ins_yr"), key=K("ins_yr"))
    if ins_in is not None:
        opt["insurance_override"] = ins_in
    dscr_min = 1.00   # Flip has no DSCR; kept so shared text calls work
    if model in ("Rental", "BRRR"):
        st.session_state.setdefault(K("points"), 0.0)
        st.session_state.setdefault(K("dscr_min"), 1.00)
        buy_pts = h[1].number_input(
            T("points"), min_value=0.0, max_value=4.0,
            step=0.5, help=T("h_points"), key=K("points"))
        opt["points"] = buy_pts
        dscr_min = h[4].number_input(
            T("dscr_min"), min_value=0.50, max_value=2.00, step=0.05,
            format="%.2f", help=T("h_dscr_min"), key=K("dscr_min"))
        opt["dscr_min"] = dscr_min
        fees_in = h[5].number_input(
            T("fees"), value=None, min_value=0.0, step=100.0,
            placeholder=T("cd_sample", x=money(FEES[state]["lender_fees"])),
            help=T("h_fees"), key=K("fees"))
        if fees_in is not None:
            opt["lender_fees"] = fees_in
    # Closing-cost inputs (Dec 4, 2026): they drive the results, so they sit with
    # the other inputs (the Closing costs tab shows every line).
    g = st.columns([1, 1, 1, 1, 1, 1, 2])
    opt["location"] = location
    st.session_state.setdefault(K("commission"), 5.0)
    opt["commission_pct"] = g[0].number_input(
        T("cd_commission_in"), min_value=0.0, max_value=10.0, step=0.5,
        help=T("h_cd_commission"), key=K("commission"))
    if model in ("Rental", "BRRR"):
        title_in = g[1].number_input(
            T("cd_title_in"), value=None, min_value=0.0, step=100.0,
            placeholder=T("cd_title_ph"), help=T("h_cd_title_in"), key=K("title_total"))
        if title_in is not None:
            opt["title_total"] = title_in
    if model == "BRRR":
        st.session_state.setdefault(K("st_points"), 2.0)
        opt["st_points"] = g[2].number_input(
            T("cd_st_points"), min_value=0.0, max_value=5.0, step=0.5,
            help=T("h_cd_st_points"), key=K("st_points"))


# Keep the deal in the page address, so the address itself is the share link
# and a page refresh keeps the numbers (Dec 18, 2026).
_close = st.session_state.get(K("close_day"))
link_params = share.encode(
    model, scenario, lang, state, property_type, location=location,
    refi=st.session_state.get("refi_val"), major=st.session_state.get("major_val"),
    close=_close if _close and _close != date.today() else None,
    numbers={n: st.session_state.get(K(n)) for n in share.NUMBERS})
if dict(st.query_params) != link_params:
    st.query_params.from_dict(link_params)
with share_col.popover(T("share_btn"), icon=":material/link:", width="stretch"):
    st.markdown(T("share_how"))
    st.code(share.link(st.context.url, link_params), language=None, wrap_lines=True)
    st.caption(T("share_note"))
    if st.button(T("share_clear"), key="share_clear"):
        for k in [k for k in st.session_state if k.startswith(f"{model}_")]:
            del st.session_state[k]
        st.query_params.clear()
        st.rerun()


if missing():
    st.info("**" + T("start_title") + "**\n\n" + T("start_note") + "\n\n"
            + T("start_missing", x=", ".join(missing())))
    st.divider()
    st.caption(T("disclaimer"))
    st.stop()
deal.update(opt)

try:
    result = analyze_deal(**deal)
except (ValueError, ZeroDivisionError) as e:
    st.error(f"{e} Fix that box above and the numbers will update.")
    st.stop()
verdict = result["verdict"]

# Headline tiles
t = st.columns(5)
# Say why when the lender test is what rejects the deal (Nov 24, 2026)
lender_d = {"Rental": "min_dscr", "BRRR": "dscr"}.get(model)
v_reason = None
if verdict == "HARD REJECT" and lender_d and result[lender_d] < dscr_min:
    v_reason = T("v_why_dscr", d=ratio(result[lender_d]), m=f"{dscr_min:.2f}")
elif verdict == "REJECT" and lender_d:          # Rental / BRRR: return below half the goal
    v_reason = T("v_why_half", x=f"{result['irr']:.2%}", h=f"{target / 200:.2%}")
elif model == "Flip" and verdict == "HARD REJECT":
    v_reason = T("v_why_loss", x=money(result["net_profit"]))
elif model == "Flip" and verdict == "REJECT":
    v_reason = T("v_why_margin", x=f"{result['profit_margin']:.2%}")
verdict_tile(t[0], verdict, T("verdict"), T("v_" + verdict, default=verdict), v_reason)

if model == "Rental":
    irr_solve = max_price_irr(deal)
    dscr_solve = max_price_dscr(deal)
    solved = [s["price"] for s in (irr_solve, dscr_solve) if s["status"] == "SOLVED"]
    walk_away = min(solved) if solved else None
    dscr_value = result["min_dscr"]
    irr_ok = result["irr"] >= target / 100
    tile(t[1], T("t_return"), f"{result['irr']:.2%}", T("c_goal", x=f"{target:.2f}"))
    tile(t[2], T("t_dscr"), ratio(dscr_value) + "x", T("c_bank", m=f"{dscr_min:.2f}"))
    tile(t[3], T("t_coc"), f"{result['cash_on_cash']:.2%}",
         T("c_coc_amt", x=money(result["cash_in"])))
elif model == "BRRR":
    irr_solve = max_price_irr(deal)
    aco = max_price_all_cash_out(deal)
    walk_away = irr_solve["price"] if irr_solve["status"] == "SOLVED" else None
    dscr_value = result["dscr"]
    if result["all_cash_out"]:
        tile(t[1], T("t_return"), T("all_cash_out"), T("c_no_cash_left"))
        irr_ok = True
    else:
        tile(t[1], T("t_return"), f"{result['irr']:.2%}", T("c_goal", x=f"{target:.2f}"))
        irr_ok = result["irr"] >= target / 100
    tile(t[2], T("t_dscr"), ratio(dscr_value) + "x", T("c_bank", m=f"{dscr_min:.2f}"))
    if result["cash_left"] < 0:
        tile(t[3], T("t_cash_left"), "$0", T("c_refi_more", x=money(-result["cash_left"])))
    else:
        back = result["cash_invested"] - result["cash_left"]
        if back < 0:     # the refinance cost more than it paid back
            cap_left = T("c_refi_paid", x=money(result["cash_invested"]), y=money(-back))
        else:
            cap_left = T("c_of_invested", x=money(result["cash_invested"]), y=money(back))
        tile(t[3], T("t_cash_left"), money(result["cash_left"]), cap_left)
else:
    walk_away = result["max_offer_mao"]
    tile(t[1], T("t_return"), f"{result['annualized_roi']:.2%}", T("c_flip_months", n=hold))
    tile(t[2], T("t_margin"), f"{result['profit_margin']:.2%}", T("c_goal", x=f"{target:.2f}"))
    tile(t[3], T("t_net_profit"), money(result["net_profit"]),
         T("c_holding", x=money(result["monthly_holding"])))

if walk_away:
    cap = T("c_vs_asking", x=money(price))
    if model == "Rental":
        bank_limit = dscr_solve["status"] == "SOLVED" and walk_away == dscr_solve["price"]
        cap = T("c_bank_sets" if bank_limit else "c_goal_sets", x=money(price))
    if model == "BRRR" and dscr_value < dscr_min:
        cap = T("c_price_cant_fix")
    tile(t[4], T("t_max_pay"), money(walk_away), cap)
elif model == "BRRR" and result["all_cash_out"]:
    tile(t[4], T("t_max_pay"), T("na"), T("c_all_back"))
else:
    tile(t[4], T("t_max_pay"), T("none"), T("c_no_price"))

if model in ("Rental", "BRRR") and not result.get("all_cash_out"):
    with t[1].popover(T("what_mean")):
        st.markdown(T("p_return", irr=f"{result['irr']:.2%}", real=f"{result['real_irr']:.2%}",
                      infl=f"{result['inflation']:.1%}", years=exit_year,
                      profit=money(result["total_profit"]),
                      real_profit=money(result["real_total_profit"])).replace("$", "\\$"))

if model in ("Rental", "BRRR"):
    when = T("when_rental") if model == "Rental" else T("when_brrr")
    with t[2].popover(T("what_mean")):
        st.markdown(T("p_dscr", x=ratio(dscr_value), when=when, m=f"{dscr_min:.2f}",
                      rent=money(rent), pitia=money(result["pitia"]),
                      pi=money(result["pi_monthly"]), tax=money(result["tax_monthly"]),
                      ins=money(result["insurance_monthly"]),
                      hoa=money(result["hoa_monthly"])).replace("$", "\\$"))

def cash_in_parts():
    """Rental: the pieces of the cash you put in, skipping any that are $0."""
    parts = [("b_down", result["down_payment"]), ("b_closing", result["closing_costs"]),
             ("b_repairs", result["rehab"]), ("b_points", result["points_cost"])]
    return [(k, v) for k, v in parts if v > 0]


def cash_in_table():
    rows = [f"| {T(k)} | {money(v)} |" for k, v in cash_in_parts()]
    rows.append(f"| **{T('cf_cash_in')}** | **{money(result['cash_in'])}** |")
    return ("| | |\n|---|---:|\n" + "\n".join(rows)).replace("$", "\\$")


def brrr_cost_table():
    """BRRR: every cost, in the order you pay it (Nov 24, 2026)."""
    r = result
    m = r["refi_month"]
    rows = [(f"**{T('bk_purchase')}**", ""),
            (T("bk_down"), money(r["down_payment"])),
            (f"{T('b_closing')} ({r['closing_pct']:.2%})", money(r["closing_costs"])),
            (T("b_repairs"), money(r["rehab"])),
            (f"**{T('cf_cash_in')}**", f"**{money(r['cash_invested'])}**"),
            (f"**{T('bk_rehab', m=r['repair_months'])}**", ""),
            (T("bk_hm_int"), money(r["rehab_interest"])),
            (T("bk_carry"), money(r["rehab_carry"])),
            (f"**{T('bk_rehab_total')}**",
             f"**{money(r['rehab_interest'] + r['rehab_carry'])}**")]
    if r["repair_months"] < m:
        # rented after repairs, still on the short-term loan (Dec 10, 2026)
        net = r["wait_rent"] - r["wait_interest"]
        rows += [(f"**{T('bk_wait', a=r['repair_months'] + 1, b=m)}**", ""),
                 (T("bk_wait_rent"), money(r["wait_rent"])),
                 (T("bk_hm_int"), "−\u2060" + money(r["wait_interest"])),
                 (f"**{T('bk_wait_total')}**",
                  f"**{money(net) if net >= 0 else '−' + chr(0x2060) + money(-net)}**")]
    rows += [
            (f"**{T('bk_refi', m=m, o=mn_ord(m))}**", ""),
            (T("l_new_loan"), money(r["refi_loan"])),
            (T("bk_payoff"), "−\u2060" + money(r["hm_loan"])),
            (T("bk_refi_cost", x=f"{r['refi_cost_pct']:.1%}"), "−\u2060" + money(r["refi_cost"]))]
    if r["points_cost"] > 0:
        rows.append((T("b_points"), "−\u2060" + money(r["points_cost"])))
    rows += [(f"**{T('l_cash_back')}**", f"**{money(r['cash_pulled_out'])}**"),
             (f"**{T('t_cash_left')}**", f"**{money(max(r['cash_left'], 0))}**"),
             (f"**{T('bk_eq_head')}**", ""),
             (T("arv"), money(r["arv"])),
             (T("l_new_loan"), "−\u2060" + money(r["refi_loan"])),
             (f"**{T('bk_equity')}**", f"**{money(r['equity_after_refi'])}**"),
             (T("bk_eq_left"), money(max(r["cash_left"], 0)))]
    if r["cash_left"] < 0:
        rows.append((T("bk_eq_extra"), "−\u2060" + money(-r["cash_left"])))
    vc = r["value_created"]
    rows.append((T("bk_eq_created"), money(vc) if vc >= 0 else "−\u2060" + money(-vc)))
    body = "\n".join(f"| {a} | {b} |" for a, b in rows)
    return ("| | |\n|---|---:|\n" + body).replace("$", "\\$")


def rental_cost_table():
    """Rental: every cost, in the order you pay it (Nov 25, 2026)."""
    r = result
    y1 = r["cash_flow_table"][0]
    last = r["cash_flow_table"][-1]
    neg = lambda v: "−\u2060" + money(v)
    pct = lambda v: f"{v * 100:.4g}%"
    rows = [(f"**{T('bk_purchase')}**", ""),
            (T("rk_down"), money(r["down_payment"])),
            (f"{T('b_closing')} ({pct(r['closing_pct'])})", money(r["closing_costs"]))]
    if r["rehab"] > 0:
        rows.append((T("b_repairs"), money(r["rehab"])))
    if r["points_cost"] > 0:
        rows.append((T("b_points"), money(r["points_cost"])))
    rows += [(f"**{T('cf_cash_in')}**", f"**{money(r['cash_in'])}**"),
             (f"**{T('rk_year1')}**", ""),
             (T("cf_gross_rent"), money(y1["gross_rent"])),
             (T("rk_vacancy", x=pct(r["vacancy_rate"])), neg(y1["vacancy"])),
             (T("rk_tax"), neg(y1["tax"])),
             (T("rk_ins"), neg(y1["insurance"])),
             (T("rk_hoa"), neg(y1["hoa"])),
             (T("rk_maint", x=pct(r["maint_rate"])), neg(y1["maintenance"])),
             (T("rk_mgmt", x=pct(r["mgmt_rate"])), neg(y1["management"])),
             (f"**{T('cf_noi')}**", f"**{money(y1['noi'])}**"),
             (T("cf_debt_service"), neg(y1["debt_service"])),
             (T("rk_capex", x=pct(r["capex_rate"])), neg(y1["capex_reserve"])),
             (f"**{T('rk_cf1')}**", f"**{money(y1['cash_flow'])}**" if y1["cash_flow"] >= 0
              else f"**{neg(-y1['cash_flow'])}**"),
             (f"**{T('rk_sale', n=r['exit_year'])}**", ""),
             (T("rk_sale_price", x=pct(r["appreciation"]), n=r["exit_year"]),
              money(last["sale_price"])),
             (T("rk_selling", x=pct(r["selling_pct"])), neg(last["selling_cost"])),
             (T("rk_payoff"), neg(last["loan_balance"])),
             (f"**{T('cf_sale_proceeds')}**", f"**{money(last['sale_proceeds'])}**")]
    body = "\n".join(f"| {a} | {b} |" for a, b in rows)
    return ("| | |\n|---|---:|\n" + body).replace("$", "\\$")


def flip_cost_table():
    """Flip: every cost, in the order you pay it (Nov 25, 2026)."""
    r = result
    n = hold
    neg = lambda v: "−\u2060" + money(v)
    pct = lambda v: f"{v * 100:.4g}%"
    hm_fee_pct = r["hm_points"] / r["hm_loan"] if r["hm_loan"] else 0
    rows = [(f"**{T('bk_purchase')}**", ""),
            (T("bk_down"), money(r["down_payment"])),
            (f"{T('b_closing')} ({pct(r['closing_pct'])})", money(r["closing_costs"])),
            (f"{T('cf_hm_fee')} ({pct(hm_fee_pct)})", money(r["hm_points"])),
            (T("b_repairs"), money(rehab)),
            (f"**{T('fk_holding', m=n)}**", ""),
            (T("bk_hm_int"), money(r["hm_interest"])),
            (T("rk_tax"), money(r["tax_monthly"] * n)),
            (T("rk_ins"), money(r["insurance_monthly"] * n)),
            (T("rk_hoa"), money(r["hoa_monthly"] * n)),
            (T("fk_util"), money(r["utilities_monthly"] * n)),
            (T("fk_upkeep"), money(r["upkeep_monthly"] * n)),
            (f"**{T('cf_cash_in')}**", f"**{money(r['cash_invested'])}**"),
            (f"**{T('fk_sale')}**", ""),
            (T("cf_sale"), money(arv)),
            (f"{T('cf_selling')} ({pct(r['selling_pct'])})", neg(r["selling_cost"])),
            (T("bk_payoff"), neg(r["hm_loan"])),
            (f"**{T('fk_cash_back')}**", f"**{money(r['cash_back_at_sale'])}**"),
            (f"**{T('t_net_profit')}** ({T('fk_profit_how')})",
             f"**{money(r['net_profit'])}**" if r["net_profit"] >= 0
             else f"**{neg(-r['net_profit'])}**")]
    body = "\n".join(f"| {a} | {b} |" for a, b in rows)
    return ("| | |\n|---|---:|\n" + body).replace("$", "\\$")


if model == "Flip":
    with t[3].popover(T("what_mean")):
        st.markdown(flip_cost_table())
        st.caption(T("fk_note", m=hold, r=f"{result['roi_on_cash']:.2%}",
                     y=f"{result['annualized_roi']:.2%}"))

if model == "BRRR":
    with t[3].popover(T("what_mean")):
        st.markdown(brrr_cost_table())
        st.caption(T("bk_note", m=result["refi_month"]))

if model == "Rental":
    with t[3].popover(T("what_mean")):
        coc = result["cash_on_cash"]
        amt = money(abs(result["cash_flow_table"][0]["cash_flow"]))
        if coc >= 0:
                st.markdown(T("p_coc_pos", x=f"{coc:.2%}", amt=amt).replace("$", "\\$"))
        else:
                st.markdown(T("p_coc_neg", x=f"{-coc:.2%}", amt=amt).replace("$", "\\$"))
        st.markdown(rental_cost_table())
        st.caption(T("rk_note"))

if walk_away:
    if model == "Rental":
        pm_key = "pm_bank" if bank_limit else "pm_goal"
    elif model == "BRRR":
        pm_key = "pm_goal"
    else:
        pm_key = "pm_flip"
    with t[4].popover(T("what_mean")):
        st.markdown(T(pm_key, price=money(walk_away), asking=money(price),
                      goal=f"{target:.2f}", m=f"{dscr_min:.2f}").replace("$", "\\$"))

if model in ("Rental", "BRRR") and result.get("points_cost", 0) > 0:
    be = int(-(-result["breakeven_months"] // 1))   # round up
    hold_months = exit_year * 12 - (refi_month if model == "BRRR" else 0)
    typed_rate = deal["annual_rate"] if model == "Rental" else deal["post_refi_rate"]
    # BRRR: the points are on the new loan, which you only pay after the refi
    text = T("p_points_brrr" if model == "BRRR" else "p_points",
             cost=money(result["points_cost"]),
             frm=f"{round(typed_rate * 100, 3):g}",
             to=f"{round(result['rate_used'] * 100, 3):g}",
             save=money(result["monthly_saving"]), be=be,
             hold=hold_months, total=exit_year * 12,
             r=refi_month if model == "BRRR" else 0).replace("$", "\\$")
    # Are the points what lift the deal to the lender's minimum?
    d_now = result[lender_d]
    d_before = analyze_deal(**{**deal, "points": 0.0})[lender_d]
    if d_before < dscr_min <= d_now:
        st.success(text + T("p_fund", d0=ratio(d_before), d1=ratio(d_now),
                            m=f"{dscr_min:.2f}"))
    elif d_now < dscr_min:
        st.error(text + T("p_no_fund", d1=ratio(d_now), m=f"{dscr_min:.2f}"))
    elif be <= hold_months:
        st.success(text + T("p_worth"))
    else:
        st.warning(text + T("p_not_worth"))


# BRRR: is the refinance month too early for a standard cash-out refinance? (Dec 9, 2026)
if model == "BRRR":
    wait = cash_out_wait(refi_type, refi_month, result["hm_loan"])
    if wait:
        msg = T("sw_" + wait["rule"], m=refi_month, o=mn_ord(refi_month),
                e=wait["earliest"], oe=mn_ord(wait["earliest"]))
        if wait["rule"] == "lien12":
            # Cost of waiting: more months of interest-only payments on the short-term loan.
            # (Rent while waiting depends on the repair months box, so this line counts
            # only the interest; the yearly return already includes that rent.)
            n = wait["earliest"] - refi_month
            per_month = result["hm_loan"] * hm_rate / 100 / 12
            msg += "\n\n" + T("sw_if_wait", e=wait["earliest"], oe=mn_ord(wait["earliest"]), n=n,
                           x=money(per_month * n), mo=money(per_month))
        msg += "\n\n" + T("sw_options_" + wait["rule"])
        with st.container(key="refi_warn"):
            st.warning(msg.replace("$", "\\$"))

# Tabs
inv, lend, sens, cf, ret, sch, cdt = st.tabs(
    [T("tab_inv"), T("tab_lend"), T("tab_sens"), T("tab_cf"), T("tab_ret"), T("tab_sch"),
     T("tab_cd")])

with inv:
    a, b = st.columns(2)
    with a:
        st.markdown("#### " + T("why"))
        if model == "Flip":
            margin = result["profit_margin"]
            check(T("k_profit", x=money(result["net_profit"])), result["net_profit"] > 0)
            check(T("k_min_profit", x=f"{margin:.2%}"), margin >= 0.10)
            check(T("k_profit_goal", x=f"{margin:.2%}", goal=f"{target:.2f}"),
                  margin >= target / 100)
        else:
            check(T("k_bank", x=ratio(dscr_value), m=f"{dscr_min:.2f}"),
                  dscr_value >= dscr_min)
            if model == "BRRR" and result["all_cash_out"]:
                check(T("k_return_aco"), True)
            else:
                check(T("k_return", x=f"{result['irr']:.2%}", goal=f"{target:.2f}"), irr_ok)
            res = result["dscr_with_reserves"]
            msg = T("k_repairs", x=f"{res:.2f}")
            if res >= 1.0:
                st.info(msg)
            else:
                st.warning(msg + T("k_repairs_low"))
            split = profit_split(result)
            if split:
                if split["all_negative"]:
                    st.warning(T("k_sale_only", n=exit_year))
                sale_key = "k_split_sale" if model == "BRRR" else "k_split_sale_rental"
                st.markdown((f"**{T('k_split_title')}**\n\n| | |\n|---|---:|\n"
                             f"| {T('k_split_cf')} | {money(split['cash_flow'])} |\n"
                             f"| + {T(sale_key)} | {money(split['sale_part'])} |\n"
                             f"| **= {T('k_split_total')}** | **{money(split['total'])}** |"
                             ).replace("$", "\\$"))
                if model == "BRRR" and result.get("tax_reassessed"):
                    st.caption(T("k_tax_arv", x=money(result["tax_after_refi_yr"])).replace("$", "\\$"))

    with b:
        st.markdown("#### " + T("fix"))
        if model == "Flip":
            over = result["over_under_mao"]
            mao = money(result["max_offer_mao"])
            if over > 0:
                line = T("f_mao_below", mao=mao, x=money(over))
            else:
                line = T("f_mao_under", mao=mao, x=money(-over))
            st.write(line.replace("$", "\\$"))
        else:
            st.write(T("f_rent_bank", x=rent_needed(result["required_rent_lender"])))
            st.write(T("f_rent_repairs", x=rent_needed(result["required_rent"])))
            if irr_solve["status"] == "SOLVED":
                st.write(T("f_max_goal", goal=f"{target:.2f}", x=money(irr_solve["price"])))
            if model == "Rental" and dscr_solve["status"] == "SOLVED":
                st.write(T("f_max_bank", x=money(dscr_solve["price"])))
            if model == "BRRR" and aco["status"] == "SOLVED":
                st.write(T("f_aco", x=money(aco["price"])))

def lender_note(approval, d, ltv, base):
    """The sentence after the lender decision, for Rental and BRRR."""
    key = {"MEETS MIN": "n_meets", "LTV HIGH": "n_ltv", "BELOW MIN": "n_below"}[approval]
    return T(key, d=ratio(d), m=f"{dscr_min:.2f}", ltv=f"{ltv:.0%}", base=T(base),
             need=rent_needed(result["required_rent_lender"])).replace("$", "\\$")


with lend:
    if model == "Rental":
        approval = approval_likelihood("Rental", result["min_dscr"], result["ltv"],
                                       dscr_min=dscr_min)
        l = st.columns(6)
        tile(l[0], T("l_loan"), money(result["loan_amount"]),
             T("c_of_price", x=f"{result['ltv']:.0%}"))
        tile(l[1], T("cf_cash_in"), money(result["cash_in"]),
             " + ".join(T(k).lower() for k, _ in cash_in_parts()))
        l = l[:1] + l[2:]
        tile(l[1], T("l_noi"), money(result["noi_y1"]), T("c_noi"))
        tile(l[2], T("l_debt"), money(result["annual_debt_service"]),
             T("c_fixed", x=f"{round(result['rate_used'] * 100, 3):g}")
             + " · " + T("c_apr", x=f"{result['apr']:.2%}"))
        tile(l[3], T("t_dscr"), ratio(result['min_dscr']) + "x",
             T("c_bank_strong", rent=money(rent), pitia=money(result["pitia"]),
               m=f"{dscr_min:.2f}"))
        note = lender_note(approval, result["min_dscr"], result["ltv"], "b_price")
        cap_rate = result["noi_y1"] / price
        tile(l[4], T("l_cap"), f"{cap_rate:.2%}", T("c_cap"))
        with l[4].popover(T("what_mean")):
            st.markdown(T("p_cap", x=f"{cap_rate:.2%}", noi=money(result["noi_y1"]),
                          price=money(price)).replace("$", "\\$"))
    elif model == "BRRR":
        refi = result["refi_ltv_effective"]
        approval = approval_likelihood("BRRR", result["dscr"], refi, dscr_min=dscr_min)
        l = st.columns(4)
        tile(l[0], T("l_new_loan"), money(result["refi_loan"]),
             T("c_on_arv", x=money(arv)) + " · " + T("c_apr", x=f"{result['apr']:.2%}"))
        tile(l[1], T("l_refi_ltv"), f"{refi:.0%}",
            T("c_refi_at", type=T("rt_" + refi_type), m=refi_month, o=mn_ord(refi_month)))
        tile(l[2], T("l_cash_back"), money(result["cash_pulled_out"]),
             T("c_after_hm_costs", x=money(result["refi_cost"] + result["points_cost"])))
        tile(l[3], T("t_dscr"), ratio(result['dscr']) + "x",
             T("c_bank_strong", rent=money(rent), pitia=money(result["pitia"]),
               m=f"{dscr_min:.2f}"))
        note = lender_note(approval, result["dscr"], refi, "b_value") + T("after_refi")
    else:
        hm_ltv_arv = result["hm_loan"] / arv
        ltc = result["hm_loan"] / (price + rehab)
        approval = approval_likelihood("Flip", hm_ltv_on_arv=hm_ltv_arv)
        l = st.columns(4)
        tile(l[0], T("l_hm_loan"), money(result["hm_loan"]), T("c_pct_price", x=f"{hm_ltv:.0f}"))
        tile(l[1], T("l_ltv_arv"), f"{hm_ltv_arv:.2%}", T("c_cap75"))
        tile(l[2], T("l_ltc"), f"{ltc:.2%}", T("c_ltc"))
        tile(l[3], T("l_time"), T("v_months", n=hold), T("c_buy_sell"))
        if approval == "LIKELY":
            note = T("note_flip_ok", x=f"{hm_ltv_arv:.2%}")
        else:
            note = T("note_flip_bad", x=f"{hm_ltv_arv:.2%}")

    st.markdown("#### " + T("fund"))
    shown = T("a_" + approval, default=approval)
    if approval in ("MEETS MIN", "LIKELY"):
        st.success(f"{shown}: {note}")
    elif approval == "LTV HIGH":
        st.warning(f"{shown}: {note}")
    else:
        st.error(f"{shown}: {note}")

    # --- Fannie Mae / Freddie Mac view (Nov 29, 2026) ---
    if model in ("Rental", "BRRR"):
        st.markdown("#### " + T("ag_head"))
        st.caption(T("ag_intro"))
        units = 2 if property_type == "Duplex" else 1
        purpose = ("purchase" if model == "Rental"
                   else "cash_out" if refi_type == "Cash-Out" else "rate_term")
        ltv_now = result["ltv"] if model == "Rental" else result["refi_ltv_effective"]
        cap = agency.max_ltv(units, purpose)
        net = agency.net_rental_income(rent, result["pitia"])
        rows = [(T("ag_rent"), money(rent)),
                (T("ag_75"), money(0.75 * rent)),
                (T("ag_pitia"), "−\u2060" + money(result["pitia"])),
                (f"**{T('ag_net')}**", f"**{money(net)}**" if net >= 0
                 else f"**−\u2060{money(-net)}**")]
        st.markdown(("| | |\n|---|---:|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows))
                    .replace("$", "\\$"))
        if net >= 0:
            st.success(T("ag_gain", x=money(net)).replace("$", "\\$"))
        else:
            st.warning(T("ag_loss", x=money(-net)).replace("$", "\\$"))
        ltv_msg = T("ag_ltv", x=f"{ltv_now:.0%}", c=f"{cap:.0%}", u=units,
                    p=T("ag_p_" + purpose))
        (st.success if ltv_now <= cap + 1e-9 else st.error)(
            ltv_msg + (T("ag_ltv_ok") if ltv_now <= cap + 1e-9 else T("ag_ltv_bad")))
        g = st.columns([1, 1, 2])
        inc = g[0].number_input(T("ag_income"), value=None, min_value=0.0, step=500.0,
                                placeholder="$0", help=T("h_ag_income"), key=K("ag_inc"))
        debts = g[1].number_input(T("ag_debts"), value=None, min_value=0.0, step=100.0,
                                  placeholder="$0", help=T("h_ag_debts"), key=K("ag_debts"))
        if inc:
            ratio_ = agency.dti(inc, debts or 0.0, net)
            band = agency.dti_band(ratio_)
            msg = T("ag_dti_" + band, x=f"{ratio_:.1%}")
            # Show how the DTI is worked out (Nov 30, 2026)
            d0 = debts or 0.0
            gain, loss = max(net, 0.0), max(-net, 0.0)
            rows = [(T("ag_income"), money(inc))]
            if gain:
                rows.append((T("ag_b_gain"), "+\u2060" + money(gain)))
            rows.append((f"**{T('ag_b_inc_total')}**", f"**{money(inc + gain)}**"))
            rows.append((T("ag_debts"), money(d0)))
            if loss:
                rows.append((T("ag_b_loss"), "+\u2060" + money(loss)))
            rows.append((f"**{T('ag_b_debt_total')}**", f"**{money(d0 + loss)}**"))
            rows.append((f"**{T('ag_b_dti', d=money(d0 + loss), i=money(inc + gain))}**",
                         f"**{ratio_:.1%}**"))
            g[2].markdown(("| | |\n|---|---:|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows))
                          .replace("$", "\\$"))
            {"OK36": st.success, "OK45": st.warning, "OK50": st.warning,
             "OVER": st.error}[band](msg)
        else:
            st.caption(T("ag_dti_need"))

with sens:
    if model == "Flip":
        st.info(T("s_flip_info"))
    elif model == "BRRR":
        tor = brrr_tornado_irr(deal)
        if tor["base_all_cash_out"]:
            st.info(T("s_brrr_aco_info"))
        else:
            rows = tor["rows"]
            names = [var_name(r["variable"]) + (" *" if r["all_cash_out"] else "") for r in rows]
            base_irr = tor["base"]
            driver_note(rows, base_irr, PLAIN)
            st.plotly_chart(tornado_chart(names, rows, base_irr, 440))
            caption = T("s_cap_brrr")
            if any(r["all_cash_out"] for r in rows):
                caption += T("s_aco_star")
            st.caption(caption)
    else:
        if irr_solve["status"] == "SOLVED":
            typed = round(deal["annual_rate"] * 100, 3)
            used = round(result["rate_used"] * 100, 3)
            rate_txt = f"{typed:g}%" + (T("s_after_points", x=f"{used:g}") if used != typed else "")
            st.markdown(T("s_reach", rate=rate_txt, goal=f"{target:.2f}",
                          price=money(irr_solve["price"])).replace("$", "\\$"))
        else:
            st.markdown(T("s_no_price", goal=f"{target:.2f}"))
        g = two_way_irr(deal)
        t_irr = target / 100
        span = max(abs(v - t_irr) for row in g["irr"] for v in row) or 0.01
        fig = go.Figure(go.Heatmap(
            z=g["irr"],
            x=[money(p) for p in g["prices"]],
            y=[f"{round(r * 100, 3):g}%" for r in g["rates"]],
            colorscale=[[0, "#e34948"], [0.5, "#f0efec"], [1, "#2a78d6"]],
            zmin=t_irr - span, zmax=t_irr + span,
            texttemplate="%{z:.2%}", textfont={"color": "#172036"},
            hovertemplate=T("s_heat_hover"),
            xgap=2, ygap=2,
            colorbar={"title": T("s_return_short"), "tickformat": ".0%"},
        ))
        fig.update_layout(
            title=T("s_heat_title", goal=f"{target:.2f}"),
            xaxis={"title": T("price"), "type": "category"},
            yaxis={"title": T("s_loan_rate"), "type": "category", "autorange": "reversed"},
            height=420,
            font={"family": "Inter, sans-serif"},
            margin={"t": 50, "l": 10, "r": 10, "b": 10},
            plot_bgcolor="#FFFFFF",
        )
        st.plotly_chart(fig)
        st.caption(T("s_heat_cap"))

        tor = tornado_irr(deal)
        tor["rows"] = [r for r in tor["rows"] if r["low"] != r["high"]]
        names = [var_name(r["variable"]) for r in tor["rows"]]
        base_irr = tor["base"]
        driver_note(tor["rows"], base_irr, PLAIN)
        st.plotly_chart(tornado_chart(names, tor["rows"], base_irr, 460))
        st.caption(T("s_cap_rental"))

with cf:
    if model == "Flip":
        # Same timeline as the breakdown, so every line adds up (Nov 29, 2026)
        st.markdown(flip_cost_table())
        st.caption(T("cf_cap_flip"))
    elif model == "BRRR":
        rows = result["cash_flow_table"]
        keys = ["noi", "debt_service", "capex_reserve", "cash_flow", "cash_out_at_refi",
                "sale_proceeds"]
        table = pd.DataFrame(
            {T("cf_year", n=r["year"], o=mn_ord(r["year"])): [r[k] for k in keys] for r in rows},
            index=[T("cf_" + k) for k in keys],
        )
        st.dataframe(table.style.format(money), width="stretch",
                     column_config={"_index": st.column_config.Column(width="large")})
        rm = result["repair_months"]
        if rm < refi_month:
            st.caption(T("cf_cap_brrr_wait", r=rm, or_=mn_ord(rm), r1=rm + 1,
                         or1=mn_ord(rm + 1), m=refi_month, o=mn_ord(refi_month)))
        else:
            st.caption(T("cf_cap_brrr", m=refi_month, o=mn_ord(refi_month)))
    else:
        rows = result["cash_flow_table"]
        keys = ["gross_rent", "effective_income", "operating_expenses", "noi", "debt_service",
                "capex_reserve", "cash_flow", "sale_proceeds"]
        table = pd.DataFrame(
            {T("cf_year", n=r["year"], o=mn_ord(r["year"])): [r[k] for k in keys] for r in rows},
            index=[T("cf_" + k) for k in keys],
        )
        st.dataframe(table.style.format(money), width="stretch",
                     column_config={"_index": st.column_config.Column(width="large")})
        dscr_row = "  ·  ".join(f"{T('cf_year_short', n=r['year'], o=mn_ord(r['year']))}: {ratio(r['dscr'])}x" for r in rows)
        st.caption(T("cf_dscr_by_year", x=dscr_row))
        st.caption(T("cf_cap_rental"))
# ---------------------------------------------------------------------------
# Return analysis and loan schedule (Dec 4, 2026; like Dash ROI v2's sheets)
# ---------------------------------------------------------------------------
def cd_label(l):
    k = l["key"]
    if k == "cd_points":
        return T(k, x=f"{l['pct']:g}")
    if k == "cd_commission":
        return T(k, x=f"{l['pct']:g}")
    if k == "cd_prepaid_int":
        return T(k, x=money2(l["per_day"]), n=l["days"])
    if k in ("cd_esc_ins", "cd_esc_tax"):
        return T(k, n=l["months"], x=money2(l["monthly"]))
    return T(k)



def md_table(header, rows):
    out = "| " + " | ".join(header) + " |\n|" + "---|" + "---:|" * (len(header) - 1) + "\n"
    out += "\n".join("| " + " | ".join(r) + " |" for r in rows)
    return out.replace("$", "\\$")


def fmt_x(v):
    return "—" if v is None else f"{v:.2f}x"


def show_year0():
    """Year 0 = the cash you put in, line by line (Dec 8, 2026)."""
    rows, total, cd = year0_breakdown(
        model, result, state, location, price, result.get("rehab", 0) or 0,
        rate / 100 if model == "Rental" else 0.0,
        lender_fees=opt.get("lender_fees"), title_total=opt.get("title_total"),
        st_points=opt.get("st_points", 2.0),
        hm_rate=hm_rate / 100 if model != "Rental" else 0.0,
        hold_months=hold if model == "Flip" else 0)
    label = {
        "down": T("y0_down", x=pct_txt(1 - result["loan_amount"] / price)) if model == "Rental" else "",
        "price": T("ret_f_price"), "st_loan": T("y0_st_loan"), "repairs": T("b_repairs"),
        "points": T("b_points") if model == "Rental" else T("ret_f_points"),
        "st_interest": T("ret_f_interest", n=hold) if model == "Flip" else "",
        "holding": T("ret_f_holding", n=hold) if model == "Flip" else ""}
    body = []
    for k, v in rows:
        if k.startswith("sec_"):
            body.append([f"**{T('cd_' + k)}**", f"**{money2(v)}**"])
            body += [[f"&nbsp;&nbsp;&nbsp;{cd_label(l)}", money2(l["amount"])]
                     for l in cd["sections"][k[-1]]]
        else:
            body.append([f"**{label[k]}**", f"**{money2(v)}**"])
    body.append([f"**= {T('y0_total')}**", f"**{money2(total)}**"])
    st.markdown("#### " + T("y0_title"))
    st.markdown(md_table(["", ""], body))
    st.caption(T("y0_note_" + model.lower()))


with ret:
    st.caption(T("ret_intro"))
    # Money in (year 0) on the left, money out (sale, returns) on the right,
    # then the year-by-year table full width below (BDash, Dec 8, 2026).
    left, right = st.columns(2, gap="medium")
    with left, st.container(key="ret_left"):
        show_year0()
    if model in ("Rental", "BRRR"):
        rows = (rental_returns(result, price) if model == "Rental"
                else brrr_returns(result, hm_rate / 100))
        infl = result["inflation"]
        tot_cf, tot_real = sum(r["cash_flow"] for r in rows), sum(r["real"] for r in rows)
        with right, st.container(key="ret_right"):
            st.markdown("#### " + T("ret_exit"))
            if model == "Rental":
                last = result["cash_flow_table"][-1]
                sp, sc, bal = last["sale_price"], last["selling_cost"], last["loan_balance"]
                yrs = exit_year
                grow_from = price
            else:
                sp, bal = result["sale_price"], result["remaining_balance"]
                sc = sp - result["net_sale_proceeds"] - bal
                yrs = exit_year - refi_month / 12
                grow_from = arv
            st.markdown(md_table(["", ""], [
                [T("ret_grow_from"), money(grow_from)],
                [T("ret_appr"), pct_txt(result["appreciation"])],
                [T("ret_years_grow"), f"{round(yrs, 2):g}"],
                [f"**{T('ret_sale_price')}**", f"**{money(sp)}**"],
                [T("ret_sell_costs"), money(-sc)],
                [T("ret_payoff"), money(-bal)],
                [f"**{T('ret_net_sale')}**", f"**{money(sp - sc - bal)}**"]]))
            st.caption(T("ret_exit_note"))
            st.markdown("#### " + T("ret_returns"))
            st.markdown(md_table(["", T("ret_nominal"), T("ret_today")], [
                [T("ret_irr"), f"{result['irr']:.2%}", f"{result['real_irr']:.2%}"],
                [T("ret_profit"), money(tot_cf), money(tot_real)]]))
            st.caption(T("ret_returns_note", x=pct_txt(infl)))
        hdr = [T("ret_year"), T("cf_cash_flow"), T("ret_real", x=pct_txt(infl)), T("ret_value"),
               T("ret_balance"), T("ret_equity"), T("cf_noi"), T("cf_debt_service"),
               T("ret_cover")]
        body = [[str(r["year"]), money(r["cash_flow"]), money(r["real"]), money(r["value"]),
                 money(r["balance"]), money(r["equity"]),
                 "—" if r["noi"] is None else money(r["noi"]),
                 "—" if r["debt"] is None else money(r["debt"]), fmt_x(r["cover"])]
                for r in rows]
        body.append([f"**{T('ret_total')}**", f"**{money(tot_cf)}**", f"**{money(tot_real)}**",
                     "", "", "", "", "", ""])
        st.markdown("#### " + T("ret_by_year"))
        st.markdown(md_table(hdr, body))
        st.caption(T("ret_by_year_note"))
    else:
        r = result
        with right, st.container(key="ret_right"):
            st.markdown("#### " + T("ret_flip_title"))
            st.markdown(md_table(["", ""], [
                [T("ret_sale_price"), money(arv)],
                [T("ret_f_price"), money(-price)], [T("b_repairs"), money(-rehab)],
                [T("ret_f_closing"), money(-r["closing_costs"])],
                [T("ret_f_points"), money(-r["hm_points"])],
                [T("ret_f_interest", n=hold), money(-r["hm_interest"])],
                [T("ret_f_holding", n=hold), money(-r["total_holding"])],
                [T("ret_sell_costs"), money(-r["selling_cost"])],
                [f"**{T('ret_profit')}**", f"**{money(r['net_profit'])}**"],
                [T("ret_f_margin"), f"{r['profit_margin']:.2%}"],
                [T("ret_f_cash"), money(r["cash_invested"])],
                [T("ret_f_roi"), f"{r['roi_on_cash']:.2%}"],
                [T("ret_f_annual", n=hold), f"{r['annualized_roi']:.2%}"]]))
            st.caption(T("ret_flip_note"))

with sch:
    if model == "Rental":
        months = rental_schedule(result)
        st.caption(T("sch_rental", x=money(result["loan_amount"]),
                     r=pct_txt(result["rate_used"]), n=exit_year))
    elif model == "BRRR":
        months = brrr_schedule(result, hm_rate / 100)
        st.caption(T("sch_brrr", x=money(result["hm_loan"]), r=pct_txt(hm_rate / 100),
                     m=refi_month, y=money(result["refi_loan"]),
                     q=pct_txt(result["rate_used"]), n=exit_year))
    else:
        months = flip_schedule(result, hm_rate / 100, hold)
        st.caption(T("sch_flip", x=money(result["hm_loan"]), r=pct_txt(hm_rate / 100), n=hold))
    if model in ("Rental", "BRRR"):
        # The loan is paid off when you sell, so the schedule stops at the sale month
        # (end of year {exit_year}, counted from the purchase - the same month the engine uses).
        months = months[:int(exit_year) * 12]
    phase = {"loan": "", "short": T("sch_short"), "new": T("sch_new")}
    df = pd.DataFrame({
        T("sch_month"): [s["month"] for s in months],
        T("sch_loan"): [phase[s["phase"]] for s in months],
        T("sch_paid"): [money2(s["payment"]) for s in months],
        T("sch_interest"): [money2(s["interest"]) for s in months],
        T("sch_principal"): [money2(s["principal"]) for s in months],
        T("sch_balance"): [money2(s["balance"]) for s in months]})
    if model == "Rental":
        df = df.drop(columns=[T("sch_loan")])
    if model in ("Rental", "BRRR"):
        # Yearly and monthly side by side; the monthly table is as tall as the yearly one.
        years = by_year(months)
        left, right = st.columns(2, gap="medium")
        with left, st.container(key="sch_year"):
            st.markdown("#### " + T("sch_by_year"))
            sell_y = exit_year
            body = [[(f"**{y['year']}** ←" if y["year"] == sell_y else str(y["year"])),
                     money(y["payment"]), money(y["interest"]), money(y["principal"]),
                     money(y["balance"])] for y in years]
            st.markdown(md_table([T("ret_year"), T("sch_paid"), T("sch_interest"),
                                  T("sch_principal"), T("sch_balance")], body))
            st.caption(T("sch_sell_note", n=sell_y, m=len(months),
                         x=money(months[-1]["balance"])).replace("$", "\\$"))
        with right:
            st.markdown("#### " + T("sch_by_month"))
            st.dataframe(df, hide_index=True, width="stretch",
                         height=max(250, 39 * (len(years) + 1)))
            st.caption(T("sch_scroll", m=len(months)))
    else:
        st.markdown("#### " + T("sch_by_month"))
        st.dataframe(df, hide_index=True, width="stretch",
                     height=min(420, 35 * (len(months) + 1) + 3))

# ---------------------------------------------------------------------------
# Closing costs in the Closing Disclosure layout (Dec 1, 2026)
# ---------------------------------------------------------------------------
def _h(x):
    """Text for the HTML tables: escape it, and keep $ from turning into math."""
    import html
    return html.escape(str(x)).replace("$", "&#36;")


def cd_table(cd, sections, total=None):
    """Closing lines as one styled table: shaded section rows, indented lines,
    and the total as the last row (Dec 10, 2026)."""
    rows = []
    for sec in sections:
        lines = cd["sections"].get(sec, [])
        if not lines:
            continue
        sub = sum(l["amount"] for l in lines)
        rows.append(f'<tr class="sec"><td>{_h(T("cd_sec_" + sec))}</td>'
                    f'<td class="n">{_h(money2(sub))}</td></tr>')
        rows += [f'<tr class="ln"><td>{_h(cd_label(l))}</td>'
                 f'<td class="n">{_h(money2(l["amount"]))}</td></tr>' for l in lines]
    if total:
        rows.append(f'<tr class="tot"><td>{_h(total[0])}</td>'
                    f'<td class="n">{_h(money2(total[1]))}</td></tr>')
    return '<table class="cdt">' + "".join(rows) + "</table>"

def show_buy_cd(cd, title, app_amount):
    """Costs (A-H) on the left, money paid ahead (F+G) on the right (Dec 10, 2026)."""
    if title:
        st.markdown("#### " + title)
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown(cd_table(cd, "ABCEH", (T("cd_costs"), cd["closing_costs"])),
                    unsafe_allow_html=True)
    with right:
        if cd["cash_items"]:
            st.markdown(cd_table(cd, "FG", (T("cd_cash_total"), cd["cash_items"])),
                        unsafe_allow_html=True)
            st.caption(T("cd_cash_items_note"))
            if cd.get("escrow"):
                st.caption(T("cd_escrow_note"))
        if cd.get("proration"):
            key = "cd_prorate_credit" if cd["proration"] < 0 else "cd_prorate_pay"
            st.caption(T(key, x=money2(abs(cd["proration"])),
                         a=cd["proration_from"].strftime("%m/%d/%Y"),
                         b=cd["proration_to"].strftime("%m/%d/%Y")).replace("$", "\\$"))


def show_sale_cd(cd, title, app_amount):
    """Government fees on the left, commission and other fees on the right."""
    if title:
        st.markdown("#### " + title)
    left, right = st.columns(2, gap="large")
    for col, sec in ((left, "E"), (right, "H")):
        if cd["sections"].get(sec):
            col.markdown(cd_table(cd, sec), unsafe_allow_html=True)
    st.markdown(cd_table(cd, "", (T("cd_sale_costs"), cd["total"])), unsafe_allow_html=True)

def ctc_box(title, cd, ctc):
    """One "cash at this closing" box (Dec 14, 2026). ctc: (kind, price, loan, payoff)."""
    kind, price, loan, payoff = ctc
    rows, total = cash_to_close(kind, cd, price, loan, payoff)
    if kind == "buy":
        head, last = "ctc_title_buy", "ctc_total_buy"
    elif kind == "refi":
        head = "ctc_title_refi"
        last = "ctc_total_back" if total >= 0 else "ctc_total_bring"
    else:
        head, last = "ctc_title_sale", "ctc_total_sale"
    body = [f'<tr class="sec"><td colspan="2">{_h(T(head))}<br>'
            f'<span style="font-weight:400">{_h(title)}</span></td></tr>']
    for k, v in rows:
        sign = "−" if v < 0 else ("+" if body[1:] else "")
        body.append(f'<tr><td>{_h(T(k))}</td>'
                    f'<td class="n">{_h(sign + " " + money2(abs(v)) if sign else money2(v))}</td></tr>')
    body.append(f'<tr class="tot"><td>{_h(T(last))}</td>'
                f'<td class="n">{_h(money2(abs(total)))}</td></tr>')
    st.markdown('<table class="cdt ctc">' + "".join(body) + "</table>", unsafe_allow_html=True)


def show_closings(items):
    """Summary first, line items on click (Dec 10, 2026).
    items: (title, cd, kind, note, ctc); ctc feeds the cash-at-closing boxes."""
    st.markdown("#### " + T("cd_sum_title"))
    rows, tc, tx = [], 0.0, 0.0
    for title, cd, kind, _, _ in items:
        cost = cd["closing_costs"] if kind == "buy" else cd["total"]
        cash = cd.get("cash_items", 0.0) if kind == "buy" else 0.0
        tc, tx = tc + cost, tx + cash
        rows.append(f'<tr><td>{_h(title)}</td><td class="n">{_h(money2(cost))}</td>'
                    f'<td class="n">{_h(money2(cash)) if cash else "—"}</td>'
                    f'<td class="n">{_h(money2(cost + cash))}</td></tr>')
    rows.append(f'<tr class="tot"><td>{_h(T("cd_sum_total_row"))}</td>'
                f'<td class="n">{_h(money2(tc))}</td><td class="n">{_h(money2(tx))}</td>'
                f'<td class="n">{_h(money2(tc + tx))}</td></tr>')
    head = "".join(f"<th>{_h(T(k))}</th>" for k in
                   ("cd_sum_closing", "cd_sum_costs", "cd_sum_cash", "cd_sum_total"))
    st.markdown(f'<table class="cdt cds"><tr>{head}</tr>' + "".join(rows) + "</table>",
                unsafe_allow_html=True)
    st.caption(T("cd_sum_note"))
    # Cash you bring to / get back at each closing (Dec 14, 2026)
    st.markdown("#### " + T("ctc_heading"))
    for col, (title, cd, _, _, ctc) in zip(st.columns(len(items), gap="medium"), items):
        with col:
            ctc_box(title, cd, ctc)
    st.caption(T("ctc_note"))
    for title, cd, kind, note, _ in items:
        with st.expander(T("cd_lines", t=title)):
            if kind == "buy":
                show_buy_cd(cd, None, None)
            else:
                show_sale_cd(cd, None, None)
            if note:
                st.caption(note)


with cdt, st.container(key="cd_wrap"):
    st.caption(T("cd_intro"))
    st.warning(T("regz_estimate"))
    q = st.columns([1, 1, 1, 1, 1])
    close_day = q[0].date_input(T("cd_close"), help=T("h_cd_close"), key=K("close_day"))
    commission = opt["commission_pct"]
    st_pts = opt.get("st_points")
    title_in = opt.get("title_total")
    ins_yr = result["insurance_monthly"] * 12
    tax_yr = result["tax_monthly"] * 12
    fees_typed = opt.get("lender_fees")
    if model == "Rental":
        loan = result["loan_amount"]
        buy = purchase_cd(state, location, price, loan, rate / 100, opt.get("points", 0),
                          fees_typed, ins_yr, tax_yr, escrow=True, close=close_day,
                          title_total=title_in)
        last = result["cash_flow_table"][-1]
        sale = sale_cd(state, location, last["sale_price"], commission, last["loan_balance"],
                       exit_year, result["inflation"])
        show_closings([(T("cd_purchase"), buy, "buy", None, ("buy", price, loan, 0)),
                       (T("cd_sale", n=exit_year, o=mn_ord(exit_year)), sale, "sale", None,
                        ("sale", last["sale_price"], 0, last["loan_balance"]))])
    elif model == "BRRR":
        # the seller's tax at the purchase is on today's value, not the value after repairs
        tax_buy = tax_yr * price / arv if result.get("tax_reassessed") else tax_yr
        buy = purchase_cd(state, location, price, result["hm_loan"], hm_rate / 100, st_pts,
                          None, ins_yr, tax_buy, escrow=False, close=close_day, short_term=True)
        # the refinance closes {refi_month} months after the purchase
        m = close_day.month - 1 + refi_month
        y, m = close_day.year + m // 12, m % 12 + 1
        refi_day = close_day.replace(year=y, month=m, day=min(close_day.day, 28))
        refi = refinance_cd(state, location, arv, result["refi_loan"], post_rate / 100,
                            opt.get("points", 0), fees_typed, tax_yr=result["tax_after_refi_yr"],
                            ins_yr=ins_yr, escrow=True, close=refi_day, title_total=title_in,
                            ins_renewal_month=close_day.month)
        sale = sale_cd(state, location, result["sale_price"], commission, years=exit_year,
                       inflation=result["inflation"], payoff=
                       result["remaining_balance"])
        show_closings([(T("cd_purchase_st"), buy, "buy", None,
                        ("buy", price, result["hm_loan"], 0)),
                       (T("cd_refi", m=refi_month, o=mn_ord(refi_month)), refi, "buy",
                        T("cd_refi_date", d=refi_day.strftime("%m/%d/%Y")),
                        ("refi", 0, result["refi_loan"], result["hm_loan"])),
                       (T("cd_sale", n=exit_year, o=mn_ord(exit_year)), sale, "sale", None,
                        ("sale", result["sale_price"], 0, result["remaining_balance"]))])
    else:
        buy = purchase_cd(state, location, price, result["hm_loan"], hm_rate / 100, points,
                          None, ins_yr, tax_yr, escrow=False, close=close_day, short_term=True)
        sale = sale_cd(state, location, arv, commission, result["hm_loan"], hold / 12,
                       result["inflation"])
        show_closings([(T("cd_purchase_st"), buy, "buy", None,
                        ("buy", price, result["hm_loan"], 0)),
                       (T("cd_sale_flip", n=hold, o=mn_ord(hold)), sale, "sale", None,
                        ("sale", arv, 0, result["hm_loan"]))])
    st.caption(T("cd_sources"))
st.divider()
st.caption(T("disclaimer") + " " + T("regz_estimate"))