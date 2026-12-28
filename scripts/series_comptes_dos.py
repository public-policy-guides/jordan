"""Comptes annuels DoS (PX-Web, tables 1-3 courant, 6-8 constant 2023) -> cache + contrôles.
Entrées : CSV bruts du dépôt de sources jordan (corpus/national-sources/dos-pxweb-comptes-annuels-tableN-activites-en.csv).
Sorties : data/seriescache/jo.dos_branches_{courant,constant}.csv ; data/diagnostics/jo-dos-comptes-controles.csv.
Aucune valeur calculée n'est écrite : P.1, P.2, B.1g, D.21-D.31 et B.1*g sont lus ; les identités sont contrôlées."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "projets/public-policy-guides/core/src"))
from ppg_core import cache

RAW = Path.home() / "data/policy-guides-sources/jordan/corpus/national-sources"
ICI = Path(__file__).resolve().parent.parent
CODES = "A B C D E F G H I J K L M N O P Q R S T".split()
TOT = {1: "Gross Domestic Product", 2: "Gross Output at Current Prices", 3: "Intermediate Consumption",
       6: None, 7: None, 8: None}

def lire(n):
    rows = list(csv.reader((RAW / f"dos-pxweb-comptes-annuels-table{n}-activites-en.csv").open(encoding="utf-8")))
    ann = [a.lstrip("*") for a in rows[0][1:]]
    prov = [a.startswith("*") for a in rows[0][1:]]
    return ann, prov, [(r[0].strip(), [float(x) if x not in ("", "..") else None for x in r[1:]]) for r in rows[1:]]

def main():
    out, ctl = {}, []
    for jeu, (t_va, t_p1, t_p2, base) in {"courant": (1, 2, 3, "2023 (prix courants)"), "constant": (6, 7, 8, "2023 = 100 (prix constants)")}.items():
        ann, prov, va = lire(t_va); _, _, p1 = lire(t_p1); _, _, p2 = lire(t_p2)
        assert len(va) == 23 and len(p1) == 21 and len(p2) == 21, (len(va), len(p1), len(p2))
        lignes = []
        src = f"DoS, PX-Web NationalAccount/Yearly, tables {t_va}, {t_p1}, {t_p2}"
        def add(op, lib, vals, code, p=prov):
            for i, a in enumerate(ann):
                if vals[i] is not None:
                    lignes.append(dict(periode=a, valeur=vals[i], base=base + (" ; provisoire" if p[i] else ""), source=src,
                                       operation_scn=op, branche_isic4=code, libelle_dos=lib))
        for k, c in enumerate(CODES):
            add("B.1g", va[k][0], va[k][1], c); add("P.1", p1[k][0], p1[k][1], c); add("P.2", p2[k][0], p2[k][1], c)
        add("B.1g", va[20][0], va[20][1], "TOTAL"); add("D.21-D.31", va[21][0], va[21][1], "TOTAL")
        add("B.1*g", va[22][0], va[22][1], "TOTAL"); add("P.1", p1[20][0], p1[20][1], "TOTAL"); add("P.2", p2[20][0], p2[20][1], "TOTAL")
        out[jeu] = lignes
        n = len(ann)
        def chk(nom, i, ecart, tol):
            ctl.append(dict(jeu=jeu, controle=nom, annee=ann[i], ecart=round(ecart, 3), tolerance=tol, ok=abs(ecart) <= tol + 1e-9))
        for i in range(n):
            chk("somme 20 branches B.1g = total B.1g", i, sum(va[k][1][i] for k in range(20)) - va[20][1][i], 0.005 * 21)
            chk("B.1g + D.21-D.31 = B.1*g (PIB)", i, va[20][1][i] + va[21][1][i] - va[22][1][i], 0.005 * 3)
            chk("somme 20 branches P.1 = total P.1", i, sum(p1[k][1][i] for k in range(20)) - p1[20][1][i], 0.005 * 21)
            chk("somme 20 branches P.2 = total P.2", i, sum(p2[k][1][i] for k in range(20)) - p2[20][1][i], 0.005 * 21)
            chk("P.1 - P.2 = B.1g (total)", i, p1[20][1][i] - p2[20][1][i] - va[20][1][i], 0.005 * 3)
            for k in range(20):
                chk(f"P.1 - P.2 = B.1g branche {CODES[k]}", i, p1[k][1][i] - p2[k][1][i] - va[k][1][i], 0.005 * 3)
    d = ICI / "data/diagnostics"; d.mkdir(parents=True, exist_ok=True)
    with (d / "jo-dos-comptes-controles.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ctl[0])); w.writeheader(); w.writerows(ctl)
    for jeu, l in out.items():
        p = ICI / "data/seriescache" / f"jo.dos_branches_{jeu}.csv"
        with p.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(l[0])); w.writeheader(); w.writerows(l)
    bad = [c for c in ctl if not c["ok"]]
    print(f"contrôles {len(ctl)}, hors tolérance {len(bad)}")
    from collections import Counter
    for (j, c), v in Counter((b["jeu"], b["controle"].split(" branche")[0]) for b in bad).items(): print(" ", j, c, v)

main()
