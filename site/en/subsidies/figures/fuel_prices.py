"""Figure « retail fuel prices, 2008-2026 » (fig-sub-fuel-prices).

The chapter cell only calls `onglets()`; the series and the deflation live here.

Prices: the five monthly series of the Ministry of Energy and Mineral Resources written by
`scripts/series_memr_fuel.py` into data/seriescache (gasoline 90 and 95, diesel, kerosene in fils
a litre; cylinder of liquefied petroleum gas of 12.5 kg in JD). The value of a month is the price
in force on its 1st; changes within a month are not drawn (list in the catalog caveat).

Constant view: prices are unit amounts, so they are also shown in constant fils (JD) of 2025,
deflated by the annual consumer price index (jo-ipc, 2018 = 100): price × CPI 2025 / CPI of the
year. Calculated values; months of 2026 are not deflated (no annual index for 2026).

    from figures import fuel_prices
    fuel_prices.onglets()     # rich component, chunk `output: asis` labelled fig-sub-fuel-prices
    fuel_prices.series()      # DataFrame of the figure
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
RACINE = ICI.parents[3]
CACHE = RACINE / "data" / "seriescache"
IPC = CACHE / "jo-ipc.csv"
BASE = 2025
SERIE = "memr-fuel-prices"

# column -> (series id, label, colour, line style)
SERIES = {
    "gasoline_90": ("memr-prix-essence-90", "Gasoline 90", "#1f4e79", "-"),
    "gasoline_95": ("memr-prix-essence-95", "Gasoline 95", "#5b9bd5", "-"),
    "diesel": ("memr-prix-diesel", "Diesel", "#c55a11", "-"),
    "kerosene": ("memr-prix-kerosene", "Kerosene", "#7f6000", "--"),
    "lpg_cylinder": ("memr-prix-gpl-12kg", "LPG cylinder, 12.5 kg", "#548235", "-"),
}
LITRE = ("gasoline_90", "gasoline_95", "diesel", "kerosene")


def _ipc() -> dict[int, float]:
    df = pd.read_csv(IPC)
    return {int(p): float(v) for p, v in zip(df["periode"], df["valeur"])}


def series() -> pd.DataFrame:
    df = None
    for col, (sid, *_r) in SERIES.items():
        s = pd.read_csv(CACHE / f"{sid}.csv", usecols=["periode", "valeur"]).rename(
            columns={"valeur": col})
        df = s if df is None else df.merge(s, on="periode", how="outer")
    df = df.rename(columns={"periode": "month"}).sort_values("month").reset_index(drop=True)
    ipc = _ipc()
    annee = df["month"].str[:4].astype(int)
    facteur = annee.map(lambda a: ipc[BASE] / ipc[a] if a in ipc else None)
    for col in SERIES:
        df[f"{col}_const{BASE}"] = (df[col] * facteur).round(2 if col == "lpg_cylinder" else 0)
    df["source"] = ("Ministry of Energy and Mineral Resources, domestic retail prices of fuels, "
                    "annual tables; constant prices: calculated with the consumer price index "
                    "(jo-ipc)")
    return df


def _tracer(df: pd.DataFrame, suffixe: str = "", titre_y: str = "Fils a litre",
            titre_y2: str = "JD a cylinder"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 4.2),
                                   gridspec_kw={"width_ratios": [2.2, 1]})
    x = pd.to_datetime(df["month"] + "-01")
    for col in LITRE:
        _sid, lib, coul, trait = SERIES[col]
        ax1.step(x, df[col + suffixe], where="post", color=coul, linestyle=trait, label=lib,
                 linewidth=1.3)
    _sid, lib, coul, trait = SERIES["lpg_cylinder"]
    ax2.step(x, df["lpg_cylinder" + suffixe], where="post", color=coul, label=lib, linewidth=1.5)
    ax1.set_ylabel(titre_y)
    ax2.set_ylabel(titre_y2)
    ax1.set_ylim(0, None)
    ax2.set_ylim(0, None)
    ax1.legend(frameon=False, fontsize=8, loc="lower right")
    ax2.legend(frameon=False, fontsize=8, loc="lower right")
    import matplotlib.dates as mdates
    ax2.xaxis.set_major_locator(mdates.YearLocator(6))
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    for ax in (ax1, ax2):
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(axis="x", labelsize=8)
    fig.tight_layout()
    return fig


def onglets(fig_id: str | None = None) -> None:
    """Rich component: Chart (current and constant prices) / Data / Sources."""
    from ppg_core import figtools_riche as fr

    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")
    fr.register_provenance(
        SERIE,
        titre="Retail prices of fuels, monthly, 2008-2026",
        source_ligne=("Ministry of Energy and Mineral Resources, « أسعار البيع المحلية للمحروقات "
                      "بأنواعها », one table a year, 2008-2026; consumer price index: Central "
                      "Bank of Jordan and Department of Statistics (jo-ipc)."),
        caveats=("Price in force on the 1st of each month; changes within a month not drawn. "
                 "Constant prices of 2025: calculated values (annual consumer price index, "
                 "2018 = 100), not shown for 2026."),
        sources_detail=[{"nom": "Ministry of Energy and Mineral Resources, domestic retail "
                                "prices of fuels, annual tables 2008-2026",
                         "url": "https://memr.gov.jo/AR/List/أسعار_البيع_المحلية_للمحروقات_بأنواعها"},
                        {"nom": "Consumer price index, all items (2018 = 100), series jo-ipc"}],
        unite="fils a litre; JD a cylinder",
        perimetre=("Gasoline 90 and 95, diesel, kerosene; cylinder of liquefied petroleum gas of "
                   "12.5 kg. Series memr-prix-essence-90, -essence-95, -diesel, -kerosene, "
                   "-gpl-12kg."))
    df = series()
    courant = _tracer(df)
    const = _tracer(df.dropna(subset=[f"gasoline_90_const{BASE}"]), suffixe=f"_const{BASE}",
                    titre_y=f"Fils of {BASE} a litre", titre_y2=f"JD of {BASE} a cylinder")
    colonnes = {"month": "Month"}
    for col, (_sid, lib, *_r) in SERIES.items():
        unite = "JD" if col == "lpg_cylinder" else "fils/l"
        colonnes[col] = f"{lib} ({unite})"
        colonnes[f"{col}_const{BASE}"] = f"{lib} ({unite} of {BASE})"
    fr.figure_tabs(
        [("Current prices", courant), (f"Constant prices of {BASE}", const)], df,
        SERIE, slug="fuel-prices", nominal=False,
        fig_id=fig_id,
        caption=("Retail prices of fuels set by the Fuel Pricing Committee, monthly, "
                 "2008-2026 (fils a litre; JD for the 12.5 kg cylinder of liquefied "
                 "petroleum gas)"),
        colonnes_table=colonnes, generated="{{< meta date >}}")


if __name__ == "__main__":
    print(series().tail(14).to_string(index=False))
