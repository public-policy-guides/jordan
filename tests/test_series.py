"""Frozen tests of the extraction scripts: re-run each one into a temporary folder and compare
with the versioned snapshot ``data/seriescache``. Skipped when the corpus of the Jordan sources repository is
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
CORPUS = SOURCES / "jordan" / "corpus" / "national-sources"
sys.path.insert(0, str(RACINE / "scripts"))

SCRIPTS = {
    "series_budget": ["jo-budget-art-253", "jo-budget-art-253-estime", "jo-budget-interets"],
    "series_budget_finances": ["jo-budget-eco-g21", "jo-budget-eco-g22", "jo-budget-eco-g24",
                               "jo-budget-eco-g25", "jo-budget-eco-g26", "jo-budget-eco-g27",
                               "jo-budget-eco-g28", "jo-budget-eco-g31",
                               "jo-budget-solde-avant-dons", "jo-budget-solde-apres-dons"],
    "series_budget_capital": ["jo-budget-cap-g21", "jo-budget-cap-g22", "jo-budget-cap-g25",
                              "jo-budget-cap-g26", "jo-budget-cap-g26-2018", "jo-budget-cap-g28",
                              "jo-budget-cap-g31", "jo-budget-cap-a508"],
    "series_budget_fonction": ["jo-budget-fonction-01", "jo-budget-fonction-02",
                              "jo-budget-fonction-03", "jo-budget-fonction-04",
                              "jo-budget-fonction-05", "jo-budget-fonction-06",
                              "jo-budget-fonction-07", "jo-budget-fonction-08",
                              "jo-budget-fonction-09", "jo-budget-fonction-10",
                              "jo-budget-fonction-01-2021", "jo-budget-fonction-02-2021",
                              "jo-budget-fonction-03-2021", "jo-budget-fonction-04-2021",
                              "jo-budget-fonction-05-2021", "jo-budget-fonction-06-2021",
                              "jo-budget-fonction-07-2021", "jo-budget-fonction-08-2021",
                              "jo-budget-fonction-09-2021", "jo-budget-fonction-10-2021"],
    "series_dette": ["jo-dette-exterieure-cbj", "jo-dette-interieure-brute-cbj",
                     "jo-dette-interieure-gouv-central-cbj", "jo-dette-interieure-unites-cbj",
                     "jo-dette-totale-mof", "jo-dette-interieure-mof", "jo-dette-exterieure-mof",
                     "jo-dette-interieure-budgetaire-mof", "jo-dette-interieure-garantie-mof"],
    "series_budget_financement": ["jo-budget-fin-total-sources-reel", "jo-budget-fin-total-emplois-reel",
                                  "jo-budget-fin-emp-deficit-reel", "jo-budget-fin-emp-amort-interieur-reel",
                                  "jo-budget-fin-emp-remb-ext-reel", "jo-budget-fin-src-emprunts-interieurs-reel",
                                  "jo-budget-fin-src-emprunts-ext-appui-budget-reel",
                                  "jo-budget-fin-total-sources-loi", "jo-budget-fin-emp-deficit-loi"],
    "series_mof": ["mof-subv-produits-mensuel", "mof-subv-produits-mensuel-long",
                   "mof-subv-strategiques-mensuel"],
    "series_mof_tax_expenditures": ["mof-de-is-total", "mof-de-is-agriculture", "mof-de-ir-total",
                                    "mof-de-ir-famille-sous-seuil", "mof-de-tgv-int-total",
                                    "mof-de-tgv-int-taux-0", "mof-de-tgv-imp-total",
                                    "mof-de-tgv-imp-preferentielles"],
    "series_mof_2008": ["mof-subv-produits-2003-2007", "mof-subv-denrees-2003-2007",
                        "mof-subv-petrole-2003-2007"],
    "series_imf_2013": ["imf-cr13130-subv-carburants", "imf-cr13130-subv-carburants-programme",
                        "imf-cr13130-subv-alimentaires", "imf-cr13130-subv-alimentaires-programme"],
    "series_memr_fuel": ["memr-prix-essence-90", "memr-prix-essence-95", "memr-prix-diesel",
                         "memr-prix-kerosene", "memr-prix-gpl-12kg"],
}


def lire(chemin: Path) -> dict[str, tuple[str, str]]:
    with chemin.open(encoding="utf-8") as f:
        return {r["periode"]: (r["valeur"], r["source"]) for r in csv.DictReader(f)}


@pytest.mark.parametrize("module", sorted(SCRIPTS))
def test_reextraction_egale_cache(module, tmp_path):
    series = SCRIPTS[module]
    if not CORPUS.is_dir():
        pytest.skip("corpus of the Jordan sources repository absent")
    # series_mof cross-checks against jo-budget-art-253 in the output folder
    for s in ("jo-budget-art-253",):
        if (CACHE / f"{s}.csv").exists():
            (tmp_path / f"{s}.csv").write_bytes((CACHE / f"{s}.csv").read_bytes())
    mod = importlib.import_module(module)
    extra = ["--diagnostics", str(tmp_path)] if module == "series_budget_financement" else []
    assert mod.main(["--corpus", str(CORPUS), "--sortie", str(tmp_path), *extra]) == 0
    for s in series:
        assert lire(tmp_path / f"{s}.csv") == lire(CACHE / f"{s}.csv"), s


@pytest.mark.parametrize("serie, periode, valeur", [
    ("jo-budget-art-253", "2015", 195.402),
    ("mof-de-ir-total", "2019", 423.6),               # MoF tax expenditures 2019-2020, p. 5 (image)
    ("mof-de-ir-famille-sous-seuil", "2020", 111.05), # same page, « عائلة مع دخل أقل من حد الاعفاء العائلي »
    ("mof-de-tgv-int-taux-0", "2019", 310.1),         # same page, GST domestic, due to 0% rate
    ("mof-de-tgv-imp-taux-reduits", "2020", 321.85),  # same page, GST imports, due to reduced rates
    ("jo-budget-art-253", "2024", 217.6),
    ("jo-budget-art-253-estime", "2017", 180.0),
    ("jo-budget-art-253-estime", "2026", 251.0),
    ("jo-budget-eco-g21", "2023", 4739.72781),    # law 2025, table 15, PDF p. 28 (image): 4,739,727,810
    ("jo-budget-eco-g22", "2023", 607.063319),    # same page, group 22 total
    ("jo-budget-eco-g24", "2022", 1427.67117),    # law 2024, table 15, PDF p. 28, group 24 total
    ("jo-budget-cap-g21", "2008", 42.292758),     # law 2010, table 16, PDF p. 19 (image): 42292758 JD
    ("jo-budget-cap-g31", "2015", 678.633),       # law 2017, table 17, PDF p. 21 (image): 678,633 thousand JD
    ("jo-budget-cap-g26", "2015", 251.719),       # same page, last year before the 509 -> 520 reclassification
    ("jo-budget-cap-g26", "2014", 249.845753),    # law 2016, table 16, PDF p. 20 (image): 249,845,753 JD
    ("jo-budget-cap-g31", "2014", 659.537904),    # same page
    ("jo-budget-fonction-01", "2015", 1370.891),       # law 2017, table 13, PDF p. 15 (image): 1,370,891 thousand JD
    ("jo-budget-fonction-04", "2015", 512.18),         # same page, function 704
    ("jo-budget-fonction-05", "2015", 45.669),         # same page, function 705
    ("jo-budget-fonction-01-2021", "2019", 1545.002227),  # law 2021, table 13, PDF p. 20 (image): 1,545,002,227 JD
    ("jo-budget-fonction-02-2021", "2019", 1227.874002),  # same page, function 702
    ("jo-budget-fonction-03-2021", "2019", 1370.382977),  # same page, function 703
    ("jo-budget-fonction-04-2021", "2019", 475.771388),   # law 2021, table 13, PDF p. 21 (image)
    ("jo-budget-fonction-03-2021", "2024", 1679.315954),  # law 2026, table 13, PDF p. 21 (image): 1,679,315,954 JD
    ("jo-budget-fonction-04-2021", "2024", 467.565428),   # law 2026, table 13, PDF p. 22 (image): 467,565,428 JD
    ("jo-budget-interets", "2007", 367.406),      # law 2009, table 6 (image): 367,406 thousand JD
    ("jo-budget-interets", "2014", 925.99),       # law 2016, table 6, PDF p. 6 (image): 925,990
    ("jo-budget-interets", "2024", 2078.134706),  # law 2026, table 6 = group 24 of table 15
    ("jo-budget-cap-g22", "2024", 309.885975),    # law 2026, table 17, PDF p. 32 (image): 309,885,975 JD
    ("jo-budget-cap-g25", "2024", 269.07355),     # same page
    ("jo-budget-solde-apres-dons", "2022", -1552.555899),  # law 2024, table 6: 1,552,555,899-
    ("jo-budget-solde-avant-dons", "2022", -2344.734463),  # law 2024, table 6: 2,344,734,463-
    ("jo-budget-solde-apres-dons", "2007", -615.114),      # law 2009, table 6: deficit printed +615,114 (thousand JD), sign reversed
    ("jo-dette-exterieure-cbj", "2019", 12338.2),          # CBJ bulletin, sheet si_18, last line, first column
    ("jo-dette-interieure-brute-cbj", "2019", 17738.1),    # CBJ bulletin, sheet si_19, Gross Domestic Debt
    ("jo-dette-interieure-brute-cbj", "1998", 1152.0),     # idem, last column (1998)
    ("jo-dette-totale-mof", "2025", 36559.9),              # MoF bulletin Oct. 2026, table 34, PDF p. 46
    ("jo-dette-totale-mof", "2019", 23958.5),              # MoF half-yearly report 2020, PDF p. 12 (image)
    ("jo-dette-exterieure-mof", "2019", 11970.4),          # same page (image)
    ("jo-dette-interieure-garantie-mof", "2022", 2553.1),    # MoF bulletin Oct. 2026, table 37, PDF p. 49 (image)
    ("jo-dette-interieure-garantie-mof", "2025", 3934.0),    # same page (image)
    ("jo-dette-interieure-budgetaire-mof", "2025", 12163.5), # table 36, PDF p. 48
    ("jo-dette-exterieure-mof", "2022", 16488.9),          # table 34, PDF p. 46
    ("jo-budget-fin-total-sources-reel", "2022", 8707.216702),        # law 2024, table 6, financing, PDF p. 9 (image)
    ("jo-budget-fin-src-emprunts-interieurs-reel", "2022", 4902.449831),
    ("jo-budget-fin-src-emprunts-ext-appui-budget-reel", "2022", 1874.666903),
    ("jo-budget-fin-emp-amort-interieur-reel", "2022", 3685.971),
    ("jo-budget-fin-emp-remb-ext-reel", "2022", 575.122396),
    ("jo-budget-fin-emp-deficit-loi", "2024", 2068.685),                # same page, column « 2024 estimated »
    ("jo-budget-fin-src-emprunts-interieurs-loi", "2011", 5053.158),    # law 2011, table 6, PDF p. 6 (image, thousands of JD)
    ("jo-budget-fin-emp-autres-utilisations-reel", "2014", 1773.06),    # law 2016, table 6, PDF p. 6 (image)
    ("jo-budget-fin-emp-remb-ext-reel", "2017", 709.221),               # law 2019, table 6, p. 8 (image)
    ("jo-budget-fin-total-sources-loi", "2024", 7498.744),
    ("jo-dette-totale-mof", "2020", 26499.3),              # MoF bulletin Jan. 2022, table 37, PDF p. 60 (image) = half-yearly report 2021
    ("jo-dette-totale-mof", "2021", 28763.1),              # same page (image)
    ("jo-dette-interieure-mof", "2021", 13625.6),
    ("jo-dette-interieure-mof", "2019", 11988.1),          # same page (image), read, not derived
    ("jo-dette-totale-mof", "2018", 22883.3),              # same page (image), revised value
    ("jo-dette-totale-mof", "2016", 21887.5),              # MoF bulletin Jan. 2021, table 9, PDF p. 37 (image)
    ("jo-dette-exterieure-mof", "2017", 11823.2),          # same page (image)
    ("jo-dette-interieure-garantie-mof", "2016", 2542.7),  # same page (image)
    ("jo-dette-interieure-budgetaire-mof", "2017", 7756.8),  # bulletin Jan. 2021, table 13, PDF p. 42 (image)
    ("jo-dette-interieure-budgetaire-mof", "2018", 8283.3),  # bulletin Jan. 2022, table 41, PDF p. 65 (image)
    ("jo-dette-interieure-garantie-mof", "2021", 2272.8),  # same page (image)
    ("mof-subv-produits-mensuel", "2025-12", 93.0),
    ("mof-subv-produits-mensuel", "2026-09", 29.9),
    ("mof-subv-produits-mensuel-long", "2025-08", 30.0),  # bulletin 2025-08, table 4, PDF p. 20
    ("mof-subv-strategiques-mensuel", "2024-12", 190.0),  # bulletin 2025-08, table 4, PDF p. 20 (sibling line)
    ("mof-subv-produits-mensuel-long", "2025-02", 5.0),   # same, revised (0.0 in the bulletins Feb.-Jun. 2025)
    ("mof-subv-produits-2003-2007", "2005", 600.1),
    ("jo-budget-ir-societes", "2007", 396.358),          # law 2009, table 8, art. 1112
    ("jo-budget-ir-societes", "2024", 1229.691951),      # law 2026, table 8, art. 1112
    ("jo-budget-contribution-nationale", "2024", 173.863098),  # law 2026, art. 1113
    ("mof-subv-denrees-2003-2007", "2007", 200.4),
    ("mof-subv-petrole-2003-2007", "2005", 530.8),
    ("imf-cr13130-subv-carburants", "2011", 567.0),
    ("imf-cr13130-subv-carburants-programme", "2013", 166.0),
    ("imf-cr13130-subv-alimentaires", "2016", 203.0),
    ("memr-prix-essence-90", "2008-01", 430.0),
    ("memr-prix-essence-90", "2008-12", 370.0),   # column 12/14-1 (image 2008)
    ("memr-prix-gpl-12kg", "2008-01", 4.25),
    ("memr-prix-essence-90", "2011-01", 655.0),   # column 1/11-1/1
    ("memr-prix-gpl-12kg", "2012-12", 10.0),
    ("memr-prix-diesel", "2015-12", 400.0),
    ("memr-prix-gpl-12kg", "2015-12", 7.5),       # 1 Dec; 7.00 from 7 Dec
    ("memr-prix-essence-90", "2016-06", 560.0),   # 6/22-1 column
    ("memr-prix-essence-90", "2018-06", 860.0),   # one-day column 6/1; 815 from 2 June
    ("memr-prix-essence-90", "2019-01", 695.0),
    ("memr-prix-essence-95", "2019-01", 905.0),
    ("memr-prix-diesel", "2019-01", 560.0),
    ("memr-prix-kerosene", "2019-01", 560.0),
    ("memr-prix-gpl-12kg", "2019-01", 7.0),
    ("memr-prix-essence-90", "2019-06", 750.0),   # 780 from 11 June
    ("memr-prix-diesel", "2020-12", 470.0),
    ("memr-prix-kerosene", "2023-01", 785.0),     # 620 from 3 January
    ("memr-prix-essence-90", "2024-12", 860.0),
    ("memr-prix-essence-95", "2024-12", 1105.0),
    ("memr-prix-diesel", "2024-12", 680.0),
    ("memr-prix-kerosene", "2024-12", 620.0),
    ("memr-prix-essence-90", "2026-05", 1000.0),
    ("memr-prix-essence-95", "2026-05", 1310.0),
    ("memr-prix-diesel", "2026-05", 790.0),
    ("memr-prix-kerosene", "2026-05", 550.0),
])
def test_valeurs_relues_a_l_image(serie, periode, valeur):
    v = lire(CACHE / f"{serie}.csv")[periode][0]
    assert float(v) == pytest.approx(valeur, abs=1e-6)
