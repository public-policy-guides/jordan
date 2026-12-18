# Relecture à l'image des tableaux saisis à la main — subsidies/_subsidies.qmd

Date : 2026-12-11. Lecture seule : aucun fichier du site n'a été modifié. Méthode : rendu des
pages en image (`pdftoppm -r 150/170/200 -png`) puis lecture directe de l'image (et, pour les
lois de budget, confrontation avec une extraction `pdftotext -layout` page par page, les chiffres
du PDF étant en chiffres latins et non en chiffres arabo-indiens — risque d'inversion de chiffres
donc faible, mais vérifié).

## 1. #tbl-sub-mof-2003-2008 — Bulletin du ministère des Finances, décembre 2008, tableau 4, p. 18

Fichier : `${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie/mof-bulletin-mensuel-2008-12-en.pdf`. Table repérée par
son titre « TABLE (4): BUDGETARY CENTRAL GOVERNMENT EXPENDITURES » sur la page 18 du fichier PDF
(`pdftoppm -f 18 -l 18`), rendue en image à 200 dpi.

Remarque sur la pagination : le bas de page de l'image montre les folios imprimés **-17-** (page
de gauche, « (Cont.) », colonnes mensuelles) et **-16-** (page de droite, colonnes annuelles
2003-2008 où se trouvent les lignes « Goods/Foods/Oil Subsidies ») — pas « 18 ». La page 18 du
fichier PDF correspond donc aux folios imprimés 16-17, non au folio « 18 » cité dans le texte. Le
tableau a néanmoins été identifié sans ambiguïté par son titre et ses en-têtes de colonnes ; la
citation de page du .qmd serait à corriger (18 → 16, ou préciser qu'il s'agit du numéro de page du
fichier PDF).

| Année | Statut | Goods (.qmd) | Goods (image) | Foods (.qmd) | Foods (image) | Oil (.qmd) | Oil (image) | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 2003 | Actual | 88.7 | 88.7 | 0.0 | 0.0 | 88.7 | 88.7 | conforme |
| 2004 | Actual | 262.4 | 262.4 | 0.0 | 0.0 | 262.4 | 262.4 | conforme |
| 2005 | Actual | 600.1 | 600.1 | 69.3 | 69.3 | 530.8 | 530.8 | conforme |
| 2006 | Actual | 292.1 | 292.1 | 78.1 | 78.1 | 214.0 | 214.0 | conforme |
| 2007 | Actual | 506.4 | 506.4 | 200.4 | 200.4 | 306.0 | 306.0 | conforme |
| 2008 | Budget | 535.0 | 535.0 | 375.0 | 375 | 160.0 | 160.0 | conforme |

Statut (Actual/Budget) de chaque colonne également conforme à l'en-tête imprimé
(« …Actual | …Actual | Actual | Budget »). Les sommes Foods+Oil=Goods sont correctes à l'arrondi
pour les six années (vérifié sur l'image, pas seulement recalculé). Attribution année ↔ colonne
vérifiée par la lecture directe des en-têtes 2003/2004/2005/2006/2007/2008(2) dans l'image : aucun
décalage de colonne, aucun chiffre inversé.

Un deuxième point signalé par la consigne (« en-têtes avec astérisques non expliquées ») : l'image
montre en fait une note explicite pour le double astérisque (« Includes the budget supplementary
2004 & budget Supplementary 2005 which are not yet approved by the parliament »). La phrase du
.qmd selon laquelle « les notes ne sont pas expliquées » n'est donc pas tout à fait exacte — nuance
textuelle, pas une erreur de valeur chiffrée. Signalé pour relecture rédactionnelle, non corrigé
ici (hors périmètre : lecture seule).

**Bilan tableau 1 : 18 cellules numériques + 6 cellules de statut vérifiées à l'image, toutes
conformes. Aucun écart.**

## 2. #tbl-sub-article-253 — Article 253, lois de budget 2018-2026

Fichiers : `gbd-loi-budget-<année>-tableaux-ar.pdf`, tableau n°15 (« جدول رقم (15) : خلاصة
التصنيف الاقتصادي للنفقات الجارية »), ligne « 253 إعانات لدعم السلع ». Localisé par
`pdftotext -layout` page par page (compte des sauts de page `\f`) puis confirmé à l'image pour
2021 (p. 27), 2024 (p. 28) et 2026 (p. 29).

| Loi (page .qmd) | Page trouvée | Estimation (.qmd) | Estimation (image/texte) | Réalisé (.qmd) | Réalisé (image/texte) | Année réalisé | Verdict |
|---|---|---:|---:|---:|---:|---|---|
| 2018 (p. 18) | p. 18 | 20.0 | 20,000 (k JD) = 20.0 | 131.3 | 131,336 (k JD) = 131.3 | 2016 | conforme |
| 2020 (p. 25) | p. 25 | 0.0 | 0 | 55.7 | 55,693,611 JD = 55.7 | 2018 | conforme |
| 2021 (p. 27) | p. 27 | 55.0 | 55,000,000 JD = 55.0 | (vide) | 0 | 2019 | conforme, nuance ci-dessous |
| 2022 (p. 28) | p. 28 | 60.0 | 60,000,000 JD = 60.0 | 0.0 | 0 | 2020 | conforme |
| 2023 (p. 28) | p. 28 | 277.0 | 277,000,000 JD = 277.0 | 55.0 | 55,000,000 JD = 55.0 | 2021 | conforme |
| 2024 (p. 28) | p. 28 | 288.5 | 288,500,000 JD = 288.5 | 60.0 | 60,000,000 JD = 60.0 | 2022 | conforme |
| 2025 (p. 28) | p. 28 | 242.5 | 242,500,000 JD = 242.5 | 157.0 | 157,000,000 JD = 157.0 | 2023 | conforme |
| 2026 (p. 29) | p. 29 | 251.0 | 251,000,000 JD = 251.0 | 217.6 | 217,600,000 JD = 217.6 | 2024 | conforme |

Les huit pages citées correspondent exactement aux pages où se trouve la ligne article 253 dans
chaque loi de budget. Attribution colonne ↔ année vérifiée par les en-têtes complets de chaque
table 15 (« تأشيري / مقدر / إعادة تقدير / فعلي » avec les millésimes), pas seulement par
proximité : aucun décalage de colonne constaté sur les trois lois contrôlées à l'image (2021,
2024, 2026, dont la table 2021 contient justement la case blanche 2019 à vérifier).

Nuance sur la loi pour 2021 (p. 27, image vérifiée) : le .qmd laisse la cellule « réalisé » vide
pour 2019 avec la note « The actual of 2019 for article 253 is not recorded. » L'image montre que
la loi imprime en fait une valeur explicite de **0** sous « فعلي 2019 » pour l'article 253, non une
case vide. Il ne s'agit pas d'un écart de valeur (le .qmd ne prétend aucune valeur, juste une case
vide), mais la formulation « not recorded » pourrait prêter à confusion avec « non imprimé » alors
que la loi imprime bien 0 pour cet article cette année-là — à nuancer dans le texte si l'intention
est de dire que ce 0 ne reflète pas la dépense réelle (déplacée sous une autre rubrique cette
année-là), ce que je n'ai pas pu vérifier indépendamment (hors périmètre de cette relecture).

**Bilan tableau 2 : 15 cellules numériques (estimation + réalisé pour 8 lois, 2021 n'ayant que
l'estimation) + 8 pages citées, toutes conformes. Aucun écart chiffré. Une nuance textuelle signalée
(valeur 0 vs case « non enregistrée » pour 2019).**

## 3. #tbl-sub-imf — FMI, Country Report 13/130, tableau 2a

PDF non présent localement (recherché dans `${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie` et par
`find ~ -iname` sur plusieurs motifs : aucun résultat). Téléchargé directement depuis
`https://www.imf.org/external/pubs/ft/scr/2013/cr13130.pdf` (1 tentative web, réussie) pour la
seule durée de cette vérification ; **non conservé dans le dépôt** (conformément à l'invariant
« aucune donnée ni PDF versionnés »), fichier resté dans `/tmp`.

Table 2a « Jordanian Central Government: Summary of Fiscal Operations, 2011–18 » trouvée à la
page 37 du fichier PDF (folio imprimé 36), comme cité dans le .qmd (« p. 37 of the PDF file »).

| Colonne | Fuel subsidies (.qmd) | Fuel subsidies (image) | Food subsidy (.qmd) | Food subsidy (image) | Verdict |
|---|---:|---:|---:|---:|---|
| 2011 (actual) | 567 | 567 | 217 | 217 | conforme |
| 2012 (programme) | 626 | 626 | 185 | 185 | conforme |
| 2012 (preliminary) | 674 | 674 | 210 | 210 | conforme |
| 2013 (programme) | 166 | 166 | 225 | 225 | conforme |
| 2013 (revised) | 0 | 0 | 225 | 225 | conforme |
| 2014 (projection) | 0 | 0 | 227 | 227 | conforme |
| 2015 (projection) | 0 | 0 | 223 | 223 | conforme |
| 2016 (projection) | 0 | 0 | 203 | 203 | conforme |

En-têtes de colonnes de l'image lus dans l'ordre : 2011 | 2012(Prog.) | 2012(Prel.) | 2013(Prog.1/)
| 2013 | 2014 | 2015 | 2016 | 2017 | 2018 (Projections) — exactement les huit premières colonnes
citées par le .qmd ; les colonnes 2017 et 2018 ne portent aucune valeur pour la ligne « Food
subsidy », ce qui correspond à l'absence de ces deux années dans le tableau du .qmd (lignes
limitées à 2011-2016 pour le sous-titre de la section).

**Bilan tableau 3 : 14 cellules numériques vérifiées à l'image, toutes conformes. Aucun écart.**

## Synthèse

- Cellules vérifiées à l'image ou au texte confronté à l'image : 18+6 (tableau 1) + 15+8 (tableau 2)
  + 14 (tableau 3) ≈ 61 cellules/attributs.
- **Aucun écart chiffré** dans les trois tableaux.
- Deux nuances textuelles (hors périmètre de correction, signalées pour relecture rédactionnelle
  ultérieure) :
  1. tableau 1 : la citation « p. 18 » correspond au folio imprimé 16 (table) / 17 (suite), pas au
     folio « 18 » ; et la note sur les astérisques de colonnes est en fait expliquée dans le
     bulletin (astérisque double référencé).
  2. tableau 2 : la case « réalisé 2019 » laissée vide dans le .qmd correspond à une valeur
     imprimée « 0 » dans la loi de budget 2021 (p. 27), pas à une absence d'impression ; à nuancer
     si l'intention du texte est différente de « valeur à zéro ».
- Report/lacune : le PDF du FMI (Country Report 13/130) n'est pas dans le corpus local ; il a été
  récupéré ponctuellement en ligne pour cette vérification mais n'a pas été versé au dépôt
  `sources-mena` (à faire si la source doit être conservée durablement — relève de l'équipe sources,
  pas de cette tâche de relecture).

## Contre-relecture (session principale, 2026-12-11, image p. 18 du PDF à 150 dpi)

- **Écart manqué ci-dessus** : les colonnes 2004 et 2005 sont « Prel. Actual » (فعلي أولي), pas « Actual » ;
  seules 2003, 2006 et 2007 sont « Actual ». Corrigé dans le chapitre (« Preliminary actual »).
- Notes du tableau : * 2007 = ملحقا الموازنة الأول والثاني ; ** 2004 et 2005 = ملاحق non encore approuvés
  par la Chambre ; (2) 2008 = ملحقان approuvés le 31/7/2008 et le 16/9/2008. Portées dans la source du tableau.
- Le détail du tableau 4 est sur base des engagements (dépenses courantes 2007 = 3 743,9) ; seule la
  dépense totale est donnée aussi sur base caisse : la phrase du chapitre « the bulletin records
  expenditure on a cash basis » est corrigée.
- Folio 16 et réalisé 2019 = 0 (loi 2021, p. 27, couche texte concordante) : corrigés dans le chapitre.
