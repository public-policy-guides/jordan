"""Public debt series of the guide (Jordan), read from the corpus; third script of the budget volume.

Writes ``data/seriescache/<id>.csv`` (periode, valeur, base, source), millions of JD, end of year.
Values are read, never computed. No total of public debt is printed in the CBJ bulletin: none is
written there (domestic and external debt do not have the same scope, see catalog.yml).

Sources (corpus ``jordan/corpus/national-sources``, not versioned):

- CBJ annual statistical bulletin (xlsx, source Ministry of Finance), sheet ``si_18`` (table 18,
  outstanding balance of external public debt, budget and guaranteed, 1990-2019) and sheet ``si_19``
  (table 19, central government domestic debt, budgetary central government and own-budget agencies,
  1998-2019). Years are read from the header row (in table 19 split over two rows).
  Controls (rounding of the publication: half the last printed digit per value, whole millions
  before 2007 or so): external debt = long-term loans +
  short-term loans + bonds + leasing + government bonds (a printed dash counts as no amount);
  long-term loans = their five lender groups; including Brady bonds = excluding + Brady;
  gross domestic debt = budgetary central government + own-budget agencies; budgetary central
  government = treasury bills and bonds + development bonds + loans and advances.
- Ministry of Finance, monthly bulletin of October 2026 (``mof-bulletin-mensuel-2026-10-ar.pdf``),
  table 34 « main debt indicators » (found by its title): debt outstanding of the government
  excluding the holdings of the Social Security Investment Fund (SSIF), total, domestic and external,
  end of 2022-2025. Control: total = domestic + external (printed).
  Same bulletin, tables 36 « domestic debt / budgetary », 37 « domestic guaranteed debt » and 38
  « domestic debt (budgetary and guaranteed) », line « ... excluding the debt holding by SSIF »,
  the four end-year columns 2022-2025 (the monthly columns are not read):
  ``jo-dette-interieure-budgetaire-mof`` and ``jo-dette-interieure-garantie-mof``. Controls: table
  38 = table 36 + table 37, and table 38 = domestic debt of table 34 (the MoF domestic debt
  includes the guaranteed debt). Values of table 37 checked on the page image (PDF p. 49).
- Ministry of Finance, monthly bulletins of January 2021 (data to December 2020) and February 2022
  (data to January 2022) (``mof-bulletin-mensuel-2020-12-ar.pdf``, ``-2022-01-ar.pdf``, Wayback copies): « main debt
  indicators » (table 9 / 37) for the total, domestic, external and guaranteed domestic debt
  excluding SSIF, and « domestic debt of the government (budgetary and guaranteed) » (table 13 / 41)
  for the budgetary domestic debt, end of 2016-2017 (January 2021) and 2018-2021 (February 2022,
  the most recent publication; end-2018 revised). Values read at the page image and checked
  against the text layer (``BULLETINS``). Controls: total = domestic + external; domestic =
  budgetary + guaranteed; domestic in both tables equal.
- Ministry of Finance, half-yearly reports 2020, 2021 and 2022: the comparatives of end-2019 (total
  and external), end-2020 and end-2021 are only a cross-check of the February 2022 bulletin (0.1).
  SCOPE: the CBJ series above INCLUDE the SSIF holdings (end-2019 external 12 338.2 = « including »
  figure of the 2020 report; excluding SSIF: 11 970.4), the MoF series EXCLUDE them; they are
  different scopes and must not be joined (see docs/notes/budget-dette-2020-2021.md).

Usage: ``uv run python scripts/series_dette.py [--corpus ...] [--sortie ...]``
"""
from __future__ import annotations

import argparse
from ppg_core.pages import page_citee
import re
import sys
from pathlib import Path

from series_budget import CORPUS, SORTIE, cle, pages

XLSX = "cbj-bulletin-statistique-annuel-en-ar.xlsx"
MOF = "mof-bulletin-mensuel-2026-10-ar.pdf"
_MN = re.compile(r"\d{1,3}(?:,\d{3})+\.\d")


def feuille(corpus: Path, nom: str) -> list[tuple]:
    import openpyxl
    wb = openpyxl.load_workbook(corpus / XLSX, read_only=True, data_only=True)
    return list(wb[nom].iter_rows(values_only=True))


def annees(rows: list[tuple], premiere: int, derniere: int) -> dict[int, int]:
    """{column: year} from the header rows ``premiere``..``derniere`` (integers 1980-2030 only)."""
    out: dict[int, int] = {}
    for r in rows[premiere:derniere + 1]:
        for j, x in enumerate(r):
            if isinstance(x, int) and 1980 <= x <= 2030 and j not in out:
                out[j] = x
    return out


def ligne(rows, i: int, attendu: str, cols: dict[int, int]) -> dict[int, float | None]:
    """Values of row ``i`` by year; the label (English, columns 2-3) must contain ``attendu``."""
    lib = " ".join(str(x) for x in rows[i][:5] if isinstance(x, str))
    if " ".join(attendu.split()).lower() not in " ".join(lib.split()).lower():
        raise ValueError(f"ligne {i + 1} : « {lib.strip()} » au lieu de « {attendu} »")
    out: dict[int, float | None] = {}
    for j, y in cols.items():
        x = rows[i][j]
        out[y] = float(x) if isinstance(x, (int, float)) else None    # printed dash = no amount
    return out


def somme(*ds):
    return {y: sum((d[y] or 0.0) for d in ds) for y in ds[0]}


def arrondi(v) -> float:
    """Half the last printed digit: 0.5 for a whole number of millions, 0.05 for one decimal."""
    return 0.0 if v is None else (0.5 if float(v).is_integer() else 0.05)


def verifie(nom: str, total: dict, parts: list[dict], erreurs: list[str]):
    for y in total:
        if total[y] is None:
            continue
        s = sum((d[y] or 0.0) for d in parts)
        if abs(total[y] - s) > arrondi(total[y]) + sum(arrondi(d[y]) for d in parts) + 1e-9:
            erreurs.append(f"{nom} {y} : total {total[y]}, somme {s:.2f}")


_MN_TOUS = re.compile(r"(?<![\d,.])\d{1,3}(?:,\d{3})*\.\d(?![\d])")
# Tables 36-38 of the MoF bulletin: line read (English label, letters only, prefix) -> series id.
MOF_36_38 = {36: ("Domesticdebtexcludingthedebtholding", "jo-dette-interieure-budgetaire-mof"),
             37: ("DebtexcludingthedebtholdingbySSIF", "jo-dette-interieure-garantie-mof"),
             38: ("DomesticdebtofDebtexcludingthedebt", None)}


def mof_annuel(corpus: Path, table: int, prefixe: str, erreurs: list[str]) -> tuple[dict, str]:
    """{year: value} of the four end-year columns (the last four amounts of the line, years read
    in the header line that ends with four years) of table ``table`` of the MoF bulletin."""
    toutes = pages(corpus / MOF)
    for i, p in enumerate(toutes):
        if not any(re.search(rf"Table \({table}\)", ln, re.I) for ln in p):
            continue
        annees_ = None
        for ln in p:
            ys = re.findall(r"(?<!\d)20\d\d(?!\d)", ln)
            if len(ys) >= 4 and annees_ is None and re.search(r"20\d\d\s*$", ln.strip()):
                annees_ = [int(y) for y in ys[-4:]]
            if re.sub(r"[^A-Za-z]", "", ln).startswith(prefixe):
                m = _MN_TOUS.findall(ln)
                if len(m) >= 17 and annees_:
                    return (dict(zip(annees_, [float(x.replace(",", "")) for x in m[-4:]])),
                            page_citee(None, i + 1))
    erreurs.append(f"MoF table {table} : ligne {prefixe} introuvable")
    return {}, "?"


def mof_table_34(corpus: Path, erreurs: list[str]) -> tuple[dict, str]:
    toutes = pages(corpus / MOF)
    trouvees = [i for i, p in enumerate(toutes) if any("TABLE (34)" in ln for ln in p)]
    if len(trouvees) != 1:
        raise ValueError(f"MoF bulletin : table 34 en pages {trouvees}")
    lignes = toutes[trouvees[0]]
    entete = next(ln for ln in lignes if "Sep. 2026" in ln)
    annees_ = [int(x) for x in re.findall(r"20\d\d", entete)]       # 2026 2025 2024 2023 2022
    cles = {"total": "Debt outstanding excluding the debt holding by SSIF (million JD)",
            "interieure": "Domestic Debt excluding SSIF (Million JD",
            "exterieure": "External Debt excluding SSIF (Million JD"}
    out: dict[str, dict[int, float]] = {}
    for nom, c in cles.items():
        k = re.sub(r"[^A-Za-z]", "", c)
        for ln in lignes:
            m = _MN.findall(ln)
            if len(m) == 5 and re.sub(r"[^A-Za-z]", "", ln[:ln.find(m[0])]).startswith(k[:30]):
                out[nom] = dict(zip(annees_[1:], [float(x.replace(",", "")) for x in m[1:]]))
                break
        else:
            erreurs.append(f"MoF table 34 : ligne {nom} introuvable")
    return out, page_citee(None, trouvees[0] + 1)


# MoF monthly bulletins of January 2021 and February 2022 (data to January 2022; corpus file
# ``-2022-01``), Wayback copies. The values were
# read at the page image (300 dpi crops, 2026-12-24) and are checked against the text layer: the
# last amounts of the line found by its Arabic label (n-th line starting with it and carrying
# amounts) must be these values, in the printed order (years descending).
# (file, table, PDF page, series name, Arabic label, occurrence, {year: image value})
BULLETINS = (
    ("mof-bulletin-mensuel-2020-12-ar.pdf", 9, 37, "total", "رصيد دين الحكومة بعد استثناء", 0,
     {2019: 23958.6, 2018: 22649.0, 2017: 22306.5, 2016: 21887.5}),
    ("mof-bulletin-mensuel-2020-12-ar.pdf", 9, 37, "interieure", "الدين الداخلي بعد استثناء", 0,
     {2019: 11988.2, 2018: 10792.4, 2017: 10483.4, 2016: 11632.5}),
    ("mof-bulletin-mensuel-2020-12-ar.pdf", 9, 37, "exterieure", "الدين الخارجي", 0,
     {2019: 11970.4, 2018: 11856.5, 2017: 11823.2, 2016: 10255.0}),
    ("mof-bulletin-mensuel-2020-12-ar.pdf", 9, 37, "garantie", "الدين الداخلي بعد استثناء", 1,
     {2019: 2423.5, 2018: 2743.5, 2017: 2726.6, 2016: 2542.7}),
    ("mof-bulletin-mensuel-2020-12-ar.pdf", 13, 42, "interieure13", "الدين الداخلي للحكومة بعد استثناء", 0,
     {2019: 11988.1, 2018: 10792.4, 2017: 10483.4, 2016: 11632.5}),
    ("mof-bulletin-mensuel-2020-12-ar.pdf", 13, 42, "budgetaire", "ضمن الموازنة العامة", 0,
     {2019: 9564.6, 2018: 8049.0, 2017: 7756.8, 2016: 9089.8}),
    ("mof-bulletin-mensuel-2022-01-ar.pdf", 37, 60, "total", "رصيد دين الحكومة بعد استثناء", 0,
     {2021: 28763.1, 2020: 26499.3, 2019: 23958.5, 2018: 22883.3}),
    ("mof-bulletin-mensuel-2022-01-ar.pdf", 37, 60, "interieure", "الدين الداخلي بعد استثناء", 0,
     {2021: 13625.6, 2020: 12784.0, 2019: 11988.1, 2018: 11026.7}),
    ("mof-bulletin-mensuel-2022-01-ar.pdf", 37, 60, "exterieure", "الدين الخارجي", 0,
     {2021: 15137.5, 2020: 13715.2, 2019: 11970.4, 2018: 11856.5}),
    ("mof-bulletin-mensuel-2022-01-ar.pdf", 37, 60, "garantie", "الدين الداخلي بعد استثناء", 1,
     {2021: 2272.8, 2020: 2328.5, 2019: 2423.5, 2018: 2743.5}),
    ("mof-bulletin-mensuel-2022-01-ar.pdf", 41, 65, "interieure13", "الدين الداخلي للحكومة بعد استثناء", 0,
     {2021: 13625.6, 2020: 12784.0, 2019: 11988.1, 2018: 11026.8}),
    ("mof-bulletin-mensuel-2022-01-ar.pdf", 41, 65, "budgetaire", "ضمن الموازنة العامة", 0,
     {2021: 11352.8, 2020: 10455.6, 2019: 9564.6, 2018: 8283.3}),
    ("mof-bulletin-mensuel-2022-01-ar.pdf", 41, 65, "garantie41", "الدين الداخلي المكفول", 0,
     {2021: 2272.8, 2020: 2328.5, 2019: 2423.5, 2018: 2743.5}),
)
# Years taken from each bulletin (the most recent publication for each year): 2016-2017 from
# January 2021, 2018-2021 from February 2022 (2018 revised: SSIF holdings 5,428.3 -> 5,194.0).
ANNEES_BULLETIN = {"mof-bulletin-mensuel-2020-12-ar.pdf": (2016, 2017),
                   "mof-bulletin-mensuel-2022-01-ar.pdf": (2018, 2019, 2020, 2021)}
# issue dates printed on the covers (the corpus file name of the second gives its data month)
MOIS = {"mof-bulletin-mensuel-2020-12-ar.pdf": "January 2021 (vol. 22, no. 12, data to December 2020)",
        "mof-bulletin-mensuel-2022-01-ar.pdf": "February 2022 (vol. 24, no. 1, data to January 2022)"}
_ARABE = re.compile(r"[\u0600-\u06FF]")
_MARQUES = re.compile("[\u200e\u200f\u202a-\u202e]")


def imprime(v: float) -> str:
    return f"{v:,.1f}"


def bulletin_image(corpus: Path, fichier: str, page: int, libelle: str, occ: int,
                   valeurs: dict[int, float], erreurs: list[str]) -> bool:
    """Check the image values against the text layer of ``page`` (see BULLETINS)."""
    lignes = pages(corpus / fichier)[page - 1]
    cand = []
    for ln in lignes:
        ln = _MARQUES.sub(" ", ln)
        m = _ARABE.search(ln)
        if not m or not cle(ln[m.start():]).startswith(cle(libelle)):
            continue
        toks = [t for t in ln[:m.start()].split() if re.fullmatch(r"[\d,]*\.\d?", t)]
        if len(toks) >= len(valeurs):
            cand.append(toks)
    attendu = [imprime(valeurs[y]) for y in sorted(valeurs, reverse=True)]
    if len(cand) <= occ:
        erreurs.append(f"{fichier} p. {page} : ligne « {libelle} » n° {occ + 1} introuvable")
        return False
    if cand[occ][-len(attendu):] != attendu:
        erreurs.append(f"{fichier} p. {page} « {libelle} » : couche texte {cand[occ][-len(attendu):]}, "
                       f"image {attendu}")
        return False
    return True


# Half-yearly report 2022, PDF p. 10: its text layer prints 4 as 5, 6 as 1 and 8 as 9 (seen on the
# page image: end-2021 total 28,763.1 read 29,713.1; domestic 13,625.6 read 13,125.1). The map is not
# invertible, so the values are read at the image; the text layer is only checked against them.
LU_A_L_IMAGE = {2022: {"total": (29160.3, 28763.1), "exterieure": (15261.6, 15137.5),
                       "interieure": (13898.8, 13625.6)}}
_GLYPHES = str.maketrans("468", "519")
# Half-yearly report 2020, PDF p. 12 (image checked): end-2019 total 23,958.5 and external 11,970.4
# excluding SSIF; its domestic paragraph gives the gross domestic debt of the central government
# (end-June 2020: 19,073.5, with SSIF), so no domestic debt excluding SSIF is written for 2019.
SANS_INTERIEURE = {2020}


def _fausse_couche(nombre: str) -> str:
    """What the faulty text layer of the 2022 report prints for ``nombre``."""
    return nombre.translate(_GLYPHES)


def rapport_semestriel(corpus: Path, annee: int) -> tuple[dict, str]:
    """End-of-year balances of year-1 (excluding SSIF) read in the half-yearly report of ``annee``.

    The page is found by « SSIF » + the external and domestic debt headings; the 2021 text layer garbles the title. Per paragraph (total, external, domestic) the
    first amount before « مليون » is end-June, the second the end of the previous year."""
    toutes = pages(corpus / f"mof-rapport-semestriel-{annee}-ar.pdf")
    tr = [i for i, p in enumerate(toutes)
          if any("SSIF" in ln for ln in p) and any("الدين الخار" in ln for ln in p)
          and any("الدين الداخ" in ln for ln in p) and any("حزيران" in ln for ln in p)]
    if len(tr) != 1:
        raise ValueError(f"rapport {annee} : section dette en pages {tr}")
    t = "\n".join(toutes[tr[0]])
    i1, i2 = t.index("الدين الخار", t.index("SSIF")), t.rindex("الدين الداخ")
    i1 = t.rfind("\n", 0, i1)
    i2 = t.rfind("\n", 0, i2)
    out = {}
    for nom, bloc in (("total", t[:i1]), ("exterieure", t[i1:i2]), ("interieure", t[i2:])):
        m = re.findall(r"(\d+(?:\.\d+)?)\s*مليون", bloc)
        if len(m) < 2:
            raise ValueError(f"rapport {annee} : montants de {nom} introuvables")
        out[nom] = (float(m[0]), float(m[1]))          # (end-June year, end year-1)
    if annee in LU_A_L_IMAGE:
        # the text layer maps some glyphs to other digits: check that the image values, put
        # through that map, give the text layer, then keep the image values
        for nom, vals in LU_A_L_IMAGE[annee].items():
            vus = tuple(float(_fausse_couche(f"{v:.1f}")) for v in vals)
            if vus != out[nom]:
                raise ValueError(f"rapport {annee} : {nom} lu {out[nom]}, attendu {vus} (image {vals})")
            out[nom] = vals
    imprime = [ln.strip() for ln in toutes[tr[0]] if re.fullmatch(r"\d{1,2}", ln.strip())]
    return out, page_citee(int(imprime[-1]) if imprime else None, tr[0] + 1)


# Bulletin of January 2022 (vol. 23, no. 12, data to December 2021; corpus file ``-2021-12``),
# debt summary table: English label -> series. Amounts are printed years descending from 2021.
JANVIER_2022 = "mof-bulletin-mensuel-2021-12-ar.pdf"
LIBELLES_JANVIER_2022 = {"total": "Debt outstanding excluding the debt holding by SSIF (million JD)",
                         "interieure": "Domestic Debt excluding SSIF (Million JD",
                         "exterieure": "External Debt excluding SSIF s (Million JD"}


def recoupe_janvier_2022(corpus: Path) -> list[tuple[str, int, float]]:
    """(series, year, value) of end-2018 to end-2021 read in the January 2022 bulletin."""
    toutes = pages(corpus / JANVIER_2022)
    tr = [i for i, p in enumerate(toutes)
          if all(any(lib in ln for ln in p) for lib in LIBELLES_JANVIER_2022.values())]
    if len(tr) != 1:
        raise ValueError(f"bulletin janvier 2022 : tableau de la dette en pages {tr}")
    out = []
    for nom, lib in LIBELLES_JANVIER_2022.items():
        ln = next(ln for ln in toutes[tr[0]] if lib in ln)
        nombres = [float(x.replace(",", "")) for x in re.findall(r"\d{1,3}(?:,\d{3})*\.\d", ln)]
        if len(nombres) < 4:
            raise ValueError(f"bulletin janvier 2022 : {nom} : {nombres}")
        out += [(nom, 2021 - k, v) for k, v in enumerate(nombres[:4])]
    return out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from ppg_core import cache

    erreurs: list[str] = []
    series: dict[str, dict[int, float]] = {}
    sources: dict[str, str] = {}
    base = "Central Bank of Jordan, annual statistical bulletin ({}), sheet {} (table {}), row {} « {} » (source: Ministry of Finance)"

    r18 = feuille(a.corpus, "si_18")
    c18 = annees(r18, 6, 6)
    lt = ligne(r18, 15, "Long-Term Loans", c18)
    grp = [ligne(r18, 16, "Arab Governments", c18), ligne(r18, 19, "Industrial Countries", c18),
           ligne(r18, 32, "Other Countries", c18), ligne(r18, 33, "Foreign Banks", c18),
           ligne(r18, 34, "Multilateral", c18)]
    st = ligne(r18, 42, "Short-Term Loans", c18)
    ob = ligne(r18, 43, "Bonds", c18)
    ls = ligne(r18, 44, "Leasing", c18)
    gb = ligne(r18, 45, "Government Bonds", c18)
    exc = ligne(r18, 47, "Excluding Collateralized", c18)
    br = ligne(r18, 48, "Collateralized Bready", c18)
    inc = ligne(r18, 50, "Including Collateralized", c18)
    verifie("dette extérieure : prêts à long terme", lt, grp, erreurs)
    verifie("dette extérieure : hors Brady", exc, [lt, st, ob, ls, gb], erreurs)
    verifie("dette extérieure : avec Brady", inc, [exc, br], erreurs)
    r19 = feuille(a.corpus, "si_19")
    c19 = annees(r19, 7, 8)
    brute = ligne(r19, 15, "Gross Domestic Debt", c19)
    budg = ligne(r19, 16, "Budgetary Central Government", c19)
    unites = ligne(r19, 27, "Own - Budget Government Agencies", c19)
    bons = ligne(r19, 17, "Treasury Bills and Bonds", c19)
    dev = ligne(r19, 20, "Development Bonds", c19)
    prets = ligne(r19, 23, "Loans & Advances", c19)
    verifie("dette intérieure : brute", brute, [budg, unites], erreurs)
    verifie("dette intérieure : gouvernement central", budg, [bons, dev, prets], erreurs)
    if len(c18) != 30 or len(c19) != 22:
        erreurs.append(f"CBJ : {len(c18)} années (table 18), {len(c19)} (table 19)")
    ids = (("jo-dette-exterieure-cbj", inc, "si_18", 18, 50, "Outstanding External Debt (Including Collateralized Brady Bonds)"),
           ("jo-dette-interieure-brute-cbj", brute, "si_19", 19, 15, "Gross Domestic Debt"),
           ("jo-dette-interieure-gouv-central-cbj", budg, "si_19", 19, 16, "Budgetary Central Government"),
           ("jo-dette-interieure-unites-cbj", unites, "si_19", 19, 27, "Own-Budget Government Agencies"))
    sortie: dict[str, list[dict]] = {}
    for sid, d, f, t, i, lib in ids:
        sortie[sid] = [{"periode": y, "valeur": round(v, 6), "source": base.format("xlsx", f, t, i + 1, lib)}
                       for y, v in sorted(d.items()) if v is not None]
    EN = {"total": "total", "interieure": "domestic", "exterieure": "external"}
    mof, page = mof_table_34(a.corpus, erreurs)
    if len(mof) == 3:
        verifie("MoF table 34 : total", mof["total"], [mof["interieure"], mof["exterieure"]],
                erreurs)
        for nom, sid in (("total", "jo-dette-totale-mof"), ("interieure", "jo-dette-interieure-mof"),
                         ("exterieure", "jo-dette-exterieure-mof")):
            sortie[sid] = [{"periode": y, "valeur": round(v, 6),
                            "source": (f"Ministry of Finance, monthly bulletin October 2026, "
                                       f"table 34 « main debt indicators », {page}, line "
                                       f"« {EN[nom]} debt excluding SSIF », end-year {y}")}
                           for y, v in sorted(mof[nom].items())]
    # tables 36-38: budgetary and guaranteed domestic debt, end of 2022-2025
    t: dict[int, tuple[dict, str]] = {n: mof_annuel(a.corpus, n, pre, erreurs)
                                      for n, (pre, _) in MOF_36_38.items()}
    if all(t[n][0] for n in MOF_36_38):
        verifie("MoF table 38 = 36 + 37", t[38][0], [t[36][0], t[37][0]], erreurs)
        if len(mof) == 3:
            verifie("MoF table 38 = domestic debt of table 34", t[38][0], [mof["interieure"]],
                    erreurs)
        for n, (_, sid) in MOF_36_38.items():
            if sid:
                titre = {36: "domestic debt / budgetary", 37: "domestic guaranteed debt"}[n]
                sortie[sid] = [{"periode": y, "valeur": v,
                                "source": (f"Ministry of Finance, monthly bulletin October 2026, "
                                           f"table {n} « {titre} », {t[n][1]}, line « debt excluding "
                                           f"the debt holding by SSIF », end-year {y}")}
                               for y, v in sorted(t[n][0].items())]
    # end-2016 to end-2021, excluding SSIF, from the monthly bulletins of January 2021 and 2022
    # (values read at the image, checked against the text layer)
    lu: dict[tuple[str, str], dict[int, float]] = {}
    ref: dict[tuple[str, str], str] = {}
    for f, tab, pg, nom, lib, occ, vals in BULLETINS:
        if bulletin_image(a.corpus, f, pg, lib, occ, vals, erreurs):
            lu[f, nom] = vals
            ref[f, nom] = f"table {tab}, {page_citee(None, pg)}"
    if len(lu) == len(BULLETINS):
        for f in ANNEES_BULLETIN:
            g = {k: v for (ff, k), v in lu.items() if ff == f}
            verifie(f"{f} : total = intérieure + extérieure", g["total"],
                    [g["interieure"], g["exterieure"]], erreurs)
            verifie(f"{f} : intérieure = budgétaire + garantie", g["interieure13"],
                    [g["budgetaire"], g["garantie"]], erreurs)
            verifie(f"{f} : intérieure (indicateurs) = intérieure (dette intérieure)",
                    g["interieure13"], [g["interieure"]], erreurs)
            if "garantie41" in g:
                verifie(f"{f} : garantie (indicateurs) = garantie (dette intérieure)",
                        g["garantie41"], [g["garantie"]], erreurs)
        TITRES = {"total": ("main debt indicators", "debt outstanding excluding the debt holding by SSIF"),
                  "interieure": ("main debt indicators", "domestic debt excluding SSIF"),
                  "exterieure": ("main debt indicators", "external debt excluding SSIF"),
                  "garantie": ("main debt indicators", "guaranteed debt / domestic debt excluding SSIF"),
                  "budgetaire": ("domestic debt of the government (budgetary and guaranteed)",
                                 "1- within the general budget")}
        cible = {"total": "jo-dette-totale-mof", "interieure": "jo-dette-interieure-mof",
                 "exterieure": "jo-dette-exterieure-mof",
                 "garantie": "jo-dette-interieure-garantie-mof",
                 "budgetaire": "jo-dette-interieure-budgetaire-mof"}
        for f, ans in ANNEES_BULLETIN.items():
            for nom, sid in cible.items():
                titre, ligne_ = TITRES[nom]
                for y in ans:
                    sortie.setdefault(sid, []).append({
                        "periode": y, "valeur": lu[f, nom][y],
                        "source": (f"Ministry of Finance, monthly bulletin {MOIS[f]}, "
                                   f"{ref[f, nom]} « {titre} », line « {ligne_} », end-year {y} "
                                   f"(text layer checked at the page image)")})
        # cross-check: the comparatives of the half-yearly reports 2020-2022 (end-2019 to 2021)
        recent = {k: v for (ff, k), v in lu.items() if ff == "mof-bulletin-mensuel-2022-01-ar.pdf"}
        for rapport in (2020, 2021, 2022):
            r, _ = rapport_semestriel(a.corpus, rapport)
            an = rapport - 1
            for nom in ("total", "exterieure", "interieure"):
                if nom == "interieure" and rapport in SANS_INTERIEURE:
                    continue      # gross domestic debt (with SSIF): not this scope
                v = recent[nom][an]
                if abs(r[nom][1] - v) > 0.1 + 1e-9:
                    erreurs.append(f"rapport semestriel {rapport} : {nom} fin {an} = {r[nom][1]}, "
                                   f"bulletin février 2022 = {v}")
        # cross-check: the bulletin of January 2022 (data to December 2021) prints the same
        # end-year balances excluding SSIF in its debt summary (English labels of the table)
        for nom, an, v in recoupe_janvier_2022(a.corpus):
            if abs(recent[nom][an] - v) > 0.1 + 1e-9:
                erreurs.append(f"bulletin janvier 2022 : {nom} fin {an} = {v}, "
                               f"bulletin février 2022 = {recent[nom][an]}")
    for sid in sortie:
        sortie[sid].sort(key=lambda d: d["periode"])
    if erreurs:
        print("[series_dette] ÉCHEC des contrôles :")
        for e in erreurs[:30]:
            print(f"  - {e}")
        print(f"  ({len(erreurs)} échecs)")
        return 1
    for sid, lignes in sortie.items():
        cache.ecrire(sid, lignes, a.sortie)
    print(f"[series_dette] {len(sortie)} séries écrites dans {a.sortie}, contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
