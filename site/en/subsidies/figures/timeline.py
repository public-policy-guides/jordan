"""Frise « price subsidies, turning points and budget headings, 1988-2026 » (rule 27e).

The chapter cell only calls `onglets()`; the events, the spans and the provenance live here.

Two families of marks, both read, nothing calculated:
- the steps of the scheme (`dispositifs/subsidies.yml`), one lane per component (food, fuel,
  electricity). Marker size follows the reach of the step (rupture, candidate rupture, step,
  adjustment); a filled marker is a step read in an official text (`verifie`), a hollow one a step
  whose text is not seen (`annonce`). The five turning points of the chapter
  (1988-89, 1996, February 2008, November 2012, 2018) are the ruptures and candidate ruptures of
  the scheme file (portee « rupture » or left empty): solid line for a rupture, dashed for a
  candidate.
- the years for which the budget laws print an actual under each heading (`data/seriescache`, the
  series of tbl-sub-goods, of the fuel compensation and of the cash support): one bar per run of
  consecutive years. An actual for year Y covers [Y, Y + 1).

    from figures import timeline
    timeline.onglets()     # rich component (Chart / Data / Sources), chunk `output: asis`
    timeline.evenements()  # DataFrame of the figure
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
from ppg_core import style  # noqa: E402

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
CACHE = RACINE / "data" / "seriescache"
DISPOSITIF = RACINE / "dispositifs" / "subsidies.yml"
DEBUT, FIN = 1988, 2026
SERIE = "subsidies-timeline"

# lanes, top to bottom: (key, label)
COULOIRS = [
    ("food", "Food and bread"),
    ("fuel", "Fuel"),
    ("electricity", "Electricity"),
    ("goods", "Goods heading\n(budget, actual)"),
    ("cash", "Cash instead of\nsubsidy (actual)"),
]
COULEUR = {"food": "#548235", "fuel": "#c55a11", "electricity": "#1f4e79"}
# short labels of the steps: abridged from their `nature` in the scheme file, no other fact
COURT = {
    "food-1988": "open-ended food subsidies",
    "food-1990": "rationing",
    "food-1994": "means tests",
    "food-1996": "prices to cost, NAF payments",
    "food-2018": "art. 253 cut, cash support",
    "food-2020": "bread support, phase 3",
    "food-2021": "wheat and fodder",
    "food-2024": "strategic food, then goods",
    "fuel-2005": "stepped price rises",
    "fuel-2008": "automatic pass-through",
    "fuel-2011": "prices frozen",
    "fuel-2012": "subsidy removed, except LPG",
    "fuel-2012-transfer": "cash transfer to families",
    "fuel-2013": "monthly adjustment resumes",
    "fuel-2019-tax": "fixed special tax",
    "fuel-2019-pricing": "pricing regulation, committee",
    "electricity-2015": "regulator renamed (EMRC)",
    "electricity-2016": "tariff adjustment mechanism",
    "electricity-2017": "monthly fuel clause",
    "electricity-2022": "subsidised tariff for registered households",
}
# label position of each mark: (level, alignment); level ±1 or ±2 above/below the lane,
# alignment "l" (text starts at the mark) or "r" (text ends at it). Chosen by eye, no data.
POSITION = {
    "food-1988": (2, "l"), "food-1990": (-1, "l"), "food-1994": (1, "l"),
    "food-1996": (-1, "l"), "food-2018": (1, "r"), "food-2020": (-1, "r"),
    "food-2021": (1, "l"), "food-2024": (-1, "l"),
    "fuel-2005": (1, "r"), "fuel-2008": (-1, "r"), "fuel-2011": (1, "l"),
    "fuel-2012": (-1, "l"), "fuel-2013": (2, "l"), "fuel-2012-transfer": (-2, "l"),
    "fuel-2019-tax": (1, "l"), "fuel-2019-pricing": (-1, "l"),
    "electricity-2015": (1, "l"), "electricity-2016": (-1, "l"),
    "electricity-2017": (2, "l"), "electricity-2022": (1, "r"),
    "jo-budget-subv-denrees:2007": (2, "r"), "jo-budget-subv-denrees-carburants:2009": (1, "l"),
    "jo-budget-subv-denrees:2013": (-1, "l"), "jo-budget-subv-fourrage:2018": (1, "l"),
    "jo-budget-subv-ble-fourrage:2021": (2, "l"), "jo-budget-subv-produits:2023": (-1, "l"),
    "jo-budget-compensation-carburants:2012": (1, "l"),
    "jo-budget-filet-social-nominatif:2018": (-1, "l"),
    "jo-budget-filet-social-global:2019": (1, "l"),
}
TAILLE = {"rupture": 120, None: 120, "etape": 55, "ajustement": 30}
PORTEE = {"rupture": "rupture", None: "candidate rupture", "etape": "step",
          "ajustement": "adjustment"}
# budget headings: series id -> (lane, label, colour); labels as in tbl-sub-goods
INTITULES = {
    "jo-budget-subv-denrees": ("goods", "Staple foodstuffs", "#1f4e79"),
    "jo-budget-subv-denrees-carburants": ("goods", "Foodstuffs and fuels", "#c55a11"),
    "jo-budget-subv-fourrage": ("goods", "Fodder", "#548235"),
    "jo-budget-subv-ble-fourrage": ("goods", "Wheat and fodder", "#7f6000"),
    "jo-budget-subv-produits": ("goods", "Goods", "#7030a0"),
    "jo-budget-compensation-carburants": ("cash", "Fuel compensation", "#c55a11"),
    "jo-budget-filet-social-nominatif": ("cash", "Cash support (art. 255)", "#548235"),
    "jo-budget-filet-social-global": ("cash", "Cash support (art. 255-256)", "#548235"),
}


def _annee(date: str) -> float:
    from ppg_core import frise
    d = str(date)
    return frise.abscisse_date({4: d + "-01-01", 7: d + "-01"}.get(len(d), d))


def _annees(serie: str) -> list[int]:
    with (CACHE / f"{serie}.csv").open(encoding="utf-8") as f:
        return sorted(int(r["periode"]) for r in csv.DictReader(f)
                      if r["valeur"] and float(r["valeur"]) != 0)


def _plages(annees: list[int]) -> list[tuple[int, int]]:
    plages: list[tuple[int, int]] = []
    for a in annees:
        if plages and a == plages[-1][1] + 1:
            plages[-1] = (plages[-1][0], a)
        else:
            plages.append((a, a))
    return plages


def evenements() -> pd.DataFrame:
    from ppg_core import dispositif
    disp = dispositif.charger(str(DISPOSITIF))
    lignes = []
    for e in disp.etapes:
        lignes.append({
            "lane": e.regime, "kind": PORTEE[e.portee], "start": str(e.date_effet), "end": "",
            "label": COURT[e.id], "status": "read" if e.statut == "verifie" else "text not seen",
            "evidence": f"step {e.id}"})
    for sid, (couloir, libelle, _c) in INTITULES.items():
        for a, b in _plages(_annees(sid)):
            lignes.append({
                "lane": couloir, "kind": "budget heading", "start": str(a), "end": str(b),
                "label": libelle, "status": "read", "evidence": f"series {sid}"})
    return pd.DataFrame(lignes)


def onglets(fig_id: str | None = None) -> None:
    """Rich component. To be called in a chunk `#| output: asis` labelled `fig-sub-timeline`."""
    from ppg_core import figtools_riche as fr

    fr.set_lang_resolver(lambda: "en")
    fr.set_entete_figdata("Figure data, generated on {stamp}", label_series="series")
    fr.register_provenance(
        SERIE,
        titre="Price subsidies: steps of the scheme and budget headings, 1988-2026",
        source_ligne=("Steps: the scheme file of the chapter (texts and secondary sources cited "
                      "in the sections); headings: budget laws (General Budget Department), "
                      "table 6 and articles 253, 255 and 256, actual printed two years later."),
        caveats=("Hollow markers: steps whose Jordanian text is not seen (known from the IMF, "
                 "another secondary source or a budget law only). Bars: years with a non-zero "
                 "actual; no budget heading before 2007 in the series, and no actual after "
                 "2024."),
        sources_detail=[{"nom": "Steps: texts and secondary sources cited in the chapter"}]
        + [{"nom": f"{lib}: budget laws, actual"} for _l, lib, _c in INTITULES.values()],
        unite="dates of effect; years with an actual",
        perimetre=("Subsidies on food, fuel and electricity; cash lines that replaced a subsidy "
                   "(fuel compensation 2012-2014, cash support 2018-2020). Water is not shown."))
    df = evenements()
    fr.figure_tabs(
        _tracer(df), df, SERIE, slug="timeline", nominal=False, fig_id=fig_id,
        caption=("Price subsidies, 1988-2026: steps of the scheme by component and years with "
                 "an actual under each budget heading"),
        colonnes_table={"lane": "Lane", "kind": "Kind", "start": "From", "end": "To",
                        "label": "What", "status": "Status"},
        generated="{{< meta date >}}")


def _cle(r) -> str:
    ev = r["evidence"]
    genre, ident = ev.split(" ", 1)
    return ident if genre == "step" else f"{ident}:{r['start']}"


def _etiquette(ax, x: float, y: float, r) -> None:
    niveau, aligne = POSITION.get(_cle(r), (1, "l"))
    dx = 0.25 if aligne == "l" else -0.25
    ax.text(x + dx, y + 0.2 * niveau, r["label"], fontsize=6.5, color="0.15",
            ha="left" if aligne == "l" else "right", va="center")


def _tracer(df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 5.4))
    y = {k: len(COULOIRS) - 1 - i for i, (k, _l) in enumerate(COULOIRS)}
    # turning points: ruptures (solid) and candidate ruptures (dashed)
    for _i, r in df[df["kind"].isin(["rupture", "candidate rupture"])].iterrows():
        x = _annee(r["start"])
        ax.axvline(x, color=style.GRIS_REPERE, lw=0.9, ls="-" if r["kind"] == "rupture" else "--",
                   zorder=0)
        ax.text(x - 0.15, -0.62, f"{r['start'][:7]}", rotation=90, fontsize=7,
                ha="right", va="bottom", color=style.GRIS_TEXTE)
    # steps
    for couloir in COULEUR:
        d = df[(df["lane"] == couloir) & (df["kind"] != "budget heading")].reset_index(drop=True)
        for _j, r in d.iterrows():
            x = _annee(r["start"])
            plein = r["status"] == "read"
            ax.scatter(x, y[couloir], s=TAILLE[{v: k for k, v in PORTEE.items()}[r["kind"]]],
                       color=COULEUR[couloir] if plein else "white",
                       edgecolor=COULEUR[couloir], lw=1.3, zorder=3)
            _etiquette(ax, x, y[couloir], r)
    # budget headings
    couleurs = {lib: c for _l, lib, c in INTITULES.values()}
    for _j, r in df[df["kind"] == "budget heading"].iterrows():
        a, b = int(r["start"]), int(r["end"])
        ax.barh(y[r["lane"]], b + 1 - a, left=a, height=0.28, color=couleurs[r["label"]],
                alpha=0.85, edgecolor="white")
        _etiquette(ax, a - 0.2 if POSITION.get(_cle(r), (1, "l"))[1] == "l" else a + 0.25,
                   y[r["lane"]], r)
    ax.set_yticks([y[k] for k, _l in COULOIRS], [lab for _k, lab in COULOIRS], fontsize=8)
    ax.set_ylim(-0.7, len(COULOIRS) - 0.45)
    ax.set_xlim(DEBUT - 0.5, FIN + 1)
    ax.set_xticks(range(DEBUT, FIN + 1, 2))
    ax.tick_params(axis="x", labelsize=7, rotation=90)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    print(evenements().to_string(index=False))
    _tracer(evenements()).savefig("/tmp/timeline.png", dpi=130)
