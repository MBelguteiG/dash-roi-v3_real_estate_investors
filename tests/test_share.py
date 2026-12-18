"""Save and share a deal by link (Dec 18, 2026)."""
from datetime import date
from pathlib import Path

from streamlit.testing.v1 import AppTest

import share
from engine.closing import locations_for

APP = str(Path(__file__).resolve().parent.parent / "app.py")

BRRR = dict(price=250000, rehab=50000, arv=410000, rent=3700, years=10, goal=12,
            hm_ltv=80, hm_rate=11, repair_months=3, refi_month=12, refi_ltv=75,
            post_rate=7.125)


def app(params=None):
    at = AppTest.from_file(APP, default_timeout=60)
    for k, v in (params or {}).items():
        at.query_params[k] = v
    return at.run()


def tiles(at):
    return [(m.label, m.value) for m in at.metric]


# --- encode / decode ---

def test_round_trip():
    p = share.encode("BRRR", "Conservative", "mn", "California", "Condo",
                     location="Los Angeles", refi="Rate/Term", major=True,
                     close=date(2027, 3, 15), numbers={**BRRR, "hoa": 250.0})
    got = share.decode(p, locations_for)
    assert got["model"] == "BRRR" and got["scenario"] == "Conservative"
    assert got["lang"] == "mn" and got["state"] == "California" and got["ptype"] == "Condo"
    assert got["refi"] == "Rate/Term" and got["major"] is True
    assert got["close"] == date(2027, 3, 15)
    assert got["numbers"] == {**BRRR, "hoa": 250.0}


def test_whole_number_boxes_get_whole_numbers():
    got = share.decode({"price": "250000.0", "years": "10", "rate": "6.875"})
    assert got["numbers"]["price"] == 250000 and isinstance(got["numbers"]["price"], int)
    assert isinstance(got["numbers"]["years"], int)
    assert got["numbers"]["rate"] == 6.875


def test_bad_values_are_left_out():
    got = share.decode({"m": "Condo", "sc": "x", "st": "Texas", "price": "abc",
                        "years": "2.5", "rate": "nan", "close": "13/45/2027",
                        "loc": "Nowhere", "evil": "1"}, locations_for)
    assert got == {"numbers": {}}


def test_income_and_debts_never_in_link():
    p = share.encode("Rental", "Base", "en", "Illinois", "SFH",
                     numbers={"price": 300000, "ag_inc": 9000, "ag_debts": 500})
    assert "ag_inc" not in p and "ag_debts" not in p and p["price"] == "300000"


def test_empty_boxes_and_english_left_out():
    p = share.encode("Rental", "Base", "en", "Illinois", "SFH", numbers={"price": None})
    assert "price" not in p and "lang" not in p


# --- the page ---

def test_blank_page_has_no_warnings():
    at = app()
    assert not at.exception
    assert not at.warning
    assert at.query_params["m"] in ("Rental", ["Rental"])


def test_link_opens_the_deal():
    p = share.encode("BRRR", "Base", "en", "Illinois", "SFH", refi="Cash-Out",
                     numbers=BRRR)
    at = app(p)
    assert not at.exception
    assert at.session_state["model"] == "BRRR"
    assert at.session_state["BRRR_price"] == 250000
    assert at.session_state["BRRR_post_rate"] == 7.125
    assert len(at.metric) >= 4      # the deal is fully filled in, results show


def test_page_keeps_deal_in_address_and_link_gives_same_results():
    at = app({"m": "Rental"})
    for ni in at.number_input:
        name = (ni.key or "").removeprefix("Rental_")
        v = dict(price=300000, down=25, rate=7, rent=2600, years=10, goal=10,
                 points=1.0, hoa=150).get(name)
        if v is not None:
            ni.set_value(v)
    at.run()
    assert not at.exception
    params = {k: (v[0] if isinstance(v, list) else v) for k, v in at.query_params.items()}
    assert params["price"] == "300000" and params["points"] == "1" and params["hoa"] == "150"
    again = app(params)
    assert tiles(again) == tiles(at)


def test_mongolian_link():
    at = app({"lang": "mn", "m": "Flip"})
    assert not at.exception
    assert at.session_state["lang"] == "mn"
    assert at.session_state["model"] == "Flip"


def test_clear_all_boxes():
    at = app(share.encode("BRRR", "Base", "en", "Illinois", "SFH", numbers=BRRR))
    at.button(key="share_clear").click().run()
    assert at.session_state["BRRR_price"] is None if "BRRR_price" in at.session_state else True
    assert "price" not in at.query_params
