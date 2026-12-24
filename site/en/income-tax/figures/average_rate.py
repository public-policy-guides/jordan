"""Figure « average rate of the personal income tax by gross income, three households, 2020 law ».

The chapter cell only calls `onglets()`; the calculation is that of
`scripts/income_tax_typical_cases.py` (table tbl-it-typical-cases), whose parameters are read in
`dispositifs/income-tax.yml` (schedule and exemptions in force on 1 January 2020). Simulation,
not data: same hypotheses as the table (wage or pension as the only income, no deduction other
than art. 9, Social Security contribution not deducted, first 30,000 JD of pension exempt).

    from figures import average_rate
    average_rate.onglets()      # rich component (Chart / Data / Sources), chunk `output: asis`
    average_rate.series()       # DataFrame of the figure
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
import income_tax_typical_cases as it  # noqa: E402

# label, art. 9 exemptions, pension?, colour, line style
MENAGES = [
    ("Single wage earner", it.PERSONAL, False, "#1f4e79", "-"),
    ("One-earner couple, two children", min(it.CEILING, it.PERSONAL + it.DEPENDANTS), False,
     "#c55a11", "--"),
    ("Single pensioner", it.PERSONAL, True, "#548235", ":"),
]
REVENUS = range(0, 100_001, 500)
SERIE = "it-average-rate"


def series() -> pd.DataFrame:
    lignes = []
    for y in REVENUS:
        ligne = {"gross_income_jd": y}
        for label, exo, pension, *_ in MENAGES:
            t = it.tax_household(y, exo, pension)
            ligne[label] = round(100 * t / y, 2) if y else 0.0
        lignes.append(ligne)
    return pd.DataFrame(lignes)


def _tracer(df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    for label, _e, _p, couleur, style in MENAGES:
        ax.plot(df["gross_income_jd"] / 1000, df[label], color=couleur, linestyle=style,
                linewidth=1.8, label=label)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 25)
    ax.set_xlabel("Annual gross income, thousand JD")
    ax.set_ylabel("Average rate, % of gross income")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="upper left", fontsize=8)
    fig.tight_layout()
    return fig


def onglets(fig_id: str | None = None) -> None:
    from ppg_core import figtools_riche as fr

    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")
    fr.register_provenance(
        SERIE,
        titre="Average rate of the personal income tax by gross income, law in force from 2020",
        source_ligne=("Calculated from Income Tax Law No. 34 of 2014 as amended by Law No. 38 "
                      "of 2018, art. 4 A.14, 9 and 11 (ISTD consolidated translation)."),
        caveats=("Illustrative calculation, not data: the wage or the pension is the household's "
                 "only income; no deduction other than art. 9; Social Security contribution "
                 "not deducted; first 30,000 JD a year of pension exempt (hypothesis)."),
        sources_detail=[{"nom": "ISTD, Income Tax Law No. 34 of 2014 as amended, consolidated "
                                "English translation, art. 4 A.14, 9 and 11, pp. 7, 11-13"}],
        unite="% of annual gross income",
        perimetre="Resident individual, 2020 onwards; solidarity contribution nil below 200,000 JD.")
    df = series()
    fr.figure_tabs(
        _tracer(df), df, SERIE, slug="it-average-rate", nominal=False, fig_id=fig_id,
        caption=("Average rate of the personal income tax by annual gross income, three "
                 "illustrative households, law in force from 2020 (% of gross income)"),
        colonnes_table={"gross_income_jd": "Gross income, JD a year",
                        **{m[0]: f"{m[0]}, %" for m in MENAGES}},
        generated="{{< meta date >}}")


if __name__ == "__main__":
    df = series()
    print(df[df["gross_income_jd"].isin([12_000, 24_000, 60_000, 100_000])].to_string(index=False))
