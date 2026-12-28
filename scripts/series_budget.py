"""Budget and national-account series of the guide, read from the PDFs of the corpus.

Writes the snapshots ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source) that
the volumes read through ``socle.plan`` (yield of a scheme). Values are read, never computed,
except: the unit (thousands of JD, then JD, are written in millions of JD; see catalog.yml),
the GDP deflator of 2025 (current over constant GDP) and articles 1111, 1112, 1113 and 1141 (sums of their sub-lines),
stated in the source column. 2024 and 2025 GDP are provisional (catalog.yml).

Sources (corpus of the Jordan sources repository, ``corpus/national-sources``, not versioned):

- budget laws, table 6 « خلاصة الموازنة العامة » (summary of the general budget) and table 7
  « الإيرادات العامة » (revenue by chapter): the column « فعلي » (actual) of the law of year N
  is the outturn of year N-2. Only actual figures are kept (no estimate, no projection).
  Thousands of JD up to the law of 2019, JD from the law of 2020. For the laws 2010-2013 and 2015
  the tables are the separate file « tableaux-principaux » (TABLEAUX_3), with a text layer: the
  series run 2007-2024. Table 6 also gives the interest on the public debt (« فوائد الدين العام »,
  ``jo-budget-interets``), equal to economic group 24 over 2015-2024 (control in
  series_budget_finances.py).
- DoS national accounts databank (PX-Web, base 2023, ISIC 4), annual tables 1 (GDP and net taxes
  on products at current prices), 6 (GDP at constant 2023 prices) and 13 (implicit GDP deflator, 2023 = 100), 2008-2024 (2024
  provisional): CSV captured in the Jordan sources repository (``dos-pxweb-cn-tableau-<n>-en.csv``).
- Statistical Yearbook of Jordan 2025, table 23.1 (GDP at current prices, p. 284 of the PDF)
  and table 23.4 (constant prices, 2023 = 100, p. 287): GDP and net taxes on products, 2017-2025.
  One source per year: the databank for 2008-2024, the Yearbook for 2025 only (the deflator of
  2025 is computed: current over constant GDP). Over 2017-2024 both sources must agree to the
  rounding of the Yearbook (control).
- Former DoS series, base 1994 (ISIC 3), 1976-2009: table 1 « Gross Domestic Product and
  Expenditures at Current Market Prices » (``dos-cn-s1-curr-1-en.xlsx``, sheet English), line
  « Gross Domestic Product at Market Prices ». Written as a separate series
  (``jo-pib-courant-base1994``, base 1994), never linked to base 2023 (overlap 2008-2009, not
  used to link). Controls: income side (compensation + operating surplus + consumption of fixed
  capital + taxes on production and imports - subsidies) and expenditure side (consumption +
  stocks + GFCF + exports - imports) equal GDP; GDP agrees, to one decimal, with the base 1994
  block of table 35 of the CBJ annual statistical bulletin (source DoS).
- Consumer price index, all items, 2018 = 100: Central Bank of Jordan, annual statistical bulletin,
  table 45 (last block, 2006-2020, source DoS; years before 2018 rebased by the bulletin) and
  Statistical Yearbook of Jordan 2025, table 22.1.4 (p. 267), 2021-2025. Control: the yearly
  inflation rates of table 22.1.5 (p. 268) for 2019-2021 agree with both (one decimal).

Controls (tolerance: the rounding of the publication, one unit per term): domestic revenue =
tax + non-tax; general revenue = domestic + grants; expenditure = current + capital; sum of the
tax chapters (table 7) = tax revenue (table 6); sub-lines 001-004 of article 1141 (table 8) =
chapter 114. A failed control is printed and the script exits with code 1.

Subsidy and transfer lines of table 6 (SUBVENTIONS): one series per printed label, non-zero
actuals only, never linked across a change of label (breaks in catalog.yml).

Article 253 « إعانات لدعم السلع » (subsidies in support of goods, group 25 « الإعانات »): read in the
table « خلاصة التصنيف الاقتصادي للنفقات الجارية » (summary of the economic classification of current
expenditure, table 15 or so; found by its title, never by its number or page) of the laws 2017-2026,
column « فعلي » (actual, year N-2), printed zeros kept (2019-2020: the support was paid under
article 256). Controls, all six columns: each group total « المجموع » = sum of its articles; grand
total = sum of the group totals; actual of article 253 = the table-6 line of the same law that
carries it (``CONTROLE_253``). The law of 2019 does not print the line 253 (nor 255) although its
group-25 total includes them: no value for 2017; the residual is checked, column by column,
against the table-6 lines listed in ``EXCEPTION_GROUPE_25``.
Before the law of 2017 the table « ... للنفقات العامة المقدرة » prints the estimate of the year only
(current, capital, total), no actual: the series starts in 2015.

Break: the actual of 2018 (law of 2020) excludes the 29 public units moved into the general
budget in 2019 (note of the law of 2020): the series are not linked across 2018-2019.

Usage: ``uv run python scripts/series_budget.py [--corpus ${POLICY_GUIDES_SOURCES}/jordan/corpus/national-sources]``
"""
from __future__ import annotations

import argparse
from ppg_core.pages import page_citee
import csv
import re
import subprocess
import sys
import unicodedata
import os
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()  # racine commune des sources
CORPUS = SOURCES / "jordan" / "corpus" / "national-sources"
SORTIE = RACINE / "data" / "seriescache"
LOIS = set(range(2009, 2027))
# Main tables of the law: 2.pdf on the GBD site, except 2010-2013 and 2015 where 2.pdf holds the
# budget assumptions and the tables are 3.pdf (captured as « tableaux-principaux »).
TABLEAUX_3 = {2010, 2011, 2012, 2013, 2015}


def pdf_tableaux(corpus: Path, annee: int) -> Path:
    suffixe = "tableaux-principaux" if annee in TABLEAUX_3 else "tableaux"
    return corpus / f"gbd-loi-budget-{annee}-{suffixe}-ar.pdf"

# Lines of table 6, by their label (compared after `cle`); series id.
TABLEAU_6 = {
    "jo-budget-recettes-interieures": "الإيرادات المحلية",
    "jo-budget-recettes-fiscales": "الإيرادات الضريبية",
    "jo-budget-recettes-non-fiscales": "الإيرادات غير الضريبية",
    "jo-budget-dons": "المنح الخارجية",
    "jo-budget-recettes-publiques": "الإيرادات العامة",
    "jo-budget-depenses-courantes": "النفقات الجارية",
    "jo-budget-depenses-capital": "النفقات الرأسمالية",
    "jo-budget-depenses-publiques": "النفقات العامة",
    # Interest on the public debt; equals the total of economic group 24 « الفوائد » of the same
    # law for 2015-2024 (control in series_budget_finances.py).
    "jo-budget-interets": "فوائد الدين العام",
}
# Subsidy and transfer lines of table 6: one series per printed label (a change of label is a
# break of scope, never linked). Only non-zero actuals are kept: a printed 0 is the sign of a
# line that did not exist, or was reclassified, in that year (see catalog.yml for the breaks).
SUBVENTIONS = {
    "jo-budget-subv-denrees": "دعم المواد التموينية",
    "jo-budget-subv-denrees-carburants": "دعم المواد التموينية والمحروقات",
    "jo-budget-compensation-carburants": "تعويض دعم المحروقات",
    "jo-budget-filet-social": "شبكة الأمان الاجتماعي",
    "jo-budget-filet-social-nominatif": "شبكة الأمان الاجتماعي/الدعم النقدي لمستحقيه",
    "jo-budget-filet-social-global": "الدعم بما فيه الدعم النقدي ودعم الاعلاف",
    "jo-budget-subv-fourrage": "دعم الأعلاف",
    "jo-budget-subv-ble-fourrage": "دعم القمح والأعلاف",
    "jo-budget-subv-produits": "دعم السلع",
    "jo-budget-soutien-institutions": "دعم المؤسسات الحكومية",
    "jo-budget-soutien-unites": "دعم الوحدات الحكومية",
    "jo-budget-naf-aide-recurrente": "المعونة النقدية المتكررة",
    "jo-budget-retraites": "التقاعد والتعويضات",
}
# Article 253 of the economic classification of current expenditure (laws 2017-2026).
ARTICLE_253 = "إعانات لدعم السلع"
LOIS_253 = range(2017, 2027)
# Cross-control: actual of article 253 (year) = this table-6 line of the same law.
CONTROLE_253 = {2015: "دعم المواد التموينية", 2016: "دعم المواد التموينية", 2018: "دعم الأعلاف",
                2021: "دعم القمح والأعلاف", 2022: "دعم القمح والأعلاف",
                2023: "دعم السلع", 2024: "دعم السلع"}
# Laws whose economic classification omits articles of group 25 while the group total includes
# them: the residual (total - printed articles) must equal, in each column, the sum of these
# table-6 lines (law 2019: articles 253 and 255 not printed; page checked on the image).
EXCEPTION_GROUPE_25 = {2019: ("دعم المواد التموينية", "شبكة الامان الاجتماعي/الدعم النقدي لمستحقيه",
                              "دعم الأعلاف")}
# Chapters of table 7 kept as series (the others enter the control of the total only).
CHAPITRES = {"111": "jo-budget-impots-revenu", "114": "jo-budget-impots-biens-services"}

_NOMBRE = re.compile(r"(?<![\d,.])(\d{1,3}(?:,\d{3})+|\d+)(-?)(?![\d,]|[\u0600-\u06FF])")
_CHAPITRE = re.compile(r"(?<!\d)(11\d)(?=\s*[\u0600-\u06FF])")
_SOUS_LIGNE_1141 = re.compile(r"(?<!\d)00([1-4])\s*ضريبة المبيعات")
_ARTICLE = re.compile(r"(?<![\d,])([23]\d\d)(?=\s*[\u0600-\u06FF])")
_MILLIERS = re.compile(r"ا?ل?[اأ]?ل?ف\s*دينار|بالالف|بااللف|بالألف")


def cle(s: str) -> str:
    """Label key robust to the faults of the text layers (lam-alef swapped, Persian yeh, heh)."""
    s = s.translate(str.maketrans("یکھىة", "يكهيه"))
    return re.sub(r"[اأإآلـ\s*]", "", s)


def texte(pdf: Path, premiere: int | None = None, derniere: int | None = None) -> list[str]:
    cmd = ["pdftotext", "-layout"]
    if premiere:
        cmd += ["-f", str(premiere), "-l", str(derniere or premiere)]
    t = subprocess.run([*cmd, str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    t = unicodedata.normalize("NFKC", t)
    t = re.sub("[\u200e\u200f\u202a-\u202e]", "", t)
    return t.translate(str.maketrans("یکھ", "يكه")).splitlines()


def nombres(ligne: str) -> list[int]:
    return [(-1 if m.group(2) else 1) * int(m.group(1).replace(",", ""))
            for m in _NOMBRE.finditer(ligne)]


def etiquette(ligne: str) -> str:
    """The Arabic label of a line (numbers, codes and punctuation removed)."""
    return re.sub(r"[\d,.%\-()]+", " ", ligne).strip()


class Loi:
    """Tables 6 and 7 of one budget law (actual column only)."""

    def __init__(self, annee: int, pdf: Path):
        self.annee, self.pdf = annee, pdf
        self.lignes = texte(pdf)
        k6 = cle("خلاصة الموازنة العامة للسنوات")
        debut = next((i for i, ln in enumerate(self.lignes) if k6 in cle(ln)), None)
        if debut is None:
            raise ValueError(f"loi {annee} : tableau 6 introuvable")
        self.debut6 = debut
        fin = next((i for i in range(debut + 1, len(self.lignes))
                    if cle("جدول رقم") in cle(self.lignes[i])), len(self.lignes))
        self.t6 = self.lignes[debut:fin]
        self.fin6 = fin
        entete = " ".join(self.t6[:8])
        self.milliers = bool(re.search(r"ا?ل?[اأ]?ل?ف\s*دينار|بالالف|بااللف|بالألف", entete))
        self.page6 = sum(ln.count("\f") for ln in self.lignes[:debut]) + 1

    @property
    def unite(self) -> str:
        return "thousands of JD" if self.milliers else "JD"

    def en_millions(self, v: int) -> float:
        return v / 1_000 if self.milliers else v / 1_000_000

    def ligne_t6(self, libelle: str) -> int | None:
        """Actual value (last number, 6 numbers required) of the table-6 line with that label."""
        ns = self.ligne_t6_colonnes(libelle)
        return None if ns is None else ns[-1]

    def ligne_t6_colonnes(self, libelle: str) -> list[int] | None:
        """The 6 numbers (estimates ... actual) of the table-6 line with that label."""
        k = cle(libelle)
        for ln in self.t6:
            if cle(etiquette(ln)) == k:
                ns = nombres(ln)
                if len(ns) == 6:
                    return ns
                raise ValueError(f"loi {self.annee}, tableau 6, « {libelle} » : "
                                 f"{len(ns)} nombres au lieu de 6")
        return None

    def chapitres(self) -> dict[str, int]:
        """{code: actual} of the tax chapters 11x of table 7 (first line with 6 numbers)."""
        out: dict[str, int] = {}
        for ln in self.lignes[self.fin6:]:
            if cle("تفاصيل") in cle(ln):      # table 8 reached
                break
            m = _CHAPITRE.search(ln)
            if m and m.group(1) not in out and len(ns := nombres(ln)) == 6:
                out[m.group(1)] = ns[-1]
        return out

    def article_1111(self) -> dict[str, int]:
        """{sub-line: actual} of article 1111 (income taxes of individuals), table 8: the lines
        with 6 numbers between the heading 1111 and the heading 1112."""
        out: dict[str, int] = {}
        dedans = False
        for ln in self.lignes[self.fin6:]:
            if re.search(r"(?<!\d)1112(?!\d)", ln):
                if dedans:
                    break
            elif re.search(r"(?<!\d)1111(?!\d)", ln) and cle("الدخل من الافراد") in cle(ln):
                dedans = True
            elif dedans and len(ns := nombres(ln)) == 6:
                m = re.search(r"(?<!\d)(00\d)(?=\s*[\u0600-\u06FF])", ln)
                if m:
                    out[m.group(1)] = ns[-1]
        return out

    def article_suivant(self, code: str) -> dict[str, int]:
        """{sub-line: actual} of article ``code`` (1112 companies, 1113 national contribution
        account), table 8: the lines with 6 numbers between its heading and the next heading
        (another article 11xx, a chapter 11x) or the line « المجموع » of chapter 111. The heading
        is searched after article 1111 only (the code alone, the label being garbled in 2009)."""
        out: dict[str, int] = {}
        apres_1111 = dedans = False
        for ln in self.lignes[self.fin6:]:
            ns = nombres(ln)
            entete = len(ns) < 6
            if not apres_1111:
                apres_1111 = bool(re.search(r"(?<!\d)1111(?!\d)", ln)
                                  and cle("الدخل من الافراد") in cle(ln))
            elif not dedans:
                if entete and re.search(rf"(?<!\d){code}(?!\d)", ln):
                    dedans = True
                elif entete and re.search(r"(?<!\d)11[2-9]\d?(?!\d)", ln):
                    break      # chapter 111 left: the article is absent from this law
            elif cle("المجموع") in cle(ln) or (entete and re.search(r"(?<!\d)11\d\d?(?!\d)", ln)):
                break
            elif not entete:
                m = re.search(r"(?<!\d)(00\d)(?=\s*[\u0600-\u06FF])", ln)
                if m:
                    out[m.group(1)] = ns[-1]
        return out

    def sous_lignes_1141(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for ln in self.lignes[self.debut6:]:
            m = _SOUS_LIGNE_1141.search(ln)
            if m and m.group(1) not in out:
                ns = nombres(ln)
                if len(ns) == 6:
                    out[m.group(1)] = ns[-1]
        return out


def pages(pdf: Path) -> list[list[str]]:
    """The lines of each page (pdftotext -layout, page breaks kept)."""
    t = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True,
                       check=True).stdout
    t = re.sub("[\u200e\u200f\u202a-\u202e]", "", unicodedata.normalize("NFKC", t))
    return [p.translate(str.maketrans("یکھ", "يكه")).splitlines() for p in t.split("\f")]


class ClassificationEconomique:
    """Table « خلاصة التصنيف الاقتصادي للنفقات الجارية » of one law: articles, group totals and
    grand total (6 columns each: 3 estimates, re-estimate N-1, budget N-1, actual N-2)."""

    TITRE = "خلاصة التصنيف الاقتصادي للنفقات الجارية"

    def __init__(self, annee: int, pdf: Path):
        self.annee = annee
        toutes = pages(pdf)
        k = cle(self.TITRE + " للسنوات")    # not « ... للوحدات الحكومية » (government units)
        trouvees = [i for i, p in enumerate(toutes) if k in cle(" ".join(p[:8]))]
        if len(trouvees) != 1:
            raise ValueError(f"loi {annee} : classification économique, pages {trouvees}")
        self.page_pdf = trouvees[0] + 1
        lignes = toutes[trouvees[0]]
        tete = " ".join(lignes[:8])
        self.milliers = bool(_MILLIERS.search(tete))
        m = re.search(r"جدول رقم\D*(\d+)", tete)
        self.tableau = m.group(1) if m else "?"
        bas = [ln.strip() for ln in lignes if ln.strip()]
        self.page_imprimee = int(bas[-1]) if bas and bas[-1].isdigit() else None
        self.articles: dict[str, list[int]] = {}
        self.groupes: dict[str, list[int]] = {}
        self.total: list[int] | None = None
        groupe = None
        for i, ln in enumerate(lignes):
            m = _ARTICLE.search(ln)    # codes (article, group) follow the numbers in the line
            ns = nombres(ln[:m.start()] if m else ln)
            if m and len(ns) != 6:    # a total line whose last amount (e.g. 292, law 2017) looks
                m, ns = None, nombres(ln)    # like an article code: read the whole line
            if len(ns) != 6:
                continue
            lib = cle(etiquette(ln))
            if m:
                self.articles[m.group(1)] = ns
                groupe = m.group(1)[:2]
            elif lib == cle("المجموع") and groupe:
                self.groupes[groupe] = ns
            else:
                suivante = next((cle(x) for x in lignes[i + 1:] if x.strip()), "")
                if cle("المجموع الكلي") in (lib or suivante):
                    self.total = ns

    def controles(self, erreurs: list[str], residus: dict[str, list[int]]) -> None:
        """Group totals and grand total, all columns; residuals of the groups kept in `residus`."""
        n = f"loi {self.annee}, classification économique"
        for g, tot in self.groupes.items():
            membres = [v for a, v in self.articles.items() if a[:2] == g]
            residus[g] = [t - sum(c) for t, c in zip(tot, zip(*membres))] + [len(membres) + 1]
        if self.total is None:
            erreurs.append(f"{n} : total général introuvable")
        else:
            for j, t in enumerate(self.total):
                controle(f"{n} : total général = groupes (colonne {j + 1})", t,
                         [v[j] for v in self.groupes.values()], erreurs)
        orphelins = {a[:2] for a in self.articles} - set(self.groupes)
        if orphelins:
            erreurs.append(f"{n} : groupes sans ligne « المجموع » : {sorted(orphelins)}")


def article_253(lois: dict[int, Loi], corpus: Path, erreurs: list[str],
                infos: list[str]) -> tuple[list[dict], list[dict]]:
    """Article 253 : réalisé (colonne N-2) et estimation de l'année de la loi (3e colonne).

    Colonnes du tableau 15 : indicatif N+2, indicatif N+1, estimation N, réestimé N-1,
    budget N-1, réalisé N-2.
    """
    lignes, estimes = [], []
    for annee in LOIS_253:
        loi = lois[annee]
        ce = ClassificationEconomique(annee, pdf_tableaux(corpus, annee))
        n = f"loi {annee}, classification économique (p. {ce.page_imprimee})"
        if ce.milliers != loi.milliers:
            erreurs.append(f"{n} : unité différente de celle du tableau 6")
        residus: dict[str, list[int]] = {}
        ce.controles(erreurs, residus)
        for g, r in residus.items():
            r, tol = r[:-1], r[-1]
            if g == "25" and annee in EXCEPTION_GROUPE_25:
                attendu = [sum(c) for c in zip(*(loi.ligne_t6_colonnes(lib) or [0] * 6
                                                for lib in EXCEPTION_GROUPE_25[annee]))]
                if any(abs(x - y) > tol + 3 for x, y in zip(r, attendu)):
                    erreurs.append(f"{n} : résidu du groupe 25 {r}, tableau 6 {attendu}")
                else:
                    infos.append(f"{n} : articles 253/255 non imprimés ; résidu du groupe 25 "
                                 f"{r} = tableau 6 (exception expliquée)")
            elif any(abs(x) > tol for x in r):
                erreurs.append(f"{n} : groupe {g}, total - articles = {r}")
        v = ce.articles.get("253")
        if v is None:
            if annee not in EXCEPTION_GROUPE_25:
                erreurs.append(f"{n} : article 253 introuvable")
            continue
        if len(v) != 6:
            erreurs.append(f"{n} : article 253 sur {len(v)} colonnes au lieu de 6")
            continue
        reel = v[-1]
        if annee - 2 in CONTROLE_253:
            lib = CONTROLE_253[annee - 2]
            t6 = loi.ligne_t6(lib)
            if t6 is None or abs(t6 - reel) > 1:
                erreurs.append(f"{n} : article 253 = {reel}, tableau 6 « {lib} » = {t6}")
        page = page_citee(ce.page_imprimee or None, ce.page_pdf)
        lignes.append({"periode": annee - 2, "valeur": round(loi.en_millions(reel), 6),
                       "source": (f"Budget law {annee}, table {ce.tableau} « {ce.TITRE} », "
                                  f"{page}, article 253 "
                                  f"« {ARTICLE_253} », column “actual” ({annee - 2})")})
        estimes.append({"periode": annee, "valeur": round(loi.en_millions(v[2]), 6),
                        "source": (f"Budget law {annee}, table {ce.tableau} « {ce.TITRE} », "
                                   f"{page}, article 253 "
                                   f"« {ARTICLE_253} », column “estimate” ({annee})")})
    return lignes, estimes


def source_loi(loi: Loi, tableau: str) -> str:
    return f"Budget law {loi.annee}, {tableau}, column “actual” ({loi.annee - 2})"


def controle(nom: str, gauche: int, termes: list[int], erreurs: list[str]) -> None:
    ecart = gauche - sum(termes)
    if abs(ecart) > len(termes):
        erreurs.append(f"{nom} : écart {ecart}")


def annuaire(corpus: Path) -> dict[str, dict[int, int]]:
    """GDP (current, constant 2023) and net taxes on products, Yearbook 2025 tables 23.1/23.4."""
    pdf = corpus / "dos-annuaire-statistique-2025-en.pdf"
    out: dict[str, dict[int, int]] = {}
    for page, cles in ((284, {"Gross Domestic Product": "courant",
                              "Net Taxes on Products": "impots_produits"}),
                       (287, {"Gross Domestic Product": "constant"})):
        lignes = texte(pdf, page)
        entete = next(ln for ln in lignes if "2017" in ln and "2025" in ln)
        annees = [int(a) for a in re.findall(r"20\d\d", entete)]
        for ln in lignes:
            for lib, nom in cles.items():
                if ln.strip().startswith(lib):
                    ns = [int(x) for x in re.findall(r"\b\d+\b", ln[len(lib) + ln.find(lib):])]
                    if len(ns) != len(annees):
                        raise ValueError(f"annuaire p. {page}, {lib} : {ns}")
                    out[nom] = dict(zip(annees, ns))
    return out


def pxweb(corpus: Path) -> dict[str, dict[int, float]]:
    """GDP and net taxes on products (table 1), GDP at constant 2023 prices (table 6) and GDP
    deflator (table 13) of the DoS databank."""
    out: dict[str, dict[int, float]] = {}
    for n, cles in ((1, {"Gross Domestic Product": "courant",
                         "Net Taxes on Products": "impots_produits"}),
                    (6, {"Gross Domestic Product": "constant"}),
                    (13, {"Gross Domestic Product": "deflateur"})):
        with open(corpus / f"dos-pxweb-cn-tableau-{n}-en.csv", encoding="utf-8-sig") as f:
            lignes = list(csv.reader(f))
        annees = [int(c.lstrip("*")) for c in lignes[0][1:]]
        for ln in lignes[1:]:
            nom = cles.get(ln[0].strip())
            if nom:
                out[nom] = {y: float(v) for y, v in zip(annees, ln[1:])}
        if set(cles.values()) - set(out):
            raise ValueError(f"PX-Web tableau {n} : lignes absentes {set(cles.values()) - set(out)}")
    return out


def pib_base1994(corpus: Path, erreurs: list[str]) -> dict[int, float]:
    """GDP at current market prices, former base 1994 (DoS table 1, 1976-2009), with its
    accounting controls and the comparison with the CBJ bulletin, table 35 (block 1994 = 100)."""
    import openpyxl
    wb = openpyxl.load_workbook(corpus / "dos-cn-s1-curr-1-en.xlsx", read_only=True,
                                data_only=True)
    lignes = [r for r in wb["English"].iter_rows(values_only=True) if r and r[0]]
    assert "Current Market Prices" in str(lignes[0][0]) and "Million JD" in str(lignes[0][0])
    annees = [int(x) for x in next(r for r in lignes if str(r[0]).strip() == "year")[1:] if x]
    v = {" ".join(str(r[0]).split()).removesuffix(" (1)"): dict(zip(annees, r[1:])) for r in lignes
         if r[1] is not None and str(r[0]).strip() != "year"}
    pib = v["Gross Domestic Product at Market Prices"]
    revenu = ("Compensation of Employees", "Operating Surplus", "Consumption of Fixed Capital",
              "Taxes on Production and Imports")
    depense = ("Gov. Final Consumption Expenditures", "Private Final Consumption Expenditures",
               "Changes in Stocks", "Gross Fixed Capital Formation",
               "Exports of Goods and Services")
    for y in annees:
        r = sum(v[k][y] for k in revenu) - v["Less: Subsidies"][y]
        d = sum(v[k][y] for k in depense) - v["Less: Imports of Goods and Services"][y]
        for nom, x in (("revenu", r), ("dépense", d),
                       ("Expenditures on GDP", v["Expenditures on Gross Domestic Product"][y])):
            if abs(x - pib[y]) > 0.5:
                erreurs.append(f"PIB base 1994 {y} : {nom} {x:.1f} contre PIB {pib[y]:.1f}")
    wb = openpyxl.load_workbook(corpus / "cbj-bulletin-statistique-annuel-en-ar.xlsx",
                                read_only=True, data_only=True)
    t35 = list(wb["si_35"].iter_rows(values_only=True))
    debut = next(i for i, r in enumerate(t35)
                 if any("(100=1994)" in str(x) and "CURRENT" in str(x) for x in r if x))
    fin = next(i for i, r in enumerate(t35)
               if i > debut and any("(100=2016)" in str(x) for x in r if x))
    assert any(str(x).strip() == "GDP" for x in t35[debut + 11]), "CBJ 35 : en-tête déplacé"
    cbj = {int(r[3]): float(r[5]) for r in t35[debut:fin]
           if isinstance(r[3], int) and r[5] is not None}
    for y in annees:
        if y not in cbj or abs(round(pib[y], 1) - cbj[y]) > 0.1:
            erreurs.append(f"PIB base 1994 {y} : DoS {pib[y]:.1f}, CBJ tableau 35 {cbj.get(y)}")
    return {y: float(x) for y, x in pib.items()}


def ipc(corpus: Path) -> tuple[dict[int, float], dict[int, float], dict[int, float]]:
    """CPI 2018 = 100: CBJ bulletin table 45 (block 2018 = 100), Yearbook 2025 table 22.1.4,
    and the yearly inflation rates of table 22.1.5 (for the control)."""
    import openpyxl
    wb = openpyxl.load_workbook(corpus / "cbj-bulletin-statistique-annuel-en-ar.xlsx",
                                read_only=True, data_only=True)
    lignes = list(wb["si_45"].iter_rows(values_only=True))
    debut = max(i for i, r in enumerate(lignes) if any("2018=100" in str(x) for x in r if x))
    entete = next(r for r in lignes[debut:] if any(str(x).strip() == "Consumer" for x in r if x))
    col = next(j for j, x in enumerate(entete) if str(x or "").strip() == "Consumer")
    cbj = {}
    for r in lignes[debut:]:
        if r[1] is not None and re.fullmatch(r"(19|20)\d\d", str(r[1]).strip()):
            cbj[int(str(r[1]).strip())] = float(r[col])
    pdf = corpus / "dos-annuaire-statistique-2025-en.pdf"
    def ligne(page: int, titre: str) -> tuple[list[int], list[float]]:
        ls = texte(pdf, page)
        assert any(titre in ln for ln in ls), f"annuaire p. {page} : {titre} absent"
        tout = next(ln for ln in ls if ln.strip().startswith("All Items"))
        return [], [float(x) for x in re.findall(r"-?\d+\.\d+", tout)]
    _, v4 = ligne(267, "Table 22.1. 4")
    annuaire_ = dict(zip(range(2025, 2020, -1), v4))   # columns printed 2025 ... 2021
    _, v5 = ligne(268, "Table 22.1. 5")
    inflation = dict(zip(range(2025, 2017, -1), v5))    # 2025 ... 2018 (2018: weight 100.0)
    return cbj, annuaire_, inflation


# Statistical Yearbook of Jordan 2025, tableau 2.1, population de fin d'année (valeurs
# reprises du chapitre « framework » ; ruptures en 2004 et 2015, notes 5 et 7 non lues).
POPULATION_ANNUAIRE_21 = {
    1995: 4_264_000, 2000: 4_857_000, 2005: 5_758_000, 2010: 6_698_000, 2014: 8_804_000,
    2015: 9_531_700, 2016: 9_798_000, 2020: 10_806_000, 2023: 11_516_000, 2024: 11_734_000,
    2025: 11_937_000,
}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--corpus", type=Path, default=CORPUS)
    p.add_argument("--sortie", type=Path, default=SORTIE)
    a = p.parse_args(argv)
    from ppg_core import cache

    series: dict[str, list[dict]] = {}
    erreurs: list[str] = []
    infos: list[str] = []
    lois: dict[int, Loi] = {}
    for annee in sorted(LOIS):
        loi = lois[annee] = Loi(annee, pdf_tableaux(a.corpus, annee))
        v = {sid: loi.ligne_t6(lib) for sid, lib in TABLEAU_6.items()}
        manque = [s for s, x in v.items() if x is None]
        if manque:
            erreurs.append(f"loi {annee} : lignes absentes du tableau 6 : {manque}")
        for sid, lib in SUBVENTIONS.items():
            x = loi.ligne_t6(lib)
            if x:
                series.setdefault(sid, []).append(
                    {"periode": annee - 2, "valeur": round(loi.en_millions(x), 6),
                     "source": source_loi(loi, f"table 6, line « {lib} »")})
        ch = loi.chapitres()
        n = f"loi {annee}"
        if None not in (v["jo-budget-recettes-interieures"], v["jo-budget-recettes-fiscales"],
                        v["jo-budget-recettes-non-fiscales"]):
            controle(f"{n} : intérieures = fiscales + non fiscales",
                     v["jo-budget-recettes-interieures"],
                     [v["jo-budget-recettes-fiscales"], v["jo-budget-recettes-non-fiscales"]],
                     erreurs)
        if None not in (v["jo-budget-recettes-publiques"], v["jo-budget-recettes-interieures"],
                        v["jo-budget-dons"]):
            controle(f"{n} : publiques = intérieures + dons", v["jo-budget-recettes-publiques"],
                     [v["jo-budget-recettes-interieures"], v["jo-budget-dons"]], erreurs)
        if None not in (v["jo-budget-depenses-publiques"], v["jo-budget-depenses-courantes"],
                        v["jo-budget-depenses-capital"]):
            controle(f"{n} : dépenses = courantes + capital", v["jo-budget-depenses-publiques"],
                     [v["jo-budget-depenses-courantes"], v["jo-budget-depenses-capital"]],
                     erreurs)
        if ch and v["jo-budget-recettes-fiscales"] is not None:
            controle(f"{n} : chapitres {sorted(ch)} = recettes fiscales",
                     v["jo-budget-recettes-fiscales"], list(ch.values()), erreurs)
        manquants = [c for c in CHAPITRES if c not in ch]
        if manquants:
            erreurs.append(f"{n} : chapitres absents du tableau 7 : {manquants}")
        a1111 = loi.article_1111()
        if not a1111:
            erreurs.append(f"{n} : article 1111 introuvable")
        else:
            series.setdefault("jo-budget-ir-personnes", []).append(
                {"periode": annee - 2, "valeur": round(loi.en_millions(sum(a1111.values())), 6),
                 "source": source_loi(loi, "table 8, article 1111, sum of its sub-lines")})
            if sorted(a1111) != ["001", "002"]:
                infos.append(f"{n} : article 1111, sous-lignes {sorted(a1111)}")
        a1112 = loi.article_suivant("1112")
        a1113 = loi.article_suivant("1113")
        if not a1112:
            erreurs.append(f"{n} : article 1112 introuvable")
        else:
            series.setdefault("jo-budget-ir-societes", []).append(
                {"periode": annee - 2, "valeur": round(loi.en_millions(sum(a1112.values())), 6),
                 "source": source_loi(loi, "table 8, article 1112, sum of its sub-lines")})
            if sorted(a1112) != ["001"]:
                infos.append(f"{n} : article 1112, sous-lignes {sorted(a1112)}")
        if a1113 and sum(a1113.values()):     # printed zeros in 2018-2019: series starts in 2020
            series.setdefault("jo-budget-contribution-nationale", []).append(
                {"periode": annee - 2, "valeur": round(loi.en_millions(sum(a1113.values())), 6),
                 "source": source_loi(loi, "table 8, article 1113, sum of its sub-lines")})
        if a1111 and a1112 and "111" in ch:
            termes = list(a1111.values()) + list(a1112.values()) + list(a1113.values())
            controle(f"{n} : chapitre 111 = articles 1111 + 1112 + 1113", ch["111"], termes,
                     erreurs)
        sl = loi.sous_lignes_1141()
        if len(sl) != 4:
            erreurs.append(f"{n} : sous-lignes 001-004 de l'article 1141 : {sorted(sl)}")
        else:
            series.setdefault("jo-budget-taxe-ventes", []).append(
                {"periode": annee - 2, "valeur": round(loi.en_millions(sum(sl.values())), 6),
                 "source": source_loi(loi, "table 8, article 1141, sum of sub-lines 001-004")})
            if "114" in ch and ch["114"] != sum(sl.values()):
                infos.append(f"{n} : chapitre 114 = 1141 + {ch['114'] - sum(sl.values())} "
                             f"({loi.unite}, autres articles)")
        for sid, x in v.items():
            if x is not None:
                series.setdefault(sid, []).append(
                    {"periode": annee - 2, "valeur": round(loi.en_millions(x), 6),
                     "source": source_loi(loi, "table 6")})
        for code, sid in CHAPITRES.items():
            if code in ch:
                series.setdefault(sid, []).append(
                    {"periode": annee - 2, "valeur": round(loi.en_millions(ch[code]), 6),
                     "source": source_loi(loi, f"table 7, chapter {code}")})

    series["jo-budget-art-253"], series["jo-budget-art-253-estime"] = article_253(
        lois, a.corpus, erreurs, infos)
    an = annuaire(a.corpus)
    px = pxweb(a.corpus)
    src = "Statistical Yearbook of Jordan 2025, table 23.1 (p. 284)"
    src_px = "DoS national accounts databank (PX-Web), annual table {} (base 2023)"
    for nom in ("courant", "impots_produits", "constant"):
        for y in sorted(set(an[nom]) & set(px[nom])):
            controle(f"PIB {nom} {y} : base de données = annuaire", an[nom][y],
                     [round(px[nom][y])], erreurs)
    src_const = "Statistical Yearbook of Jordan 2025, table 23.4 (p. 287)"
    for sid, nom, t, sa in (("jo-pib-courant", "courant", 1, src),
                            ("jo-impots-nets-produits", "impots_produits", 1, src),
                            ("jo-pib-constant", "constant", 6, src_const)):
        series[sid] = ([{"periode": y, "valeur": v, "base": "2023", "source": src_px.format(t)}
                        for y, v in px[nom].items()]
                       + [{"periode": y, "valeur": v, "base": "2023", "source": sa}
                          for y, v in an[nom].items() if y not in px[nom]])
    calcule = {y: round(100 * an["courant"][y] / an["constant"][y], 4)
               for y in an["courant"] if y in an["constant"]}
    for y in sorted(set(calcule) & set(px["deflateur"])):
        if abs(calcule[y] - px["deflateur"][y]) > 0.05:
            erreurs.append(f"déflateur {y} : base de données {px['deflateur'][y]}, "
                           f"annuaire {calcule[y]}")
    series["jo-deflateur-pib"] = (
        [{"periode": y, "valeur": v, "base": "2023", "source": src_px.format(13)}
         for y, v in px["deflateur"].items()]
        + [{"periode": y, "valeur": v, "base": "2023",
            "source": ("calculated from the Statistical Yearbook of Jordan 2025, tables 23.1 and "
                       "23.4 (GDP at current over constant 2023 prices)")}
           for y, v in calcule.items() if y not in px["deflateur"]])
    series["jo-pib-courant-base1994"] = [
        {"periode": y, "valeur": round(v, 6), "base": "1994",
         "source": ("DoS national accounts, former series base 1994 (ISIC 3), table 1, "
                    "Gross Domestic Product at Market Prices")}
        for y, v in pib_base1994(a.corpus, erreurs).items()]
    cbj, an_ipc, inflation = ipc(a.corpus)
    tous = {**cbj, **an_ipc}
    for y in (2019, 2020, 2021):
        taux = round(100 * (tous[y] / tous[y - 1] - 1), 1)
        if abs(taux - inflation[y]) > 0.1:
            erreurs.append(f"IPC {y} : inflation {taux} (séries) contre {inflation[y]} (22.1.5)")
    series["jo-ipc"] = (
        [{"periode": y, "valeur": round(v, 2), "base": "2018",
          "source": "Central Bank of Jordan, annual statistical bulletin, table 45 (2018 = 100)"}
         for y, v in sorted(cbj.items()) if y not in an_ipc]
        + [{"periode": y, "valeur": v, "base": "2018",
            "source": "Statistical Yearbook of Jordan 2025, table 22.1.4 (p. 267)"}
           for y, v in sorted(an_ipc.items())])
    # Population de fin d'année : relevé à la main du tableau 2.1 de l'annuaire 2025 (années
    # imprimées seules ; pas de couche texte exploitée ici). 2015 : résultat du recensement.
    series["jo-population"] = [
        {"periode": y, "valeur": v, "base": "",
         "source": ("Department of Statistics, Statistical Yearbook of Jordan 2025, table 2.1 "
                    "(year-end population)")}
        for y, v in POPULATION_ANNUAIRE_21.items()]
    if erreurs:
        print("[series_budget] ÉCHEC des contrôles :")
        for e in erreurs:
            print(f"  - {e}")
        return 1
    for i in infos:
        print(f"  ℹ {i}")
    for sid, lignes in series.items():
        cache.ecrire(sid, sorted(lignes, key=lambda r: r["periode"]), a.sortie)
    annees = sorted({r["periode"] for r in series["jo-budget-recettes-fiscales"]})
    print(f"[series_budget] {len(series)} séries écrites dans {a.sortie} ; budget : "
          f"{len(annees)} années ({annees[0]}-{annees[-1]}), contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
