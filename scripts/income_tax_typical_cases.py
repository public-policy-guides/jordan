"""Illustrative typical cases of the personal income tax, law in force from 1 January 2020.

Reproduces the calculations of docs/notes/income-tax-research-note-2026-12-22.md, § 3, and
prints the Markdown table tbl-it-typical-cases of site/en/income-tax/_income_tax.qmd.
Simulations, not data. Hypotheses (from the note): the wage or the pension is the only income;
no deduction other than the art. 9 exemptions; employee's Social Security contribution not
deducted; taxable income rounded down to the dinar (art. 11 E); for a pensioner the first
2,500 JD of the gross monthly pension (art. 4 A.14) are exempt before the art. 9 exemptions.

Usage: uv run python scripts/income_tax_typical_cases.py
"""

from decimal import ROUND_HALF_UP, Decimal
import math
from pathlib import Path

DISPOSITIF = Path(__file__).resolve().parents[1] / "dispositifs" / "income-tax.yml"
DATE = "2020-01-01"


def parametre(pid: str, date: str = DATE):
    """Value of a parameter of dispositifs/income-tax.yml in force at `date` (ISO)."""
    from ppg_core.dispositif import charger
    valeurs = charger(DISPOSITIF).parametre(pid).valeurs
    return valeurs[max(d for d in valeurs if d <= date)]


# Art. 11 A.1 of Law 34/2014 as replaced by Law 38/2018: (upper limit, rate), from the dispositif.
_SEUILS = parametre("bareme_ir")
SCHEDULE = [(nxt[0], rate) for (_, rate), nxt in zip(_SEUILS, _SEUILS[1:])] \
    + [(math.inf, _SEUILS[-1][1])]
PERSONAL = parametre("exoneration_personnelle")            # art. 9 A.1, 2020 onwards
DEPENDANTS = parametre("exoneration_personnes_a_charge")   # art. 9 A.2, whatever their number
EXPENSES = parametre("deduction_frais_adulte")             # art. 9 A.3 a-c, per person
CEILING = parametre("plafond_exonerations")                # art. 9 B.1
PENSION_EXEMPT_YEAR = 2_500 * 12   # art. 4 A.14
INCOMES = [12_000, 24_000, 60_000]


def tax(taxable: float) -> float:
    taxable = max(0, math.floor(taxable))
    due, lower = 0.0, 0
    for upper, rate in SCHEDULE:
        due += rate * max(0, min(taxable, upper) - lower)
        lower = upper
    return due


HOUSEHOLDS = [
    # label, art. 9 exemptions, pension?
    ("Single wage earner", PERSONAL, False),
    ("Single wage earner, with invoices", PERSONAL + EXPENSES, False),
    ("One-earner couple, two children", PERSONAL + DEPENDANTS, False),
    ("One-earner couple, two children, with invoices",
     min(CEILING, PERSONAL + DEPENDANTS + 4 * EXPENSES), False),
    ("Single pensioner", PERSONAL, True),
    ("Pensioner, breadwinner", PERSONAL + DEPENDANTS, True),
]


def tax_household(gross: float, exemptions: float, pension: bool) -> float:
    """Tax due on a gross wage or pension, under the hypotheses of the module docstring."""
    base = max(0, gross - PENSION_EXEMPT_YEAR) if pension else gross
    return tax(base - exemptions)


def pct(t: float, y: float) -> str:
    return str(Decimal(str(100 * t / y)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def main() -> None:
    head = ["Household", "Exemptions of art. 9<br>(JD)"]
    for y in INCOMES:
        head += [f"Tax, {y:,} JD<br>(JD)", f"Average rate, {y:,} JD<br>(%)"]
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for label, exemptions, pension in HOUSEHOLDS:
        row = [label, f"{exemptions:,}"]
        for y in INCOMES:
            t = tax_household(y, exemptions, pension)
            row += [f"{t:,.0f}", pct(t, y)]
        print("| " + " | ".join(row) + " |")


if __name__ == "__main__":
    main()
