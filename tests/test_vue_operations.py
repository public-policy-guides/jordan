"""La vue par opération (site/en/framework/_gen/fw-operations.md) suit plan-macro.yml."""
from __future__ import annotations

import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "scripts"))

import vue_operations  # noqa: E402


def test_vue_a_jour():
    assert vue_operations.SORTIE.read_text(encoding="utf-8") == vue_operations.rendu(), \
        "relancer : uv run python scripts/vue_operations.py"


def test_aucun_code_scn_publie():
    # aucune page publiée ne montre de code d'opération (D.51, D.211…)
    import re
    assert not re.search(r"\bD\.\d", vue_operations.rendu())


def test_chaque_rattachement_a_ses_secteurs():
    from ppg_core import plan as socle_plan
    p = socle_plan.charger(RACINE / "plan-macro.yml")
    for r in p.rattachements:
        assert r.compte and r.cote and r.secteur_recoit, r.ref
