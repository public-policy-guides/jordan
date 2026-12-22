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

# Art. 11 A.1 of Law 34/2014 as replaced by Law 38/2018: (upper limit, rate).
SCHEDULE = [(5_000, 0.05), (10_000, 0.10), (15_000, 0.15), (20_000, 0.20),
            (1_000_000, 0.25), (math.inf, 0.30)]
PERSONAL = 9_000          # art. 9 A.1, 2020 onwards
DEPENDANTS = 9_000        # art. 9 A.2, 2020 onwards, whatever their number
EXPENSES = 1_000          # art. 9 A.3 a-c, per person (children: 3,000 at most)
CEILING = 23_000          # art. 9 B.1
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
            base = max(0, y - PENSION_EXEMPT_YEAR) if pension else y
            t = tax(base - exemptions)
            row += [f"{t:,.0f}", pct(t, y)]
        print("| " + " | ".join(row) + " |")


if __name__ == "__main__":
    main()
