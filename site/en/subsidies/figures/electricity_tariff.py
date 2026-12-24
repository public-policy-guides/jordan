"""Figure « household electricity tariff, 2016-2022 » (fig-sub-electricity-households).

The chapter cell only calls `onglets()`; the schedules and the calculation live here.

Schedules: the household retail tariff of the Energy and Minerals Regulatory Commission, read in
its bilingual brochure (emrc-retail-tariff-2022): the schedule of seven blocks in force from
1 January 2016 to 31 March 2022 (table of p. 16) and the two schedules of 1 April 2022, subsidised
and unsubsidised (§ 6, pp. 6-7); the fixed cash subsidy of the subsidised households (§ 6, p. 8).
Rates in fils per kWh; the rate of each block applies to the kWh consumed within it
(`socle.bareme.montant_du`).

Calculated values: the bill of the month, before the fuel adjustment clause and the minimum
monthly bill, and the average price per kWh (bill / consumption). The subsidised schedule is
also shown net of the fixed cash subsidy (2.50 JD for 51-200 kWh, 2.00 JD for 201-600 kWh).

    from figures import electricity_tariff
    electricity_tariff.onglets()   # rich component, chunk `output: asis`
    electricity_tariff.series()    # DataFrame of the figure
"""
from __future__ import annotations

import sys

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from ppg_core.bareme import montant_du  # noqa: E402

SERIE = "emrc-household-tariff"
KWH_MAX = 1500

# [(threshold in kWh, rate in fils per kWh)]: the block starts above the threshold.
BAREMES = {
    "y2016": [(0, 33), (160, 72), (300, 86), (500, 114), (600, 158), (750, 188), (1000, 265)],
    "subsidised": [(0, 50), (300, 100), (600, 200)],
    "unsubsidised": [(0, 120), (1000, 150)],
}
LIBELLES = {
    "y2016": "1 Jan. 2016 - 31 Mar. 2022",
    "subsidised": "Subsidised, from 1 Apr. 2022",
    "unsubsidised": "Unsubsidised, from 1 Apr. 2022",
    "subsidised_net": "Subsidised, net of the fixed cash subsidy",
}
COULEURS = {"y2016": "#7f7f7f", "subsidised": "#548235", "unsubsidised": "#c55a11",
            "subsidised_net": "#548235"}
# Fixed cash subsidy (fils a month) by band of monthly consumption (kWh, bounds included).
SUBVENTION_FIXE = [(51, 200, 2500), (201, 600, 2000)]


def subvention_fixe(kwh: float) -> float:
    for bas, haut, montant in SUBVENTION_FIXE:
        if bas <= kwh <= haut:
            return montant
    return 0.0


def facture(cle: str, kwh: float) -> float:
    """Bill of the month in fils, before the fuel adjustment clause and the minimum bill."""
    if cle == "subsidised_net":
        return montant_du(BAREMES["subsidised"], kwh) - subvention_fixe(kwh)
    return montant_du(BAREMES[cle], kwh)


def _taux(cle: str, kwh: float) -> float:
    bareme = BAREMES[cle]
    return [t for s, t in bareme if kwh > s][-1]


def series(pas: int = 10) -> pd.DataFrame:
    seuils = {s for b in BAREMES.values() for s, _t in b if s} | {50, 51, 200, 201, 600, 601}
    points = sorted(set(range(pas, KWH_MAX + 1, pas)) | seuils)
    lignes = []
    for x in points:
        ligne = {"kwh": x}
        for cle in BAREMES:
            ligne[f"{cle}_rate"] = _taux(cle, x)
        for cle in LIBELLES:
            f = facture(cle, x)
            ligne[f"{cle}_bill"] = round(f / 1000, 3)
            ligne[f"{cle}_avg"] = round(f / x, 1)
        lignes.append(ligne)
    df = pd.DataFrame(lignes)
    df["source"] = ("Energy and Minerals Regulatory Commission, retail tariff (brochure of 2022); "
                    "bills and average prices: calculated values")
    return df


def _tracer(df: pd.DataFrame, grandeur: str):
    fig, ax = plt.subplots(figsize=(8.5, 4.3))
    fin = 1.0  # kWh: dense grid for the curves
    xs = [x * fin for x in range(1, KWH_MAX + 1)]
    for cle, lib in LIBELLES.items():
        ys = [facture(cle, x) / (x if grandeur == "avg" else 1000) for x in xs]
        net = cle == "subsidised_net"
        ax.plot(xs, ys, color=COULEURS[cle], lw=1.4 if net else 2.2,
                ls=(0, (4, 3)) if net else "-", label=lib)
    if grandeur == "avg":
        for cle in BAREMES:
            b = BAREMES[cle]
            sx = [s for s, _t in b] + [KWH_MAX]
            sy = [t for _s, t in b]
            ax.step(sx, sy + [sy[-1]], where="post", color=COULEURS[cle], lw=0.8, alpha=0.5)
        ax.set_ylabel("Fils per kWh (thin steps: rate of the block)")
    else:
        ax.set_ylabel("JD a month")
    ax.set_xlabel("Monthly consumption (kWh)")
    ax.set_xlim(0, KWH_MAX)
    ax.set_ylim(0, None)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def onglets(fig_id: str | None = None) -> None:
    """Rich component: Average price / Monthly bill / Data / Sources."""
    from ppg_core import figtools_riche as fr

    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")
    fr.register_provenance(
        SERIE,
        titre="Household electricity tariff, 2016-2022",
        source_ligne=("Energy and Minerals Regulatory Commission, « التعريفة الكهربائية (تعريفة "
                      "التجزئة) / Electricity Tariff (Retail Tariff) », brochure, table p. 16 and "
                      "§ 6, pp. 6-8."),
        caveats=("Bills and average prices are calculated values, before the fuel adjustment "
                 "clause and the minimum monthly bill; the rate of each block applies to the kWh "
                 "consumed within that block."),
        sources_detail=[{"nom": "Energy and Minerals Regulatory Commission, retail tariff in "
                                "force from 1 April 2022 (bilingual brochure)"}],
        unite="fils per kWh; JD a month",
        perimetre=("Households; schedule of 1 January 2016 - 31 March 2022, subsidised and "
                   "unsubsidised schedules of 1 April 2022."))
    df = series()
    colonnes = {"kwh": "Monthly consumption (kWh)"}
    for cle, lib in LIBELLES.items():
        if cle in BAREMES:
            colonnes[f"{cle}_rate"] = f"{lib}: rate of the block (fils/kWh)"
        colonnes[f"{cle}_avg"] = f"{lib}: average price (fils/kWh)"
        colonnes[f"{cle}_bill"] = f"{lib}: bill (JD)"
    vue_prix = _tracer(df, "avg")
    # Denominator rule: an administered tariff, published in nominal fils per kWh; read in
    # constant dinars it would no longer be the tariff in force (decision of 2026-12-23).
    vue_prix.denominateur_exempt = ("administered tariff, published in nominal fils per kWh; "
                                    "a constant-price reading would not be the tariff in force")
    fr.figure_tabs(
        [("Average price per kWh", vue_prix), ("Monthly bill", _tracer(df, "bill"))],
        df, SERIE, slug="electricity-tariff", nominal=False, fig_id=fig_id,
        caption=("Household electricity tariff: rate of the block and average price per kWh, "
                 "by monthly consumption, schedules of 2016 and 2022 (fils per kWh)"),
        colonnes_table=colonnes, generated="{{< meta date >}}")


if __name__ == "__main__":
    d = series(100)
    print(d[["kwh"] + [c for c in d.columns if c.endswith("_avg")]].to_string(index=False))
