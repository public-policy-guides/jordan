"""Fuel and food subsidies, 2011-2016, read from table 2a of IMF Country Report 13/130 (2013).

Writes ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), like
``series_mof_2008.py``. Values are read, never computed; periods are years.

Source (corpus of sources-mena, ``corpus/jordanie``, not versioned): IMF, « Jordan: First Review
Under the Stand-By Arrangement… », Country Report 13/130 (April 2013),
``fmi-cr-13-130-sba-premiere-revue-2013-en.pdf``, table 2a « Jordanian Central Government: Summary
of Fiscal Operations, 2011–18 » (in millions of Jordanian dinars). Columns, as printed:
2011 ; 2012 « Prog. » ; 2012 « Prel. » ; 2013 « Prog. 1/ » ; 2013 (revised programme) ; then
« Projections » 2014-2018. Only 2011-2016 are written, the span used by the chapter.

Series (million JD), two per line so that no two vintages share a column:
- ``imf-cr13130-subv-carburants`` / ``imf-cr13130-subv-alimentaires``: « Fuel subsidies » /
  « Food subsidy », 2011, 2012 preliminary, 2013 revised programme, 2014-2016 projections;
- ``…-programme``: the same lines, 2012 and 2013 programme columns.

Controls: the header reads 2011 2012 2012 2013 2013 2014 … 2018 under « Prog. Prel. Prog. 1/ »;
each line has ten values. A failed control is printed and the script exits with code 1.

Usage: ``uv run python scripts/series_imf_2013.py [--corpus ${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie]``
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from series_mof import CORPUS, SORTIE, pages

RAPPORT = "fmi-cr-13-130-sba-premiere-revue-2013-en.pdf"
TITRE = "Table 2a. Jordanian Central Government: Summary of Fiscal Operations, 2011"
# printed columns, left to right
COLONNES = [(2011, "actual"), (2012, "prog"), (2012, "prel"), (2013, "prog"), (2013, "revised"),
            (2014, "proj"), (2015, "proj"), (2016, "proj"), (2017, "proj"), (2018, "proj")]
LIGNES = {"carburants": "Fuel subsidies", "alimentaires": "Food subsidy"}
_NOMBRE = re.compile(r"(?<![\d.,])-?\d{1,3}(?:,\d{3})*(?![\d.,])")


def lire(pdf: Path) -> tuple[int, dict[str, list[float]]]:
    """(PDF page, {line: [ten printed values]})."""
    trouvees = [(i, p) for i, p in enumerate(pages(pdf)) if any(TITRE in ln for ln in p)]
    if len(trouvees) != 1:
        raise ValueError(f"tableau 2a : pages {[i + 1 for i, _ in trouvees]}")
    i, lignes = trouvees[0]
    if not any(re.search(r"Prog\.\s+Prel\.\s+Prog\.\s*1/", ln) for ln in lignes):
        raise ValueError("tableau 2a : en-tête « Prog. Prel. Prog. 1/ » introuvable")
    if not any(re.search(r"2011\s+2012\s+2012\s+2013\s+2013\s+2014\s+2015\s+2016\s+2017\s+2018",
                         ln) for ln in lignes):
        raise ValueError("tableau 2a : en-tête des années introuvable")
    out: dict[str, list[float]] = {}
    for nom, lib in LIGNES.items():
        ln = next((x for x in lignes if re.match(rf"\s*{re.escape(lib)}\s+\d", x)), None)
        if ln is None:
            raise ValueError(f"tableau 2a : ligne « {lib} » introuvable")
        vs = [float(x.replace(",", "")) for x in _NOMBRE.findall(ln)]
        if len(vs) != len(COLONNES):
            raise ValueError(f"tableau 2a, « {lib} » : {len(vs)} valeurs, {len(COLONNES)} attendues")
        out[nom] = vs
    return i + 1, out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from socle import cache

    try:
        page, t = lire(a.corpus / RAPPORT)
    except ValueError as e:
        print(f"[series_imf_2013] ÉCHEC : {e}")
        return 1
    statut = {"actual": "","prel": "preliminary", "revised": "revised programme",
              "proj": "projection", "prog": "programme"}
    for nom, lib in LIGNES.items():
        for suffixe, garder in (("", {"actual", "prel", "revised", "proj"}), ("-programme", {"prog"})):
            lignes = [{"periode": an, "valeur": v,
                       "source": (f"IMF, Country Report 13/130 (April 2013), table 2a « Jordanian "
                                  f"Central Government: Summary of Fiscal Operations, 2011–18 », "
                                  f"line « {lib} », p. 35 of the printed report (PDF p. {page}), "
                                  f"column {an} {statut[col]}".rstrip())}
                      for (an, col), v in zip(COLONNES, t[nom]) if col in garder and an <= 2016]
            cache.ecrire(f"imf-cr13130-subv-{nom}{suffixe}", lignes, a.sortie)
    print(f"  ℹ 2017-2018 (non écrits) : carburants {t['carburants'][-2:]}, "
          f"alimentaires {t['alimentaires'][-2:]}")
    print(f"[series_imf_2013] 4 séries 2011-2016 (PDF p. {page}), contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
