"""Figure « who is covered, what is paid in and out », Social Security Corporation (rule 27e).

The chapter cell only calls `onglets()`; the series, the ratios and the provenance live here.

People (left panel): compulsorily insured persons active at the end of the year and pensioners
of the Corporation, cumulative at the end of the year, as written in the text of the annual
reports of the Corporation (read in the text layer, NFKC, 2026-12-23). Establishments covered
are given in the data table only.

Money (right panel): contributions to the old-age, disability and death insurance and
recurring pensions paid, in million current JD, from the table « revenue, expenditure and
insurance surplus » of two reports: table 56 of the report for 2019 (years 2015-2019) and table
55 of the report for 2024 (years 2020-2024). Each figure is read, none is summed. They are
aggregates: never in constant dinars (rule « nature → enrichissement » of the socle); the figure
shows them as a share of GDP at current prices (series jo-pib-courant, base 2023). The share is
a calculated value.

    from figures import coverage
    coverage.onglets()       # rich component (Chart / Data / Sources), chunk `output: asis`
    coverage.figure()        # matplotlib figure; writes figdata/coverage.csv
    coverage.series()        # DataFrame of the figure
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
PIB = RACINE / "data" / "seriescache" / "jo-pib-courant.csv"

# year: (compulsorily insured active, establishments active, pensioners cumulative, source)
EFFECTIFS = {
    2017: (1_215_576, 51_279, 209_157, "annual report 2017, pp. 12, 14 and 21"),
    2018: (1_235_752, 52_854, 225_987, "annual report 2018, pp. 15, 17 and 24"),
    2019: (1_274_660, 54_806, 242_181, "annual report 2019, pp. 22, 24 and 31"),
    2020: (1_253_826, 61_822, 260_051, "annual report 2020, pp. 20, 22 and 29"),
    2021: (1_320_852, 64_872, 278_170, "annual report 2021, pp. 17, 20 and 27"),
    2022: (1_386_783, 68_413, 298_443, "annual report 2022, pp. 11, 13 and 17"),
    2023: (1_422_709, 69_789, 325_944, "annual report 2023, pp. 29, 32 and 40"),
    2024: (1_458_737, 70_396, 359_459, "annual report 2024, pp. 23, 26 and 34"),
}

# year: (old-age, disability and death contributions, recurring pensions), million JD, source
FINANCES = {
    2015: (1_048.700, 733.901, "annual report 2019, table 56, p. 93"),
    2016: (1_186.580, 818.400, "annual report 2019, table 56, p. 93"),
    2017: (1_332.227, 909.383, "annual report 2019, table 56, p. 93"),
    2018: (1_421.809, 1_019.561, "annual report 2019, table 56, p. 93"),
    2019: (1_499.462, 1_144.233, "annual report 2019, table 56, p. 93"),
    2020: (1_499.69, 1_283.28, "annual report 2024, table 55, p. 110"),
    2021: (1_590.30, 1_403.73, "annual report 2024, table 55, p. 110"),
    2022: (1_769.12, 1_521.28, "annual report 2024, table 55, p. 110"),
    2023: (1_804.34, 1_659.91, "annual report 2024, table 55, p. 110"),
    2024: (1_874.38, 1_830.69, "annual report 2024, table 55, p. 110"),
}

ANNEES = range(2015, 2025)
FIGDATA = ICI.parent / "figdata" / "coverage.csv"
SERIE = "ssc-coverage"


def _pib() -> dict[int, float]:
    df = pd.read_csv(PIB)
    return {int(p): float(v) for p, v in zip(df["periode"], df["valeur"])}


def series() -> pd.DataFrame:
    pib = _pib()
    lignes = []
    for annee in ANNEES:
        actifs, etab, retraites, src_eff = EFFECTIFS.get(annee, (None, None, None, None))
        cotis, pensions, src_fin = FINANCES[annee]
        sources = [s for s in (src_eff, src_fin) if s]
        lignes.append({
            "year": annee, "insured_active": actifs, "establishments": etab,
            "pensioners": retraites, "contributions_mjd": cotis, "pensions_mjd": pensions,
            "gdp_mjd": pib.get(annee),
            "contributions_pct_gdp": round(100 * cotis / pib[annee], 2) if annee in pib else None,
            "pensions_pct_gdp": round(100 * pensions / pib[annee], 2) if annee in pib else None,
            "source": "Social Security Corporation, " + "; ".join(dict.fromkeys(sources))
                      + "; GDP: DoS national accounts databank, table 1 (base 2023)"})
    return pd.DataFrame(lignes)


def ecrire_figdata(df: pd.DataFrame) -> Path:
    FIGDATA.parent.mkdir(exist_ok=True)
    with FIGDATA.open("w", encoding="utf-8") as f:
        f.write("# Social Security Corporation: insured persons, pensioners, contributions and "
                "pensions.\n# Shares of GDP: calculated values (current JD over GDP at current "
                "prices, base 2023).\n")
        df.to_csv(f, index=False)
    return FIGDATA


def figure():
    df = series()
    ecrire_figdata(df)
    return _tracer(df)


def onglets(fig_id: str | None = None) -> None:
    """Rich component (rule: every published figure has its Data and Sources tabs).

    Provenance declared here (`register_provenance`), not in catalog.yml. To be called in a
    chunk `#| output: asis` labelled `fig-ss-coverage`."""
    from ppg_core import figtools_riche as fr

    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")
    fr.register_provenance(
        SERIE,
        titre=("Social Security Corporation: insured persons and pensioners, 2017-2024; "
               "contributions and pensions, 2015-2024"),
        source_ligne=("Social Security Corporation, annual reports 2017 to 2024; Department of "
                      "Statistics, national accounts databank (GDP)."),
        caveats=("Shares of GDP: calculated values (contributions or pensions in current JD "
                 "over GDP at current prices, base 2023), not published by the Corporation. "
                 "Years 2015-2019 from table 56 of the report for 2019, years 2020-2024 from "
                 "table 55 of the report for 2024."),
        sources_detail=[{"nom": f"Social Security Corporation, {s}"} for s in dict.fromkeys(
            [v[-1] for v in EFFECTIFS.values()] + [v[-1] for v in FINANCES.values()])],
        unite="persons (thousands); per cent of GDP",
        perimetre=("Insured persons: compulsorily covered and active at the end of the year "
                   "(voluntary members excluded). Pensioners: all pensions of the Corporation "
                   "in payment, cumulative at the end of the year. Contributions: old-age, "
                   "disability and death insurance only (work injury, maternity and voluntary "
                   "contributions excluded). Pensions: recurring pensions."))
    df = series()
    fig = _tracer(df)
    fr.figure_tabs(
        fig, df, SERIE, slug="coverage", nominal=False, fig_id=fig_id,
        caption=("Social Security Corporation: compulsorily insured persons and pensioners, "
                 "2017-2024 (thousands); old-age, disability and death contributions and "
                 "recurring pensions, 2015-2024 (per cent of GDP)"),
        colonnes_table={"year": "Year", "insured_active": "Insured, compulsory, active",
                        "establishments": "Establishments, active",
                        "pensioners": "Pensioners, cumulative",
                        "contributions_mjd": "Old-age, disability and death contributions, "
                                             "million JD",
                        "pensions_mjd": "Recurring pensions, million JD",
                        "gdp_mjd": "GDP, million JD",
                        "contributions_pct_gdp": "Contributions, % of GDP",
                        "pensions_pct_gdp": "Pensions, % of GDP"},
        generated="{{< meta date >}}")


def _tracer(df: pd.DataFrame):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.2))
    eff = df.dropna(subset=["insured_active"])
    ax1.plot(eff["year"], eff["insured_active"] / 1e3, marker="o", color="#1f4e79",
             label="Insured, compulsory, active")
    ax1.plot(eff["year"], eff["pensioners"] / 1e3, marker="s", linestyle="--",
             color="#c55a11", label="Pensioners, cumulative")
    ax1.set_ylim(0, 1600)
    ax1.set_ylabel("Thousands, end of year")
    ax2.plot(df["year"], df["contributions_pct_gdp"], marker="o", color="#1f4e79",
             label="Old-age, disability and death contributions")
    ax2.plot(df["year"], df["pensions_pct_gdp"], marker="s", linestyle="--", color="#c55a11",
             label="Recurring pensions")
    ax2.set_ylim(0, 6)
    ax2.set_ylabel("Per cent of GDP")
    for ax in (ax1, ax2):
        ax.set_xlim(2014.6, 2024.4)
        ax.set_xticks(range(2015, 2025, 1))
        ax.tick_params(axis="x", labelsize=8)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, loc="lower right", fontsize=8)
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    print(series().to_string(index=False))
