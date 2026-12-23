"""Frozen tests of the extraction scripts: re-run each one into a temporary folder and compare
with the versioned snapshot ``data/seriescache``. Skipped when the corpus of sources-mena is
absent (PDF not versioned). Spot values read at the image are also frozen."""
from __future__ import annotations

import csv
import importlib
import sys
import os
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()  # racine commune des sources
CACHE = RACINE / "data" / "seriescache"
CORPUS = SOURCES / "mena" / "corpus" / "jordanie"
sys.path.insert(0, str(RACINE / "scripts"))

SCRIPTS = {
    "series_budget": ["jo-budget-art-253", "jo-budget-art-253-estime"],
    "series_mof": ["mof-subv-produits-mensuel"],
    "series_mof_2008": ["mof-subv-produits-2003-2007", "mof-subv-denrees-2003-2007",
                        "mof-subv-petrole-2003-2007"],
    "series_imf_2013": ["imf-cr13130-subv-carburants", "imf-cr13130-subv-carburants-programme",
                        "imf-cr13130-subv-alimentaires", "imf-cr13130-subv-alimentaires-programme"],
}


def lire(chemin: Path) -> dict[str, tuple[str, str]]:
    with chemin.open(encoding="utf-8") as f:
        return {r["periode"]: (r["valeur"], r["source"]) for r in csv.DictReader(f)}


@pytest.mark.parametrize("module", sorted(SCRIPTS))
def test_reextraction_egale_cache(module, tmp_path):
    series = SCRIPTS[module]
    if not CORPUS.is_dir():
        pytest.skip("corpus sources-mena absent")
    # series_mof cross-checks against jo-budget-art-253 in the output folder
    for s in ("jo-budget-art-253",):
        if (CACHE / f"{s}.csv").exists():
            (tmp_path / f"{s}.csv").write_bytes((CACHE / f"{s}.csv").read_bytes())
    mod = importlib.import_module(module)
    assert mod.main(["--corpus", str(CORPUS), "--sortie", str(tmp_path)]) == 0
    for s in series:
        assert lire(tmp_path / f"{s}.csv") == lire(CACHE / f"{s}.csv"), s


@pytest.mark.parametrize("serie, periode, valeur", [
    ("jo-budget-art-253", "2015", 195.402),
    ("jo-budget-art-253", "2024", 217.6),
    ("jo-budget-art-253-estime", "2017", 180.0),
    ("jo-budget-art-253-estime", "2026", 251.0),
    ("mof-subv-produits-mensuel", "2025-12", 93.0),
    ("mof-subv-produits-mensuel", "2026-09", 29.9),
    ("mof-subv-produits-2003-2007", "2005", 600.1),
    ("mof-subv-denrees-2003-2007", "2007", 200.4),
    ("mof-subv-petrole-2003-2007", "2005", 530.8),
    ("imf-cr13130-subv-carburants", "2011", 567.0),
    ("imf-cr13130-subv-carburants-programme", "2013", 166.0),
    ("imf-cr13130-subv-alimentaires", "2016", 203.0),
])
def test_valeurs_relues_a_l_image(serie, periode, valeur):
    v = lire(CACHE / f"{serie}.csv")[periode][0]
    assert float(v) == pytest.approx(valeur, abs=1e-6)
