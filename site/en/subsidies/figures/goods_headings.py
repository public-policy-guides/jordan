"""Figure « subsidies on goods, headings of table 6 of the budget laws, 2008-2024 » (rule 27e).

The chapter cell only calls `onglets()`; the series, the conversion and the provenance live here.

Series (read, catalog.yml, data/seriescache): the five headings of table 6 of the budget laws that
carry the subsidy on goods, actual, as printed (the same as table tbl-sub-goods): staple
foodstuffs (2008, 2013-2017), foodstuffs and fuels (2009-2012), fodder (2018), wheat and fodder
(2021-2022), goods (2023-2024). Headings are not linked: each one is drawn apart. None is printed
for 2019-2020 (the cash support of articles 255-256 is not a subsidy on goods).

Calculated here, not observed: shares of general expenditure (actual of the budget laws,
`jo-budget-depenses-publiques`) and of GDP at current prices (base 2023, `jo-pib-courant`; 2024
provisional). The GDP base 2023 starts in 2008. A budget aggregate is never put in constant dinars
(rule « nature → enrichissement » of the socle): it is read as a share of GDP and of expenditure.

    from figures import goods_headings
    goods_headings.onglets()    # rich component (Chart / Data / Sources), chunk `output: asis`
    goods_headings.series()     # DataFrame of the figure
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib

if "ipykernel" not in sys.modules:  # inline display in a Quarto cell
    matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
CACHE = RACINE / "data" / "seriescache"

PREMIERE, DERNIERE = 2008, 2024
# series id: (label, colour), in the order of the headings
INTITULES = {
    "jo-budget-subv-denrees": ("Staple foodstuffs", "#1f4e79"),
    "jo-budget-subv-denrees-carburants": ("Foodstuffs and fuels", "#c55a11"),
    "jo-budget-subv-fourrage": ("Fodder", "#548235"),
    "jo-budget-subv-ble-fourrage": ("Wheat and fodder", "#7f6000"),
    "jo-budget-subv-produits": ("Goods", "#7030a0"),
}
DEPENSES, PIB = "jo-budget-depenses-publiques", "jo-pib-courant"
SERIE = "jo-subv-produits-intitules"


def _lire(serie: str) -> dict[int, float]:
    with (CACHE / f"{serie}.csv").open(encoding="utf-8") as f:
        return {int(r["periode"]): float(r["valeur"]) for r in csv.DictReader(f) if r["valeur"]}


def series() -> pd.DataFrame:
    dep, pib = _lire(DEPENSES), _lire(PIB)
    lignes = []
    for sid, (libelle, _) in INTITULES.items():
        for annee, v in sorted(_lire(sid).items()):
            if not PREMIERE <= annee <= DERNIERE or v == 0:
                continue
            lignes.append({
                "year": annee, "heading": libelle, "jd_current": round(v, 1),
                "pct_expenditure": round(100 * v / dep[annee], 2),
                "pct_gdp": round(100 * v / pib[annee], 2),
            })
    return pd.DataFrame(lignes)


def onglets(fig_id: str | None = None) -> None:
    """Rich component (every published figure has its Data and Sources tabs).

    To be called in a chunk `#| output: asis` labelled `fig-sub-goods-headings`."""
    from ppg_core import figtools_riche as fr

    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")
    fr.register_provenance(
        SERIE,
        titre="Subsidies on goods, headings of table 6 of the budget laws, actual, 2008-2024",
        source_ligne=("Budget laws (General Budget Department), table 6, actual printed two years "
                      "later; general expenditure, actual of the same laws; GDP at current "
                      "prices, Department of Statistics (base 2023)."),
        caveats=("Shares are calculated, not observed. Headings are not linked; none is "
                 "printed for 2019-2020."),
        sources_detail=[{"nom": f"{lib}: budget laws, table 6, actual"}
                        for lib, _c in INTITULES.values()]
        + [{"nom": "General expenditure: budget laws, actual"},
           {"nom": "GDP at current prices: Department of Statistics, national accounts databank "
                   "(base 2023)"}],
        unite="% of general expenditure; % of GDP; million JD, current (data)",
        perimetre=("Subsidy on goods only: excludes the fuel cash compensation (2012-2014), the "
                   "cash support of articles 255-256 (2018-2020) and electricity and water."))
    df = series()
    fr.figure_tabs(
        _tracer(df), df, SERIE, slug="goods-headings", nominal=False, fig_id=fig_id,
        caption=("Subsidies on goods by heading of the budget laws, actual, 2008-2024: % of "
                 "general expenditure and % of GDP"),
        colonnes_table={"year": "Year", "heading": "Heading", "jd_current": "Million JD, current",
                        "pct_expenditure": "% of general expenditure", "pct_gdp": "% of GDP"},
        generated="{{< meta date >}}")


def _tracer(df: pd.DataFrame):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.2))
    for libelle, couleur in INTITULES.values():
        # one row per year, empty where the heading is not printed: no line across a gap
        d = (df[df["heading"] == libelle].set_index("year")
             .reindex(range(PREMIERE, DERNIERE + 1)).reset_index())
        for ax, y in ((ax1, "pct_expenditure"), (ax2, "pct_gdp")):
            ax.plot(d["year"], d[y], marker="o", color=couleur, label=libelle)
    ax1.set_ylabel("% of general expenditure")
    ax2.set_ylabel("% of GDP")
    for ax in (ax1, ax2):
        ax.set_ylim(0, None)
        ax.set_xlim(PREMIERE - 0.6, DERNIERE + 0.6)
        ax.set_xticks(range(PREMIERE, DERNIERE + 1, 2))
        ax.spines[["top", "right"]].set_visible(False)
    ax1.legend(frameon=False, fontsize=8, loc="upper right")
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    print(series().to_string(index=False))
