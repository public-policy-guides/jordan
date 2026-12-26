# Cadre des comptes nationaux jordaniens (2026-12-26)

Préalable demandé par l'humain (26/12) avant tout déplacement des sections « Public revenue » et
« Subsidies and transfers » du volume cadre (framework) vers le volume budget. Recherche : chercheur-sources
(26/12, 40 min) ; points marqués **vérifié** relus dans le corpus par la session principale.

Statuts : **vérifié** (lu dans le document) ; **annoncé** (rapporté par une autre source, ou extrait de
moteur de recherche) ; **introuvable**.

## 1. Système et bases

- SCN 2008 : **vérifié**. Fiche de métadonnées du DoS `dos-comptes-nationaux-annuels-en.xlsx`
  (https://dosweb.dos.gov.jo/Databank/Metadata/Annual_Accounts.xlsx), § 5.1, 6.2, 7.1. Date d'adoption :
  **introuvable**. La page « Annual Accounts » du DoS évoque « SNA 1993 by institutional sectors and amendments
  to the 2008 system » (formulation ambiguë).
- Série antérieure (base 1994) : SCN 1968 « in addition to using some of the principles of the 1993 SNA »,
  valeur ajoutée à prix constants par double déflation ou extrapolation de la consommation intermédiaire de
  1994 : **vérifié** (CBJ, *Annual Statistical Data 1964-2013*, p. 109 du PDF,
  `cbj-donnees-statistiques-annuelles-1964-2013-ar.pdf`). Série courante : SCN 2008, **vérifié** aussi dans
  l'annuaire statistique 2025 du DoS (chapitre « National Accounts », p. 283 du PDF). Le passage SCN 1968 →
  SCN 2008 coïncide donc avec la série 2008- ; sa date de publication reste **introuvable**. Le FMI (Article IV
  2012, CR 12/119, p. 59 du PDF) note en 2012 une approche par la dépense annuelle encore à construire.
- Séries : **vérifié** (§ 4.2, 4.3). Série courante 2008-2024, base 2023 = 100 ; série antérieure 1976-2009,
  base 1994 = 100. La feuille arabe dit « 2008-2023 » au § 4.2, la feuille anglaise « 2008-2024 » ; le § 3.3
  des deux feuilles dit 2008-2024.
- Base intermédiaire 2016, puis passage de 2016 à 2023 annoncé le 1er décembre 2025 : **annoncé** (Jordan
  News/Petra ; Reuters). PIB 2023 réévalué à 39,8 Md JD, soit environ +10 % (couverture, secteur informel).
  Tableaux ressources-emplois 2023 et rétropolation 2008-2023 : **annoncés**.
- Révisions : **vérifié** (§ 6.4), en cas de nouvelles sources ou de changement de base ; pas de calendrier.
  Loi sur la statistique n° 12 de 2012 (§ 3.2, d'après l'agent).

## 2. Comptes publiés

- **Vérifié** (§ 3.3) : PIB par activité aux prix courants et constants, production, consommation
  intermédiaire, PIB par la dépense et par le revenu aux prix courants (2008-2024), indice dérivé.
- Corpus local : tableaux PX-Web 1-10 et 13 (par activité) seulement. La ligne des impôts est « Net Taxes on
  Products » (D.21 − D.31) : **vérifié** (tableau 1, 2008 : 1 651,40 sur un PIB de 18 204,11). Les subventions
  (D.31) ne sont pas isolées. Les tableaux par la dépense et par le revenu ne sont pas publiés (voir Lacunes) : la
  consommation finale des administrations et la rémunération des salariés n'ont **pas été lues**.
- Série 1976-2009 (classeurs locaux `dos-cn-s1…s4`, d'après l'agent) : revenu disponible et son affectation,
  avec « Gov. Final Consumption » et « Less: Subsidies ».
- Comptes de secteurs institutionnels (S.13 administrations publiques, S.14 ménages) : aucun tableau publié
  dans la base 2008-2024 (**introuvable**).
- Comptes trimestriels 2008-2026 dans le corpus (d'après l'agent).

## 3. Les administrations publiques dans les comptes

- Production non marchande évaluée aux coûts (rémunérations, consommation intermédiaire, consommation de
  capital fixe) ; sources : MoF, General Budget Department, ministère des Affaires municipales, municipalité
  du Grand Amman, etc. (page « Annual Accounts » du DoS, d'après l'agent : **annoncé**).
- Champ : administration centrale, municipalités, une partie des unités à budget propre ; la Social Security
  Corporation n'est pas nommée (**introuvable**).

## 4. Statistiques de finances publiques (SFP)

- MSFP 2001 depuis 2003 dans les déclarations au FMI : **vérifié** par l'agent (ROSC transparence budgétaire
  2006, corpus). MSFP 2014 revendiqué par le bulletin du MoF (General Government Finance Bulletin) : **annoncé**
  (PDF non ouverts) ; date du passage **introuvable**. PIMA 2017 (CR 17/366, p. 34, § 38) cite le MSFP 2014.
- Champ du bulletin : administrations publiques consolidées depuis avril 2005, incomplètes (ROSC 2006, § 1 et
  40). Défauts relevés en 2006 : sécurité sociale non consolidée, 16 universités hors budget, comptes hors
  budget, 39 unités à budget propre, 100 municipalités.
- NSDD (SDDS) depuis janvier 2010 (SGDD depuis 2000) : vérifié par l'agent (ROSC, Article IV 2012).
- Série FMI GFS « S13 » 1972-2024 dans le corpus (`imf-gfs-soo-s13-jor-annuel-xdc-en.csv`) : champ réel
  (administrations publiques ou administration centrale budgétaire) **non vérifié**.

## 5. Passerelle budget → SFP → comptes

Aucune passerelle publiée (**introuvable**). L'évaluation de la transparence budgétaire du FMI (CR 21/224,
2021) recommande une étude avec le DoS pour assurer la cohérence MSFP / comptes nationaux (**annoncé**,
PDF en 403).

## Conséquences pour le guide

1. Les rattachements de `plan-macro.yml` (D.51, D.211, D.61, D.62, D.31) sont des **classements SCN 2008 par
   le guide** : les comptes du DoS ne publient aucune de ces opérations isolément. Seules les séries
   budgétaires (lois de budget, réalisé) et la ligne D.21 − D.31 des comptes sont observées.
2. `serie_comptes: jo-impots-nets-produits` (taxe générale sur les ventes) est une série d'impôts **nets des
   subventions** ; son libellé le dit (« Net taxes on products, national accounts ») : rien à changer.
3. Sections « Public revenue » / « Subsidies and transfers » : rien dans les comptes du DoS ne les rattache
   aux comptes nationaux plutôt qu'au budget. Leur matière (lois de budget, bulletin du MoF) relève du budget
   et des SFP. La décision du 24/12 (laisser) reste en vigueur ; à rouvrir avec ce cadre (voir backlog).

## Lacunes

- Rapports du FMI 2021 et 2025, bulletins du MoF, pages DQAF du DSBB : non ouverts (403 ou délai).
- PIB 2008-2024 par la dépense et par le revenu (annoncé au § 3.3 des métadonnées) : **non publié** (vérifié
  le 26/12). L'API PX-Web du DoS (`NationalAccount/Yearly`) ne liste que les tableaux 1-10 et 13 ; l'annuaire
  2025 (chapitre 23) ne donne que le PIB par activité (tableaux 23.1-23.7) ; la page « Annual Accounts Tables »
  ne propose que l'ancienne série (CITI rév. 2 et 3), déjà dans le corpus (empreintes identiques). Pistes non
  suivies : CEIC (série « SNA 1993 : GDP by expenditure », payante) ; base des principaux agrégats de la
  Division de statistique de l'ONU (consommation finale des administrations, déclarée par le pays) ; tableaux
  de la CBJ (bulletin statistique mensuel).
- Index plein texte : `session.sh` corrigé (`ppg-index`, etc.) par policy-guides-sources-mena#3 (fusionnée le
  26/12) ; la copie locale du dépôt mena (main, 4 commits de retard, `docs/notes/backlog.md` modifié par une autre
  session) n'est pas encore mise à jour : d'ici là, appeler `ppg-index` directement.
- Champ de la série FMI GFS S13 ; page « Data quality » du DoS ; tableaux entrées-sorties : non examinés.
