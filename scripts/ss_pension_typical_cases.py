"""Illustrative old-age pensions for typical careers, Social Security Law No. 1 of 2014.

Prints the Markdown table tbl-ss-pension-cases of site/en/social-security/_social_security.qmd,
following docs/notes/social-security-research-note-2026-12-22.md, § 2-3, and the plan
docs/notes/social-security-social-security-plan-2026-12-22.yml (section "pensions").
Simulations, not data. Hypotheses: old-age pension at the legal age (art. 62 a), W = monthly
average of the last 36 contributory wages (art. 62 b), n = years of contribution, no dependant
(the base of the 12 % dependant increase is not settled by the texts read), 40 JD added on award
(art. 89 b), cap of art. 91 a (pension, increases included, at most W) applied, before any
annual indexation (art. 90) and without the minimum pension (art. 89 a, value not sourced).

Usage: uv run python scripts/ss_pension_typical_cases.py
"""

from decimal import ROUND_HALF_UP, Decimal

THRESHOLD = 1_500          # art. 62 b: first tranche of the average wage (JD)
RATE_LOW = Decimal("0.025")   # art. 62 b: accrual per year on the first 1,500 JD
RATE_HIGH = Decimal("0.02")   # art. 62 b: accrual per year above 1,500 JD
AWARD_INCREASE = 40        # art. 89 b: added on award (JD)
WAGES = [500, 1_000, 1_500, 2_000, 3_000]   # W, JD per month (3,000 = statutory ceiling, art. 20 a)
YEARS = [15, 25, 35]       # 15 years = 180 contributions, the minimum of art. 62 a


def pension(w: int, n: int) -> tuple[Decimal, bool]:
    """Monthly pension in JD and whether the cap of art. 91 a binds."""
    w_d = Decimal(w)
    base = n * (RATE_LOW * min(w_d, THRESHOLD) + RATE_HIGH * max(w_d - THRESHOLD, 0))
    total = base + AWARD_INCREASE
    capped = total > w_d
    return (min(total, w_d), capped)


def fmt(x: Decimal) -> str:
    return f"{x.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP):,}"


def main() -> None:
    head = ["Average wage W<br>(JD per month)"]
    for n in YEARS:
        head += [f"Pension, {n} years<br>(JD per month)", f"Pension / W, {n} years<br>(%)"]
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    any_cap = False
    for w in WAGES:
        row = [f"{w:,}"]
        for n in YEARS:
            p, capped = pension(w, n)
            any_cap |= capped
            row += [fmt(p) + (" (cap)" if capped else ""), fmt(100 * p / w)]
        print("| " + " | ".join(row) + " |")
    if not any_cap:
        print("\n<!-- cap of art. 91 a not reached in this grid -->")


if __name__ == "__main__":
    main()
