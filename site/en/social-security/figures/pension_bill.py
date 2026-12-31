"""Figure « civil and military pensions paid by the Treasury, 2007-2024 » (fig-ss-pension-bill).

The chapter cell only calls `onglets()`; the series and the ratios live here.

Series: the line « التقاعد والتعويضات » (retirement and compensation) of table 6 of the budget
laws, column « فعلي » (actual, year N-2 of the law N), written by `scripts/series_budget.py`
into data/seriescache/jo-budget-retraites.csv (million current JD). It is an aggregate: shown in
current JD and as a share of GDP (jo-pib-courant, base 2023, from 2008) and of the current
expenditure of the general budget (jo-budget-depenses-courantes, same table 6). The shares are
calculated values. The current expenditure breaks in 2018-2019 (29 public units moved into the
general budget in 2019): the share of current expenditure is drawn in two segments.

    from figures import pension_bill
    pension_bill.onglets()   # rich component, chunk `output: asis`
    pension_bill.series()    # DataFrame of the figure
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from ppg_core import style  # noqa: E402

ICI = Path(__file__).resolve().parent
CACHE = ICI.parents[3] / "data" / "seriescache"
SERIE = "jo-budget-retraites"
RUPTURE = 2018  # last year of the old scope of the general budget


def _lire(sid: str) -> dict[int, float]:
    df = pd.read_csv(CACHE / f"{sid}.csv")
    return {int(p): float(v) for p, v in zip(df["periode"], df["valeur"])}


def series() -> pd.DataFrame:
    ret, pib, dc = _lire(SERIE), _lire("jo-pib-courant"), _lire("jo-budget-depenses-courantes")
    lignes = []
    for a in sorted(ret):
        lignes.append({
            "year": a, "pensions_mjd": round(ret[a], 3),
            "gdp_mjd": pib.get(a), "current_exp_mjd": dc.get(a),
            "pct_gdp": round(100 * ret[a] / pib[a], 2) if a in pib else None,
            "pct_current_exp": round(100 * ret[a] / dc[a], 1) if a in dc else None,
            "source": ("Budget laws, table 6, line « التقاعد والتعويضات » and current expenditure, "
                       "column actual; GDP: DoS national accounts databank, table 1 (base 2023)")})
    return pd.DataFrame(lignes)


def _tracer(df: pd.DataFrame):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.2))
    ax1.plot(df["year"], df["pensions_mjd"], marker="o", color="#1f4e79")
    ax1.set_ylim(0, None)
    ax1.set_ylabel("Million JD, current prices")
    g = df.dropna(subset=["pct_gdp"])
    l1 = ax2.plot(g["year"], g["pct_gdp"], marker="o", color="#1f4e79", label="Share of GDP (left)")
    ax3 = ax2.twinx()
    l2 = []
    for seg in (df[df["year"] <= RUPTURE], df[df["year"] > RUPTURE]):
        l2 += ax3.plot(seg["year"], seg["pct_current_exp"], marker="s", ls="--", color="#c55a11",
                       label=("Share of current expenditure (right)"
                              if seg["year"].min() < RUPTURE else None))
    ax2.axvline(RUPTURE + 0.5, color=style.GRIS_REPERE, lw=0.8, ls=":")
    ax2.set_ylim(0, None)
    ax3.set_ylim(0, None)
    ax2.set_ylabel("Share of GDP (%)", color="#1f4e79")
    ax3.set_ylabel("Share of current expenditure (%)", color="#c55a11")
    ax3.spines[["top"]].set_visible(False)
    lignes = l1 + [x for x in l2 if not x.get_label().startswith("_")]
    ax2.legend(lignes, [x.get_label() for x in lignes], frameon=False, fontsize=8,
               loc="center right")
    for ax in (ax1, ax2):
        ax.set_xticks(range(2008, 2025, 4))
        ax.tick_params(axis="x", labelsize=8)
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def onglets(fig_id: str | None = None) -> None:
    from ppg_core import figtools_riche as fr

    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")
    fr.register_provenance(
        SERIE,
        titre="Retirement and compensation, civil and military pensions paid by the Treasury, 2007-2024",
        source_ligne=("General Budget Department, budget laws 2009-2026, table 6 « خلاصة الموازنة "
                      "العامة », line « التقاعد والتعويضات », column actual; Department of "
                      "Statistics, national accounts databank (GDP)."),
        caveats=("Shares are calculated values. The current expenditure of the general budget "
                 "breaks in 2018-2019 (29 public units moved into the budget in 2019): the share "
                 "of current expenditure is not linked across the break. The line is not split "
                 "between civil and military schemes."),
        sources_detail=[{"nom": "General Budget Department, budget laws 2009-2026, table 6",
                         "url": "https://www.gbd.gov.jo"},
                        {"nom": "Department of Statistics, national accounts databank, table 1 "
                                "(base 2023)"}],
        unite="million JD; per cent",
        perimetre="Line « التقاعد والتعويضات » of the general budget, actual, years 2007-2024.")
    df = series()
    fr.figure_tabs(
        _tracer(df), df, SERIE, slug="pension-bill", nominal=False, fig_id=fig_id,
        caption=("Civil and military pensions paid by the Treasury, line « retirement and "
                 "compensation » of the budget laws, 2007-2024 (million JD; per cent of GDP and "
                 "of current expenditure)"),
        colonnes_table={"year": "Year", "pensions_mjd": "Retirement and compensation, million JD",
                        "gdp_mjd": "GDP, million JD",
                        "current_exp_mjd": "Current expenditure, million JD",
                        "pct_gdp": "Share of GDP (%)",
                        "pct_current_exp": "Share of current expenditure (%)"},
        generated="{{< meta date >}}")


if __name__ == "__main__":
    print(series().drop(columns="source").to_string(index=False))
