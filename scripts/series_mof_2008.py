"""Goods subsidies, foodstuffs and oil, 2003-2007, read from the Ministry of Finance bulletin of December 2008.

Writes ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), like
``series_mof.py``. Values are read, never computed; periods are years.

Source (corpus of sources-mena, ``corpus/jordanie``, not versioned): Ministry of Finance,
General Government Finance Bulletin, December 2008 (``mof-bulletin-mensuel-2008-12-en.pdf``),
table 4 « BUDGETARY CENTRAL GOVERNMENT EXPENDITURES », the page holding the line
« Goods Subsidies ». Columns, read from the right: 2003 actual, 2004 and 2005 preliminary actual,
2006 actual, 2007 actual, 2008 budget, then the monthly columns. Only 2003-2007 are written: the
budget of 2008 is not an outcome (it is given in the note of the table of the chapter).

Series (million JD):
- ``mof-subv-produits-2003-2007``: « Goods Subsidies » (« اعانات دعم السلع »);
- ``mof-subv-denrees-2003-2007``: « Foods Subsidies » (« دعم المواد التموينية »);
- ``mof-subv-petrole-2003-2007``: « Oil Subsidies » (« دعم المحروقات »).

Controls (tolerance: the rounding of the publication, 0.05 per printed value involved):
- foodstuffs + oil = goods subsidies, every annual column (and the budget of 2008);
- the year header reads 2008, 2007, 2006, 2005, 2004, 2003 after « Budget ».
A failed control is printed and the script exits with code 1.

Usage: ``uv run python scripts/series_mof_2008.py [--corpus ${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie]``
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from series_mof import CORPUS, SORTIE, pages, proche

BULLETIN = "mof-bulletin-mensuel-2008-12-en.pdf"
TITRE = "BUDGETARY CENTRAL GOVERNMENT EXPENDITURES"
ANNEES = [2008, 2007, 2006, 2005, 2004, 2003]  # read right to left: 2003 ... 2008
LIGNES = {
    "produits": ("Goods Subsidies", "اعانات دعم السلع"),
    "denrees": ("Foods Subsidies", "دعم المواد التموينية"),
    "petrole": ("Oil Subsidies", "دعم المحروقات"),
}
SERIES = {k: f"mof-subv-{k}-2003-2007" for k in LIGNES}
_ENTIER_OU_DEC = re.compile(r"(?<![\d.])-?\d{1,3}(?:,\d{3})*(?:\.\d)?(?![\d.])")


def lire(pdf: Path) -> tuple[int, dict[str, dict[int, float]]]:
    """(PDF page, {line: {year: value}}) of the six annual columns (last six numbers of the line)."""
    trouvees = [(i, p) for i, p in enumerate(pages(pdf))
                if any(TITRE in ln for ln in p) and any("Goods Subsidies" in ln for ln in p)]
    if len(trouvees) != 1:
        raise ValueError(f"tableau 4 : pages {[i + 1 for i, _ in trouvees]}")
    i, lignes = trouvees[0]
    entete = next((ln for ln in lignes if re.search(r"2008\s*\(2\)\s+\*2007\s+2006\s+\*\*2005\s+"
                                                    r"\*\*2004\s+2003", ln)), None)
    if entete is None:
        raise ValueError("tableau 4 : en-tête des années (2008(2) *2007 2006 **2005 **2004 2003) "
                         "introuvable")
    out: dict[str, dict[int, float]] = {}
    for nom, (lib, _) in LIGNES.items():
        ln = next((x for x in lignes if re.match(rf"\s*{re.escape(lib)}\s+[-\d]", x)), None)
        if ln is None:
            raise ValueError(f"tableau 4 : ligne « {lib} » introuvable")
        # the budget 2008 of foodstuffs is printed « 375 » (no decimal): integers accepted
        vs = [float(x.replace(",", "")) for x in _ENTIER_OU_DEC.findall(ln)]
        if len(vs) < 6:
            raise ValueError(f"tableau 4, « {lib} » : {len(vs)} valeurs")
        out[nom] = dict(zip(ANNEES, vs[-6:]))
    return i + 1, out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from socle import cache

    page, t = lire(a.corpus / BULLETIN)
    erreurs = [f"{an} : denrées {t['denrees'][an]} + pétrole {t['petrole'][an]} "
               f"≠ produits {t['produits'][an]}"
               for an in ANNEES
               if not proche(t["denrees"][an] + t["petrole"][an], t["produits"][an], 3)]
    if erreurs:
        print("[series_mof_2008] ÉCHEC des contrôles :")
        for e in erreurs:
            print(f"  - {e}")
        return 1
    statut = {2003: "actual", 2004: "preliminary actual", 2005: "preliminary actual",
              2006: "actual", 2007: "actual"}
    for nom, (lib, ar) in LIGNES.items():
        lignes = [{"periode": an, "valeur": t[nom][an],
                   "source": (f"Ministry of Finance, General Government Finance Bulletin, December "
                              f"2008, table 4 « Budgetary central government expenditures », line "
                              f"« {lib} » (« {ar} »), p. 16 of the printed bulletin (PDF p. {page}), "
                              f"annual columns (2003-2007)")}
                  for an in sorted(statut)]
        cache.ecrire(SERIES[nom], lignes, a.sortie)
    print(f"  ℹ budget 2008 (non écrit) : produits {t['produits'][2008]}, denrées "
          f"{t['denrees'][2008]}, pétrole {t['petrole'][2008]}")
    print(f"[series_mof_2008] {len(SERIES)} séries 2003-2007 (PDF p. {page}), contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
