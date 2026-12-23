"""Frozen values of fig-sub-electricity-households (EMRC household schedules, 2016 and 2022).

The rates are those of the brochure emrc-retail-tariff-2022 (table p. 16; § 6, pp. 6-8); the
averages quoted in the chapter text are calculated from them.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "site" / "en" / "subsidies"))

from figures import electricity_tariff as et  # noqa: E402


@pytest.mark.parametrize("cle,kwh,moyenne", [
    ("y2016", 300, 51.2), ("y2016", 1000, 114.7),
    ("subsidised", 300, 50.0), ("subsidised", 1000, 125.0),
    ("unsubsidised", 1000, 120.0), ("subsidised_net", 300, 43.3),
])
def test_moyennes_du_texte(cle, kwh, moyenne):
    assert round(et.facture(cle, kwh) / kwh, 1) == moyenne


def test_croisement_subventionne_non_subventionne():
    # 45 000 + 200 (x - 600) = 120 x  →  x = 937.5 kWh
    assert et.facture("subsidised", 937.5) == pytest.approx(et.facture("unsubsidised", 937.5))
    assert et.facture("subsidised", 900) < et.facture("unsubsidised", 900)
    assert et.facture("subsidised", 950) > et.facture("unsubsidised", 950)


def test_subvention_fixe_bornes():
    assert [et.subvention_fixe(k) for k in (50, 51, 200, 201, 600, 601)] == [
        0, 2500, 2500, 2000, 2000, 0]
