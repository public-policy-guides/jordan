"""Tax expenditures 2019 to 2021 (corporate income tax, personal income tax, general sales tax), read
from the Ministry of Finance report (2019-2020) and from the General Budget Law for 2023 (2021).

Writes ``data/seriescache/<id>.csv`` (columns periode, valeur, base, source), like
``series_memr_fuel.py``. Values are read, never computed.

Source (corpus of the Jordan sources repository, ``corpus/national-sources``, not versioned): Ministry of Finance,
« تقديرات النفقات الضريبية (الضرائب المباشرة وغير المباشرة) للأعوام 2019-2020 », file
``mof-depenses-fiscales-ar.pdf`` (5 pages, undated; bibliography key ``mof-tax-expenditures-2022``),
page 5. The table has a native text layer with English labels in the left column; columns, from
the left: 2020 %GDP, 2020 value, 2019 %GDP, 2019 value (millions of JD).

Rows are found by their English label (followed by the numbers) inside a block bounded by two
English labels of the page, because the same labels occur in several blocks (« Development Zones »,
« Other », « due to 4% rate », « Individuals », « Employees »):

- corporate income tax: « CORPORATE INCOME TAX » … « REAL PROPERTY TAXES »;
- personal income tax: « PERSONAL INCOME TAX » … « CORPORATE INCOME TAX », with the sub-blocks
  « Individual » … « Family » and « Family » … « CORPORATE INCOME TAX »;
- general sales tax on domestic goods and services: « GST DOMESTIC » … « GST IMPORTS »;
- general sales tax on imports: « GST IMPORTS » … « SST », with the sub-blocks « Due to Reduced
  Rates » … « Preferential Transactions » and « Preferential Transactions » … « SST ».

The English labels of the family lines read « singles with earnings less/more than Family
exemption »; the Arabic labels read « عائلة » (family): the series follow the Arabic.

Year 2021: General Budget Law for 2023, tables volume (``gbd-loi-budget-2023-tableaux-ar.pdf``,
bibliography key ``jo-budget-law-2023``), Table No. 9 « تقديرات النفقات الضريبية … للسنوات 2021 - 2020 »,
PDF page 14 (printed page 13); Arabic labels only, same rows as the report except the Petra line (absent:
no 2021 value). Its text layer has the four numbers at the start of each row (2021 %GDP, 2021 value,
2020 %GDP, 2020 value): rows are taken in page order (``RANGS_LOI_2023``). Control: every 2020 value of
the law equals the value of the report (the law repeats it) to two roundings (0.1), which also checks
the row order. Four rows differ by rounding only (personal income tax total 342.9 in the law against
342.8 in the report, whose lines add up to 342.9; 57.95/57.9; 8.55/8.5; 111.09/111.05); the series keep
the report for 2020.

Series (millions of current JD): ``mof-de-is-*`` (8), ``mof-de-ir-*`` (11), ``mof-de-tgv-int-*`` (6),
``mof-de-tgv-imp-*`` (13).

Controls (exit code 1 on failure): one row per series; each total equals the sum of its lines, to
the rounding of the publication (0.05 per term added), each year; 2020 identical in both sources to two roundings.

Usage: ``uv run python scripts/series_mof_tax_expenditures.py [--corpus DIR] [--sortie DIR]``
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

from ppg_core import cache

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "data" / "seriescache"
FICHIER = "mof-depenses-fiscales-ar.pdf"
PAGE = 5
FICHIER_LOI = "gbd-loi-budget-2023-tableaux-ar.pdf"
PAGE_LOI = 14  # printed page 13
# Rows of Table No. 9 with four numbers, in page order; None = row outside the series (indirect and
# direct totals, special sales tax, customs duties, property tax, grand total).
RANGS_LOI_2023: list[str | None] = [
    None,  # الضرائب غير المباشرة
    "mof-de-tgv-int-total", "mof-de-tgv-int-taux-0", "mof-de-tgv-int-taux-4", "mof-de-tgv-int-taux-7",
    "mof-de-tgv-int-taux-10", "mof-de-tgv-int-exonerees",
    "mof-de-tgv-imp-total", "mof-de-tgv-imp-taux-reduits", "mof-de-tgv-imp-exonerees-taux-0",
    "mof-de-tgv-imp-taux-1", "mof-de-tgv-imp-taux-2", "mof-de-tgv-imp-taux-4", "mof-de-tgv-imp-taux-5",
    "mof-de-tgv-imp-taux-7", "mof-de-tgv-imp-taux-10", "mof-de-tgv-imp-preferentielles",
    "mof-de-tgv-imp-paiement-differe", "mof-de-tgv-imp-zones-developpement", "mof-de-tgv-imp-autres",
    None, None, None,  # الضريبة الخاصة على المبيعات : total, imported, domestic
    *[None] * 14,  # الرسوم الجمركية : total and 13 lines
    None,  # الضرائب المباشرة
    "mof-de-ir-total", "mof-de-ir-individu", "mof-de-ir-individu-sous-seuil",
    "mof-de-ir-individu-sur-seuil", "mof-de-ir-individu-sur-seuil-individus",
    "mof-de-ir-individu-sur-seuil-salaries", "mof-de-ir-famille", "mof-de-ir-famille-sous-seuil",
    "mof-de-ir-famille-sur-seuil", "mof-de-ir-famille-sur-seuil-individus",
    "mof-de-ir-famille-sur-seuil-salaries",
    "mof-de-is-total", "mof-de-is-agriculture", "mof-de-is-industrie", "mof-de-is-zones-developpement",
    "mof-de-is-zones-developpement-manufacturier", "mof-de-is-zones-developpement-autres",
    "mof-de-is-incitations-investissement",
    None, None,  # الضريبة على الملكية ; مجموع الضرائب المباشرة وغير المباشرة
]
QUATRE = re.compile(r"^\s*(\d[\d,]*\.\d+)\s+(\d[\d,]*\.\d+)\s+(\d[\d,]*\.\d+)\s+(\d[\d,]*\.\d+)")

# (start label, end label) of a block -> {series id: English label at the start of the row}.
BLOCS: list[tuple[str, str, dict[str, str]]] = [
    ("CORPORATE INCOME TAX", "REAL PROPERTY TAXES", {
        "mof-de-is-total": "CORPORATE INCOME TAX",
        "mof-de-is-industrie": "Industrial sector",
        "mof-de-is-agriculture": "Argi. Sector",
        "mof-de-is-zones-developpement": "Development Zones",
        "mof-de-is-zones-developpement-manufacturier": "Manufacturing activities",
        "mof-de-is-zones-developpement-autres": "Other",
        "mof-de-is-petra": "Petra Province",
        "mof-de-is-incitations-investissement": "Investment incentives",
    }),
    ("PERSONAL INCOME TAX", "CORPORATE INCOME TAX", {
        "mof-de-ir-total": "PERSONAL INCOME TAX",
        "mof-de-ir-individu": "Individual",
        "mof-de-ir-famille": "Family",
    }),
    ("Individual", "Family", {
        "mof-de-ir-individu-sous-seuil": "singles with earnings less than personal exemption",
        "mof-de-ir-individu-sur-seuil": "singles with earnings more than personal exemption",
        "mof-de-ir-individu-sur-seuil-individus": "Individuals",
        "mof-de-ir-individu-sur-seuil-salaries": "Employees",
    }),
    ("Family", "CORPORATE INCOME TAX", {
        "mof-de-ir-famille-sous-seuil": "singles with earnings less than Family exemption",
        "mof-de-ir-famille-sur-seuil": "singles with earnings more than Family exemption",
        "mof-de-ir-famille-sur-seuil-individus": "Individuals",
        "mof-de-ir-famille-sur-seuil-salaries": "Employees",
    }),
    ("GST DOMESTIC", "GST IMPORTS", {
        "mof-de-tgv-int-total": "GST DOMESTIC",
        "mof-de-tgv-int-taux-0": "due to 0% rate",
        "mof-de-tgv-int-taux-4": "due to 4% rate",
        "mof-de-tgv-int-taux-7": "due to 7% rate",
        "mof-de-tgv-int-taux-10": "due to 10% rate",
        "mof-de-tgv-int-exonerees": "exempt sales",
    }),
    ("GST IMPORTS", "SST", {
        "mof-de-tgv-imp-total": "GST IMPORTS",
    }),
    ("Due to Reduced Rates", "Preferential Transactions", {
        "mof-de-tgv-imp-taux-reduits": "Due to Reduced Rates",
        "mof-de-tgv-imp-exonerees-taux-0": "exempt & due to 0% rate",
        "mof-de-tgv-imp-taux-1": "due to 1% rate",
        "mof-de-tgv-imp-taux-2": "due to 2% rate",
        "mof-de-tgv-imp-taux-4": "due to 4% rate",
        "mof-de-tgv-imp-taux-5": "due to 5% rate",
        "mof-de-tgv-imp-taux-7": "due to 7% rate",
        "mof-de-tgv-imp-taux-10": "due to 10% rate",
    }),
    ("Preferential Transactions", "SST", {
        "mof-de-tgv-imp-preferentielles": "Preferential Transactions / Special Agreements",
        "mof-de-tgv-imp-paiement-differe": "Deferred tax payment",
        "mof-de-tgv-imp-zones-developpement": "Development Zones",
        "mof-de-tgv-imp-autres": "others",
    }),
]

# Arabic label of the row, for the source note (the corporate lines, read in full in the image);
# the other rows are cited by their English label, the Arabic column being cut in the text layer.
LIBELLES_SOURCE = {
    "mof-de-is-total": "ضريبة الدخل على الشركات",
    "mof-de-is-industrie": "القطاع الصناعي",
    "mof-de-is-agriculture": "القطاع الزراعي",
    "mof-de-is-zones-developpement": "المناطق التنموية",
    "mof-de-is-zones-developpement-manufacturier": "الأنشطة التحويلية",
    "mof-de-is-zones-developpement-autres": "باقي الأنشطة الاقتصادية",
    "mof-de-is-petra": "إقليم البتراء",
    "mof-de-is-incitations-investissement": "إعفاء تشجيع الاستثمار",
}

# total -> lines that add up to it.
SOMMES = {
    "mof-de-is-total": ["mof-de-is-industrie", "mof-de-is-agriculture", "mof-de-is-zones-developpement",
                        "mof-de-is-petra", "mof-de-is-incitations-investissement"],
    "mof-de-is-zones-developpement": ["mof-de-is-zones-developpement-manufacturier",
                                      "mof-de-is-zones-developpement-autres"],
    "mof-de-ir-total": ["mof-de-ir-individu", "mof-de-ir-famille"],
    "mof-de-ir-individu": ["mof-de-ir-individu-sous-seuil", "mof-de-ir-individu-sur-seuil"],
    "mof-de-ir-individu-sur-seuil": ["mof-de-ir-individu-sur-seuil-individus",
                                     "mof-de-ir-individu-sur-seuil-salaries"],
    "mof-de-ir-famille": ["mof-de-ir-famille-sous-seuil", "mof-de-ir-famille-sur-seuil"],
    "mof-de-ir-famille-sur-seuil": ["mof-de-ir-famille-sur-seuil-individus",
                                    "mof-de-ir-famille-sur-seuil-salaries"],
    "mof-de-tgv-int-total": ["mof-de-tgv-int-taux-0", "mof-de-tgv-int-taux-4", "mof-de-tgv-int-taux-7",
                             "mof-de-tgv-int-taux-10", "mof-de-tgv-int-exonerees"],
    "mof-de-tgv-imp-total": ["mof-de-tgv-imp-taux-reduits", "mof-de-tgv-imp-preferentielles"],
    "mof-de-tgv-imp-taux-reduits": ["mof-de-tgv-imp-exonerees-taux-0", "mof-de-tgv-imp-taux-1",
                                    "mof-de-tgv-imp-taux-2", "mof-de-tgv-imp-taux-4",
                                    "mof-de-tgv-imp-taux-5", "mof-de-tgv-imp-taux-7",
                                    "mof-de-tgv-imp-taux-10"],
    "mof-de-tgv-imp-preferentielles": ["mof-de-tgv-imp-paiement-differe",
                                       "mof-de-tgv-imp-zones-developpement", "mof-de-tgv-imp-autres"],
}
NOMBRE = re.compile(r"\d[\d,]*(?:\.\d+)?")
ARRONDI = 0.05


def nettoyer(ligne: str) -> str:
    """Remove the bidi control characters of the text layer."""
    return re.sub(r"[\u202a-\u202e\u200e\u200f]", "", ligne)


def _commence(ligne: str, lib: str) -> bool:
    """The row starts with the label, followed by spaces and a number (« Individual » ≠ « Individuals »)."""
    return re.match(re.escape(lib) + r"\s+\d", ligne) is not None


def _index(lignes: list[str], lib: str, apres: int = -1) -> int:
    for i, l in enumerate(lignes):
        if i > apres and l.startswith(lib):
            return i
    sys.exit(f"[series_mof_tax_expenditures] borne {lib!r} introuvable")


def lire(pdf: Path) -> dict[str, dict[int, float]]:
    texte = subprocess.run(["pdftotext", "-layout", "-f", str(PAGE), "-l", str(PAGE), str(pdf), "-"],
                           check=True, capture_output=True, text=True).stdout
    lignes = [nettoyer(l).strip() for l in texte.splitlines()]
    valeurs: dict[str, dict[int, float]] = {}
    for debut_lib, fin_lib, lignes_bloc in BLOCS:
        debut = _index(lignes, debut_lib)
        bloc = lignes[debut:_index(lignes, fin_lib, debut)]
        for sid, lib in lignes_bloc.items():
            trouvees = [l for l in bloc if _commence(l, lib)]
            if len(trouvees) != 1:
                sys.exit(f"[series_mof_tax_expenditures] {lib!r} : {len(trouvees)} ligne(s) dans le bloc {debut_lib!r}")
            nombres = [float(n.replace(",", "")) for n in NOMBRE.findall(trouvees[0][len(lib):])]
            if len(nombres) < 4:
                sys.exit(f"[series_mof_tax_expenditures] {lib!r} : {nombres} (4 nombres attendus)")
            _pib20, v20, _pib19, v19 = nombres[:4]
            valeurs[sid] = {2019: v19, 2020: v20}
    return valeurs


def lire_loi_2023(pdf: Path, v: dict[str, dict[int, float]]) -> list[str]:
    """Add 2021 from Table No. 9 of the Budget Law 2023; return the control errors on 2020."""
    texte = subprocess.run(["pdftotext", "-layout", "-f", str(PAGE_LOI), "-l", str(PAGE_LOI), str(pdf), "-"],
                           check=True, capture_output=True, text=True).stdout
    rangs = [m for l in texte.splitlines() if (m := QUATRE.match(nettoyer(l)))]
    if len(rangs) != len(RANGS_LOI_2023):
        sys.exit(f"[series_mof_tax_expenditures] loi 2023 : {len(rangs)} lignes à quatre nombres, "
                 f"{len(RANGS_LOI_2023)} attendues")
    erreurs = []
    for sid, m in zip(RANGS_LOI_2023, rangs):
        if sid is None:
            continue
        _pib21, v21, _pib20, v20 = (float(x.replace(",", "")) for x in m.groups())
        if abs(v20 - v[sid][2020]) > 2 * ARRONDI + 1e-9:  # two roundings
            erreurs.append(f"2020 : {sid} loi 2023 {v20} ≠ rapport {v[sid][2020]}")
        v[sid][2021] = v21
    return erreurs


def controler(v: dict[str, dict[int, float]]) -> list[str]:
    erreurs = []
    for an in (2019, 2020, 2021):
        for total, parts in SOMMES.items():
            if an not in v[total]:
                continue
            somme = sum(v[s].get(an, 0.0) for s in parts)
            if abs(somme - v[total][an]) > ARRONDI * len(parts) + 1e-9:
                erreurs.append(f"{an} : {total} {v[total][an]} ≠ somme des lignes {somme:.2f}")
    return erreurs


def _libelle(sid: str) -> str:
    if sid in LIBELLES_SOURCE:
        return LIBELLES_SOURCE[sid]
    for _d, _f, lignes_bloc in BLOCS:
        if sid in lignes_bloc:
            return lignes_bloc[sid]
    raise KeyError(sid)


def _source(sid: str, an: int) -> str:
    if an == 2021:
        return ("General Budget Law for 2023, Table No. 9 (tax expenditure estimates 2020-2021), "
                f"p. 13, row {RANGS_LOI_2023.index(sid) + 1} (report line « {_libelle(sid)} »), column “value” (2021)")
    return (f"Ministry of Finance, tax expenditure estimates 2019-2020, p. {PAGE}, "
            f"line « {_libelle(sid)} », column “value” ({an})")


def main(argv: list[str] | None = None) -> int:
    racine = os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources"
    defaut = Path(racine).expanduser() / "jordan" / "corpus" / "national-sources"
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--corpus", type=Path, default=defaut)
    ap.add_argument("--sortie", type=Path, default=SORTIE)
    a = ap.parse_args(argv)
    v = lire(a.corpus / FICHIER)
    erreurs = lire_loi_2023(a.corpus / FICHIER_LOI, v) + controler(v)
    if erreurs:
        print("\n".join(erreurs), file=sys.stderr)
        return 1
    for sid, par_an in v.items():
        cache.ecrire(sid, [
            {"periode": an, "valeur": val, "base": "", "source": _source(sid, an)}
            for an, val in sorted(par_an.items())], a.sortie)
    print(f"[series_mof_tax_expenditures] {len(v)} séries écrites, contrôles OK (sommes 2019-2021, 2020 loi = rapport)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
