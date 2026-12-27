"""Vue par opération des comptes nationaux, édition anglaise (volume framework).

Lit `plan-macro.yml` (socle.plan) et écrit `site/en/framework/_gen/fw-operations.md` : une ligne
par rattachement, groupée par opération, avec les secteurs qui versent et qui reçoivent et le lien
vers le domicile du dispositif.

Appelle `socle.plan.vue_par_operation_md` (core#308) : en-têtes anglais, liens depuis un volume,
sans code SCN (aucune page publiée ne montre de code d'opération).

    uv run python scripts/vue_operations.py [--check]
"""

from __future__ import annotations

import sys
from pathlib import Path

from ppg_core import plan as socle_plan

RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "site/en/framework/_gen/fw-operations.md"

# Compte du gabarit sequence-comptes → libellé anglais (SCN 2008, ch. 7 et 8).
COMPTES = {
    "revenus_primaires": "allocation of primary income",
    "distribution_secondaire": "secondary distribution of income",
}
LEGENDE = ("The schemes of the guide by national accounts transaction: classification by the guide "
           "under the 2008 SNA, not published by the Department of Statistics")


def rendu() -> str:
    p = socle_plan.charger(RACINE / "plan-macro.yml")
    table = socle_plan.vue_par_operation_md(
        p, lang="en", link_prefix="../", codes=False, account_column=True, capitalize=True,
        account_names=COMPTES, labels={"no_sector": "not allocated to sectors"},
        legende=LEGENDE, label="tbl-fw-operations")
    return ("<!-- Engendré par scripts/vue_operations.py depuis plan-macro.yml : ne pas éditer. -->\n\n"
            + table)


def main() -> int:
    texte = rendu()
    if "--check" in sys.argv:
        if not SORTIE.exists() or SORTIE.read_text(encoding="utf-8") != texte:
            print(f"{SORTIE.relative_to(RACINE)} : périmé, relancer scripts/vue_operations.py")
            return 1
        return 0
    SORTIE.write_text(texte, encoding="utf-8")
    print(f"écrit : {SORTIE.relative_to(RACINE)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
