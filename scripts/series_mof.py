"""Monthly series of the Ministry of Finance bulletins, read from the PDFs of the corpus.

Writes ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), like
``series_budget.py``. Values are read, never computed; periods are months (AAAA-MM).

Sources (corpus of the Jordan sources repository, ``corpus/national-sources``, not versioned): Ministry of Finance,
General Government Finance Bulletin, the files listed in ``BULLETINS`` (named after the month of
the data, except ``2026-10`` named after its cover; the cover carries the following month).
In each one, the table « GENERAL EXPENDITURES OF CENTRAL GOVERNMENT / GENERAL BUDGET » is found by
its title and by the line « Goods Subsidies, of which: » (« Goods Subsidies » without « of which »
in the December 2024 bulletin), never by a page number: the table number (4, 32, 29...) and the
page move with the month. Columns, read from the header: Jan.-month of Y and of Y-1, the 13 or 14
monthly columns (month of the data back to the same month of Y-1, or one more), the budget of Y,
the actuals Y-1 to Y-4 or Y-5 (Y-1 preliminary in the editions headed « Prel. »). Only the monthly
columns are written; the months before the window are not printed in that bulletin.

Merge: a month printed in several bulletins takes the value of the most recent one; every
difference above the rounding (0.05) with another bulletin is listed in
``docs/notes/mof-subv-produits-mensuel-revisions.csv`` (revision, not a failure).

Series ``mof-subv-produits-mensuel``: line « Goods Subsidies, of which: » (« اعانات دعم السلع »,
article 253 of the economic classification), million JD.

CAUTION, change of classification: up to the bulletin of August 2025 (and in December 2024) the
line « Goods Subsidies » is 0.0 in the months while the line below it, « Strategic food
Subsidies », carries the payments (e.g. 190.0 in Dec. 2024) and is a sibling of it: « Subsidies »
= public + private + goods + strategic + councils. From the bulletin of October 2026 the strategic
food line is « of which » the goods line (Dec. 2025: 93.0 in both). The series reads the goods
line as printed, so it is not homogeneous across the change; the columns where only the
« sibling » equation holds are listed in ``docs/notes/mof-subv-produits-mensuel-regimes.csv``.

Controls, for each bulletin (tolerance: the rounding of the publication, 0.05 per printed value
involved):
- months Jan.-m of Y = column Jan.-m of Y;
- Jan.-m of Y-1 + months m+1 to Dec. of Y-1 = actual of Y-1 (= when m is December);
- « Subsidies » = public + private + goods + provincial councils (+ strategic food when it is a
  sibling), every column;
- « of which: Strategic food Subsidies » <= Goods Subsidies where it is « of which »;
- the annual actuals of Goods Subsidies = series ``jo-budget-art-253`` (budget laws, article 253),
  when its snapshot exists (goods + strategic food where the latter is a sibling);
- months common to two bulletins: revisions listed, see above.
A failed control is printed and the script exits with code 1.

Usage: ``uv run python scripts/series_mof.py [--corpus ${POLICY_GUIDES_SOURCES}/jordan/corpus/national-sources]``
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
CORPUS = SOURCES / "jordan" / "corpus" / "national-sources"
SORTIE = RACINE / "data" / "seriescache"
BULLETINS = [f"mof-bulletin-mensuel-{m}-ar.pdf" for m in (
    "2024-12", "2025-01", "2025-02", "2025-03", "2025-04", "2025-05", "2025-06", "2025-07",
    "2025-08", "2026-10")]
NOTES = RACINE / "docs" / "notes"
SERIE = "mof-subv-produits-mensuel"
SERIE_LONGUE = "mof-subv-produits-mensuel-long"
SERIE_STRAT = "mof-subv-strategiques-mensuel"
TITRE = "GENERAL EXPENDITURES OF CENTRAL GOVERNMENT"  # compared in upper case
MOIS = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "Jun.", "Jul.", "Aug.", "Sep.", "Oct.", "Nov.",
        "Dec."]
LIGNES = {
    "produits": "Goods Subsidies, of which:",
    "strategiques": "Strategic food Subsidies",
    "subventions": "Subsidies",
    "publiques": "Subsidies for Non Financial Public Institutions",
    "privees": "Subsidies for Non Financial Private Institutions",
    "conseils": "Provincial councils maintenance",
    "filet": "Social safety net / cash support",  # optional: printed up to the actuals of 2020
}
OPTIONNELLES = {"filet"}
# Publication inconsistencies, read again on the page and kept (never masked): the column
# Jan.-May / Jan.-Jun. 2025 of the bulletins May and June 2025 prints Goods 44.0 and Strategic food
# 49.0, and « Subsidies » only adds up with the strategic figure (the 5.0 of Feb. 2025 is under
# Strategic food but not under Goods, which prints 0.0 in Feb. there, 5.0 in the bulletin of Aug. 2025).
INCOHERENCES = {("2025-05", "cumul-2025"), ("2025-06", "cumul-2025")}
_VALEUR = re.compile(r"(?<![\d.])-?\d{1,3}(?:,\d{3})*\.\d(?!\d)")


def pages(pdf: Path) -> list[list[str]]:
    t = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True,
                       check=True).stdout
    t = re.sub("[\u200e\u200f\u202a-\u202e]", "", t)
    return [p.splitlines() for p in t.split("\f")]


def colonnes(lignes: list[str], n_valeurs: int) -> tuple[list[str], int, int]:
    """Labels of the columns of the table, read from the header.

    Order: cumulative Jan.-month Y, Y-1; the printed months, latest first (13 or 14); the budget
    of Y; the actuals Y-1, Y-2, ... (the first one preliminary in the editions headed « Prel. »).
    The count of months is read from the header, that of actuals is what the line has left.
    Returns (labels, year Y, month of the data).
    """
    entete = next(ln for ln in lignes if re.search(r"\bBudget\b", ln) and "Jan" in ln
                  and re.search(r"\b20\d\d\s+20\d\d\b", ln))
    entete = entete.split("Budget")[0]
    an = [int(x) for x in re.findall(r"\b20\d\d\b", entete)]
    mois = re.findall(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\.?(?=\s|$)", entete)
    if len(an) != 2 or an[1] != an[0] - 1 or len(mois) not in (13, 14):
        raise ValueError(f"en-tête du tableau illisible : années {an}, {len(mois)} mois")
    y = an[0]
    cols = [f"cumul-{y}", f"cumul-{y - 1}"]
    precedent = 13
    ks = []
    for m in mois:
        k = MOIS.index(m if m.endswith(".") or m == "May" else m + ".") + 1
        if k > precedent:
            y -= 1
        precedent = k
        ks.append(k)
        cols.append(f"{y}-{k:02d}")
    y = an[0]
    reste = n_valeurs - len(cols) - 1
    if reste < 3:
        raise ValueError(f"{n_valeurs} valeurs : colonnes des réalisés annuels illisibles")
    return (cols + [f"budget-{y}"] + [f"annuel-{y - 1 - i}" for i in range(reste)], y, ks[0])


def lire(pdf: Path) -> dict:
    """Table of the bulletin found by its title and its line: {page, table, y, m, lines}."""
    pat = re.compile(r"^\s*Goods Subsidies(?:, of which:)?\s+[-\d]")
    trouvees = [(i, p) for i, p in enumerate(pages(pdf))
                if any(TITRE in ln.upper() for ln in p) and any(pat.match(ln) for ln in p)]
    if len(trouvees) != 1:
        raise ValueError(f"{pdf.name} : tableau des dépenses, pages {[i + 1 for i, _ in trouvees]}")
    i, lignes = trouvees[0]
    numero = next((m.group(1) for ln in lignes if (m := re.search(r"TABLE \((\d+)\)", ln))), "?")
    out: dict[str, dict[str, float]] = {}
    cols = None
    for nom, lib in LIGNES.items():
        regex = pat if nom == "produits" else re.compile(rf"^\s*{re.escape(lib)}\s+[-\d]")
        for ln in lignes:
            if regex.match(ln):
                vs = [float(x.replace(",", "")) for x in _VALEUR.findall(ln)]
                if cols is None:
                    cols, y, m = colonnes(lignes, len(vs))
                if len(vs) != len(cols):
                    raise ValueError(f"{pdf.name}, « {lib} » : {len(vs)} valeurs, "
                                     f"{len(cols)} colonnes")
                out[nom] = dict(zip(cols, vs))
                break
        else:
            if nom in OPTIONNELLES:
                continue
            raise ValueError(f"{pdf.name} : ligne « {lib} » introuvable")
    return {"page": i + 1, "table": numero, "y": y, "m": m, "lignes": out}


def proche(a: float, b: float, n: int) -> bool:
    return abs(a - b) <= 0.05 * n + 1e-9


def controler(nom: str, b: dict, loi: dict[int, float] | None, regimes: list) -> list[str]:
    """Controls of one bulletin; the columns in the « sibling » regime go to ``regimes``."""
    t, y, m = b["lignes"], b["y"], b["m"]
    g = t["produits"]
    err: list[str] = []
    m_y = [g[f"{y}-{k:02d}"] for k in range(1, m + 1)]
    if not proche(sum(m_y), g[f"cumul-{y}"], len(m_y) + 1):
        err.append(f"{nom} janv.-m{m} {y} : somme {sum(m_y):.1f}, imprimé {g[f'cumul-{y}']}")
    fin = [g[f"{y - 1}-{k:02d}"] for k in range(m + 1, 13)]
    if not proche(g[f"cumul-{y - 1}"] + sum(fin), g[f"annuel-{y - 1}"], len(fin) + 2):
        err.append(f"{nom} {y - 1} : cumul + mois suivants = {g[f'cumul-{y - 1}'] + sum(fin):.1f}, "
                   f"réalisé {g[f'annuel-{y - 1}']}")
    separe: dict[str, bool] = {}
    for c in g:
        pub, pri, con, sub = (t[k][c] for k in ("publiques", "privees", "conseils", "subventions"))
        con += t["filet"][c] if "filet" in t else 0.0  # + cash support line when printed
        ouvert = proche(pub + pri + g[c] + con, sub, 5)  # strategic food « of which »
        frere = proche(pub + pri + g[c] + con + t["strategiques"][c], sub, 6)
        if (nom, c) in INCOHERENCES:
            regimes.append((nom, c, g[c], t["strategiques"][c], sub))
            separe[c] = False
            continue
        if not (ouvert or frere):
            err.append(f"{nom} {c} : Subsidies {sub}, sous-lignes {pub + pri + g[c] + con:.1f} "
                       f"(+ strategic {t['strategiques'][c]})")
        separe[c] = frere and not ouvert
        if separe[c]:
            regimes.append((nom, c, g[c], t["strategiques"][c], sub))
        elif t["strategiques"][c] > g[c] + 1e-9:
            err.append(f"{nom} {c} : Strategic food {t['strategiques'][c]} > Goods {g[c]}")
    if loi:
        for c in g:
            if c.startswith("annuel-") and int(c[7:]) in loi:
                v = g[c] + (t["strategiques"][c] if separe[c] else 0.0)
                if not proche(loi[int(c[7:])], v, 2 if separe[c] else 1):
                    err.append(f"{nom} réalisé {c[7:]} : bulletin {g[c]} (+ strategic "
                               f"{t['strategiques'][c]}), article 253 {loi[int(c[7:])]}")
    return err


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    p.add_argument("--diagnostics", type=Path, default=NOTES)
    a = p.parse_args(argv)
    from ppg_core import cache

    loi = None
    art = a.sortie / "jo-budget-art-253.csv"
    if art.exists():
        with art.open(encoding="utf-8") as f:
            loi = {int(r["periode"]): float(r["valeur"]) for r in csv.DictReader(f)}
    erreurs: list[str] = []
    regimes: list = []
    lus = []
    for fichier in BULLETINS:
        b = lire(a.corpus / fichier)
        nom = fichier.split("-ar")[0].removeprefix("mof-bulletin-mensuel-")
        b["nom"], b["fichier"] = nom, fichier
        lus.append(b)
        erreurs += controler(nom, b, loi, regimes)
    lus.sort(key=lambda b: (b["y"], b["m"]))
    est_mois = re.compile(r"\d{4}-\d\d").fullmatch
    # (series key in the bulletin dict) -> merged months, the most recent bulletin wins
    fusion: dict[str, dict[str, tuple[float, dict]]] = {"produits": {}, "strategiques": {}}
    rev = []
    for ligne, retenu in fusion.items():
        for b in lus:  # oldest first: the most recent overwrites
            for c, v in b["lignes"][ligne].items():
                if est_mois(c):
                    retenu[c] = (v, b)
        for b in lus:  # every other bulletin differing from the retained value
            for c, v in b["lignes"][ligne].items():
                if est_mois(c) and b is not retenu[c][1] and abs(retenu[c][0] - v) > 0.05 + 1e-9:
                    rev.append([ligne, c, retenu[c][1]["nom"], retenu[c][0], b["nom"], v,
                                round(retenu[c][0] - v, 1)])
    rev.sort(key=lambda r: (r[0], r[1], r[4]))
    a.diagnostics.mkdir(parents=True, exist_ok=True)
    with (a.diagnostics / "mof-subv-produits-mensuel-revisions.csv").open(
            "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ligne", "periode", "bulletin_retenu", "valeur_retenue", "autre_bulletin",
                    "valeur_autre", "ecart"])
        w.writerows(rev)
    with (a.diagnostics / "mof-subv-produits-mensuel-regimes.csv").open(
            "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["bulletin", "colonne", "goods_subsidies", "strategic_food", "subsidies"])
        w.writerows([r for r in regimes if r[3] != 0.0])
    if erreurs:
        print("[series_mof] ÉCHEC des contrôles :")
        for e in erreurs:
            print(f"  - {e}")
        return 1
    noms = ["January", "February", "March", "April", "May", "June", "July", "August",
            "September", "October", "November", "December"]

    def lignes_de(retenu: dict, libelle: str, arabe: str) -> list[dict]:
        out = []
        for c in sorted(retenu):
            v, b = retenu[c]
            cy, cm = divmod(b["y"] * 12 + b["m"], 12)  # cover = month following the data
            out.append({"periode": c, "valeur": v, "source": (
                f"Ministry of Finance, General Government Finance Bulletin, {noms[cm]} {cy} "
                f"(file {b['fichier']}, data to {MOIS[b['m'] - 1]} {b['y']}), table {b['table']}, "
                f"line « {libelle} » (« {arabe} »), PDF p. {b['page']}, monthly column {c}")})
        return out

    # displayed series: the bulletin of October 2026 alone (unchanged)
    b26 = next(b for b in lus if b["nom"] == "2026-10")
    g26 = b26["lignes"]["produits"]
    cache.ecrire(SERIE, [{"periode": c, "valeur": g26[c], "source": (
        "Ministry of Finance, General Government Finance Bulletin, October 2026, table 29, "
        "line « Goods Subsidies, of which: » (« اعانات دعم السلع »), pp. 36-37 "
        "(one double page), monthly columns")} for c in sorted(g26) if est_mois(c)], a.sortie)
    long_ = fusion["produits"]
    cache.ecrire(SERIE_LONGUE, lignes_de(long_, "Goods Subsidies", "اعانات دعم السلع"), a.sortie)
    cache.ecrire(SERIE_STRAT, lignes_de(
        fusion["strategiques"], "Strategic food Subsidies", "دعم السلع الغذائية الاستراتيجية"),
        a.sortie)
    mois = sorted(long_)
    manque = [f"{y}-{k:02d}" for y in range(int(mois[0][:4]), int(mois[-1][:4]) + 1)
              for k in range(1, 13) if mois[0] <= f"{y}-{k:02d}" <= mois[-1]
              and f"{y}-{k:02d}" not in long_]
    print(f"  ℹ {len(lus)} bulletins ; {len(rev)} révisions > 0,05 (docs/notes/…-revisions.csv) ; "
          f"{len(regimes)} colonnes en régime frère ; mois manquants : {manque or 'aucun'}")
    print(f"[series_mof] {SERIE} (13 mois, 2026-10) + {SERIE_LONGUE} + {SERIE_STRAT} : "
          f"{len(mois)} mois ({mois[0]} à {mois[-1]}), contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
