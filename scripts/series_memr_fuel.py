"""Monthly retail fuel prices, 2008-2026, read from the annual MEMR price lists (PDF).

Writes ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), like
``series_imf_2013.py``. Values are read, never computed; periods are months (AAAA-MM).

Source (corpus of the Jordan sources repository, ``corpus/national-sources``, not versioned): Ministry of Energy and Mineral
Resources (MEMR), page « أسعار البيع المحلية للمحروقات بأنواعها », one one-page PDF per year,
``memr-prix-carburants-YYYY-ar.pdf``, title « أسعار البيع المحلية للمحروقات بأنواعها لعام YYYY »
(2008: « أسعار بيع المحروقات المحلية… », 2010-2011: « أسعار المنتجات النفطية المحلية لعام… »).

Series (price in force on the 1st of the month; ``memr-prix-gpl-12kg`` in JD per cylinder, the
others in fils per litre): ``memr-prix-essence-90``, ``-essence-95``, ``-diesel`` (« السولار »),
``-kerosene`` (« الكاز »), ``-gpl-12kg`` (« الغاز المسال 12.5 كغم »).

Reading. The PDFs have a native text layer whose Arabic is in presentation forms, letters reversed
(and degraded to U+FFFD in 2020-2026), so the words are read with ``pdftotext -bbox`` (positions)
and rows are identified by the unit column (« فلس/لتر », « دينار/اسطوانة »), by the digits of
the label (90, 95, 12.5) and by the exact words « السوالر » / « الكاز » (the Arabic letters lost
in 2020-2026 are matched with a wildcard). Columns are the clusters of the x positions of the
numbers. Dates come from the header: each column carries its start date (« M/D-D », « M/D-M/D »,
« D-D », « M/D »), or none (one column per month, taken in order, January at the right). A column
starts on the date printed after the dash; the price of a month is that of the last column
starting on or before the 1st. Changes inside a month (printed columns starting after the 1st) are
not averaged: they are listed in ``data/diagnostics/memr-fuel-changements-intra-mensuels.csv``
and summarised in the printed note.

Controls (exit code 1 on failure): header year = file year; exactly one row per series; every
key row has a value in every column (blank cells are reported, and fatal if they hit a column
starting on the 1st); column starts strictly increasing from 1 January, December reached;
essence-95 > essence-90 every column; LPG between 1 and 20 JD.

Usage: ``uv run python scripts/series_memr_fuel.py [--corpus ${POLICY_GUIDES_SOURCES}/jordan/corpus/national-sources]``
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from series_mof import CORPUS, RACINE, SORTIE

ANNEES = range(2008, 2027)
DIAG = RACINE / "data" / "diagnostics" / "memr-fuel-changements-intra-mensuels.csv"
TITRE = "أسعار البيع المحلية للمحروقات بأنواعها لعام"
URL = "https://memr.gov.jo/AR/List/أسعار_البيع_المحلية_للمحروقات_بأنواعها"
SERIES = {  # key -> series id
    "90": "memr-prix-essence-90", "95": "memr-prix-essence-95", "diesel": "memr-prix-diesel",
    "kerosene": "memr-prix-kerosene", "gpl": "memr-prix-gpl-12kg",
}
LIBELLE = {"90": "بنزين 90", "95": "بنزين 95", "diesel": "السولار", "kerosene": "الكاز",
           "gpl": "الغاز المسال 12.5 كغم"}
DEBUG = False
_NOMBRE = re.compile(r"^\d+(?:\.\d+)?$")


def mots(pdf: Path) -> list[tuple[float, float, float, str]]:
    """(x0, x1, y centre, text) of every word; Arabic words are un-reversed (NFKC + reverse)."""
    t = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True).stdout
    out = []
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">'
                         r'(.*?)</word>', t):
        x0, y0, x1, y1 = (float(v) for v in m.groups()[:4])
        s = re.sub("[\u200e\u200f\u202a-\u202e]", "", m.group(5)).replace("&amp;", "&")
        if re.search("[\u0600-\u06ff\ufb50-\ufefc]", s):
            s = unicodedata.normalize("NFKC", s)[::-1].replace("ی", "ي").replace("ھ", "ه")
        out.append((x0, x1, (y0 + y1) / 2, s))
    return out


def classer(etiquette: str, unite: str) -> str | None:
    """Series key of a row from its label (without the unit) and its unit, or None."""
    sans = re.sub(r"[\s()\-–]", "", etiquette)
    if "فلس" in unite:
        if "بواخر" in sans or "كهرباء" in sans or "طائرات" in sans:
            return None
        if re.fullmatch(r"(ال)?[سس]والر|(ال)?سولار", sans):
            return "diesel"
        if re.fullmatch(r"(ال)?.از", sans):
            return "kerosene"
        if "بنز" in sans or sans.startswith("ب"):
            if re.search(r"90|09", sans):
                return "90"
            if re.search(r"95|59", sans):
                return "95"
        return None
    if "اسطوانة" in unite:
        if re.search(r"12\.5|5\.21", sans):
            return "gpl"
        if re.search(r"50|05", sans):
            return None
        return "gpl" if sans.startswith("ال") else None  # 2008, 2010: « الغاز السائل » alone
    return None


def lire_annee(pdf: Path, annee: int) -> dict:
    """{'colonnes': [(start (m,d), header text)], 'valeurs': {key: [value|None per column]},
    'lignes': {key: printed label}, 'vides': n}. Raises ValueError on a failed control."""
    W = mots(pdf)
    lam = [w for w in W if w[3] == "لعام"]
    titre = [w for w in W if re.fullmatch(r"20\d\d", w[3]) and any(abs(w[2] - x[2]) < 4 for x in lam)]
    if len(titre) != 1 or int(titre[0][3]) != annee:
        raise ValueError(f"{annee} : année du titre {[w[3] for w in titre]}")
    ty = titre[0][2]
    unit_x = sorted(w[0] for w in W if re.match(r"^(فلس|دين.*)/", w[3]))
    if not unit_x:
        raise ValueError(f"{annee} : colonne des unités introuvable")
    ux = unit_x[0]
    donnees = [w for w in W if _NOMBRE.match(w[3]) and w[1] < ux - 1 and w[2] > ty + 10
               and not (len(w[3]) == 4 and w[3].startswith("20") and "." not in w[3])]
    # rows = clusters of y
    lignes: list[list] = []
    for w in sorted(donnees, key=lambda w: w[2]):
        if lignes and abs(lignes[-1][0][2] - w[2]) < 3:
            lignes[-1].append(w)
        else:
            lignes.append([w])
    lignes = [r for r in lignes if len(r) >= 3]
    haut = [r for r in lignes if any(w[0] >= ux - 2 and abs(w[2] - r[0][2]) <= 7
                                     and re.match(r"^(فلس|دين.*)/", w[3]) for w in W)]
    lignes = haut
    # columns = clusters of x centres
    xs = sorted((w[0] + w[1]) / 2 for r in lignes for w in r)
    centres: list[list[float]] = [[xs[0]]]
    for x in xs[1:]:
        if x - centres[-1][-1] > 10:
            centres.append([x])
        else:
            centres[-1].append(x)
    cx = [sum(c) / len(c) for c in centres]
    cx.sort(reverse=True)  # right to left = January first
    n = len(cx)

    def col(w):
        c = (w[0] + w[1]) / 2
        return min(range(n), key=lambda i: abs(cx[i] - c))

    # key rows
    trouvees: dict[str, tuple[list, str]] = {}
    for r in lignes:
        y = sum(w[2] for w in r) / len(r)
        zone = [w for w in W if w[0] >= ux - 2 and abs(w[2] - y) <= 7]
        unite = " ".join(w[3] for w in zone if re.match(r"^(فلس|دين.*)/", w[3]))
        if not unite:
            continue  # e.g. the « days in the month » row of 2013-2014
        et = " ".join(w[3] for w in sorted(zone, key=lambda w: -w[0])
                      if not re.match(r"^(فلس|دين.*)/", w[3]) and w[3].strip("\ufffd")
                      )
        k = classer(et, unite)
        if DEBUG:
            print(annee, round(y), repr(et), repr(unite), k)
        if k:
            if k in trouvees:
                raise ValueError(f"{annee} : deux lignes pour {k} ({trouvees[k][1]!r}, {et!r})")
            trouvees[k] = (r, et)
    manque = set(SERIES) - set(trouvees)
    if manque:
        raise ValueError(f"{annee} : lignes introuvables {sorted(manque)}")
    y0 = min(sum(w[2] for w in r) / len(r) for r, _ in trouvees.values())
    # header dates, by column
    ent: dict[int, list] = {i: [] for i in range(n)}
    for w in W:
        if (w[2] < y0 - 5 and w[2] > ty + 10 and re.fullmatch(r"[\d/\-]+", w[3]) and re.search(r"\d", w[3])
                and ("/" in w[3] or "-" in w[3])):
            ent[col(w)].append(w)
    cols, cur = [], 0
    for i in range(n):
        txt = "".join(w[3] for w in sorted(ent[i], key=lambda w: w[0]))
        nb = [int(v) for v in re.findall(r"\d+", txt)]
        if len(nb) >= 4:
            start = (nb[2], nb[3]); cur = start[0]
        elif len(nb) == 3:
            start = (nb[0], nb[2]); cur = start[0]
        elif len(nb) == 2 and "-" not in txt:
            start = (nb[0], nb[1]); cur = start[0]
        elif len(nb) == 2:  # « D2-D1 » : month implied
            if nb[1] == 1:
                cur += 1
            start = (cur, nb[1])
        elif not nb:
            cur += 1
            start = (cur, 1)
        else:
            raise ValueError(f"{annee} : en-tête de colonne {i + 1} illisible : {txt!r}")
        cols.append((start, txt))
    starts = [c[0] for c in cols]
    if starts[0] != (1, 1) or any(b <= a for a, b in zip(starts, starts[1:])) or starts[-1][0] != 12:
        raise ValueError(f"{annee} : dates de début incohérentes {starts}")
    vals, vides = {}, 0
    for k, (r, _) in trouvees.items():
        v: list[float | None] = [None] * n
        for w in r:
            i = col(w)
            if v[i] is not None:
                raise ValueError(f"{annee} : deux valeurs dans la colonne {i + 1} de {k}")
            v[i] = float(w[3])
        for i, x in enumerate(v):
            if x is None:
                vides += 1
        vals[k] = v
    return {"colonnes": cols, "valeurs": vals, "lignes": {k: et for k, (_, et) in trouvees.items()},
            "vides": vides}


def controles(annee: int, t: dict) -> list[str]:
    err = []
    starts = [c[0] for c in t["colonnes"]]
    for i, s in enumerate(starts):
        for k, v in t["valeurs"].items():
            if v[i] is None:
                err.append(f"{annee} : {k} vide, colonne {i + 1} (début {s[1]}/{s[0]})")
            elif k == "gpl" and not 1 <= v[i] <= 20:
                err.append(f"{annee} : GPL {v[i]} hors 1-20 JD (colonne {i + 1})")
        a, b = t["valeurs"]["90"][i], t["valeurs"]["95"][i]
        if a is not None and b is not None and not b > a:
            err.append(f"{annee} : 95 ({b}) <= 90 ({a}), colonne {i + 1}")
    return err


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    p.add_argument("--diag", type=Path, default=DIAG)
    a = p.parse_args(argv)
    from ppg_core import cache

    sortie: dict[str, list[dict]] = {s: [] for s in SERIES.values()}
    chg: list[list] = []
    blancs: list[str] = []
    echecs: list[str] = []
    for an in ANNEES:
        pdf = a.corpus / f"memr-prix-carburants-{an}-ar.pdf"
        try:
            t = lire_annee(pdf, an)
        except (ValueError, FileNotFoundError) as e:
            echecs.append(f"{an} : {e}")
            continue
        err = controles(an, t)
        blancs += [e for e in err if "vide" in e]
        echecs += [e for e in err if "vide" not in e]
        starts = [c[0] for c in t["colonnes"]]
        for m in range(1, 13):
            i = max(j for j, s in enumerate(starts) if s <= (m, 1))
            for k, sid in SERIES.items():
                v = t["valeurs"][k][i]
                if v is None:
                    echecs.append(f"{an}-{m:02d} : {k} sans valeur au 1er (colonne {i + 1})")
                    continue
                d, mo = starts[i][1], starts[i][0]
                sortie[sid].append({"periode": f"{an}-{m:02d}", "valeur": v, "source": (
                    f"MEMR, « {TITRE} {an} » (memr-prix-carburants-{an}-ar.pdf, p. 1), ligne "
                    f"« {t['lignes'][k]} » ({LIBELLE[k]}), colonne en vigueur au 1er du mois "
                    f"(début {d}/{mo}), valeur {v:g}")})
        for i in range(1, len(starts)):
            if starts[i][1] != 1:
                for k, sid in SERIES.items():
                    v0, v1 = t["valeurs"][k][i - 1], t["valeurs"][k][i]
                    if v0 != v1:
                        chg.append([f"{an}-{starts[i][0]:02d}-{starts[i][1]:02d}", sid, v0, v1])
    if echecs:
        print(f"[series_memr_fuel] ÉCHEC : {len(echecs)} contrôle(s)")
        for e in echecs[:12]:
            print("  ✗", e)
        return 1
    for sid, lignes in sortie.items():
        cache.ecrire(sid, lignes, a.sortie)
    a.diag.parent.mkdir(parents=True, exist_ok=True)
    with a.diag.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date_effet", "serie", "avant", "apres"])
        w.writerows(sorted(chg))
    par_an = Counter(c[0][:4] for c in chg)
    print("  ℹ changements en cours de mois (non moyennés, valeur du 1er retenue ; détail dans "
          f"{a.diag.name}) : " + ", ".join(f"{y} : {n}" for y, n in sorted(par_an.items())))
    for c in chg:
        if c[0] in ("2019-06-11", "2023-01-03") or c[0].startswith(("2018-01", "2018-06")):
            print(f"  ℹ {c[0]} {c[1]} {c[2]:g} → {c[3]:g}")
    if blancs:
        print(f"  ℹ {len(blancs)} cellules vides imprimées hors du 1er du mois (laissées vides)")
    print(f"[series_memr_fuel] 5 séries mensuelles 2008-2026 ({len(ANNEES)} PDF), contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
