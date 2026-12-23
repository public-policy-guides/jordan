"""Budget series of the guide, third script: the financing budget « موازنة التمويل ».

Imports the readers of ``series_budget.py`` and writes ``data/seriescache/<id>.csv`` (columns
periode, valeur, base, source), in millions of JD. Values are read, never computed (unit
conversion apart).

The financing budget (sources of financing = uses) is printed in two places of the budget law:
- in table 6 « خلاصة الموازنة العامة » (all laws that print it: heading « موازنة التمويل »,
  then the headings « المصادر » / « الاستخدامات »), thousands of JD or JD depending on the law;
- from the law 2023, also as a table of its own « موازنة التمويل للسنوات » (in JD).
Both are read by the same parser (section found by its headings, never by a page number).
Columns, left to right: indicative N+2, indicative N+1, law N (« مقدر »), re-estimate N-1
(« إعادة تقدير »), law N-1 as voted (« مقدر »), actual N-2 (« فعلي »).

Series ``jo-budget-fin-<key>-<vintage>`` with vintage ``loi`` (year N, value of the law N),
``reest`` (year N-1, re-estimate printed in the law N) and ``reel`` (year N-2, actual printed in the
law N). Keys come from the table ``LIBELLES`` (printed label -> key); a printed label without an
entry is an error. Source: law, table, PDF page ("no page number printed" when the page has no
number), line, column.

Controls, per section and column: total of sources = sum of the source lines; total of uses = sum
of the use lines; total of sources = total of uses; the use « تسديد عجز الموازنة » (deficit
financing) = deficit after grants of table 6 (0 for a surplus); stand-alone table = table 6
(same law, same column). Tolerance: rounding of the publication (see ``tolerance``).
Diagnostics: ``data/diagnostics/budget-financement-controles.csv`` (one line per control).

Usage: ``uv run python scripts/series_budget_financement.py [--corpus ...] [--sortie ...]``
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

import series_budget as sb
from series_budget import CORPUS, RACINE, SORTIE, Loi, cle, etiquette, nombres, pages, pdf_tableaux

LOIS = sorted(sb.LOIS)
# Column index (0 = leftmost printed) -> (vintage, year offset from the law year)
COLONNES = {2: ("loi", 0), 3: ("reest", -1), 5: ("reel", -2)}
AUTRES_COLONNES = {0: "indicative N+2", 1: "indicative N+1", 4: "law N-1"}
_UNITE_MILLIERS = re.compile(r"ا?ل?[اأ]?ل?ف\s*دينار|بالالف|بااللف|بالألف")

# printed label (compared after `cle`) -> (key, section). Several printed labels may share a key
# (wording changes between laws); the key is then the same line of the financing budget.
LIBELLES: dict[tuple[str, str], str] = {}
for _lib, _key, _sec in [
    ("القروض الخارجية لتمويل مشاريع رأسمالية", "emprunts-ext-projets", "S"),
    ("مسحوبات القروض الخارجية", "emprunts-ext-projets", "S"),
    ("المعاد جدولته من أقساط القروض الخارجية", "ext-reechelonne-principal", "S"),
    ("المعاد جدولته من فوائد القروض الخارجية", "ext-reechelonne-interets", "S"),
    ("عوائد التخاصية", "privatisation", "S"),
    ("قروض مؤسسات دولية لدعم الموازنة", "emprunts-ext-appui-budget", "S"),
    ("قروض أخرى", "emprunts-ext-autres", "S"),
    ("قروض أخرى اصدار سندات يورو", "emprunts-ext-autres", "S"),
    ("قروض محلية بالدولار", "emprunts-locaux-dollar", "S"),
    ("إصدار سندات اليوروبوند", "eurobonds-emission", "S"),
    ("إصدار سندات اليورو وسندات محلية بالدولار", "eurobonds-et-obligations-dollar-emission", "S"),
    ("قروض وسندات اخرى بعملات اجنبية", "emprunts-obligations-devises-autres", "S"),
    ("إصدار سندات محلية بالدولار", "obligations-locales-dollar-emission", "S"),
    ("القروض الداخلية", "emprunts-interieurs", "S"),
    ("وفر الموازنة", "surplus-budget", "S"),
    ("أخرى", "autres-sources", "S"),
    ("تسديد عجز الموازنة", "deficit", "U"),
    ("تسديد أقساط القروض الداخلية المستحقة", "remb-interieur", "U"),
    ("تسديد أقساط القروض الخارجية المستحقة", "remb-ext", "U"),
    ("اطفاءات الدين الداخلي", "amort-interieur", "U"),
    ("إطفاء سندات دين للبنك المركزي", "amort-obligations-bcj", "U"),
    ("إطفاء سندات دين للبنك المرآزي", "amort-obligations-bcj", "U"),   # printed with a faulty letter
    ("شراء جزء من ديون نادي باريس", "rachat-club-de-paris", "U"),
    ("اطفاء سندات اليورو", "eurobonds-amortissement", "U"),
    ("اطفاء سندات اليوروبوند", "eurobonds-amortissement", "U"),
    ("اطفاء سندات اليورو وسندات محلية بالدولار", "eurobonds-et-obligations-dollar-amortissement", "U"),
    ("اطفاء سندات محلية بالدولار", "obligations-locales-dollar-amortissement", "U"),
    ("اطفاء قروض وسندات اخرى بعملات اجنبية", "obligations-devises-autres-amortissement", "U"),
    ("تسديد أقساط قروض محلية بالدولار", "remb-locaux-dollar", "U"),
    ("سلف وزارة المالية لسلطة المياه", "avances-eau", "U"),
    ("تسديد أقساط القروض الداخلية المستحقة على سلطة المياه", "remb-interieur-eau", "U"),
    ("اقساط قروض معالجة المتأخرات الحكومية", "arrieres-gouvernementaux", "U"),
    ("اقساط قروض معالجة المتأخرات الحكومية والتأجير التمويلي", "arrieres-gouvernementaux", "U"),
    ("تسديد مستحقات شركة الصكوك الاسلامية", "sukuk-remb", "U"),
    ("أخرى", "autres-utilisations", "U"),
    ("أخرى/وفر مصادر التمويل", "autres-utilisations", "U"),
    ("استخدامات أخرى", "autres-utilisations", "U"),
]:
    LIBELLES[(cle(_lib), _sec)] = _key
TOTAL = cle("المجموع")
ENTETES = {cle("المصادر"): "S", cle("الاستخدامات"): "U"}
# Label of the table that the page has to carry for each kind of section
TITRE_AUTONOME = cle("موازنة التمويل للسنوات")


def tolerance(unite: str, n: int) -> float:
    """Rounding of the publication: in JD every printed amount is exact (0); in thousands of JD
    each printed amount is rounded to 0.5, so n amounts in play give n/2."""
    return 0 if unite == "JD" else n * 0.5


def lire_page(lignes: list[str]) -> tuple[list[dict], dict]:
    """Rows {section, label, nums, total?, flags} read after the heading « المصادر » up to the
    second « المجموع » (label before or after the numbers, wrapped labels glued, stray marks
    ``*`` / ``(1)`` and page numbers dropped)."""
    debut = next((i for i, ln in enumerate(lignes)
                  if not nombres(ln) and cle(etiquette(ln)).startswith(cle("المصادر"))
                  and len(etiquette(ln)) < 40), None)
    if debut is None:
        return [], {}
    unite = "JD"
    for ln in lignes[:debut]:
        if _UNITE_MILLIERS.search(ln):
            unite = "k JD"
        elif "بالدينار" in ln:
            unite = "JD"
    rows: list[dict] = []
    section, attente, totaux = "S", None, 0
    for ln in lignes[debut:]:
        ns = nombres(ln)
        lab = re.sub(r"\s+", " ", re.sub(r"[*()]", " ", etiquette(ln))).strip()
        if lab.startswith("1 ") or lab == "1":      # note mark « (1) » read as a digit
            lab = lab[1:].strip()
        if ns and len(ns) != 6:
            continue                                  # page number or note: not a table row
        flags = []
        if ns:
            if lab and re.search(r"\d\s*$", ln.strip()) and not re.match(r"[\d,\s]+$", ln[-8:]):
                flags.append("number printed after the label, kept in column order")
            if lab:
                row = {"section": section, "label": lab, "nums": ns, "flags": flags}
            else:
                attente = ns
                continue
        elif not lab:
            continue
        elif attente is not None:
            row = {"section": section, "label": lab, "nums": attente, "flags": flags}
            attente = None
        elif cle(lab) in ENTETES or cle(lab).startswith(cle("المصادر")) \
                or cle(lab).startswith(cle("الاستخدامات")):
            continue
        elif lab.startswith("تتضمن") or lab.startswith("1 "):
            continue
        else:                                         # continuation of a wrapped label
            if rows and not rows[-1].get("total"):
                rows[-1]["label"] += " " + lab
                rows[-1]["flags"].append("label on two lines, glued")
            continue
        rows.append(row)
        if cle(row["label"]) == TOTAL:
            row["total"] = True
            totaux += 1
            if totaux == 2:
                break
            section = "U"
    return rows, {"unite": unite}


def sections(annee: int, pdf: Path) -> list[dict]:
    out = []
    for i, lignes in enumerate(pages(pdf), 1):
        if not any(cle(etiquette(ln)) == cle("المصادر") or
                   cle(etiquette(ln)).startswith(cle("المصادر")) and len(etiquette(ln)) < 40
                   for ln in lignes if not nombres(ln)):
            continue
        if not any(cle("تسديد عجز الموازنة") in cle(ln) for ln in lignes):
            continue
        rows, info = lire_page(lignes)
        # a « المجموع » row of the first section closed the sources: re-split if the label was inline
        bas = [ln.strip() for ln in lignes if ln.strip()]
        autonome = any(TITRE_AUTONOME in cle(ln) for ln in lignes)
        imprimee = int(bas[-1]) if bas and bas[-1].isdigit() else None
        out.append({"annee": annee, "page_pdf": i, "page_imprimee": imprimee, "rows": rows,
                    "autonome": autonome, "unite": info.get("unite", "JD"), "lignes": lignes})
    return out


def source(sec: dict, row: dict, col: int) -> str:
    vint, dec = COLONNES[col]
    quoi = {"loi": f"law {sec['annee']}", "reest": f"re-estimate {sec['annee'] - 1}",
            "reel": f"actual {sec['annee'] - 2}"}[vint]
    page = (f"p. {sec['page_imprimee']} (PDF p. {sec['page_pdf']})" if sec["page_imprimee"]
            else f"PDF p. {sec['page_pdf']} (no page number printed)")
    tab = ("stand-alone table « موازنة التمويل للسنوات »" if sec["autonome"]
           else "table 6 « خلاصة الموازنة العامة », section « موازنة التمويل »")
    s = (f"Budget law {sec['annee']}, {tab}, {page}, line « {row['label']} », "
         f"column “{quoi}” (position {col + 1} from the left)")
    if row["flags"]:
        s += "; " + "; ".join(sorted(set(row["flags"])))
    return s


def deficit_t6(loi: Loi) -> list[int] | None:
    """Deficit after grants of table 6, as a positive number (0 for a surplus), 6 columns."""
    for lib, signe in (("العجز بعد المنح", 1), ("العجز/الوفر بعد المنح", -1)):
        v = loi.ligne_t6_colonnes(lib)
        if v is not None:
            return [max(0, signe * x) for x in v]
    return None


def controles(annee: int, sec: dict, loi: Loi, diag: list[dict], erreurs: list[str]) -> None:
    rows, u = sec["rows"], sec["unite"]
    nom = f"loi {annee} {'autonome' if sec['autonome'] else 'tableau 6'} (PDF p. {sec['page_pdf']})"

    def enreg(controle: str, j: int, ecart: float, tol: float, expl: str = "") -> None:
        statut = "ok" if abs(ecart) <= tol else "ECHEC"
        diag.append({"loi": annee, "tableau": "autonome" if sec["autonome"] else "tableau 6",
                     "controle": controle, "colonne": j + 1, "ecart": ecart, "tolerance": tol,
                     "statut": statut})
        if statut == "ECHEC":
            erreurs.append(f"{nom} : {controle} (col. {j + 1}) écart {ecart}")

    for j in range(6):
        tot = {r["section"]: r["nums"][j] for r in rows if r.get("total")}
        for s_ in "SU":
            lignes = [r["nums"][j] for r in rows if r["section"] == s_ and not r.get("total")]
            enreg(f"total {s_} = somme des lignes", j, tot[s_] - sum(lignes), tolerance(u, len(lignes)))
        enreg("total sources = total emplois", j, tot["S"] - tot["U"], tolerance(u, 2))
    d = next((r for r in rows if r["section"] == "U" and
              LIBELLES.get((cle(r["label"]), "U")) == "deficit"), None)
    t6 = deficit_t6(loi)
    if d is None or t6 is None:
        erreurs.append(f"{nom} : ligne du déficit ou solde du tableau 6 introuvable")
        return
    for j in range(6):
        enreg("déficit (financement) = déficit après dons du tableau 6", j,
              d["nums"][j] - t6[j],      # same unit (checked in main)
              tolerance(u, 2))


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    p.add_argument("--diagnostics", type=Path, default=RACINE / "data" / "diagnostics")
    a = p.parse_args(argv)
    from socle import cache

    erreurs: list[str] = []
    infos: list[str] = []
    diag: list[dict] = []
    series: dict[str, list[dict]] = {}
    for annee in LOIS:
        pdf = pdf_tableaux(a.corpus, annee)
        loi = Loi(annee, pdf)
        secs = sections(annee, pdf)
        if len(secs) not in (1, 2) or sum(1 for s in secs if s["autonome"]) > 1:
            erreurs.append(f"loi {annee} : {len(secs)} sections trouvées")
            continue
        for sec in secs:
            if sec["unite"] != ("k JD" if loi.milliers else "JD") and not sec["autonome"]:
                erreurs.append(f"loi {annee} : unité {sec['unite']} différente du tableau 6")
            for r in sec["rows"]:
                if not r.get("total") and (cle(r["label"]), r["section"]) not in LIBELLES:
                    erreurs.append(f"loi {annee} : libellé non mappé « {r['label']} » ({r['section']})")
            controles(annee, sec, loi, diag, erreurs)
        if len(secs) == 2:                      # stand-alone table = table 6
            def par_cle(sc):
                return {(r["section"], "total" if r.get("total") else
                         LIBELLES.get((cle(r["label"]), r["section"]), r["label"])): r["nums"]
                        for r in sc["rows"]}
            d6, da = par_cle(next(s for s in secs if not s["autonome"])), \
                par_cle(next(s for s in secs if s["autonome"]))
            if d6.keys() != da.keys():
                erreurs.append(f"loi {annee} : lignes différentes, table 6 / table autonome")
            for k_ in d6.keys() & da.keys():
                if d6[k_] != da[k_]:
                    erreurs.append(f"loi {annee} : table 6 ≠ table autonome, {k_}")
        sec = next(s for s in secs if not s["autonome"])
        div = 1_000 if sec["unite"] == "k JD" else 1_000_000
        for r in sec["rows"]:
            key = "total-" + ("sources" if r["section"] == "S" else "emplois") if r.get("total") \
                else LIBELLES.get((cle(r["label"]), r["section"]))
            if key is None:
                continue
            key = ("src-" if r["section"] == "S" else "emp-") + key if not r.get("total") else key
            for col, (vint, dec) in COLONNES.items():
                series.setdefault(f"jo-budget-fin-{key}-{vint}", []).append(
                    {"periode": annee + dec, "valeur": round(r["nums"][col] / div, 6),
                     "base": "", "source": source(sec, r, col)})
    a.diagnostics.mkdir(parents=True, exist_ok=True)
    with (a.diagnostics / "budget-financement-controles.csv").open("w", newline="",
                                                                    encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["loi", "tableau", "controle", "colonne", "ecart",
                                          "tolerance", "statut"])
        w.writeheader()
        w.writerows(diag)
    if erreurs:
        print("[series_budget_financement] ÉCHEC des contrôles :")
        for e in erreurs[:40]:
            print(f"  - {e}")
        print(f"  ({len(erreurs)} échecs)")
        return 1
    for sid, lignes in series.items():
        # one value per period: the law N-1 re-estimate and the law N value are different periods
        vus = {}
        for l in lignes:
            vus.setdefault(l["periode"], l)
        cache.ecrire(sid, sorted(vus.values(), key=lambda r: r["periode"]), a.sortie)
    print(f"[series_budget_financement] {len(series)} séries écrites dans {a.sortie}, "
          f"{len(diag)} contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
