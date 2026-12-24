"""Tax expenditures of the corporate income tax, 2019 and 2020, read from the Ministry of Finance report.

Writes ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), like
``series_memr_fuel.py``. Values are read, never computed.

Source (corpus of sources-mena, ``corpus/jordanie``, not versioned): Ministry of Finance,
« تقديرات النفقات الضريبية (الضرائب المباشرة وغير المباشرة) للأعوام 2019-2020 », file
``mof-depenses-fiscales-ar.pdf`` (5 pages, undated; bibliography key ``mof-tax-expenditures-2022``),
page 5. The table has a native text layer with English labels in the left column; columns, from
the left: 2020 %GDP, 2020 value, 2019 %GDP, 2019 value (millions of JD).

Rows are found by their English label inside the block that starts at « CORPORATE INCOME TAX »
and ends at « REAL PROPERTY TAXES » (labels « Development Zones » and « Other » also occur in
other blocks of the page, hence the block).

Series (millions of current JD):
``mof-de-is-total``, ``-industrie``, ``-agriculture``, ``-zones-developpement``,
``-zones-developpement-manufacturier``, ``-zones-developpement-autres``, ``-petra``,
``-incitations-investissement``.

Controls (exit code 1 on failure): one row per series; the five lines (industry, agriculture,
development zones, Petra, investment incentives) add up to the total, and the two sub-lines to the
development zones, to the rounding of the publication (0.05).

Usage: ``uv run python scripts/series_mof_tax_expenditures.py [--corpus DIR]``
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

from ppg_core import cache

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "data" / "seriescache"
FICHIER = "mof-depenses-fiscales-ar.pdf"
PAGE = 5

# serie id -> English label at the start of the row (inside the CIT block), in page order.
LIGNES = {
    "mof-de-is-total": "CORPORATE INCOME TAX",
    "mof-de-is-industrie": "Industrial sector",
    "mof-de-is-agriculture": "Argi. Sector",
    "mof-de-is-zones-developpement": "Development Zones",
    "mof-de-is-zones-developpement-manufacturier": "Manufacturing activities",
    "mof-de-is-zones-developpement-autres": "Other",
    "mof-de-is-petra": "Petra Province",
    "mof-de-is-incitations-investissement": "Investment incentives",
}
LIBELLES_SOURCE = {
    "mof-de-is-total": "ضريبة الدخل على الشركات",
    "mof-de-is-industrie": "القطاع الصناعي",
    "mof-de-is-agriculture": "القطاع الزراعي",
    "mof-de-is-zones-developpement": "المناطق التنموية",
    "mof-de-is-zones-developpement-manufacturier": "الأنشطة التحويلية",
    "mof-de-is-zones-developpement-autres": "باقي الأنشطة الاقتصادية",
    "mof-de-is-petra": "إقليم البتراء",
    "mof-de-is-incitations-investissement": "إعفاء تشجيع الاستثمار",
}
NOMBRE = re.compile(r"\d[\d,]*(?:\.\d+)?")
TOL = 0.05


def nettoyer(ligne: str) -> str:
    """Remove the bidi control characters of the text layer."""
    return re.sub(r"[\u202a-\u202e\u200e\u200f]", "", ligne)


def lire(pdf: Path) -> dict[str, dict[int, float]]:
    texte = subprocess.run(["pdftotext", "-layout", "-f", str(PAGE), "-l", str(PAGE), str(pdf), "-"],
                           check=True, capture_output=True, text=True).stdout
    lignes = [nettoyer(l).strip() for l in texte.splitlines()]
    debut = next(i for i, l in enumerate(lignes) if l.startswith("CORPORATE INCOME TAX"))
    fin = next(i for i, l in enumerate(lignes) if i > debut and l.startswith("REAL PROPERTY TAXES"))
    bloc = lignes[debut:fin]
    valeurs: dict[str, dict[int, float]] = {}
    for sid, lib in LIGNES.items():
        trouvees = [l for l in bloc if l.startswith(lib)]
        if len(trouvees) != 1:
            sys.exit(f"[series_mof_tax_expenditures] {lib!r} : {len(trouvees)} ligne(s) dans le bloc IS")
        nombres = [float(n.replace(",", "")) for n in NOMBRE.findall(trouvees[0][len(lib):])]
        if len(nombres) < 4:
            sys.exit(f"[series_mof_tax_expenditures] {lib!r} : {nombres} (4 nombres attendus)")
        pib20, v20, pib19, v19 = nombres[:4]
        valeurs[sid] = {2019: v19, 2020: v20}
    return valeurs


def controler(v: dict[str, dict[int, float]]) -> list[str]:
    erreurs = []
    for an in (2019, 2020):
        cinq = sum(v[s][an] for s in ("mof-de-is-industrie", "mof-de-is-agriculture",
                                      "mof-de-is-zones-developpement", "mof-de-is-petra",
                                      "mof-de-is-incitations-investissement"))
        if abs(cinq - v["mof-de-is-total"][an]) > TOL:
            erreurs.append(f"{an} : somme des cinq lignes {cinq:.2f} ≠ total {v['mof-de-is-total'][an]}")
        zd = v["mof-de-is-zones-developpement-manufacturier"][an] + v["mof-de-is-zones-developpement-autres"][an]
        if abs(zd - v["mof-de-is-zones-developpement"][an]) > TOL:
            erreurs.append(f"{an} : sous-lignes des zones {zd:.2f} ≠ {v['mof-de-is-zones-developpement'][an]}")
    return erreurs


def main() -> None:
    defaut = Path(os.path.expandvars("${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie"))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--corpus", type=Path, default=defaut)
    a = ap.parse_args()
    v = lire(a.corpus / FICHIER)
    erreurs = controler(v)
    if erreurs:
        print("\n".join(erreurs), file=sys.stderr)
        sys.exit(1)
    for sid, par_an in v.items():
        cache.ecrire(sid, [
            {"periode": an, "valeur": val, "base": "",
             "source": f"Ministry of Finance, tax expenditure estimates 2019-2020, p. {PAGE}, "
                       f"line « {LIBELLES_SOURCE[sid]} », column “value” ({an})"}
            for an, val in sorted(par_an.items())], SORTIE)
    print(f"[series_mof_tax_expenditures] {len(v)} séries écrites, contrôles OK")


if __name__ == "__main__":
    main()
