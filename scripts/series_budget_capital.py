"""Budget series of the guide, third script: capital expenditure by economic nature (actual).

Imports the readers of ``series_budget.py`` and writes ``data/seriescache/<id>.csv`` (columns
periode, valeur, base, source), in millions of JD. Values are read, never computed (unit conversion
apart: JD in the laws 2010-2016, thousands of JD in the laws 2017-2019, JD from the law 2020, as printed in the table header).

- ``jo-budget-cap-g<code>``: group totals (line « المجموع » of each group: 21 compensation of
  employees, 22 use of goods and services, 25 subsidies, 26 support/grants, 28 other expenses,
  31 non-financial assets) of the table « خلاصة النفقات الرأسمالية للسنوات » (laws 2010-2016; the law 2009 prints 5 columns, no actual: not read) /
  « خلاصة التصنيف الاقتصادي للنفقات الرأسمالية للسنوات » (laws 2017-2026), found by its title
  (the PDF text renders خلاصة as « خالصة » in some laws: ``cle``), column « فعلي » (actual, year
  N-2) = 2008-2024. A group whose printed label changes, or whose composition changes by a
  reclassification of article 509 « الدعم لوحدات حكومية عامة / رأسمالية » (group 26) towards
  article 520 « إعانات المؤسسات العامة غير المالية / رأسمالية » (group 25) is never linked: the
  series is cut (id suffix ``-<first law>``; actual 2016 onward, i.e. law 2018 onward, for groups
  25 and 26: the group 25 printed 0 in the laws 2016-2017 is not a series), see the ``ℹ`` lines of the output.
- ``jo-budget-cap-a508``: article 508 « أشغال وانشاءات » (public works), same cut rule.
The grand total « المجموع الكلي » is not written: it equals ``jo-budget-depenses-capital`` (table 6,
control below), the series used as the total.

Controls (all six columns): group = its articles; grand total = groups; grand total = capital
expenditure of table 6 of the same law (``jo-budget-depenses-capital``). Tolerance: the rounding
of the publication, as in ``series_budget`` (one unit per term). A failed control exits 1.

The numbers are read on the part of the line before the first Arabic letter (the 6 amounts sit
left of the label and the codes); group headers are lines without amounts carrying a 2-digit code.

Usage: ``uv run python scripts/series_budget_capital.py [--corpus ...] [--sortie ...]``
"""
from __future__ import annotations

import argparse
from ppg_core.pages import page_citee
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import series_budget as sb
from series_budget import (CORPUS, SORTIE, Loi, cle, controle, nombres, pages, pdf_tableaux)

TITRES = (cle("خلاصة النفقات الرأسمالية للسنوات"),
          cle("خلاصة التصنيف الاقتصادي للنفقات الرأسمالية للسنوات"))
_ARAB = re.compile(r"[\u0600-\u06FF]")
_JEUX = {"21", "22", "25", "26", "28", "31", "23", "24", "27", "29"}
RECLASSEMENT = 2018    # first law whose actual column (2016) is after the 509 -> 520 reclassification
GROUPES = {"21", "22", "25", "26", "28", "31"}


def pages_espaces(pdf: Path) -> list[list[str]]:
    """Like ``series_budget.pages`` but the direction marks become spaces: two amounts printed
    side by side may otherwise be glued into one number (laws 2012 and 2015, article 507)."""
    t = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True,
                       check=True).stdout
    t = re.sub("[\u200e\u200f\u202a-\u202e]", " ", unicodedata.normalize("NFKC", t))
    return [p.translate(str.maketrans("یکھ", "يكه")).splitlines() for p in t.split("\f")]


class TableauCapital:
    """The capital-expenditure summary table of one law (3 estimates, re-estimate, budget, actual)."""

    def __init__(self, annee: int, pdf: Path):
        self.annee = annee
        toutes = pages_espaces(pdf)
        trouvees = [i for i, p in enumerate(toutes)
                    if any(k in cle(" ".join(p[:8])) for k in TITRES)]
        if len(trouvees) != 1:
            raise ValueError(f"loi {annee} : tableau des dépenses en capital, pages {trouvees}")
        self.page_pdf = trouvees[0] + 1
        lignes = toutes[trouvees[0]]
        self.sans_reel = cle("فعلي") not in cle(" ".join(lignes[:8]))
        tete = " ".join(lignes[:8])
        self.milliers = bool(sb._MILLIERS.search(tete))
        m = re.search(r"جدول رقم\D*(\d+)", tete)
        self.tableau = m.group(1) if m else "?"
        self.groupes: dict[str, list[int]] = {}
        self.libelles: dict[str, str] = {}
        self.articles: dict[str, list[tuple[str | None, str, list[int]]]] = {}
        self.total: list[int] | None = None
        self.lignes_vues = 0
        g = None
        for ln in lignes:
            m = _ARAB.search(ln)
            tete_ln, queue = (ln[:m.start()], ln[m.start():]) if m else (ln, "")
            ns = nombres(tete_ln)
            lib = " ".join(re.sub(r"[\d,.\-()/]+", " ", queue).split())
            if len(ns) == 6 and not (ns[0] in range(2000, 2040) and ns[1] == ns[0] - 1):
                self.lignes_vues += 1
                if cle("المجموع الكلي") == cle(lib):
                    self.total = ns
                elif cle(lib) == cle("المجموع"):
                    if g is None:
                        raise ValueError(f"loi {annee} : total de groupe sans groupe")
                    self.groupes[g] = ns
                else:
                    code = next((c for c in re.findall(r"(?<!\d)(5\d\d)(?!\d)", queue)), None)
                    if g is None:
                        raise ValueError(f"loi {annee} : article sans groupe")
                    self.articles.setdefault(g, []).append((code, lib, ns))
            elif not ns and queue:
                codes = re.findall(r"(?<![\d,])(\d{2})(?![\d,])", ln)
                if len(codes) == 1 and codes[0] in _JEUX and not re.search(r"\d{3}", ln):
                    g = codes[0]
                    self.libelles[g] = lib

    def en_millions(self, v: int) -> float:
        return v / 1_000 if self.milliers else v / 1_000_000

    def controles(self, erreurs: list[str]) -> None:
        n = f"loi {self.annee}, tableau {self.tableau} (PDF p. {self.page_pdf})"
        if set(self.groupes) != set(self.articles):
            erreurs.append(f"{n} : groupes {sorted(self.groupes)} / articles {sorted(self.articles)}")
        for g, tot in self.groupes.items():
            membres = [v for _, _, v in self.articles.get(g, [])]
            for j in range(6):
                controle(f"{n} : groupe {g} = articles (col. {j + 1})", tot[j],
                         [m[j] for m in membres], erreurs)
        if self.total is None:
            erreurs.append(f"{n} : total général introuvable")
        else:
            for j in range(6):
                controle(f"{n} : total général = groupes (col. {j + 1})", self.total[j],
                         [v[j] for v in self.groupes.values()], erreurs)
        inconnus = set(self.groupes) - GROUPES
        if inconnus:
            erreurs.append(f"{n} : groupes inattendus {sorted(inconnus)}")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from ppg_core import cache

    erreurs: list[str] = []
    infos: list[str] = []
    lignes: dict[str, list[tuple]] = {}      # key -> [(law, label, tag, value, source)]
    for annee in sorted(sb.LOIS):
        pdf = pdf_tableaux(a.corpus, annee)
        try:
            loi = Loi(annee, pdf)
            t = TableauCapital(annee, pdf)
        except ValueError as e:
            erreurs.append(str(e))
            continue
        n = f"loi {annee}, tableau {t.tableau} (PDF p. {t.page_pdf})"
        if t.sans_reel:
            infos.append(f"loi {annee} : tableau {t.tableau} sans colonne « فعلي » (5 colonnes), non lu")
            continue
        if t.milliers != loi.milliers:
            infos.append(f"loi {annee} : unité du tableau {t.tableau} ({'milliers' if t.milliers else 'JD'}) "
                         f"différente du tableau 6 ({loi.unite}) : comparaison en JD")
        t.controles(erreurs)
        t6 = loi.ligne_t6_colonnes("النفقات الرأسمالية")
        if t6 is None or t.total is None:
            erreurs.append(f"{n} : tableau 6 ou total introuvable")
        else:
            ft, f6 = (1000 if t.milliers else 1), (1000 if loi.milliers else 1)
            for j in range(6):
                ecart = t.total[j] * ft - t6[j] * f6
                if abs(ecart) > max(ft, f6):    # one unit of the coarser table
                    erreurs.append(f"{n} : total = dépenses en capital du tableau 6 "
                                   f"(col. {j + 1}) : écart {ecart} JD")
        src = f"Budget law {annee}, table {t.tableau} « خلاصة النفقات الرأسمالية », {page_citee(None, t.page_pdf)}"
        for g, v in t.groupes.items():
            # reclassification: from the actual 2016 (law 2018) article 509 (group 26) is split
            # and its public-enterprise subsidies go to article 520 (group 25): groups 25 and 26
            # are cut there; the group 25 printed 0 before (laws 2016-2017) did not exist.
            if g == "25" and annee < RECLASSEMENT:
                continue
            tag = "apres-reclassement" if g in ("25", "26") and annee >= RECLASSEMENT else ""
            lignes.setdefault(f"g{g}", []).append(
                (annee, t.libelles.get(g, "?"), tag, t.en_millions(v[-1]),
                 f"{src}, group {g} « {t.libelles.get(g, '?')} », line « المجموع », "
                 f"column “actual” ({annee - 2})"))
        for g, arts in t.articles.items():
            for c, lib, v in arts:
                if c == "508":
                    lignes.setdefault("a508", []).append(
                        (annee, lib, "", t.en_millions(v[-1]),
                         f"{src}, article 508 « {lib} », column “actual” ({annee - 2})"))
    series: dict[str, list[dict]] = {}
    for k, ls in lignes.items():
        runs: list[list[tuple]] = []
        for l in sorted(ls):
            if runs and cle(runs[-1][-1][1]) == cle(l[1]) and runs[-1][-1][2] == l[2] \
                    and runs[-1][-1][0] == l[0] - 1:
                runs[-1].append(l)
            else:
                runs.append([l])
        if len(runs) > 1:
            infos.append(f"{k} : coupures {[(r[0][0], r[-1][0], r[0][1], r[0][2]) for r in runs]}")
        for i, r in enumerate(runs):
            sid = f"jo-budget-cap-{k}" + ("" if i == 0 else f"-{r[0][0]}")
            series[sid] = [{"periode": l[0] - 2, "valeur": round(l[3], 6), "source": l[4]}
                           for l in r]
    if erreurs:
        print("[series_budget_capital] ÉCHEC des contrôles :")
        for e in erreurs[:40]:
            print(f"  - {e}")
        print(f"  ({len(erreurs)} échecs)")
        return 1
    for i in infos:
        print(f"  ℹ {i}")
    for sid, ls in series.items():
        cache.ecrire(sid, sorted(ls, key=lambda r: r["periode"]), a.sortie)
    print(f"[series_budget_capital] {len(series)} séries écrites dans {a.sortie}, contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
