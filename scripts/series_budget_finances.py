"""Budget series of the guide, second script: economic groups of current expenditure and budget balance.

Imports the readers of ``series_budget.py`` (budget laws of the corpus, tables 6 and 15) and writes
``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), in millions of JD.
Values are read, never computed (unit conversion apart; sign convention below).

- ``jo-budget-eco-g<code>``: group totals (line « المجموع » of each group) of the table
  « خلاصة التصنيف الاقتصادي للنفقات الجارية » (table 15, found by its title), laws 2017-2026,
  column « فعلي » (actual, year N-2) = 2015-2024. Group code and label as printed. A group whose
  printed label changes between laws is never linked: the series is cut (id suffix, see below).
  Controls (all six columns): group = its articles (the shared checks of ``series_budget``, with
  the known exception of the law 2019, group 25), grand total = groups, grand total = current
  expenditure of table 6 of the same law (``jo-budget-depenses-courantes``), group 24 = the
  table-6 line « فوائد الدين العام » (``jo-budget-interets``, written by ``series_budget``).
- ``jo-budget-solde-avant-dons`` / ``jo-budget-solde-apres-dons``: lines « العجز/الوفر قبل / بعد
  المنح » (balance before / after grants) printed in table 6, laws 2009-2026 (actual 2007-2024).
  Until the law 2016 the line is labelled « العجز » (deficit) and printed as a positive number
  for a deficit; from the law 2017 « العجز/الوفر » and printed negative for a deficit. The series are
  written in one sign convention (negative = deficit, as printed from the law 2017); the sign of
  the earlier laws is reversed (stated in the source column). Control: balance = revenue minus
  expenditure (before grants: domestic revenue; after grants: general revenue), all six columns,
  and the financing line « تسديد عجز الموازنة » = the deficit after grants (0 when the
  balance is a surplus, as printed in the indicative columns of the laws 2017-2018).

Usage: ``uv run python scripts/series_budget_finances.py [--corpus ...] [--sortie ...]``
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import series_budget as sb
from series_budget import (CORPUS, SORTIE, ClassificationEconomique, Loi, cle, controle,
                           etiquette, nombres, pages, pdf_tableaux)

LOIS_ECO = range(2017, 2027)
_CODE = re.compile(r"(?<![\d,.])(\d{2,3})(?=[\u0600-\u06FF])")
SOLDES = {"jo-budget-solde-avant-dons": ("قبل", "الإيرادات المحلية"),
          "jo-budget-solde-apres-dons": ("بعد", "الإيرادات العامة")}


def libelles_groupes(pdf: Path, ce: ClassificationEconomique) -> dict[str, str]:
    """{group code: printed label}: the 2-digit code is printed beside the first article of the
    group, before or after the article label (order varies from law to law)."""
    out: dict[str, str] = {}
    for ln in pages(pdf)[ce.page_pdf - 1]:
        codes = list(_CODE.finditer(ln))
        for i, m in enumerate(codes):
            if len(m.group(1)) == 2:
                fin = codes[i + 1].start() if i + 1 < len(codes) else len(ln)
                out.setdefault(m.group(1), " ".join(ln[m.end():fin].split()))
    return out


def lire_groupes(lois: dict[int, Loi], corpus: Path, erreurs: list[str], infos: list[str]):
    """{group: [(law, label, actual, source)]} after the controls of each law."""
    res: dict[str, list[tuple]] = {}
    for annee in LOIS_ECO:
        loi = lois[annee]
        pdf = pdf_tableaux(corpus, annee)
        ce = ClassificationEconomique(annee, pdf)
        n = f"loi {annee}, classification économique (PDF p. {ce.page_pdf})"
        if ce.milliers != loi.milliers:
            erreurs.append(f"{n} : unité différente du tableau 6")
        residus: dict[str, list[int]] = {}
        ce.controles(erreurs, residus)
        for g, r in residus.items():
            r, tol = r[:-1], r[-1]
            if g == "25" and annee in sb.EXCEPTION_GROUPE_25:
                attendu = [sum(c) for c in zip(*(loi.ligne_t6_colonnes(lib) or [0] * 6
                                                for lib in sb.EXCEPTION_GROUPE_25[annee]))]
                if any(abs(x - y) > tol + 3 for x, y in zip(r, attendu)):
                    erreurs.append(f"{n} : résidu du groupe 25 {r}, tableau 6 {attendu}")
                else:
                    infos.append(f"loi {annee} : groupe 25, articles 253/255 non imprimés, "
                                 f"résidu = tableau 6 (exception expliquée)")
            elif any(abs(x) > tol for x in r):
                erreurs.append(f"{n} : groupe {g}, total - articles = {r}")
        t6 = loi.ligne_t6_colonnes("النفقات الجارية")
        if ce.total is None or t6 is None:
            erreurs.append(f"{n} : total général ou tableau 6 introuvable")
        else:
            for j in range(6):
                controle(f"{n} : total général = dépenses courantes du tableau 6 (col. {j + 1})",
                         ce.total[j], [t6[j]], erreurs)
        interets = loi.ligne_t6_colonnes("فوائد الدين العام")
        if "24" not in ce.groupes or interets is None:
            erreurs.append(f"{n} : groupe 24 ou ligne « فوائد الدين العام » introuvable")
        else:
            for j in range(6):
                controle(f"{n} : groupe 24 = « فوائد الدين العام » du tableau 6 (col. {j + 1})",
                         ce.groupes["24"][j], [interets[j]], erreurs)
        libs = libelles_groupes(pdf, ce)
        page = (f"p. {ce.page_imprimee} (PDF p. {ce.page_pdf})" if ce.page_imprimee
                else f"PDF p. {ce.page_pdf} (no page number printed)")
        for g, v in ce.groupes.items():
            if g not in libs:
                erreurs.append(f"{n} : libellé du groupe {g} introuvable")
                continue
            src = (f"Budget law {annee}, table {ce.tableau} « {ce.TITRE} », {page}, group {g} "
                   f"« {libs[g]} », line « المجموع », column “actual” ({annee - 2})")
            res.setdefault(g, []).append((annee, libs[g], loi.en_millions(v[-1]), src))
    return res


def soldes(lois: dict[int, Loi], erreurs: list[str], infos: list[str]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {s: [] for s in SOLDES}
    for annee, loi in sorted(lois.items()):
        n = f"loi {annee}, tableau 6"
        depenses = loi.ligne_t6_colonnes("النفقات العامة")
        for sid, (cote, recettes) in SOLDES.items():
            trouvees = []
            for ln in loi.t6:
                k = cle(etiquette(ln))
                if k in (cle(f"العجز {cote} المنح"), cle(f"العجز/الوفر {cote} المنح")) \
                        and len(nombres(ln)) == 6:
                    trouvees.append((k, nombres(ln)))
            if len(trouvees) != 1:
                erreurs.append(f"{n} : ligne de solde {cote} dons : {len(trouvees)} trouvée(s)")
                continue
            k, ns = trouvees[0]
            inverse = "وفر" not in k      # old label « deficit »: printed positive = deficit
            lu = [-x for x in ns] if inverse else ns
            rec = loi.ligne_t6_colonnes(recettes)
            for j in range(6):
                controle(f"{n} : solde {cote} dons = recettes - dépenses (col. {j + 1})", lu[j],
                         [rec[j], -depenses[j]], erreurs)
            if cote == "بعد":
                fin = next((nombres(ln) for ln in loi.t6
                            if cle(etiquette(ln)) == cle("تسديد عجز الموازنة")
                            and len(nombres(ln)) == 6), None)
                if fin is None:
                    erreurs.append(f"{n} : ligne de financement du déficit introuvable")
                else:
                    for j in range(6):
                        controle(f"{n} : financement du déficit = - solde après dons, "
                                 f"0 si excédent (col. {j + 1})", fin[j], [max(0, -lu[j])], erreurs)
            tab = (f"Budget law {annee}, table 6, line « {'العجز/الوفر' if not inverse else 'العجز'} "
                   f"{cote} المنح », column “actual” ({annee - 2})")
            if inverse:
                tab += "; printed as a positive deficit, sign reversed (negative = deficit)"
            out[sid].append({"periode": annee - 2, "valeur": round(loi.en_millions(lu[-1]), 6),
                             "source": tab})
    return out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from socle import cache

    erreurs: list[str] = []
    infos: list[str] = []
    lois = {y: Loi(y, pdf_tableaux(a.corpus, y)) for y in sorted(sb.LOIS)}
    groupes = lire_groupes(lois, a.corpus, erreurs, infos)
    series: dict[str, list[dict]] = {}
    for g, lignes in groupes.items():
        # runs of consecutive laws with the same label (a change of label cuts the series)
        runs: list[list[tuple]] = []
        for l in sorted(lignes):
            if runs and cle(runs[-1][-1][1]) == cle(l[1]) and runs[-1][-1][0] == l[0] - 1:
                runs[-1].append(l)
            else:
                runs.append([l])
        if len(runs) > 1:
            infos.append(f"groupe {g} : libellés {[(r[0][0], r[-1][0], r[0][1]) for r in runs]}")
        for i, r in enumerate(runs):
            sid = f"jo-budget-eco-g{g}" + ("" if i == 0 else f"-{r[0][0]}")
            series[sid] = [{"periode": l[0] - 2, "valeur": round(l[2], 6), "source": l[3]}
                           for l in r]
    series.update(soldes(lois, erreurs, infos))
    if erreurs:
        print("[series_budget_finances] ÉCHEC des contrôles :")
        for e in erreurs[:40]:
            print(f"  - {e}")
        print(f"  ({len(erreurs)} échecs)")
        return 1
    for i in infos:
        print(f"  ℹ {i}")
    for sid, lignes in series.items():
        cache.ecrire(sid, sorted(lignes, key=lambda r: r["periode"]), a.sortie)
    print(f"[series_budget_finances] {len(series)} séries écrites dans {a.sortie}, contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
