# Groupe 26 (dépenses courantes) : la chute de 2018 à 2019 expliquée (2026-12-24)

Recherche bornée accordée par l'humain (« go », point 3 du backlog, l. ~1373), corpus seul. Deux sous-agents
`chercheur-sources` (sonnet, environ 1 min chacun ; aucun n'a reçu « [handoff-auto] » : le correctif de
`handoff-auto.ts` fonctionne). Les chiffres décisifs ont été revus à l'image par la session principale.

## Question

Le groupe 26 « الدعم / المنح » des dépenses courantes (`jo-budget-eco-g26`, même grandeur que `jo-budget-soutien-unites`)
tombe de 122,5 M JD (réalisé 2018, loi 2020) à 21,1 M JD (réalisé 2019, loi 2021). Son seul article est le 263,
« الدعم لوحدات حكومية عامة ». NB : ces articles appartiennent au tableau des dépenses **courantes** (tableau 15) ; dans
le tableau des dépenses en capital, le groupe 26 n'a que l'article 509 (voir `series_budget_capital.py`).

## Résultat : effet de périmètre, vérifié

1. **L'article 263 est le soutien courant de l'État aux unités.** Loi des budgets des unités 2019
   (`gbd-loi-budget-unites-2019-tableaux-ar.pdf`, tableau 17 « الدعم الحكومي الجاري والرأسمالي للسنوات 2017 - 2021
   موزعاً حسب الوحدة », p. 20, milliers de JD, **vu à l'image**), ligne « المجموع », colonne « جاري » :

   | Colonne | Tableau 17 (unités) | Art. 263 (loi 2019, tableau 15, p. 24) |
   |---|---|---|
   | réalisé 2017 | 109 963 | 109 963 |
   | estimé 2018 | 128 000 | 128 000 |
   | réestimé 2018 | 118 378 | 118 378 |
   | estimé 2019 | 21 463 | 21 463 |

   Égalité exacte dans les quatre colonnes (art. 263 lu en couche texte, et déjà relevé dans
   `budget-research-note.md` § 4).

2. **Décomposition de la baisse** (réestimé 2018 → estimé 2019, tableau 17, vu à l'image) : −96 915 =
   −95 606 (unités de la liste de l'art. 18, loi 1/2019) − 1 517 (الصندوق الوطني لدعم الحركة الشبابية والرياضية, 8138,
   à 0 en 2019, raison non lue) − 103 (radio-télévision 17 587 → 17 484) − 109 (cour constitutionnelle 1 762 → 1 653)
   + 420 (commission électorale 1 906 → 2 326). Principaux bénéficiaires parmi les 29 (réestimé 2018) : Awqaf 68 381,
   formation professionnelle 9 776, commission de l'intégrité 3 402, Fonds d'aide nationale 3 010, énergie atomique
   3 024. Dix des 29 unités n'ont aucune ligne au tableau 17 (régulateurs à recettes propres, etc.).

3. **Côté budget général** : le tableau 10 de la loi 2019 (`gbd-loi-budget-2019-tableaux-ar.pdf`, p. 15-16, en dinars,
   **vu à l'image**) compte exactement 29 chapitres à 0 en 2018 (estimé et réestimé) et non nuls en estimé 2019 :
   15 p. 15 (1603-1605, 1803, 2003, 2004, 2202, 2502, 2602, 2702-2705, 2802, 2803) et 14 p. 16 (2902, 2903, 3104-3106,
   3202, 3203, 3302, 3402, 3501, 3601, 3701, 3801, 3901). Ce sont les 29 unités de l'art. 18. Leur dépense courante
   estimée 2019 : 177,8 M JD (somme du dépôt), dont Awqaf 72,96 M et hôpital Prince Hamzah 21,66 M.

Lecture : le transfert aux unités disparaît parce que celles-ci sont désormais des chapitres du budget général ; leur
dépense apparaît dans leurs chapitres (et non plus sous le groupe 26). L'égalité 263 = tableau 17 est un fait lu ; le
mot « effet de périmètre » est la lecture du dépôt, que le texte ne formule pas.

## Autres points de la consigne

- **Article 272** : « مساعدات اجتماعية » (groupe 27). Loi 2019 p. 24 (milliers de JD) : estimé 2018 224 975,
  réestimé 2018 224 700, estimé 2019 284 828 ; loi 2020 p. 25 : réalisé 2018 210 568 258 JD. Couche texte. Ce qui
  entre dans 272 n'est pas dit (hausse de 2019 compatible avec l'entrée du Fonds d'aide nationale, non démontrée :
  le chapitre 2802 du Fonds ne porte que 3,1 M en 2019).
- **Article 271** « التقاعد والتعويضات » = ligne « التقاعد والتعويضات » du tableau 6 de la même loi : 1 321 000
  (2018) et 1 370 000 (2019) milliers de JD dans les deux tableaux (loi 2019 p. 8 et p. 24, couche texte). Le chapitre
  le dit déjà en renvoyant au volume sécurité sociale.
- **Discours du budget 2019** : absent du corpus (seul `gbd-discours-budget-2027-ar.pdf`) ; non nécessaire, la
  question est tranchée par les tableaux.

## Reports et lacunes

- Article 263 et article 272 lus en couche texte seulement (l'égalité tombe juste ; image non faite).
- Soutien au fonds de la jeunesse (8138) mis à 0 en 2019 : raison non cherchée.
- Réalisé 2018 du soutien par unité non imprimé dans les lois des unités 2018-2019 (seuls estimé et réestimé) ;
  le réalisé 2018 de 263 (122,5 M) vient de la loi 2020.
- Contenu de 272 avant et après 2019 : non tranché.
