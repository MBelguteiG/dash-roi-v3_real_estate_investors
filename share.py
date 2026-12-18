"""Save and share a deal by link (Dec 18, 2026).

The deal's boxes are kept in the page address (query parameters), so a link
opens the same deal with the same numbers. No accounts, no database.

    ?m=BRRR&sc=Base&st=Illinois&pt=SFH&price=250000&rehab=50000&...

Only deal boxes go into the link. Income and monthly debts (Fannie Mae /
Freddie Mac DTI) are personal, so they are never put in a link.
This file does no financial maths.
"""
from datetime import date

MODELS = ["Rental", "BRRR", "Flip"]
SCENARIOS = ["Conservative", "Base", "Aggressive"]
LANGS = ["en", "mn"]
STATES = ["Illinois", "California"]
TYPES = ["SFH", "Condo", "Townhouse", "Duplex"]
REFI = ["Cash-Out", "Rate/Term"]

# Number boxes that can go into a link: name -> whole number (True) or not.
# A whole-number box in Streamlit refuses a decimal value, so the type matters.
NUMBERS = {
    "price": True, "rent": True, "years": True, "rehab": True, "arv": True,
    "repair_months": True, "refi_month": True, "hold": True,
    "utilities": True, "upkeep": True,
    "down": False, "rate": False, "goal": False, "hm_ltv": False, "hm_rate": False,
    "refi_ltv": False, "post_rate": False, "lender_fee": False,
    "hoa": False, "tax_yr": False, "ins_yr": False, "points": False,
    "dscr_min": False, "fees": False, "commission": False, "title_total": False,
    "st_points": False,
}
PRIVATE = {"ag_inc", "ag_debts"}      # never in a link


def _num(text, whole):
    try:
        v = float(text)
    except (TypeError, ValueError):
        return None
    if v != v or v in (float("inf"), float("-inf")):
        return None
    if whole:
        return int(round(v)) if abs(v - round(v)) < 1e-9 else None
    return v


def _fmt(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, int) or float(v).is_integer():
        return str(int(v))
    return repr(float(v))


def decode(params, locations_for=None):
    """Link parameters -> what to put in the page's boxes.

    Returns a dict with model, scenario, lang, state, ptype, location, refi,
    major, close and numbers {name: value}. Anything unknown or malformed is
    left out, so a broken link opens an empty page instead of an error.
    """
    get = lambda k: (params.get(k) or None)
    out = {"numbers": {}}
    for key, allowed, name in (("m", MODELS, "model"), ("sc", SCENARIOS, "scenario"),
                               ("lang", LANGS, "lang"), ("st", STATES, "state"),
                               ("pt", TYPES, "ptype"), ("rt", REFI, "refi")):
        v = get(key)
        if v in allowed:
            out[name] = v
    loc = get("loc")
    if loc and locations_for and loc in locations_for(out.get("state", STATES[0])):
        out["location"] = loc
    if get("mr") in ("0", "1"):
        out["major"] = get("mr") == "1"
    try:
        out["close"] = date.fromisoformat(get("close"))
    except (TypeError, ValueError):
        pass
    for name, whole in NUMBERS.items():
        v = _num(get(name), whole)
        if v is not None:
            out["numbers"][name] = v
    return out


def encode(model, scenario, lang, state, ptype, location=None, refi=None, major=None,
           close=None, numbers=None):
    """What is on the page -> link parameters (a dict of short text values).
    Empty boxes are left out; private boxes are never included."""
    p = {"m": model, "sc": scenario}
    if lang != "en":
        p["lang"] = lang
    p["st"], p["pt"] = state, ptype
    if location:
        p["loc"] = location
    if model == "BRRR":
        if refi:
            p["rt"] = refi
        if major:
            p["mr"] = "1"
    if close:
        p["close"] = close.isoformat()
    for name, v in (numbers or {}).items():
        if name in PRIVATE or name not in NUMBERS or v is None:
            continue
        s = _fmt(v)
        if s is not None:
            p[name] = s
    return p


def link(base_url, params):
    """Full link to share."""
    from urllib.parse import urlencode
    base = (base_url or "").split("?")[0]
    return base + "?" + urlencode(params) if params else base
