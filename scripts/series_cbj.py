"""Series of the central government budget, CBJ annual statistical bulletin, table 17 (sheet si_17).

Reads the cached values (data_only) of columns B..K, rows 13..69. A formula cell without cached
value is never recomputed: it is left empty and listed. Writes data/seriescache/jo-cbj-*.csv and
data/diagnostics/cbj-table17-*.csv; prints a short report; exit code 1 on accounting failure.
Cross-check against the budget-law series is reported, never corrected (exit code unaffected).
"""
import csv
import re
import sys
import os
from pathlib import Path

import openpyxl

RACINE = Path(__file__).resolve().parent.parent
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()  # racine commune des sources
CLASSEUR = SOURCES / "jordan" / "corpus" / "national-sources" / "cbj-bulletin-statistique-annuel-en-ar.xlsx"
SORTIE = RACINE / "data" / "seriescache"
DIAG = RACINE / "data" / "diagnostics"
SOURCE = "CBJ annual statistical bulletin, table 17"
# column letter -> series id
COLONNES = {
    "B": "jo-cbj-solde-hors-dons", "C": "jo-cbj-solde", "D": "jo-cbj-depenses-capital",
    "E": "jo-cbj-depenses-courantes", "F": "jo-cbj-depenses", "G": "jo-cbj-dons",
    "H": "jo-cbj-recettes-interieures", "I": "jo-cbj-recettes-dons",
}
# Years excluded: 1965/64 and 1966/65 are fiscal years straddling two calendar years (labels
# as printed; no calendar-year equivalent); (1)1966 is « Nine Months » (note 1), not a year.
EXCLUS = {"1965/64", "1966/65", "(1)1966"}
# Cross-check: CBJ id -> budget-law series id already cached
RECOUPEMENT = {
    "jo-cbj-recettes-interieures": "jo-budget-recettes-interieures", "jo-cbj-dons": "jo-budget-dons",
    "jo-cbj-depenses-courantes": "jo-budget-depenses-courantes",
    "jo-cbj-depenses-capital": "jo-budget-depenses-capital", "jo-cbj-depenses": "jo-budget-depenses-publiques",
}


def nombre(v):
    """(value, flag): numbers as is; text like '(3)-338.2' parsed, flagged."""
    if isinstance(v, (int, float)):
        return round(float(v), 3), ""
    if isinstance(v, str):
        m = re.fullmatch(r"\s*\((\d)\)\s*(-?[\d.]+)\s*", v)
        if m:
            return round(float(m.group(2)), 3), f"note ({m.group(1)})"
    return None, ""


def lire():
    cache = openpyxl.load_workbook(CLASSEUR, data_only=True)["si_17"]
    formules = openpyxl.load_workbook(CLASSEUR)["si_17"]
    lignes, sans_cache = [], []
    for r in range(13, 70):
        etiquette = cache[f"K{r}"].value
        if etiquette is None:
            continue
        etiquette = str(etiquette).strip()
        m = re.fullmatch(r"(?:\((\d)\))?(\d{4})", etiquette)
        annee = int(m.group(2)) if m and etiquette not in EXCLUS else None
        vals = {}
        for col in COLONNES:
            v, flag = nombre(cache[f"{col}{r}"].value)
            f = formules[f"{col}{r}"].value
            if v is None and isinstance(f, str) and f.startswith("="):
                sans_cache.append((r, col, f))
            vals[col] = (v, flag, isinstance(f, str) and f.startswith("="))
        lignes.append({"ligne": r, "etiquette": etiquette, "annee": annee, "note": m.group(1) if m else "", "v": vals})
    return lignes, sans_cache


def controles(lignes):
    """Accounting identities; tolerance 0.1 x number of printed terms."""
    erreurs = []
    ident = [("F=D+E", "F", ["D", "E"], 1), ("I=H+G", "I", ["H", "G"], 1),
             ("B=H-F", "B", ["H", "F"], 1), ("C=I-F", "C", ["I", "F"], 1)]
    for L in lignes:
        for nom, cible, termes, _ in ident:
            vs = [L["v"][c][0] for c in [cible] + termes]
            if None in vs:
                continue
            calc = vs[1] + vs[2] if nom[2:].find("+") > 0 else vs[1] - vs[2]
            tol = 0.1 * (len(termes) + 1)
            if abs(vs[0] - calc) > tol + 1e-6:
                erreurs.append((L["etiquette"], nom, vs[0], round(calc, 3)))
    return erreurs


def lire_cache(sid):
    p = SORTIE / f"{sid}.csv"
    if not p.exists():
        return {}
    with p.open(newline="") as f:
        return {int(r["periode"]): float(r["valeur"]) for r in csv.DictReader(f)}


# CBJ statistical database, node 103 (domestic revenue of the central government), monthly
# 2009-01 onwards, million JD: variable -> budget-law series it should equal once summed over
# a complete calendar year (sum of 12 values rounded to 0.1: tolerance 0.7).
BASE_CBJ = CLASSEUR.parent / "cbj-statisticaldb-recettes-domestiques-mensuel-2009-2026-ar.json.gz"
RECOUPEMENT_BASE = {
    "D_103_V_1": "jo-budget-recettes-interieures", "D_103_V_2": "jo-budget-recettes-fiscales",
    "D_103_V_3": "jo-budget-impots-revenu", "D_103_V_4": "jo-budget-ir-personnes",
    "D_103_V_9": "jo-budget-taxe-ventes",
}


# Series written from node 103 (annual sums of complete calendar years): variable -> series id.
# Distinct from the budget-law series (different source), never spliced with them.
SERIES_BASE = {
    "D_103_V_1": "jo-cbjdb-recettes-interieures", "D_103_V_2": "jo-cbjdb-recettes-fiscales",
    "D_103_V_3": "jo-cbjdb-impots-revenu", "D_103_V_4": "jo-cbjdb-ir-personnes",
    "D_103_V_7": "jo-cbjdb-ir-societes", "D_103_V_23": "jo-cbjdb-contribution-nationale",
    "D_103_V_8": "jo-cbjdb-ventes-immeubles", "D_103_V_9": "jo-cbjdb-biens-services",
    "D_103_V_11": "jo-cbjdb-commerce-international", "D_103_V_12": "jo-cbjdb-douanes",
}
SOURCE_BASE = "CBJ statistical database, node 103 (sum of monthly values)"
# Identities between annual sums: (name, total, parts, kind). Tolerance 0.05 x 12 per term.
IDENT_BASE = [
    ("V1=V2+V13+V14", "D_103_V_1", ["D_103_V_2", "D_103_V_13", "D_103_V_14"], "="),
    ("V2=V3+V8+V9+V11", "D_103_V_2", ["D_103_V_3", "D_103_V_8", "D_103_V_9", "D_103_V_11"], "="),
    ("V3=V4+V7+V23", "D_103_V_3", ["D_103_V_4", "D_103_V_7", "D_103_V_23"], "="),
    ("V4=V5+V6", "D_103_V_4", ["D_103_V_5", "D_103_V_6"], "="),
    ("V11>=V12", "D_103_V_11", ["D_103_V_12"], ">="),
]


def lire_base():
    """(number of months per year, annual sums per (year, variable))."""
    import gzip
    import json
    d = json.loads(json.loads(gzip.open(BASE_CBJ).read()))["ColumnAndData"]["Data"]
    mois, somme = {}, {}
    for r in d:
        a = int(r["Year"])
        mois[a] = mois.get(a, 0) + 1
        for k, v in r.items():
            if k.startswith("D_103_") and v is not None:
                somme[(a, k)] = somme.get((a, k), 0.0) + v
    return mois, somme


def series_base():
    """Write jo-cbjdb-*.csv (complete years only; national contribution from its first non-zero
    year). Returns the identity gaps (reported, never corrected)."""
    if not BASE_CBJ.exists():
        return ["base CBJ absente du corpus"]
    mois, somme = lire_base()
    annees = sorted(a for a, m in mois.items() if m == 12)
    for k, sid in SERIES_BASE.items():
        vals = [(a, round(somme[(a, k)], 1)) for a in annees if (a, k) in somme]
        if k == "D_103_V_23":
            debut = next(a for a, v in vals if v != 0)
            vals = [(a, v) for a, v in vals if a >= debut]
        with (SORTIE / f"{sid}.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["periode", "valeur", "base", "source"])
            for a, v in vals:
                w.writerow([a, v, "", SOURCE_BASE])
    ecarts = []
    for a in annees:
        for nom, tot, parts, sorte in IDENT_BASE:
            t = somme.get((a, tot), 0.0)
            p = sum(somme.get((a, x), 0.0) for x in parts)
            e = round(t - p, 1)
            tol = 0.05 * 12 * (len(parts) + 1)
            if (sorte == ">=" and e < -tol) or (sorte == "=" and abs(e) > tol):
                ecarts.append((a, nom, round(t, 1), round(p, 1), e))
    with (DIAG / "cbj-statisticaldb-identites.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["periode", "identite", "total", "somme_parties", "ecart"])
        w.writerows(ecarts)
    return ecarts


def recoupement_base():
    """Annual sums of the CBJ database (complete years only) against the budget-law series.
    Reported, never corrected; returns the rows and the list of gaps above tolerance."""
    import gzip
    import json
    if not BASE_CBJ.exists():
        return [], ["base CBJ absente du corpus"]
    d = json.loads(json.loads(gzip.open(BASE_CBJ).read()))["ColumnAndData"]["Data"]
    mois, somme = {}, {}
    for r in d:
        a = int(r["Year"])
        mois[a] = mois.get(a, 0) + 1
        for k in RECOUPEMENT_BASE:
            if r.get(k) is not None:
                somme[(a, k)] = somme.get((a, k), 0.0) + r[k]
    lignes, gros = [], []
    for k, bud in RECOUPEMENT_BASE.items():
        ref = lire_cache(bud)
        for a in sorted(ref):
            if mois.get(a) == 12 and (a, k) in somme:
                e = round(somme[(a, k)] - ref[a], 3)
                lignes.append((k, bud, a, round(somme[(a, k)], 1), ref[a], e))
                if abs(e) > 0.7:
                    gros.append(f"{bud} {a} : base {somme[(a, k)]:.1f}, loi {ref[a]}")
    return lignes, gros


def main():
    SORTIE.mkdir(parents=True, exist_ok=True)
    DIAG.mkdir(parents=True, exist_ok=True)
    lignes, sans_cache = lire()
    series = {sid: {} for sid in COLONNES.values()}
    for L in lignes:
        if L["annee"] is None:
            continue
        for col, sid in COLONNES.items():
            v = L["v"][col][0]
            if v is not None:
                series[sid][L["annee"]] = v
    for sid, d in series.items():
        with (SORTIE / f"{sid}.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["periode", "valeur", "base", "source"])
            for a in sorted(d):
                w.writerow([a, d[a], "", SOURCE])
    err = controles(lignes)
    with (DIAG / "cbj-table17-lignes.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ligne_feuille", "etiquette", "periode", "colonne", "valeur", "marque", "formule"])
        for L in lignes:
            for col, (v, flag, isf) in L["v"].items():
                w.writerow([L["ligne"], L["etiquette"], L["annee"] or "", col, v, flag or ("exclu" if L["annee"] is None else ""), isf])
    ecarts = []
    for cbj, bud in RECOUPEMENT.items():
        ref = lire_cache(bud)
        for a, v in sorted(ref.items()):
            if a in series[cbj]:
                ecarts.append((cbj, bud, a, series[cbj][a], v, round(series[cbj][a] - v, 3)))
    with (DIAG / "cbj-table17-recoupement.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cbj", "budget", "periode", "cbj_valeur", "budget_valeur", "ecart"])
        w.writerows(ecarts)
    with (DIAG / "cbj-table17-erreurs.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["etiquette", "identite", "publie", "calcule"])
        w.writerows(err)
    print(f"lignes lues {len(lignes)}, exclues {sum(L['annee'] is None for L in lignes)}, "
          f"séries {len(series)} ({min(series['jo-cbj-depenses'])}-{max(series['jo-cbj-depenses'])})")
    print(f"formules sans valeur en cache : {len(sans_cache)} {sans_cache[:5]}")
    print(f"identités en échec : {len(err)}")
    for e in err[:10]:
        print("  ", e)
    gros = [e for e in ecarts if abs(e[5]) > 0.5]
    print(f"recoupement : {len(ecarts)} comparaisons, {len(gros)} écarts > 0,5 M JD (voir cbj-table17-recoupement.csv)")
    for e in gros[:15]:
        print("  ", e[0].removeprefix("jo-cbj-"), e[2], e[3], e[4], e[5])
    lb, gb = recoupement_base()
    with (DIAG / "cbj-statisticaldb-recoupement.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["variable", "budget", "periode", "somme_mensuelle", "budget_valeur", "ecart"])
        w.writerows(lb)
    print(f"base CBJ (noeud 103) : {len(lb)} comparaisons, {len(gb)} écarts > 0,7 M JD")
    for g in gb[:10]:
        print("  ", g)
    eb = series_base()
    print(f"séries jo-cbjdb-* : {len(SERIES_BASE)} écrites ; identités en écart : {len(eb)} (cbj-statisticaldb-identites.csv)")
    for e in eb[:12]:
        print("  ", e)
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
