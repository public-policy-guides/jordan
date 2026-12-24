"""Figures « Takaful-1 / UCT and winter aid » and « targeted aid » of the National Aid Fund.

The chapter cells only call `takaful()` and `targeted()` (chunks `#| output: asis`, labelled
`fig-ct-takaful` and `fig-ct-targeted`); the figures, their data and their provenance live here.

Data: annual reports of the National Aid Fund, read on the page images (pages of the PDF file in
`SOURCES_*`), the values formerly printed in tables tbl-ct-series-takaful and
tbl-ct-targeted-series of the chapter. No report for 2019. « about » values of the reports are
kept with the flag `approximate`.

Rule « nature → enrichissement » of the socle: households and persons are counts (shown as such);
the amount paid in the year is an aggregate (kept in current dinars, in the Data tab); the average
per household or person is an individual amount, drawn in dinars of `cd.ANNEE_BASE` (implicit
GDP deflator, `scripts/constant_dinars.py`). The Takaful-1 / UCT instalment changes from quarterly
to monthly in 2022: its average per instalment is given in the Data tab, not drawn.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

if "ipykernel" not in sys.modules:  # inline display in a Quarto cell
    matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "scripts"))
import constant_dinars as cd  # noqa: E402

ANNEES = range(2015, 2023)

# year: (households, persons, paid an instalment JD, instalment)
TAKAFUL = {
    2020: (55_217, 333_600, 12_060_558, "quarterly"),
    2021: (88_438, 504_894, 17_892_711, "quarterly"),
    2022: (120_266, 711_915, 11_629_145, "monthly"),
}
# year: (households, approximate?, paid JD)
HIVER = {
    2017: (90_000, True, 2_309_910),
    2018: (95_853, False, 2_936_731),
    2020: (101_496, False, 3_007_595),
    2021: (104_169, False, 3_055_365),
    2022: (219_473, False, 3_290_521),
}
SOURCES_TAKAFUL = [
    "National Aid Fund, annual report 2017, p. 29",
    "National Aid Fund, annual report 2018, p. 28 of the PDF file",
    "National Aid Fund, annual report 2020, pp. 22 and 28",
    "National Aid Fund, annual report 2021, pp. 16 and 20",
    "National Aid Fund, annual report 2022, pp. 22 and 31",
]

# aid: {year: (beneficiaries, approximate?, paid JD)} ; beneficiaries = households, persons for
# the physical rehabilitation
CIBLEES = {
    "Emergency aid": {2015: (3_934, False, 787_420), 2016: (3_721, False, 805_440),
                      2017: (4_322, False, 930_000), 2018: (5_008, False, 1_036_020),
                      2020: (5_740, False, 1_188_305), 2021: (5_056, False, 1_047_875),
                      2022: (5_444, False, 1_100_400)},
    "Immediate aid": {2015: (6_033, False, 109_820), 2016: (6_080, False, 110_130),
                      2017: (4_954, False, 74_095), 2018: (5_381, False, 96_421),
                      2020: (4_377, False, 112_204), 2021: (4_603, False, 88_325),
                      2022: (6_066, False, 110_800)},
    "Physical rehabilitation (persons)": {
        2015: (497, False, 152_270), 2016: (571, False, 175_658), 2017: (710, False, 250_984),
        2018: (638, False, 198_675), 2020: (668, False, 211_588), 2021: (720, False, 264_376),
        2022: (733, False, 311_263)},
    "Quarterly additional aid": {2017: (10_000, True, 964_578), 2018: (30_694, False, 2_899_862),
                                 2020: (9_943, False, 2_292_420), 2021: (11_236, False, 1_083_000),
                                 2022: (24_794, False, 2_269_950)},
}
SOURCES_CIBLEES = [
    "National Aid Fund, annual report 2015, pp. 26, 27 and 29 of the PDF file",
    "National Aid Fund, annual report 2016, pp. 26, 27 and 29 of the PDF file",
    "National Aid Fund, annual report 2017, pp. 23, 24, 26 and 29 of the PDF file",
    "National Aid Fund, annual report 2018, pp. 20-24 and 27 of the PDF file",
    "National Aid Fund, annual report 2020, pp. 26-29 of the PDF file",
    "National Aid Fund, annual report 2021, pp. 18-19 of the PDF file",
    "National Aid Fund, annual report 2022, pp. 26-30 of the PDF file",
]
COULEURS = ["#1f4e79", "#c55a11", "#548235", "#7f6000"]
COL_CST = f"per_beneficiary_jd_{cd.ANNEE_BASE}"


def _constant(montant: float | None, annee: int) -> float | None:
    if montant is None:
        return None
    v = cd.en_dinars_constants(montant, annee)
    return None if v is None else round(v, 1)


def series_takaful() -> pd.DataFrame:
    lignes = []
    for a in range(min(HIVER), ANNEES[-1] + 1):
        t, h = TAKAFUL.get(a), HIVER.get(a)
        hiver_moy = None if h is None else h[2] / h[0]
        lignes.append({
            "year": a,
            "takaful_households": t[0] if t else None,
            "takaful_persons": t[1] if t else None,
            "takaful_paid_instalment_jd": t[2] if t else None,
            "takaful_instalment": t[3] if t else None,
            "takaful_per_household_instalment_jd": round(t[2] / t[0], 1) if t else None,
            "winter_households": h[0] if h else None,
            "winter_households_approximate": (h[1] if h else None),
            "winter_paid_jd": h[2] if h else None,
            "winter_per_household_jd": None if hiver_moy is None else round(hiver_moy, 1),
            f"winter_per_household_jd_{cd.ANNEE_BASE}": _constant(hiver_moy, a),
            "source": "no annual report for 2019" if a == 2019 else "",
        })
    return pd.DataFrame(lignes)


def series_ciblees() -> pd.DataFrame:
    lignes = []
    for aide, valeurs in CIBLEES.items():
        for a in ANNEES:
            if a not in valeurs:
                continue
            n, approx, paye = valeurs[a]
            moy = paye / n
            lignes.append({"aid": aide, "year": a, "beneficiaries": n,
                           "approximate": approx, "paid_jd": paye,
                           "per_beneficiary_jd": round(moy, 1),
                           COL_CST: _constant(moy, a)})
    return pd.DataFrame(lignes)


def _axes_annees(ax, debut: int = ANNEES[0]) -> None:
    ax.set_xlim(debut - 0.4, ANNEES[-1] + 0.6)
    ax.set_xticks(list(range(debut, ANNEES[-1] + 1)))
    ax.tick_params(axis="x", labelsize=8)
    ax.spines[["top", "right"]].set_visible(False)


def _tracer_takaful(df: pd.DataFrame):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.2))
    ax1.plot(df["year"], df["takaful_households"] / 1e3, marker="o", color=COULEURS[0],
             label="Takaful-1, then UCT")
    ax1.plot(df["year"], df["winter_households"] / 1e3, marker="s", color=COULEURS[1],
             label="Winter aid")
    ax1.set_ylim(0, 240)
    ax1.set_ylabel("Households paid (thousands)")
    ax1.legend(frameon=False, fontsize=8, loc="upper left")
    col_cst = f"winter_per_household_jd_{cd.ANNEE_BASE}"
    ax2.plot(df["year"], df["winter_per_household_jd"], marker="o", color=COULEURS[1],
             label="Current JD")
    ax2.plot(df["year"], df[col_cst], marker="s", linestyle="--", color="#7f7f7f",
             label=cd.unite())
    ax2.set_ylim(0, 40)
    ax2.set_ylabel("Winter aid per household paid (JD)")
    ax2.legend(frameon=False, fontsize=8, loc="lower left")
    for ax in (ax1, ax2):
        _axes_annees(ax, debut=min(HIVER))
    fig.tight_layout()
    return fig


def _tracer_ciblees(df: pd.DataFrame):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.2))
    for (aide, g), c in zip(df.groupby("aid", sort=False), COULEURS):
        g = g.set_index("year").reindex(list(ANNEES))
        ax1.plot(g.index, g["beneficiaries"] / 1e3, marker="o", color=c, label=aide)
        ax2.plot(g.index, g[COL_CST], marker="o", color=c, label=aide)
    ax1.set_ylim(0, 35)
    ax1.set_ylabel("Households or persons paid (thousands)")
    ax1.legend(frameon=False, fontsize=7, loc="upper left")
    ax2.set_ylim(0, 500)
    ax2.set_ylabel(f"Paid per beneficiary in the year ({cd.unite()})")
    for ax in (ax1, ax2):
        _axes_annees(ax)
    fig.tight_layout()
    return fig


def _commun(fr) -> None:
    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")


def takaful(fig_id: str | None = None) -> None:
    """Rich component (Chart / Data / Sources) of `fig-ct-takaful`."""
    from ppg_core import figtools_riche as fr

    _commun(fr)
    serie = "naf-takaful-winter"
    fr.register_provenance(
        serie,
        titre="Takaful-1, then Unified Cash Transfer, and winter aid of the National Aid Fund, "
              "2017-2022",
        source_ligne="National Aid Fund, annual reports 2017, 2018 and 2020-2022 (no report "
                     "for 2019).",
        caveats=cd.note_methode(),
        sources_detail=[{"nom": n} for n in SOURCES_TAKAFUL],
        unite=f"households; JD, current and of {cd.ANNEE_BASE}",
        perimetre=("Takaful-1 paid in quarterly instalments until 2021, monthly from 2022 as "
                   "the Unified Cash Transfer; winter aid paid each December, in 2022 also to "
                   "the households of the Unified Cash Transfer. 2017 winter households: "
                   "« about 90,000 » in the report."))
    df = series_takaful()
    fr.figure_tabs(
        _tracer_takaful(df), df, serie, slug="takaful-winter", nominal=False, fig_id=fig_id,
        caption=("Takaful-1, then Unified Cash Transfer, and winter aid of the National Aid "
                 "Fund, 2017-2022: households paid, and winter aid per household paid in JD "
                 f"(current and of {cd.ANNEE_BASE})"),
        colonnes_table={
            "year": "Year", "takaful_households": "Takaful-1 / UCT: households",
            "takaful_persons": "Takaful-1 / UCT: persons",
            "takaful_paid_instalment_jd": "Takaful-1 / UCT: paid an instalment (JD)",
            "takaful_instalment": "Instalment",
            "winter_households": "Winter aid: households",
            "winter_paid_jd": "Winter aid: paid (JD)",
            "winter_per_household_jd": "Winter aid per household (JD, current)",
            f"winter_per_household_jd_{cd.ANNEE_BASE}":
                f"Winter aid per household (JD of {cd.ANNEE_BASE})"},
        generated="{{< meta date >}}")


def targeted(fig_id: str | None = None) -> None:
    """Rich component (Chart / Data / Sources) of `fig-ct-targeted`."""
    from ppg_core import figtools_riche as fr

    _commun(fr)
    serie = "naf-targeted-aid"
    fr.register_provenance(
        serie,
        titre="Targeted aid of the National Aid Fund, 2015-2022",
        source_ligne="National Aid Fund, annual reports 2015-2018 and 2020-2022 (no report "
                     "for 2019).",
        caveats=cd.note_methode(),
        sources_detail=[{"nom": n} for n in SOURCES_CIBLEES],
        unite=f"households or persons; JD paid in the year, current and of {cd.ANNEE_BASE}",
        perimetre=("Emergency aid, immediate aid, physical rehabilitation (persons) and "
                   "quarterly additional aid (from 2017; « about 10,000 » households in 2017)."))
    df = series_ciblees()
    fr.figure_tabs(
        _tracer_ciblees(df), df, serie, slug="targeted-aid", nominal=False, fig_id=fig_id,
        caption=("Targeted aid of the National Aid Fund, 2015-2022: households or persons paid, "
                 f"and amount paid per beneficiary in the year, in JD of {cd.ANNEE_BASE}"),
        colonnes_table={
            "aid": "Aid", "year": "Year", "beneficiaries": "Households or persons",
            "paid_jd": "Paid in the year (JD, current)",
            "per_beneficiary_jd": "Per beneficiary (JD, current)",
            COL_CST: f"Per beneficiary (JD of {cd.ANNEE_BASE})"},
        generated="{{< meta date >}}")


if __name__ == "__main__":
    print(series_takaful().to_string(index=False))
    print(series_ciblees().to_string(index=False))
