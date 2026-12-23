# Fiche du plan : chapitre « The general budget » (volume budget)

Architecte, 2026-12-23. Le plan structuré est dans `budget-plan.yml` ; il vise `site/en/budget/_budget.qmd`.
Il n'existe pas de note documentaire dédiée. Le matériau se limite aux séries du cache et à leurs caveats
(`catalog.yml`, `scripts/series_budget.py`, `series_budget_finances.py`, `series_dette.py`, `series_cbj.py`),
au cadrage `budget-cadrage-2026-12-23.md`, au backlog (chantiers A et D, 16e session), au registre `mena`
(section jordanie) et au volume framework. Aucun fait n'a été ajouté.

Contrôles faits :
- `uv run ppg-scaffold --plan docs/notes/budget-plan.yml --sortie /tmp/budget-x.qmd` passe sans
  avertissement (25 emplacements de prose, 6 blocs) ;
- les 6 blocs `tableau_series` ont été engendrés à blanc par `socle.plan.series_riche_md`, avec un figdata
  écrit dans `/tmp`, sans aucun avertissement de série ;
- `ppg-generate` n'a pas été lancé : il écrirait `site/en/budget/_gen/`.

**Préalable (hors plan, non fait)** : il faut ajouter le volume `budget` à `structure-en.yml`, en partie I
« The framework », après `framework`. Le gabarit est celui de l'Égypte (`../egypt/structure-en.yml` :
`slug: budget`, `chapitres: [index.qmd, _budget.qmd]`, `annexes: [_glossaire.qmd]`, `adjacent_topics`).
Viennent ensuite `index.qmd` (`ppg-volume-overview --scaffold`) et la clé `weight` (voir § 6).

## 1. Type de chapitre et frontière

- **Type** (§ 5, r. 32) : chapitre de cadre ou de « longue période du livre », budgétaire seul. Il n'a ni
  dispositif, ni épine de réformes, ni base législative (`base_legislative: false`), comme le framework.
  Le plan type r. 16 s'applique donc sous une forme réduite. L'ouverture et la vue d'ensemble sont gardées ;
  les sections de mise en place, de calcul, de réformes et d'état du droit sont remplacées par des sections
  `autre`, une par grandeur (totaux, solde, nature des dépenses, dette).
- **Champ** : le budget général de l'administration centrale, colonne « réalisé » (N-2) des lois de budget.
  Les séries CBJ et MoF servent de familles séparées, de même nature budgétaire mais sur un autre champ.
- **Hors chapitre, avec renvoi** :
  - les recettes par chapitre et par impôt, ainsi que les lignes de subventions et de filet social du
    tableau 6 : framework (hypothèse b) ;
  - chaque impôt : income-tax, corporate-tax, sales-tax ;
  - l'article 253 : subsidies ;
  - les retraites du Trésor : social-security ;
  - l'aide récurrente du NAF : cash-transfers.
- **Exclus, faute de matériau** :
  - les budgets des unités gouvernementales (lois `law-gu` 2009-2022, non extraites) ;
  - la SSC ;
  - les comptes des administrations publiques : le DoS ne publie plus les secteurs institutionnels depuis
    2009 (registre). Il n'y a donc **pas de section « comptes »**.
- **Domicile** : le budget domicilie le solde, la nature économique des dépenses courantes et la dette. Le
  framework garde le domicile des recettes et des lignes de transferts (hypothèse b).

## 2. Sections (dans l'ordre), avec le premier plan et le replié

| # | Section (ancre) | Ce qu'elle établit | Premier plan | Replié |
|---|---|---|---|---|
| 0 | Ouverture + **Overview** (`sec-bud-overview`) | objet et champ ; ruptures de série ; 2 à 4 points | tableau `tbl-bud-breaks` (rédigé, 4 colonnes : date, ce qui change, source, conséquence de lecture) ; encadré « Sources and dating » qui renvoie au § 1 | — |
| 1 | Sources and dating (`sec-bud-sources`) | loi N → réalisé N-2 ; tableaux 6, 7, 15 ; CBJ t. 17-19 ; MoF t. 34 ; unités ; signe du déficit ; 29 unités | prose | — (la base caisse / engagements de 2007 renvoie au framework) |
| 2 | Revenue and expenditure, 2007-2024 (`sec-bud-revenue-expenditure`) | totaux de recettes et de dépenses, en part du PIB | `tbl-bud-totals` (riche, % du PIB) | composition des recettes : renvoi à `tbl-fw-budget-revenue` ; longue période : renvoi à `tbl-fw-cbj-budget` |
| 3 | The budget balance (`sec-bud-balance`) | solde avant et après dons, ligne imprimée | `tbl-bud-balance` (riche, % du PIB) | sous-section `sec-bud-balance-long-period` : `tbl-bud-balance-cbj` (1967-2020, % du PIB base 1994) |
| 4 | Current expenditure by economic nature, 2015-2024 (`sec-bud-current-expenditure`) | 8 groupes, part des dépenses courantes et du PIB | `tbl-bud-economic` (riche, total = dépenses courantes) | — |
| 5 | Public debt (`sec-bud-debt`) | encours CBJ (1990/1998-2019) et MoF (2022-2025), jamais additionnés ni raccordés | `tbl-bud-debt-cbj`, `tbl-bud-debt-mof` | — |
| 6 | Tax revenue, by type and by volume (`sec-bud-tax-revenue`) | où lire les impôts | un paragraphe de renvois | — |

- Ordre économique : on montre les totaux, puis le solde, puis la nature de la dépense, enfin la dette ; les
  sources viennent en tête parce que la datation N-2 commande toute la lecture (cadrage, point 1).
- Aucune section n'est prévue sur le modèle ou sur l'extraction. La section « Sources and dating » dit
  quelle ligne de quelle loi est lue, sans raconter le dépouillement.

## 3. Grandes réformes, ruptures, classement des textes

Ce chapitre n'a **pas de dispositif**, donc ni rupture, ni étape, ni ajustement de droit à classer. Seules
des **ruptures de série** existent. Elles sont tirées de `catalog.yml` et portées par `tbl-bud-breaks` :

1. 1992-1993 : nouvelle méthodologie du MoF, appliquée à partir de 1993 (bulletin CBJ, note 2) ;
2. 2010-2012 : budgets supplémentaires inclus ;
3. 2018-2019 : 29 unités publiques intégrées au budget général. Le texte qui le décide n'a pas été
   identifié : `todo (documentaliste)` ;
4. lois 2009-2016 : le déficit est imprimé en positif, et son signe est inversé dans la série ;
5. 2018-2019 : chute du groupe 26, inexpliquée.

Textes du matériau :
- lois de budget 2009-2026 : ce sont des sources de chiffres, sans classement ;
- loi 38/2018, art. 11 G : elle vise un plafond fixé par une loi sur la dette publique. Elle n'est citée
  que par renvoi au volume corporate-tax. La loi sur la dette elle-même n'est **connue que par cette
  mention** : `todo (documentaliste)`.
- cadre juridique du budget (loi d'organisation du budget, Constitution) : **absent du matériau**,
  `todo (documentaliste)`. S'il est versé, il pourrait faire naître une courte section « How the budget is
  voted ».

## 4. Figures et tableaux attendus

Tous ces tableaux portent des **agrégats** (crédits, recettes, solde, encours) : la vue est en part du PIB
(et des dépenses courantes pour la nature économique), **jamais en monnaie constante**. Aucun tableau brut :
ce sont des composants riches, avec onglets Données et Sources.

| Label | Séries (identifiants exacts du cache) | Vue rapportée | État |
|---|---|---|---|
| `tbl-bud-breaks` | rédigé, d'après les caveats | — | faisable |
| `tbl-bud-totals` | `jo-budget-recettes-interieures`, `jo-budget-dons`, `jo-budget-recettes-publiques`, `jo-budget-depenses-courantes`, `jo-budget-depenses-capital`, `jo-budget-depenses-publiques` | % du PIB `jo-pib-courant` (base 2023, depuis 2008 ; 2007 vide) | **faisable** (essai à blanc) |
| `tbl-bud-balance` | `jo-budget-solde-avant-dons`, `jo-budget-solde-apres-dons` | % du PIB base 2023 | **faisable** |
| `tbl-bud-balance-cbj` | `jo-cbj-solde-hors-dons`, `jo-cbj-solde` | % du PIB `jo-pib-courant-base1994` (1976-2009 seulement) | **faisable** |
| `tbl-bud-economic` | `jo-budget-eco-g21`, `g22`, `g24`, `g25`, `g26`, `g27`, `g28`, `g31` | % de `jo-budget-depenses-courantes` et % du PIB | **faisable** |
| `tbl-bud-debt-cbj` | `jo-dette-exterieure-cbj`, `jo-dette-interieure-brute-cbj`, `jo-dette-interieure-gouv-central-cbj`, `jo-dette-interieure-unites-cbj` | % du PIB base 2023 (2008-2019) ; 1990-2007 sans part | faisable ; **parts avant 2008 après travail** (socle : PIB par segments, ou second bloc) |
| `tbl-bud-debt-mof` | `jo-dette-totale-mof`, `jo-dette-interieure-mof`, `jo-dette-exterieure-mof` | % du PIB base 2023 | **faisable** |
| Figure recettes / dépenses / solde en % du PIB | mêmes séries | % du PIB | **après décision** : le socle n'a pas de bloc « figure de plusieurs séries en % du PIB » hors `rendement` (il faudrait un rattachement `plan-macro`) ; à défaut, l'onglet Données suffit |
| Figure « Ce que pèse … » de l'`index.qmd` | `weight: {series: [...]}` avec `jo-budget-depenses-publiques` et `jo-budget-recettes-publiques` en % du PIB | % du PIB | faisable, une fois le volume au manifeste |

Il n'y a **aucune réforme à marquer** sur ces figures (pas de dispositif). Seule la rupture 2018-2019 se dit
dans les notes.

## 5. Points à signaler au rédacteur

1. On lit les chiffres dans les composants : aucune part du PIB ni des dépenses n'est calculée dans la prose.
2. On n'additionne jamais la dette intérieure et la dette extérieure CBJ, et on ne raccorde jamais la série
   CBJ (s'arrête en 2019) à la série MoF (commence en 2022).
3. Il faut ménager quatre familles distinctes : les lois de budget, le bulletin CBJ (t. 17-19), le bulletin
   MoF (t. 34), et en renvoi seulement la base CBJ du nœud 103 (framework).
4. Le solde est une ligne imprimée et non un calcul ; la convention de signe se dit une seule fois (§ 1).
5. Le groupe 27 (prestations sociales) et la ligne « retraites » du tableau 6 ne se rapprochent pas, faute de
   savoir si l'un contient l'autre.
6. Le chapitre n'emploie que des clés de références existantes, toutes présentes dans
   `site/en/framework/references.json` : `jo-budget-law-2009` à `-2026`, `cbj-annual-statistical-bulletin`
   (qui sert aussi pour les tableaux 18-19 de la dette), `cbj-statistical-database-node-103`,
   `mof-ggf-bulletin-2026-10`, `mof-ggf-bulletin-2008-12`. Le `references.json` du volume budget est à
   constituer à partir de ces clés, sans en créer.

## 6. Questions au documentaliste, désaccords possibles, risques

- **Questions au documentaliste** :
  - le cadre juridique du budget général ;
  - le texte qui fait entrer les 29 unités en 2019 ;
  - la loi sur la dette publique et son plafond ;
  - le contenu du groupe 27 ;
  - la chute du groupe 26 ;
  - la classification économique avant la loi 2017.
- **Désaccords possibles** :
  - le titre « The general budget » contre « The actual State budget » (Égypte). Je recommande le premier :
    le champ est le budget général jordanien, et le titre égyptien désigne un compte définitif ;
  - le traitement de la dette dans ce volume ou dans un chapitre à part. Je recommande ce volume : il n'y a
    que deux tableaux ;
  - l'absence de section « comptes ».
- **Risques** :
  - la section 6, faite de renvois seuls, pourrait paraître creuse. C'est le prix de l'hypothèse (b) ;
  - l'absence de part du PIB pour la dette 1990-2007 pourrait laisser croire que la série manque ;
  - le renvoi au framework pour la composition des recettes oblige le lecteur à changer de volume.

## 7. Ce que l'hypothèse (a) changerait

Hypothèse (a) : déplacer `sec-fw-public-revenue` et `sec-fw-subsidies` dans ce volume.

- **Ajouts au volume budget** :
  - une section « Revenue by chapter and by tax », placée entre les §§ 2 et 3, reçoit les blocs
    `budget-revenue`, `cbjdb-revenue` et `cbj-budget`, ainsi que le tableau janvier-septembre (t. 28 MoF) ;
  - une section « Subsidies and transfers in the budget » est placée après la nature économique ;
  - la section 6 du présent plan disparaît, fondue dans la première ;
  - le passage sur la base caisse / engagements de 2007 rejoint « Sources and dating ».
- **Ce qui change** :
  - les labels deviennent `tbl-bud-*`, ou bien on garde `tbl-fw-*` en acceptant un préfixe étranger au
    chapitre ;
  - les ancres `sec-fw-public-revenue` et `sec-fw-subsidies` disparaissent : il y a des liens
    entrants à reprendre : vérifié par grep, `_income_tax.qmd` et `_subsidies.qmd` citent `sec-fw-public-revenue`
    ou `sec-fw-subsidies`. Il reste à vérifier les liens externes (le cadrage en fait le critère) ;
  - le framework garde un renvoi d'une phrase ;
  - il faut recapturer le golden des deux volumes.
- **Gain** : un seul domicile pour les comptes publics ; `tbl-bud-totals` cesse alors de répéter en partie
  `tbl-fw-budget-revenue` (recettes publiques et dons figurent dans les deux sous (b), ce qui reste une
  redondance d'une colonne, acceptée).

## Reports

- Ajout du volume `budget` à `structure-en.yml` et `index.qmd` (non faits : hors de mon périmètre).
- Figure de plusieurs séries en % du PIB : décision socle ou rattachement `plan-macro`.
- Parts du PIB de la dette 1990-2007 : un bloc `tableau_series` n'accepte qu'un seul PIB (piste socle).

## Lacunes

- Financement du déficit (emprunts, amortissements) : non extrait.
- Dette 2020-2021 et série MoF avant 2022 : rapports semestriels MoF non exploités.
- Classification économique avant 2015.
- Dépenses en capital par nature.
- Intérêts avant 2015.
- Dette garantie intérieure.
- Cadre juridique du budget.
- Loi sur la dette publique.
- Texte des 29 unités.
- Comptes des administrations publiques après 2009.
