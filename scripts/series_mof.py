"""Monthly series of the Ministry of Finance bulletin, read from the PDF of the corpus.

Writes ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), like
``series_budget.py``. Values are read, never computed; periods are months (AAAA-MM).

Source (corpus of sources-mena, ``corpus/jordanie``, not versioned): Ministry of Finance,
General Government Finance Bulletin, October 2026 (``mof-bulletin-mensuel-2026-10-ar.pdf``),
table 29 « GENERAL EXPENDITURES OF CENTRAL GOVERNMENT / GENERAL BUDGET », found by its title and
by the line « Goods Subsidies, of which: » (one PDF page holding a double printed page). Columns,
read from the header: Jan.-Sep. of Y and Y-1, the thirteen months Sep. Y back to Sep. Y-1, the
budget of Y and the actuals of Y-1 to Y-4. Only the monthly columns are written: the months
Jan.-Aug. Y-1 are not printed, they stay empty.

Series ``mof-subv-produits-mensuel``: line « Goods Subsidies, of which: » (« اعانات دعم السلع »,
article 253 of the economic classification), million JD.

Controls (tolerance: the rounding of the publication, 0.05 per printed value involved):
- months Jan.-Sep. Y = column Jan.-Sep. Y;
- Jan.-Sep. Y-1 + Oct. + Nov. + Dec. Y-1 = actual of Y-1;
- « Subsidies » = its four sub-lines (non-financial public and private institutions, goods,
  provincial councils), every column;
- « of which: Strategic food Subsidies » <= Goods Subsidies, every column (equality reported);
- the annual actuals Y-2 to Y-4 of Goods Subsidies = series ``jo-budget-art-253`` (budget laws,
  article 253), when its snapshot exists.
A failed control is printed and the script exits with code 1.

Usage: ``uv run python scripts/series_mof.py [--corpus ${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie]``
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
import os
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()  # racine commune des sources
CORPUS = SOURCES / "mena" / "corpus" / "jordanie"
SORTIE = RACINE / "data" / "seriescache"
BULLETIN = "mof-bulletin-mensuel-2026-10-ar.pdf"
SERIE = "mof-subv-produits-mensuel"
TITRE = "GENERAL EXPENDITURES OF CENTRAL GOVERNMENT"
MOIS = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "Jun.", "Jul.", "Aug.", "Sep.", "Oct.", "Nov.",
        "Dec."]
LIGNES = {
    "produits": "Goods Subsidies, of which:",
    "strategiques": "Strategic food Subsidies",
    "subventions": "Subsidies",
    "publiques": "Subsidies for Non Financial Public Institutions",
    "privees": "Subsidies for Non Financial Private Institutions",
    "conseils": "Provincial councils maintenance",
}
_VALEUR = re.compile(r"(?<![\d.])-?\d{1,3}(?:,\d{3})*\.\d(?!\d)")


def pages(pdf: Path) -> list[list[str]]:
    t = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True,
                       check=True).stdout
    t = re.sub("[\u200e\u200f\u202a-\u202e]", "", t)
    return [p.splitlines() for p in t.split("\f")]


def colonnes(lignes: list[str]) -> list[str]:
    """Labels of the 20 columns: cumY, cumY-1, AAAA-MM x13, budget-Y, Y-1 ... Y-4."""
    entete = next(ln for ln in lignes if "Budget" in ln and "Sep." in ln and "Jan." in ln)
    an = [int(x) for x in re.findall(r"\b20\d\d\b", entete.split("Sep.")[0])]
    mois = re.findall(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\.?(?=\s)", entete)
    if len(an) != 2 or an[1] != an[0] - 1 or len(mois) != 13:
        raise ValueError(f"en-tête du tableau 29 illisible : années {an}, {len(mois)} mois")
    y = an[0]
    cols = [f"cumul-{y}", f"cumul-{y - 1}"]
    precedent = 13
    for m in mois:
        k = MOIS.index(m if m.endswith(".") or m == "May" else m + ".") + 1
        if k > precedent:
            y -= 1
        precedent = k
        cols.append(f"{y}-{k:02d}")
    ligne_annees = next(ln for ln in lignes if "Jan.-Sep." in ln and re.search(r"20\d\d", ln))
    annuels = [int(x) for x in re.findall(r"\b20\d\d\b", ligne_annees)]
    if len(annuels) != 4 or annuels[0] != an[0] - 1:
        raise ValueError(f"années des réalisés annuels : {annuels}")
    return cols + [f"budget-{an[0]}"] + [f"annuel-{a}" for a in annuels]


def lire(pdf: Path) -> tuple[int, dict[str, dict[str, float]]]:
    """(PDF page, {line: {column: value}}) of table 29."""
    trouvees = [(i, p) for i, p in enumerate(pages(pdf))
                if any(TITRE in ln for ln in p) and any(LIGNES["produits"] in ln for ln in p)]
    if len(trouvees) != 1:
        raise ValueError(f"tableau 29 : pages {[i + 1 for i, _ in trouvees]}")
    i, lignes = trouvees[0]
    cols = colonnes(lignes)
    out: dict[str, dict[str, float]] = {}
    for nom, lib in LIGNES.items():
        for ln in lignes:
            if re.match(rf"\s*{re.escape(lib)}\s+[-\d]", ln):
                vs = [float(x.replace(",", "")) for x in _VALEUR.findall(ln)]
                if len(vs) != len(cols):
                    raise ValueError(f"tableau 29, « {lib} » : {len(vs)} valeurs, "
                                     f"{len(cols)} colonnes")
                out[nom] = dict(zip(cols, vs))
                break
        else:
            raise ValueError(f"tableau 29 : ligne « {lib} » introuvable")
    return i + 1, out


def proche(a: float, b: float, n: int) -> bool:
    return abs(a - b) <= 0.05 * n + 1e-9


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from socle import cache

    page, t = lire(a.corpus / BULLETIN)
    g = t["produits"]
    mois = sorted(c for c in g if re.fullmatch(r"\d{4}-\d\d", c))
    y = int(next(c for c in g if c.startswith("cumul-")).split("-")[1])
    erreurs: list[str] = []
    infos: list[str] = []
    m_y = [g[f"{y}-{k:02d}"] for k in range(1, 10)]
    if not proche(sum(m_y), g[f"cumul-{y}"], len(m_y) + 1):
        erreurs.append(f"janv.-sept. {y} : somme {sum(m_y):.1f}, imprimé {g[f'cumul-{y}']}")
    fin = [g[f"{y - 1}-{k}"] for k in ("10", "11", "12")]
    if not proche(g[f"cumul-{y - 1}"] + sum(fin), g[f"annuel-{y - 1}"], 5):
        erreurs.append(f"{y - 1} : janv.-sept. + oct.-déc. = {g[f'cumul-{y - 1}'] + sum(fin):.1f}, "
                       f"réalisé {g[f'annuel-{y - 1}']}")
    egal = 0
    for c in g:
        termes = [t[k][c] for k in ("publiques", "privees", "produits", "conseils")]
        if not proche(sum(termes), t["subventions"][c], 5):
            erreurs.append(f"{c} : Subsidies {t['subventions'][c]}, sous-lignes {sum(termes):.1f}")
        if t["strategiques"][c] > g[c] + 1e-9:
            erreurs.append(f"{c} : Strategic food {t['strategiques'][c]} > Goods {g[c]}")
        egal += t["strategiques"][c] == g[c]
    infos.append(f"Strategic food = Goods Subsidies dans {egal} colonnes sur {len(g)}")
    art = a.sortie / "jo-budget-art-253.csv"
    if art.exists():
        with art.open(encoding="utf-8") as f:
            loi = {int(r["periode"]): float(r["valeur"]) for r in csv.DictReader(f)}
        commun = [an for an in range(y - 4, y) if an in loi and f"annuel-{an}" in g]
        for an in commun:
            if not proche(loi[an], g[f"annuel-{an}"], 1):
                erreurs.append(f"réalisé {an} : bulletin {g[f'annuel-{an}']}, article 253 {loi[an]}")
        infos.append(f"réalisés annuels {commun} = jo-budget-art-253 (contrôle croisé)")
    if erreurs:
        print("[series_mof] ÉCHEC des contrôles :")
        for e in erreurs:
            print(f"  - {e}")
        return 1
    src = (f"Ministry of Finance, General Government Finance Bulletin, October 2026, table 29, "
           f"line « Goods Subsidies, of which: » (« اعانات دعم السلع »), PDF p. {page} "
           f"(double printed page 36-37), monthly columns")
    cache.ecrire(SERIE, [{"periode": c, "valeur": g[c], "source": src} for c in mois],
                 a.sortie)
    for i in infos:
        print(f"  ℹ {i}")
    print(f"[series_mof] {SERIE} : {len(mois)} mois ({mois[0]} à {mois[-1]}), contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
