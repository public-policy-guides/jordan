# Fiche du plan : chapitre « Corporate income tax » (volume corporate-tax)

Architecte, 2026-12-23. Plan structuré : `corporate-tax-plan.yml`. Cible :
`site/en/corporate-tax/_corporate_tax.qmd`. Seule source factuelle : `corporate-tax-research-note.md`
(et ses compléments). Classement porté par `dispositifs/corporate-tax.yml`, mis à jour (`portee`, `rupture_de`,
`regime`, `avant`/`apres`). Aucun fait ajouté. `ppg-scaffold --plan … --output /tmp/cit-x.qmd` passe sans
avertissement : 34 emplacements de prose, 8 blocs.

**Préalable (hors plan)** : le volume `corporate-tax` n'existe pas dans `structure-en.yml`. Il faut l'ajouter
(partie III ou partie « revenus secondaires » selon le gabarit : D.51, impôts sur le revenu, à côté
d'income-tax). Le rattachement à `plan-macro.yml` reste aussi à poser (backlog).

## 1. Frontière

- **Cœur** : l'impôt sur le revenu des personnes morales prévu par la loi de l'impôt sur le revenu (57/1985,
  28/2009, 34/2014, 38/2018). On y trouve l'assiette, les taux par secteur (art. 11 B), la réduction
  industrielle de 2019-2023 (art. 11 C) et les retenues à la source. La réduction industrielle reste dans le
  cœur : elle fixe le taux d'un secteur du barème général, elle n'aménage pas un régime à part.
- **Secondaires** (trois, chacun dans sa section) :
  1. la **contribution nationale** (38/2018, art. 11 F). C'est un prélèvement distinct, avec sa propre
     affectation (la dette publique) et sa propre ligne budgétaire (art. 1113) ; il s'ajoute au cœur sans le
     modifier ;
  2. les **zones de développement, zones franches et zones moins développées** (30/2014, 38/2018 art. 11 I,
     21/2022). Le régime dépend du lieu d'activité et relève de la loi sur l'investissement, et non de la loi
     de l'impôt ;
  3. l'**ASEZA d'Aqaba** (32/2000). C'est un régime propre, que réservent 34/2014 art. 78 B et 21/2022
     art. 50.
- **Hors chapitre, avec renvoi** : le barème des personnes physiques et la contribution au-delà de
  200 000 JD (art. 11 F.1.f) relèvent du volume income-tax ; la GST de 7 % sur les services consommés en zone
  de développement (21/2022 art. 29 A) relève de sales-tax.
- Pourquoi les zones et l'ASEZA restent dans ce chapitre : elles fixent un taux d'IS (5 %, 10 %, exonération).
  Il n'existe pas de volume « investissement » auquel les rattacher.

## 2. Sections (ordre r. 16) : ce qui est au premier plan, ce qui est replié

| # | Section (ancre) | Ce qu'elle établit | Premier plan | Replié (titre du bloc) |
|---|---|---|---|---|
| 0 | Ouverture + **Overview** (`sec-cit-overview`) | l'IS est fixé par secteur ; quatre ruptures ; poids | tableau des ruptures `tbl-cit-breaks`, à 4 colonnes ; 2 à 4 points ; poids (1 229,7 M JD en 2024) | — |
| 1 | Origins (`sec-cit-origins`) | 1985 : barème des personnes physiques plafonné par catégorie, selon la forme juridique ; l'antécédent n'est pas lu | architecture de 1985 | « Income tax laws applied to companies, 1933-2009: texts, periods of application and Official Gazette reference » |
| 2 | How the tax is calculated (`sec-cit-how-it-works`) | chaîne de liquidation (art. 3-8, 11), formule T = t_s·Y + c_s·Y | tableau court `tbl-cit-rates` (secteur, taux, contribution, **sans colonne de somme**) | sous-section Withholding : taux par loi, 1985-2019 (tableau replié) |
| 3 | The major reforms (`sec-cit-reforms`) | 2009, 2014, 2018 : avant → après | bloc `reformes` (régime général) ; tableau de la loi `tbl-cit-industry` (réductions 2019-2023, **sans colonne de taux effectif**) | « Corporate income tax under the Income Tax Laws, 1985-2019: texts, date of effect and rates by sector » |
| 4 | The law in force (`sec-cit-law-in-force`) | état au **1er janvier 2024** (34/2014 modifiée par 38/2018) ; population : TODO | bloc `etat_du_droit` | — |
| 5 | The national contribution (`sec-cit-contribution`) | née de 38/2018 ; taux de 1 à 7 % du revenu imposable ; affectation à la dette ; extinction (art. 11 G) | mécanisme (renvoi à `tbl-cit-rates`) | — |
| 6 | Development zones, free zones and the least developed areas (`sec-cit-zones`) | 30/2014 → 38/2018 art. 11 I → 21/2022 | `tbl-cit-zones` (lieu, traitement, texte) ; bloc `reformes` (régime zones) | « Income tax in development zones, free zones and the least developed areas, 2014-2023: texts and treatment » ; catégories A-D |
| 7 | The Aqaba Special Economic Zone (`sec-cit-aqaba`) | 5 % du revenu total ; exceptions | prose | « Income tax in the Aqaba Special Economic Zone: Law No. 32 of 2000 and its articles on income tax » |
| 8 | What the tax yields (`sec-cit-yield`) | art. 1112 (2007-2024) et 1113 (2020-2024), en part des recettes fiscales et du PIB | composant riche `tbl-cit-yield` | — ; sous-section « What the preferential regimes cost » (famille des études) |

- Pas de section « comptes » : aucun encadré du pays n'est prévu. On l'ajoutera avec le rattachement D.51.
- Pas de section longue période distincte : la seule source budgétaire est la série 1112. La base CBJ
  n'apporte qu'une phrase de recoupement.
- La base législative est désactivée (`base_legislative: false`), comme pour sales-tax : le dispositif n'a pas
  de paramètres.

## 3. Grandes réformes (cœur)

| Date d'effet | Texte, article | Ce que la loi cherche | Contexte | Avant → après | Ce qui y naît |
|---|---|---|---|---|---|
| 1985 (à la publication) | 57/1985 art. 17 A, C ; JO p. 1411 | objet non relevé | aucune source | antécédent non lu (25/1964) → barème des personnes physiques plafonné à 35-55 % selon la catégorie et la forme juridique | — |
| 1/1/2010 | loi temporaire 28/2009 art. 11 B | objet non relevé | aucune source | plafonds (taux plats 15/25/35 % dans la consolidée, non datés) → 30 / 24 / 14 % | pouvoir d'abaisser les taux (art. 11 C), sans décision lue |
| 1/1/2015 | 34/2014 art. 11 B ; JO p. 7403 | objet non relevé | aucune source | 30/24/14 → 35 / 24 / 14 (industrie) / **20 %** ; électricité et mines passent à 24 % | — (la loi 30/2014 sur l'investissement est de la même année mais distincte : voir § 4) |
| 1/1/2019 | 38/2018 art. 8 (remplace l'art. 11 B, C, F, G, I) ; JO p. 7291-7295 | pour F : affectation « au remboursement de la dette publique » (F.1, mots de la loi) ; sinon objet non relevé | aucune source | industrie de 14 % → 20 % moins une réduction de l'impôt dû (de 25 % à 5 %, 2019-2023) ; pas de contribution → 1 à 7 % | **naissances groupées** : contribution nationale (§ 5) et taux de zone 5/10 % (§ 6), une ligne chacune avec renvoi |

Entre-temps : après 2019, aucune modification des taux de l'art. 11 n'est établie. Une phrase renvoie au
registre.

## 4. Ruptures propres aux dispositifs secondaires

- **Zones** : la loi 30/2014 (art. 5, 11, 14 ; JO p. 6026-6032, lue sur image) est une rupture **à
  confirmer**, faute d'antécédent lu. Seconde lecture possible : une étape d'un régime antérieur des zones,
  non documenté. Hors grande réforme, elle reste dans sa section, et la frise la porte. La loi 21/2022 est
  une **étape** de 30/2014. Elle introduit pourtant un nouveau public (projets employant au moins 250
  Jordaniens) qui pourrait en faire une rupture, mais elle n'est lue que dans la **traduction du ministère**,
  qui n'est pas une édition officielle : elle ne peut pas porter de rupture.
- **ASEZA** : la loi 32/2000 est la naissance du régime. Elle est classée en **étape signalée**, sans
  `rupture_de` : l'article est lu dans une consolidation (portail des douanes), et non dans le JO 4453. Elle
  passera en rupture une fois l'édition officielle vue.
- **Contribution** : sa rupture est 38/2018, et non une rupture propre.

## 5. Classement de chaque texte

| Texte | Classement | Remarque |
|---|---|---|
| Lois de 1933, 50/1951, 12/1954, 25/1964 | registre, **sans rupture** | connues par les fichiers ou par la consolidée (art. 79 A) ; chiffres illisibles |
| Loi temporaire 34/1982 | registre, signalée | connue par **la seule citation** de l'art. 79 A.2 ; aucun fichier |
| 57/1985 | **rupture** (par défaut) | antécédent non lu |
| Modification de 57/1985 (taux 15/25/35 %) | étape de 1985, `annonce` | numéro et date inconnus ; connue par la consolidée seule |
| 32/2000 (ASEZA) | étape signalée (régime Aqaba) | rupture du secondaire en attente du JO |
| 28/2009 temporaire | **rupture** | une seule source ; art. 11 C non suivi d'effet connu |
| 30/2014 investissement | **rupture du secondaire (zones)**, à confirmer | antécédent non lu |
| Règlements des zones moins développées et des zones de développement (2015-2016 ?) | ajustements / textes d'application de 30/2014 | numéros et années non lus |
| 34/2014 | **rupture** | deux lectures possibles : rupture (loi nouvelle, nouvelles catégories à 24 %, taux général de 20 %) ou étape de 2009 (même architecture sectorielle). Je recommande la rupture : la loi est nouvelle et abroge la précédente (art. 79). La revue humaine tranche |
| 38/2018 | **rupture** | deux lectures possibles : loi modificative, donc étape de 2014, ou rupture par le nouveau prélèvement et sa nouvelle affectation. Je recommande la rupture : nouveau financeur et nouvel objectif, dans les mots de l'art. 11 F.1 |
| Règlement 18/2020 (industrie) et règlement de l'art. 11 D | registre, signalés | connus par **l'intitulé seul** (rapport MoF p. 5) ; texte non trouvé |
| 21/2022 | étape de 30/2014 | traduction non officielle |
| Consolidée 2026 (jordanlawyer) | hors classement | non relue |
| Loi GST 25/2009 | **hors sujet** | rien à voir avec l'IR (note § 0.5) |

Le chapitre compte quatre ruptures du cœur, plus une du secondaire des zones. C'est dans la fourchette de
trois à six.

## 6. Figures et tableaux attendus

| Id | Contenu | Série / source | Nature → vue | État |
|---|---|---|---|---|
| `tbl-cit-yield` (composant riche) | art. 1112 de 2007 à 2024, art. 1113 de 2020 à 2024 | `jo-budget-ir-societes`, `jo-budget-contribution-nationale` ; PIB `jo-pib-courant` ; total `jo-budget-recettes-fiscales` | agrégat → part des recettes fiscales et part du PIB (base 2023 : PIB vide en 2007), **pas de dinars constants** | **faisable** (vérifié : le figdata s'engendre). Ensuite : poser `ref: corporate-tax` dans plan-macro, passer au bloc `rendement riche` (marque de la rupture 2018-2019, réformes de 2010, 2015 et 2019 sur la figure) |
| Escalier des taux par secteur, 1985-2024 | banques, groupe à 24 %, industrie, autres | paramètres de taux **à saisir dans le dispositif** (`tableau_valeurs`, `escalier: true`) | taux → aucune vue rapportée | **après travail de données** (saisie des paramètres par étape) |
| `tbl-cit-breaks` | ruptures, 4 colonnes | dispositif / note | — | faisable |
| `tbl-cit-rates` | secteur, taux (11 B), contribution (11 F.1) | note §§ 2 et 4 | taux | faisable ; **sans somme** (le cumul est calculé, non écrit dans la loi) |
| `tbl-cit-industry` | réductions de l'impôt dû, 2019-2023 (tableau de la loi) | note § 3 | taux | faisable ; ne pas montrer de colonne « taux effectif » |
| Retenues par loi (replié) | honoraires, dépôts, non-résidents, prix | note § 6 | taux | faisable |
| `tbl-cit-zones` + catégories A-D (replié) | traitement selon le lieu | note § 7 | taux | faisable |
| Dépenses fiscales IS 2019-2020 (tableau court) | sept lignes, deux années | `mof-depenses-fiscales-ar.pdf`, clé **`mof-tax-expenditures-2022`** (déjà dans sales-tax) | agrégat, famille « études » ; % du PIB donné par la source | **à documenter d'abord** : instantané à verser au cache et au catalogue ; jamais mêlé à l'art. 1112 |

## 7. Ancres de glossaire (ids existants de `glossaire.yml`)

`corporate-income-tax`, `legal-person`, `national-solidarity-contribution` (terme à renommer, voir § 9),
`basic-telecommunications-companies`, `basic-mining-companies`, `financial-intermediaries`,
`financial-leasing`, `industrial-tax-reduction`, `development-zone`, `free-zone`, `registered-institution`,
`less-developed-areas`, `final-tax`, `carried-forward-loss`, `accrual-basis`, `related-persons`,
`investment-council`, `tax-expenditure`, `taxable-income`.
⚠ `glossaire.yml` définit deux fois plusieurs de ces ids (`corporate-income-tax`, `legal-person`,
`carried-forward-loss`, `related-persons`, `development-zone`, `free-zone`, `registered-institution`,
`less-developed-areas`) : une fois vers la ligne 761 (§ 10 de la note), une fois vers la ligne 1571 (passe 1).
Il faut dédoublonner avant la rédaction (passe terminologie ; je n'y ai pas touché).

## 8. Références (clés CSL)

- **Existantes** (`site/en/income-tax/references.json`) : `jo-income-tax-law-1933`,
  `jo-income-tax-law-50-1951`, `jo-income-tax-law-12-1954`, `jo-income-tax-law-25-1964`,
  `jo-income-tax-law-57-1985`, `jo-income-tax-temp-law-28-2009`, `jo-income-tax-law-34-2014`,
  `jo-income-tax-law-38-2018`, `istd-income-tax-law-34-2014-consolidated-ar`,
  `istd-income-tax-law-34-2014-consolidated-en`, `istd-income-tax-law-34-2014-en`, `jo-budget-law-2009` à
  `jo-budget-law-2026`, `cbj-statistical-database-node-103`,
  `jordanlawyer-income-tax-law-34-2014-consolidated-2026` (à citer seulement comme non relue).
- **Existante ailleurs** : `mof-tax-expenditures-2022` (sales-tax), qui désigne le même rapport que la clé
  proposée `mof-tax-expenditures-2019-2020`. Je recommande de réutiliser la clé existante (question à la
  bibliographie).
- **À créer** (proposées en § 9 de la note) : `jo-investment-law-30-2014`,
  `jo-investment-environment-law-21-2022` (URL à remplacer par la traduction du ministère versée,
  `moin-loi-21-2022-…-en.pdf`), `jo-regulation-income-tax-less-developed-areas-44-2016`,
  `jo-regulation-income-tax-development-zones`, `jo-aqaba-special-economic-zone-law-32-2000` (la note doit
  être mise à jour : texte lu, JO 4453 p. 3423), `jo-income-tax-regulation-18-2020` (intitulé seul).

## 9. Points à signaler au rédacteur

1. **20 % et non 22 %** : le taux général de 34/2014 se cite d'après l'arabe (JO p. 7403). L'anglais de
   l'ISTD (p. 17) donne 22 % par erreur ; le dire une fois, en note, et ne jamais citer l'anglais pour cette
   valeur.
2. **Intitulé « national contribution »** : c'est la recommandation de la note (arabe « حساب المساهمة الوطنية »),
   **retenue à défaut de choix humain**. On mentionne une fois l'anglais de l'ISTD (« National Solidarity
   Account »). Le glossaire garde pour l'instant « National solidarity contribution » : un renommage est à
   décider (backlog).
3. **Textes non relus par un arabophone, à marquer `<!-- TODO (relecteur arabophone) -->`** : 38/2018
   art. 11 G (l'extinction porte-t-elle sur tout l'alinéa F, sociétés comprises ?) et 57/1985 art. 17 C.3
   (« sociétés non résidentes » ?). La prose ne tranche pas : « selon le texte arabe, sous réserve de
   confirmation ».
4. La réduction industrielle est une **réduction de l'impôt dû**, et non un taux. Pas de taux de 15 à 19 %
   écrits comme s'ils étaient dans la loi, pas de colonne de taux effectif, pas de somme taux + contribution
   (r. 11b).
5. 21/2022 est lue en traduction ministérielle ; l'ASEZA dans une consolidation ; 30/2014 et les règlements
   ont leur numéro de JO non lu. Le dire en une proposition, sans récit de recherche.
6. Familles de chiffres séparées : budget (art. 1112/1113), base CBJ (une phrase de recoupement), étude MoF
   (dépenses fiscales, sous-section à part).
7. L'article 1113 couvre personnes physiques et sociétés, sans ventilation : ne pas l'attribuer aux seules
   sociétés.

## 10. Questions au documentaliste, désaccords possibles, risques

- **Questions** : antécédent des zones avant 2014 ; JO 4453 (ASEZA) en édition officielle ; texte arabe de
  21/2022 ; règlement 18/2020 et règlement de l'art. 11 D ; modifications de l'IS de 2019 à 2026 ;
  colonne des valeurs 1113 de 2021 et 2023 (100,0 et 125,0, valeurs rondes : réalisé ou estimé ?) ; nombre
  de personnes morales déclarantes ; tout contexte d'époque (exposés des motifs).
- **Désaccords de classement possibles** : 34/2014 (rupture ou étape de 2009) ; 38/2018 (rupture ou étape) ;
  30/2014 (rupture du secondaire ou étape d'un régime non lu) ; 21/2022 (étape ou rupture : nouveau public) ;
  réduction industrielle placée dans le cœur plutôt qu'en section secondaire.
- **Risques du repli** : le registre 1933-2009 cache que la lignée avant 1985 n'est qu'annoncée (le texte
  principal doit le dire) ; le tableau replié des retenues cache la divergence AR/EN sur les « customs
  brokers » (à mettre en note visible) ; le tableau court des dépenses fiscales risque d'être lu comme une
  série alors qu'il ne couvre que deux ans.

## Reports

- Escalier des taux par secteur : il faut d'abord saisir des paramètres datés dans `dispositifs/corporate-tax.yml`.
- `plan-macro.yml` (rattachement `corporate-tax`, D.51) et `structure-en.yml` (volume absent) : à poser
  avant le scaffold réel.
- Instantané des dépenses fiscales IS 2019-2020 (cache et catalogue).
- Dédoublonnage du glossaire ; renommage de `national-solidarity-contribution`.

## Lacunes

Taux avant 1985 ; loi modificative de 57/1985 ; texte arabe de 21/2022 ; JO 4453 ; règlements 18/2020 et de
l'art. 11 D ; règlement d'amortissement ; numéros et dates du JO des lois de l'IR ; population couverte ;
contexte des réformes ; dépenses fiscales après 2020 ; coût fiscal de l'ASEZA.
