# Dette publique, fins d'année 2020 et 2021 (rapports semestriels du MoF)

Millions de JD. Script : `scripts/series_dette.py` (fonction `rapport_semestriel`).

## Source et pages
Les rapports semestriels ne donnent que le solde de **fin juin** ; le solde de **fin d'année** précédente est
imprimé en comparatif (« مقابل … في نهاية عام »). Fin 2020 vient du rapport 2021 (PDF p. 12, p. 11 imprimée),
fin 2021 du rapport 2022 (PDF p. 10, p. 9 imprimée). Section « المديونية الخارجية والداخلية » (la couche texte
2021 abîme le titre : page repérée par SSIF + intitulés dette extérieure/intérieure).

| fin d'année | total | extérieure | intérieure | contrôle |
|---|---|---|---|---|
| 2020 | 26 499,3 | 13 715,2 | 12 784 | somme 26 499,2 : dans l'arrondi |
| 2021 | 28 763,1 | 15 137,5 | 13 625,6 | somme 28 763,1 : exacte (lu à l'image, voir ci-dessous) |

**Correction (2026-12-24)** : l'« incohérence » de fin 2021 était un défaut de la couche texte, pas de la
publication. Sur l'image de la p. 10 du rapport 2022, fin 2021 = 28 763,1 (total), 13 625,6 (intérieure),
15 137,5 (extérieure) ; fin juin 2022 = 29 160,3, 13 898,8, 15 261,6 ; parts 88,4 %, 89,5 %, 46,3 %, 47,1 %,
42,2 %, 42,4 %. La couche texte de cette page substitue 4→5, 6→1, 8→9 (substitution non inversible) :
`scripts/series_dette.py` garde les valeurs lues à l'image (`LU_A_L_IMAGE`) et vérifie qu'elles redonnent la
couche texte par cette substitution. Fin 2020 (rapport 2021, p. 12) relue à l'image : conforme.

## Périmètre
- Rapports 2021/2022 : « hors SSIF » (« بعد استثناء ما يحمله صندوق استثمار أموال الضمان الاجتماعي »),
  extérieur « موازنة ومكفول ». Mêmes mots que le tableau 34.
- Recoupement : comparatifs fin 2023 du rapport 2024 = tableau 34 (extérieur 18 207,9, intérieur 14 081,4,
  total 32 289,3) ; fin 2024 du rapport 2025 = tableau 34 (19 335, 14 843,4, 34 178,4). **Fin 2022** : le rapport
  2022 est de juin et ne l'imprime pas ; fin 2022 n'est donc recoupée que par le tableau 34. Les points
  2020-2021 sont raccordés à la série `*-mof`.
- **Découverte : la série CBJ (1990-2019) n'est PAS hors SSIF.** Le rapport 2020 donne fin 2019 : extérieur
  hors SSIF 11 970,4 contre 12 338,2 « avec » (= valeur CBJ 2019) ; dette intérieure de l'administration
  centrale 19 073,5 à fin juin 2020 (+1 335,5 depuis fin 2019 → 17 738,0 ≈ CBJ 17 738,1, brute) ; total
  central fin 2019 : 23 958,5 hors SSIF, 30 076,2 avec. Le docstring ancien (« même périmètre ») était faux :
  CBJ = avec SSIF, MoF = hors SSIF (écart extérieur 2019 : 367,8). **Ne pas raccorder CBJ et MoF** (rupture à
  2019/2020). Le recoupement 2019 par le rapport 2019 est impossible : il est « avec » SSIF (juin 2019 :
  extérieur 12 404,3, fin 2018 12 087,5 = CBJ 2018).
- Fin 2019 hors SSIF (rapport 2020 : total 23 958,5, extérieur 11 970,4) n'est pas écrit : intérieur
  hors SSIF non imprimé (il serait calculé : 11 988,1).

## Réserves
Valeurs tirées de paragraphes de texte, non d'un tableau ; sondées sur les pages citées (nombres lus par
regex sur le premier/second montant avant « مليون »).
