"""FMI GFS_SOO, Jordanie, secteur S13 (administrations publiques), annuel, monnaie nationale -> cache + contrôles.
Entrée : jordan/corpus/national-sources/imf-gfs-soo-s13-jor-annuel-xdc-en.csv (dépôt de sources jordan). OBS_VALUE en JD, ramené en millions de JD.
Valeurs lues, rien d'imputé ; année absente = pas de ligne."""
import csv, sys
from pathlib import Path
RAW = Path.home() / "data/policy-guides-sources/jordan/corpus/national-sources/imf-gfs-soo-s13-jor-annuel-xdc-en.csv"
ICI = Path(__file__).resolve().parent.parent
# code GFS : (libellé, code SCN 2008 approchant ou "")
CODES = {"G1_T": ("Revenue", "P.11+D.2+D.4+D.5+D.61+D.7+D.9 (approx.)"), "G11_T": ("Taxes", "D.2+D.5 (approx.)"),
         "G12_T": ("Social contributions", "D.61"), "G13_T": ("Grants (revenue)", "D.7"), "G14_T": ("Other revenue", ""),
         "G2_T": ("Expense", ""), "G21_T": ("Compensation of employees", "D.1"), "G22_T": ("Use of goods and services", "P.2 (approx.)"),
         "G24_T": ("Interest", "D.41"), "G25_T": ("Subsidies", "D.3"), "G26_T": ("Grants (expense)", "D.7"),
         "G27_T": ("Social benefits", "D.62+D.632 (approx.)"), "G28_T": ("Other expense", ""),
         "G2M_T": ("Expenditure (expense + net investment in nonfinancial assets)", ""),
         "G31_A_T": ("Net investment in nonfinancial assets", "P.5-K.1 (approx.)"),
         "GGOB_T": ("Gross operating balance", "B.8g (approx.)"), "GNLB_T": ("Net lending/borrowing", "B.9"),
         "GPB_T": ("Primary net lending/borrowing", "")}
r = list(csv.DictReader(RAW.open(encoding="utf-8")))
v = {}
for x in r:
    if x["SECTOR"] == "S13" and x["INDICATOR"] in CODES and x["OBS_VALUE"] != "" and x["UNIT"] == "XDC" and x["TYPE_OF_TRANSFORMATION"] == "XDC":
        v[(x["INDICATOR"], x["TIME_PERIOD"])] = round(float(x["OBS_VALUE"]) / 1e6, 3)
src = "FMI, GFS Statement of Operations (IMF.STA:GFS_SOO), api.imf.org, S13, annuel, monnaie nationale"
lignes = [dict(periode=a, valeur=val, base="GFS (MSFP 2014), comptabilité de caisse ou mixte selon FMI (BASES_OF_RECORDING=CA)", source=src,
               code_gfs=c.removesuffix("_T"), operation_scn=CODES[c][1], libelle=CODES[c][0]) for (c, a), val in sorted(v.items(), key=lambda t: (t[0][1], t[0][0]))]
p = ICI / "data/seriescache/jo.fmi_gfs_s13.csv"
with p.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(lignes[0])); w.writeheader(); w.writerows(lignes)
ctl, ann = [], sorted({a for (_, a) in v})
g = lambda c, a: v.get((c, a))
for a in ann:
    def chk(n, e, t): ctl.append(dict(controle=n, annee=a, ecart=round(e, 3), tolerance=t, ok=abs(e) <= t + 1e-9))
    if all(g(c, a) is not None for c in ("G1_T", "G11_T", "G12_T", "G13_T", "G14_T")):
        chk("G1 = G11+G12+G13+G14", g("G1_T", a) - sum(g(c, a) for c in ("G11_T", "G12_T", "G13_T", "G14_T")), 0.05 * 5)
    if all(g(c, a) is not None for c in ("G2_T", "G21_T", "G22_T", "G24_T", "G25_T", "G26_T", "G27_T", "G28_T")):
        chk("G2 = G21+G22+G24+G25+G26+G27+G28 (G23 absent)", g("G2_T", a) - sum(g(c, a) for c in ("G21_T", "G22_T", "G24_T", "G25_T", "G26_T", "G27_T", "G28_T")), 0.05 * 8)
    if g("G1_T", a) is not None and g("G2_T", a) is not None and g("GGOB_T", a) is not None:
        chk("G1 - G2 = GGOB", g("G1_T", a) - g("G2_T", a) - g("GGOB_T", a), 0.05 * 3)
    if g("G1_T", a) is not None and g("G2M_T", a) is not None and g("GNLB_T", a) is not None:
        chk("G1 - G2M = GNLB", g("G1_T", a) - g("G2M_T", a) - g("GNLB_T", a), 0.05 * 3)
    if g("G2M_T", a) is not None and g("G2_T", a) is not None and g("G31_A_T", a) is not None:
        chk("G2M - G2 = G31", g("G2M_T", a) - g("G2_T", a) - g("G31_A_T", a), 0.05 * 3)
    if g("GPB_T", a) is not None and g("GNLB_T", a) is not None and g("G24_T", a) is not None:
        chk("GNLB + intérêts = GPB", g("GNLB_T", a) + g("G24_T", a) - g("GPB_T", a), 0.05 * 3)
d = ICI / "data/diagnostics"; d.mkdir(parents=True, exist_ok=True)
with (d / "jo-fmi-gfs-s13-controles.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(ctl[0])); w.writeheader(); w.writerows(ctl)
bad = [c for c in ctl if not c["ok"]]
print(f"{len(lignes)} valeurs, années {ann}; contrôles {len(ctl)}, hors tolérance {len(bad)}")
for c in bad: print(" ", c["controle"], c["annee"], c["ecart"])
