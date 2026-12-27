"""Vue par opération des comptes nationaux, édition anglaise (volume framework).

Lit `plan-macro.yml` (socle.plan) et écrit `site/en/framework/_gen/fw-operations.md` : une ligne
par rattachement, groupée par opération, avec les secteurs qui versent et qui reçoivent et le lien
vers le domicile du dispositif.

Pourquoi pas `socle.plan.vue_par_operation_md` : ses en-têtes sont en français, ses liens partent
de la racine de l'édition (non d'un volume) et elle imprime le code SCN, qu'aucune page publiée ne
montre (agent comptable-national). Report au backlog : paramètres `langue`, `prefixe_liens` et
`codes` dans le socle, puis retrait de ce script.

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


def rendu() -> str:
    p = socle_plan.charger(RACINE / "plan-macro.yml")
    sect = p.secteurs

    def secteurs(ids: list[str]) -> str:
        return ", ".join(sect.get(s, s) for s in ids) or "not allocated to sectors"

    lignes = ["| Transaction | Scheme | Account | Paid by | Received by |",
              "|---|---|---|---|---|"]
    for _code, rs in socle_plan.par_operation(p).items():
        mots = next((r.libelle_operation for r in rs if r.libelle_operation), "")
        for i, r in enumerate(rs):
            op = mots[:1].upper() + mots[1:] if i == 0 else ""
            href = r.href()
            nom = f"[{r.nom()}](../{href})" if href else r.nom()
            lignes.append(f"| {op} | {nom} | {COMPTES.get(r.compte or '', '')} | "
                          f"{secteurs(r.secteur_verse)} | {secteurs(r.secteur_recoit)} |")
    return ("<!-- Engendré par scripts/vue_operations.py depuis plan-macro.yml : ne pas éditer. -->\n\n"
            + "\n".join(lignes)
            + "\n\n: The schemes of the guide by national accounts transaction: classification "
              "by the guide under the 2008 SNA, not published by the Department of Statistics "
              "{#tbl-fw-operations}\n")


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
