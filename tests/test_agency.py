"""Fannie Mae / Freddie Mac view (Nov 29, 2026). Rules from Fannie Selling Guide
B3-3.1-08, B3-6-02 and the Eligibility Matrix; Freddie Guide 5306.1 and 4203."""
import pytest
from engine import agency


def test_net_rental_income():
    assert agency.net_rental_income(2500, 1937) == pytest.approx(-62)       # loss
    assert agency.net_rental_income(2800, 1500) == pytest.approx(600)       # gain


@pytest.mark.parametrize("units, purpose, cap", [
    (1, "purchase", 0.85), (2, "purchase", 0.75), (4, "purchase", 0.75),
    (1, "rate_term", 0.75), (2, "rate_term", 0.75),
    (1, "cash_out", 0.75), (2, "cash_out", 0.70)])
def test_max_ltv(units, purpose, cap):
    assert agency.max_ltv(units, purpose) == cap


def test_dti_gain_adds_to_income():
    # 2,500 debts / (8,000 + 600 gain) = 29.07%
    assert agency.dti(8000, 2500, 600) == pytest.approx(2500 / 8600)


def test_dti_loss_adds_to_debts():
    # (2,500 + 62 loss) / 8,000 = 32.03%
    assert agency.dti(8000, 2500, -62) == pytest.approx(2562 / 8000)


@pytest.mark.parametrize("ratio, band", [(0.36, "OK36"), (0.3601, "OK45"),
                                         (0.45, "OK45"), (0.46, "OK50"),
                                         (0.50, "OK50"), (0.5001, "OVER")])
def test_dti_band(ratio, band):
    assert agency.dti_band(ratio) == band


def test_dti_needs_income():
    with pytest.raises(ValueError):
        agency.dti(0, 1000, -50)
