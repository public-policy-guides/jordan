"""Budget series of the guide, fourth script: public expenditure by function (COFOG), actual.

Imports the readers of ``series_budget.py`` and writes ``data/seriescache/<id>.csv`` (columns
periode, valeur, base, source), in millions of JD. Values are read, never computed (unit
conversion apart: thousands of JD in the laws 2017-2019, JD from the law 2020, as printed in the
table header).

- ``jo-budget-fonction-<nn>``: the 10 first-level functions (sections) of the table « خلاصة
  التصنيف الوظيفي للنفقات العامة (المقدرة) حسب الأقسام (والمجموعات) الوظيفية للسنوات » (found by
  its title, never by its page; the PDF text renders خلاصة as « خالصة » in some laws: ``cle``),
  total of the section (current + capital), column « فعلي » (actual, year N-2) = 2015-2024.
  Laws 2017-2020: summary by section (one page, 6 year columns, each = capital, current, total
  on two printed lines: read by word position, ``pdftotext -bbox``, because the text layout
  breaks the rows). Laws 2021-2026: detailed table (sub-functions), 6 columns, several pages:
  line « مجموع المجموعة الوظيفية » of each section.
  The laws up to 2016 print the estimate of the year only (no actual): not read.

  =====  ======================  ==========================================
  id     COFOG 1999 code, label  printed label (Arabic)
  =====  ======================  ==========================================
  01     701 General public      الخدمات العمومية العامة
         services
  02     702 Defence             الدفاع
  03     703 Public order and    النظام العام وشؤون السلامة العامة
         safety
  04     704 Economic affairs    الشؤون الاقتصادية
  05     705 Environmental       حماية البيئة
         protection
  06     706 Housing and         الاسكان ومرافق المجتمع
         community amenities
  07     707 Health              الصحة
  08     708 Recreation,         الشؤون الدينية والثقافية
         culture and religion
  09     709 Education           التعليم
  10     710 Social protection   الحماية الاجتماعية
  =====  ======================  ==========================================

A function whose printed label changes from one law to the next is never linked: the series is
cut (id suffix ``-<first law>``), see the ``ℹ`` lines of the output. No label changes over the
ten laws. All ten series are nevertheless cut between the actual 2018 (law 2020) and the actual
2019 (law 2021): ``jo-budget-fonction-<nn>`` = 2015-2018, ``jo-budget-fonction-<nn>-2021`` =
2019-2024, because the actual 2018 excludes the 29 public units moved into the general budget in
2019 (``RUPTURE``). The jumps at the cut (e.g. 706: 246.8 then 157.9 M JD) are in the printed
figures.

Controls (all six columns of each law; tolerance = rounding of the publication, one unit per
term): section total = current + capital; sum of the sections = grand total (total, current and
capital); laws 2021-2026 also: section = sum of its sub-functions (current, capital and total);
grand total, current and capital = lines « النفقات العامة », « النفقات الجارية » and
« النفقات الرأسمالية » of table 6 of the same law (``jo-budget-depenses-publiques``,
``-courantes``, ``-capital``). A failed control exits 1.

Usage: ``uv run python scripts/series_budget_fonction.py [--corpus ...] [--sortie ...]``
"""
from __future__ import annotations

import argparse
from ppg_core.pages import pages_citees
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import series_budget as sb
from series_budget import (CORPUS, SORTIE, Loi, cle, controle, nombres, pages, pdf_tableaux)

TITRE = cle("خلاصة التصنيف الوظيفي")
K_GRP, K_KLI, K_GEN = cle("مجموع المجموعة الوظيفية"), cle("المجموع الكلي"), cle("مجموع النفقات العامة")
K_COUR, K_CAP, K_SOM = cle("النفقات الجارية"), cle("النفقات الرأسمالية"), cle("المجموع")
K_MCOUR, K_MCAP = cle("مجموع النفقات الجارية"), cle("مجموع النفقات الرأسمالية")
# First law whose actual (2019) is after the entry of 29 public units into the general budget:
# the actual 2018 (law 2020) excludes them (note of the law 2020, see series_budget.py): the
# series are cut there, whatever the printed labels.
RUPTURE = 2021
SECTIONS = [f"70{i}" for i in range(1, 10)] + ["710"]
ID = {c: f"{int(c) - 700:02d}" for c in SECTIONS}
# Printed labels (read on the page images). The PDF text layer of the laws 2021-2026 renders the
# lam-alef ligature « لا » as « ال » (« السالمة », « االقتصادية »): the label written in the
# source column is this canonical one, and a printed label is compared on its skeleton without
# alef and lam (``squelette``), so that the text-layer defect never cuts a series.
LIBELLES = {"701": "الخدمات العمومية العامة", "702": "الدفاع",
            "703": "النظام العام وشؤون السلامة العامة", "704": "الشؤون الاقتصادية",
            "705": "حماية البيئة", "706": "الاسكان ومرافق المجتمع", "707": "الصحة",
            "708": "الشؤون الدينية والثقافية", "709": "التعليم", "710": "الحماية الاجتماعية"}


def squelette(lib: str) -> str:
    return re.sub("[اأإآل]", "", cle(lib))
_ARAB = re.compile(r"[\u0600-\u06FF]")
_ENTETE = re.compile(r"\s*(70[1-9]|710)(?!\d)\s*([\u0600-\u06FF][^\d]*)$")


def titre(lignes: list[str]) -> str:
    return cle(" ".join(lignes[:8]))


def annee_colonnes(ns: list[int]) -> bool:
    return all(2000 <= x <= 2040 for x in ns)


class TableauFonction:
    """The functional-classification summary of one law (3 estimates, re-estimate, budget, actual)."""

    def __init__(self, annee: int, pdf: Path):
        self.annee = annee
        toutes = pages(pdf)
        trouvees = [i for i, p in enumerate(toutes) if TITRE in titre(p)
                    and cle("للسنوات") in titre(p) and cle("للنفقات العامة") in titre(p)]
        if not trouvees:
            raise ValueError(f"loi {annee} : tableau fonctionnel introuvable")
        self.pages_pdf = [i + 1 for i in trouvees]
        entete = " ".join(toutes[trouvees[0]][:8])
        self.detail = cle("والمجموعات") in cle(entete)
        if not self.detail and len(trouvees) != 1:
            raise ValueError(f"loi {annee} : tableau fonctionnel, pages {self.pages_pdf}")
        suite = [trouvees[0]]
        for i in trouvees[1:]:
            if i != suite[-1] + 1:
                break
            suite.append(i)
        self.autres_pages = [i + 1 for i in trouvees if i not in suite]
        trouvees = suite
        self.pages_pdf = [i + 1 for i in trouvees]
        self.milliers = bool(sb._MILLIERS.search(entete))
        m = re.search(r"جدول رقم\D*(\d+)", entete)
        self.tableau = m.group(1) if m else "?"
        self.libelles: dict[str, str] = {}
        self.total: dict[str, list[int]] = {}        # section -> 6 totals
        self.courant: dict[str, list[int]] = {}
        self.capital: dict[str, list[int]] = {}
        self.sous: dict[str, list[dict]] = {}         # section -> sub-functions (detail laws)
        self.grand = {"total": None, "courant": None, "capital": None}
        self.lignes_vues = 0
        self.corrigees = 0
        self.position: dict[str, str] = {}
        if self.detail:
            self._detail([toutes[i] for i in trouvees])
        else:
            self._resume(pdf, trouvees[0] + 1)

    # -- laws 2021-2026: detailed table, text layer ---------------------------------------
    def _detail(self, pgs: list[list[str]]) -> None:
        s = None
        sf = None
        for ln in (x for p in pgs for x in p):
            m = _ENTETE.match(ln)
            if m and not re.search(r"\d", m.group(2)):
                s = m.group(1)
                self.libelles[s] = " ".join(m.group(2).split())
                self.sous[s] = []
                continue
            ns = nombres(ln)
            if len(ns) != 6 or annee_colonnes(ns):
                continue
            self.lignes_vues += 1
            queue = re.sub(r"[\d,.\-()/]+", " ", ln)
            k = cle(queue)
            if s is None:
                raise ValueError(f"loi {self.annee} : ligne de chiffres avant toute section")
            if K_GRP in k:
                self.total[s] = ns
            elif K_KLI in k or K_GEN in k:
                if K_COUR in k:
                    self.grand["courant"] = ns
                elif K_CAP in k:
                    self.grand["capital"] = ns
                else:
                    self.grand["total"] = ns
            elif k.startswith(K_MCOUR):
                self.courant[s] = ns
            elif k.startswith(K_MCAP):
                self.capital[s] = ns
            elif k == K_SOM:
                self.sous[s][-1]["total"] = ns
            elif K_COUR in k:
                sf = {"courant": ns, "capital": None, "total": None}
                self.sous[s].append(sf)
            elif K_CAP in k:
                self.sous[s][-1]["capital"] = ns
            elif self.sous[s] and self.sous[s][-1]["capital"] is None:
                # wrapped label: the line carries a label fragment, « النفقات الرأسمالية » is
                # printed alone on the next line (law 2021, sub-function 7011)
                self.sous[s][-1]["capital"] = ns
                self.corrigees += 1
            else:
                raise ValueError(f"loi {self.annee} : ligne non reconnue « {k} » {ns[-1]}")
        # the grand total line is printed without section header after the last section
        # (text « المجمـــوع الكلي ... » / « مجمـــوع النفقات العامة »): found above.

    # -- laws 2017-2020: summary by section, words positions -----------------------------
    def _resume(self, pdf: Path, page: int) -> None:
        t = subprocess.run(["pdftotext", "-bbox", "-f", str(page), "-l", str(page), str(pdf), "-"],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, check=True).stdout
        mots = [(float(a), float(b), float(c), unicodedata.normalize("NFKC", w[::-1]))
                for a, b, c, w in re.findall(
                    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="[\d.]+">(.*?)</word>', t)]
        nombre = re.compile(r"^(\d{1,3}(,\d{3})+|\d+)$")
        # numbers are not reversed by the bbox output: read them from the raw text
        mots_n = [(float(a), float(b), float(c), w)
                  for a, b, c, w in re.findall(
                      r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="[\d.]+">(.*?)</word>', t)
                  if nombre.match(w)]
        y0 = min(m[1] for m in mots_n if re.fullmatch(r"20[0-4]\d", m[3]))
        mots_n = [m for m in mots_n if m[1] >= y0]      # page number in the margin
        mots = [m for m in mots if not nombre.match(m[3][::-1]) and not nombre.match(m[3])]
        # year header: 6 words 20xx on the same line
        annees = sorted([m for m in mots_n if re.fullmatch(r"20[0-4]\d", m[3])], key=lambda m: m[0])
        annees = [m for m in annees if abs(m[1] - annees[0][1]) < 3]
        if len(annees) != 6:
            raise ValueError(f"loi {self.annee} : {len(annees)} en-têtes d'année (6 attendus)")
        centres = [(a[0] + a[2]) / 2 for a in annees]
        bornes = [(centres[i] + centres[i + 1]) / 2 for i in range(5)]

        def colonne(x: float) -> int:
            return sum(x > b for b in bornes)

        y_ent = annees[0][1]
        codes = sorted([m for m in mots_n if re.fullmatch(r"70[1-9]|710", m[3]) and m[1] > y_ent],
                       key=lambda m: m[1])
        if [c[3] for c in codes] != SECTIONS:
            raise ValueError(f"loi {self.annee} : sections lues {[c[3] for c in codes]}")
        hauts = [c[1] - 6 for c in codes]
        for i, c in enumerate(codes):
            haut, bas = hauts[i], (hauts[i + 1] if i + 1 < len(codes) else c[1] + 30)
            bande = [m for m in mots_n if haut <= m[1] < bas and m[2] < centres[5] + 60]
            lib = sorted([m for m in mots if haut <= m[1] < bas and m[0] > bornes[4] + 60],
                         key=lambda m: -m[0])
            self.libelles[c[3]] = " ".join(m[3] for m in lib if m[0] < c[0])
            self._bande(c[3], bande, colonne)
        # grand total: band after the last section (no code): numbers below the last section
        dernier = codes[-1][1]
        total_y = [m for m in mots_n if dernier + 30 <= m[1] < dernier + 75 and m[2] < centres[5] + 60]
        if total_y:
            self._bande("total", total_y, colonne)

    def _bande(self, section: str, mots: list[tuple], colonne) -> None:
        par_col: dict[int, list[tuple]] = {}
        for m in mots:
            par_col.setdefault(colonne((m[0] + m[2]) / 2), []).append(m)
        tot, cur, cap = [], [], []
        for j in range(6):
            ms = par_col.get(j, [])
            if len(ms) != 3:
                raise ValueError(f"loi {self.annee} : section {section}, colonne {j}, {len(ms)} nombres")
            self.lignes_vues += 1
            bas = max(ms, key=lambda m: m[1])
            deux = sorted([m for m in ms if m is not bas], key=lambda m: m[0])
            val = lambda m: int(m[3].replace(",", ""))
            tot.append(val(bas))
            cap.append(val(deux[0]))        # printed first (left): capital
            cur.append(val(deux[1]))
        if section == "total":
            self.grand = {"total": tot, "courant": cur, "capital": cap}
        else:
            self.total[section], self.courant[section], self.capital[section] = tot, cur, cap
            self.position[section] = "mots, colonne de droite : capital gauche, courant droite, total dessous"

    def en_millions(self, v: int) -> float:
        return v / 1_000 if self.milliers else v / 1_000_000

    def controles(self, erreurs: list[str]) -> None:
        n = f"loi {self.annee}, tableau {self.tableau} (PDF p. {self.pages_pdf[0]})"
        if sorted(self.total) != sorted(SECTIONS):
            erreurs.append(f"{n} : sections lues {sorted(self.total)}")
            return
        for s in SECTIONS:
            for j in range(6):
                controle(f"{n} : section {s} = courant + capital (col. {j + 1})", self.total[s][j],
                         [self.courant[s][j], self.capital[s][j]], erreurs)
            if self.detail:
                if not self.sous[s]:
                    erreurs.append(f"{n} : section {s} sans sous-fonction")
                for nom, tab in (("total", self.total), ("courant", self.courant),
                                 ("capital", self.capital)):
                    for j in range(6):
                        termes = []
                        for sf in self.sous[s]:
                            if sf[nom] is None:
                                erreurs.append(f"{n} : sous-fonction de {s} sans ligne {nom}")
                                break
                            termes.append(sf[nom][j])
                        else:
                            controle(f"{n} : section {s} {nom} = sous-fonctions (col. {j + 1})",
                                     tab[s][j], termes, erreurs)
        for nom, tab in (("total", self.total), ("courant", self.courant), ("capital", self.capital)):
            g = self.grand[nom]
            if g is None:
                erreurs.append(f"{n} : {nom} général introuvable")
                continue
            for j in range(6):
                controle(f"{n} : {nom} général = sections (col. {j + 1})", g[j],
                         [tab[s][j] for s in SECTIONS], erreurs)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from ppg_core import cache

    erreurs: list[str] = []
    infos: list[str] = []
    lignes: dict[str, list[tuple]] = {}      # id -> [(law, label, value, source)]
    for annee in sorted(range(2017, 2027)):
        pdf = pdf_tableaux(a.corpus, annee)
        try:
            loi = Loi(annee, pdf)
            t = TableauFonction(annee, pdf)
        except ValueError as e:
            erreurs.append(str(e))
            continue
        n = f"loi {annee}, tableau {t.tableau} (PDF p. {t.pages_pdf[0]}-{t.pages_pdf[-1]})"
        infos.append(f"loi {annee} : pages {t.pages_pdf}, {'détail' if t.detail else 'résumé'}, "
                     f"{t.lignes_vues} lignes, {t.corrigees} corrigée(s), unité {'milliers' if t.milliers else 'JD'}")
        if t.milliers != loi.milliers:
            infos.append(f"loi {annee} : unité du tableau fonctionnel différente du tableau 6")
        t.controles(erreurs)
        ft, f6 = (1000 if t.milliers else 1), (1000 if loi.milliers else 1)
        for nom, lib6 in (("total", "النفقات العامة"), ("courant", "النفقات الجارية"),
                          ("capital", "النفقات الرأسمالية")):
            t6 = loi.ligne_t6_colonnes(lib6)
            g = t.grand.get(nom)
            if t6 is None or g is None:
                erreurs.append(f"{n} : tableau 6 « {lib6} » ou général introuvable")
                continue
            for j in range(6):
                ecart = g[j] * ft - t6[j] * f6
                if abs(ecart) > max(ft, f6):
                    erreurs.append(f"{n} : {nom} général = tableau 6 « {lib6} » (col. {j + 1}) : "
                                   f"écart {ecart} JD")
        pg = pages_citees((None, t.pages_pdf[0]), (None, t.pages_pdf[-1]))
        src = f"Budget law {annee}, table {t.tableau} « خلاصة التصنيف الوظيفي للنفقات العامة », {pg}"
        for s in SECTIONS:
            if s not in t.total:
                continue
            lib = t.libelles.get(s, "?").translate(str.maketrans("یکھ", "يكه"))
            if squelette(lib) != squelette(LIBELLES[s]):
                erreurs.append(f"{n} : libellé de {s} « {lib} » ≠ « {LIBELLES[s]} »")
            lib = LIBELLES[s]
            how = ("line « مجموع المجموعة الوظيفية »" if t.detail
                   else "section total (line below the capital and current figures), by word position")
            lignes.setdefault(ID[s], []).append(
                (annee, lib, t.en_millions(t.total[s][-1]),
                 f"{src}, function {s} « {lib} », {how}, column “actual” ({annee - 2})"))
            # GUI-46 : parts courante et en capital de la section (lues, contrôlées : total = courant + capital)
            for nom, d in (("courantes", t.courant), ("capital", t.capital)):
                if s in d:
                    lignes.setdefault(f"{ID[s]}-{nom}", []).append(
                        (annee, lib, t.en_millions(d[s][-1]),
                         f"{src}, function {s} « {lib} », {'current' if nom == 'courantes' else 'capital'} "
                         f"expenditure, column “actual” ({annee - 2})"))
    series: dict[str, list[dict]] = {}
    for k, ls in lignes.items():
        runs: list[list[tuple]] = []
        for l in sorted(ls):
            if runs and cle(runs[-1][-1][1]) == cle(l[1]) and runs[-1][-1][0] == l[0] - 1 \
                    and l[0] != RUPTURE:
                runs[-1].append(l)
            else:
                runs.append([l])
        if len(runs) > 1:
            infos.append(f"{k} : coupures {[(r[0][0], r[-1][0], r[0][1]) for r in runs]}")
        for i, r in enumerate(runs):
            sid = f"jo-budget-fonction-{k}" + ("" if i == 0 else f"-{r[0][0]}")
            series[sid] = [{"periode": l[0] - 2, "valeur": round(l[2], 6), "source": l[3]}
                           for l in r]
    if erreurs:
        print("[series_budget_fonction] ÉCHEC des contrôles :")
        for e in erreurs[:40]:
            print(f"  - {e}")
        print(f"  ({len(erreurs)} échecs)")
        for i in infos:
            print(f"  ℹ {i}")
        return 1
    for i in infos:
        print(f"  ℹ {i}")
    for sid, ls in series.items():
        cache.ecrire(sid, sorted(ls, key=lambda r: r["periode"]), a.sortie)
    print(f"[series_budget_fonction] {len(series)} séries écrites dans {a.sortie}, contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
