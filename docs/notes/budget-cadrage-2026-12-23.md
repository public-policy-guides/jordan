# Cadrage du volume « budget » (chantier D, 2026-12-23)

Décision de l'humain du 2026-12-23 : chantiers A (impôt sur les sociétés) et D (budget et finances publiques).

## Existant (ne pas refaire)

- `scripts/series_budget.py` : lois de budget, tableaux 6 et 7 (réalisé N-2, 2007-2024 sauf scans 2008-2011,
  2013), recettes publiques / intérieures / fiscales / non fiscales / dons, dépenses publiques / courantes /
  capital, chapitres 111 et 114, articles 1111, 1112, 1113, 1141 ; classe `ClassificationEconomique`
  (tableau « خلاصة التصنيف الاقتصادي للنفقات الجارية », lois 2017-2026) : n'en garde que l'article 253.
- `scripts/series_cbj.py` : bulletin statistique annuel CBJ (tableau 17, comptes définitifs 1967-2020) et
  base de données nœud 103 (recettes mensuelles 2009-2025).
- Volume framework : `sec-fw-public-revenue` (tbl-fw-budget-revenue, tbl-fw-cbjdb-revenue, tbl-fw-cbj-budget).

## Plan du volume (slug `budget`, partie I « The framework », comme l'Égypte)

1. Sources et datation (loi de budget N → réalisé N-2 ; rupture 2018-2019 des 29 unités ; scans manquants).
2. Recettes et dépenses 2007-2024, en part du PIB (séries existantes).
3. Solde : recettes publiques − dépenses publiques (calcul, ou ligne imprimée du tableau 6 si elle existe :
   à établir par l'extraction), avant et après dons.
4. Structure des dépenses courantes par nature économique 2015-2024 : groupes de la classification
   économique (rémunérations, biens et services, intérêts, subventions, prestations sociales / retraites,
   autres) — NOUVELLE extraction (D2), totaux de groupe déjà lus par `ClassificationEconomique`.
5. Dette publique (dette du gouvernement central, intérieure / extérieure) — source à établir
   (bulletin annuel CBJ xlsx, rapports semestriels MoF au corpus) ; série longue si possible.
6. Recettes fiscales par nature (renvoi aux volumes ; tableaux existants).

## Décision de fond à faire trancher (notée, ne bloque pas)

Les sections « Public revenue » et « Subsidies and transfers in the budget » du framework :
- (a) les déplacer dans le volume budget, le framework gardant population, PIB, prix et un renvoi —
  recommandé : un seul endroit pour les comptes publics, framework allégé ;
- (b) les laisser dans le framework, le volume budget ne portant que dépenses, solde et dette — aucun
  déplacement d'ancres, mais comptes publics répartis sur deux volumes.
Ce qui ferait changer : si des liens externes pointent vers les ancres `sec-fw-*` → (b).
