# Fiche du plan révisé — chapitre « Social security » (volume social-security), 2026-12-22

Plan structuré : `social-security-social-security-plan-2026-12-22.yml` (contrôle `ppg-scaffold` passé sans
avertissement, 34 emplacements, 3 blocs). Il remplace le plan du 2026-12-06. Cible : `site/en/social-security/_social_security.qmd`.
Matériau : notes `social-security-research-note.md`, `…-2026-12-22.md` (A1, A2), `…-2026-12-22-b.md` (A4, A5, C4),
`dispositifs/social-security.yml`. Aucun fait ajouté.

## 1. Type de chapitre, frontière, domicile

- **Type** : chapitre de dispositif, une seule épine : la loi 1/2014 de la SSC. 2 914 mots aujourd'hui, environ
  7 000 à 8 000 attendus : pas de scission (seuil r. 33 : 25 000).
- **Ce sans quoi le dispositif n'existe pas** : cotisations, plafond, pension de vieillesse (A2) et prestations des
  quatre autres assurances (A1). Ces deux blocs passent **avant les réformes** (r. 20, l'économique avant le juridique).
- **Dispositifs secondaires** : réductions pour jeunes (existant), prestations de crise 2020-2021 (C4), assurance
  maladie (A5), régimes civil et militaire (A4).
- **A4 n'appartient pas à l'épine SSC** : régimes financés par le Trésor, loi 34/1959. Domicile provisoire ici, parce
  que la matière lue tient à la frontière (art. 4 a 2, 4 b 1, 6 c) et à une facture de retraites. Si les lois civile
  et militaire sont lues, il faudra un chapitre propre dans ce volume. La section deviendra alors un renvoi.
- **A5** : la branche santé relève de la loi SSC. L'assurance maladie civile est un autre dispositif, sans volume
  santé dans le dépôt : une mention d'existence seulement, renvoi à cash-transfers (@sec-ct-other-aid) pour les
  bénéficiaires du NAF.
- **C4 a son domicile ici** (décision du 2026-12-22). Cash-transfers reçoit une phrase et un lien dans
  @sec-ct-programmes, près de Takaful-2.
- **Titre** proposé : « Social security: contributions, benefits and pensions », l'ancre restant inchangée. Options :
  (a) le garder, recommandé, car le chapitre couvre désormais les prestations et la santé ;
  (b) garder l'ancien titre, ce qui ne casse rien mais le rend inexact.
  À trancher par l'humain. Il faut alors mettre à jour la ligne de `index.qmd`, `#sec-social-security-plan`.

## 2. Règle de source donnée au rédacteur

| Origine | Traitement |
|---|---|
| Texte lu (loi, règlement, table annexée) | écrit |
| Rapport extérieur (Banque mondiale, FMI, SSA ; famille « rapports extérieurs », r. 10) | écrit en l'attribuant (« according to the World Bank »), marqué « annonce ». Jamais dans un tableau du droit, l'état du droit ou un registre |
| Communiqué SSC repris par Petra (plafonds 2025-2026) | écrit comme « announced by the Corporation » |
| Presse (Sawaleif, Al-Maqar, Jordan Times, Jordan News) | **non écrit**. Seule exception : l'encadré du projet de 2026 |

## 3. Sections dans l'ordre (ancres existantes conservées)

| # | Section (ancre) | Statut | Premier plan | Replié |
|---|---|---|---|---|
| 0 | Ouverture `#sec-social-security` | modifiée : +1 phrase sur les régimes hors SSC | — | — |
| 1 | Overview `#sec-ss-overview` | lignes de tbl-ss-breaks enrichies, points remplacés, plan étendu | tbl-ss-breaks (« loi fondatrice et principales étapes », une rupture) | — |
| 2 | Contributions `#sec-ss-calculation` | +taux volontaire, +art. 33, +art. 42 b, +plafond indexé | tbl-ss-rates | — |
| 3 | **Pension de vieillesse `#sec-ss-pensions`** | **déplacée** avant les réformes ; A2 | formule, majorations, minimum (règle), plafond, indexation, exemple chiffré, tbl-ss-pension-cases | callout « Early pension: reductions by age and combination with a wage » (tables 5, 7) |
| 4 | **Autres prestations `#sec-ss-branches`** (nouv.) | A1, 4 sous-sections : disability-death, work-injury, maternity, unemployment | tbl-ss-benefits | — (tables 1, 2, 4 de la loi : une phrase chacune) |
| 5 | Reforms `#sec-ss-reforms` (+ law-2014, reforms-2019-2024) | ajouts ponctuels ; naissances groupées de 2014 (santé, exclusion civile/militaire) avec renvoi | bloc réformes | registre (inchangé) ; **encadré non replié « A bill under discussion, December 2026 »** |
| 6 | State of law `#sec-ss-state-of-law` | renvois seulement | bloc état du droit | — |
| 7 | Young workers `#sec-ss-young-workers` | inchangée | tbl-ss-young | — |
| 8 | **Crise 2020-2021 `#sec-ss-crisis-2020`** (nouv.) | C4, attribuée à la Banque mondiale | tbl-ss-crisis | — |
| 9 | **Health insurance `#sec-ss-health`** (nouv.) | A5 | art. 3 en prose | — |
| 10 | **Civil and military schemes `#sec-ss-civil-military`** (nouv.) | A4 | fig-ss-pension-bill, puis le droit | callout « Budget line 'retirement and compensation', 2010-2014 » |
| 11 | Yield `#sec-ss-yield` | vide, TODO | — | — |

Aucune section n'est supprimée. Seul changement de place : `#sec-ss-pensions` passe de la 6e à la 3e position, ce qui
laisse les renvois intacts. Le paragraphe des pensions existant est gardé tel quel puis complété. Les TODO existants
sont repris dans le YAML. L'ancien TODO « règles militaires partielles ; prestations… non résumées » est clos par A1 ;
la partie militaire reste dans reforms-2019-2024.

## 4. Classement des textes nouveaux

Le chapitre garde **une seule rupture lue**, la loi 1/2014 (r. 15 : tableau « loi fondatrice et principales étapes »).

| Texte | Classement | Fondement |
|---|---|---|
| Loi 1/2014, art. 3 (branche santé) | naissance groupée dans la rupture 2014 ; ne jamais écrire « crée », car la loi 7/2010 n'a pas été lue | art. 3 lu |
| Loi 1/2014, art. 50-57 (chômage, compte d'épargne) | relève de la rupture 2014 ; même réserve | lu |
| Loi 1/2014, art. 4 a 2, 4 b 1, 6 c (exclusion des régimes civil et militaire) | relève de la rupture 2014 (champ) | lu |
| Loi 24/2019, art. 90 b-e (indexation plafonnée à 20 JD, montant égal) | **étape** de 2014. Autre lecture : ajustement. L'état antérieur n'est pas lu (« avant non relevé ») | lu (version anglaise ; arabe à vérifier) |
| Loi 24/2019, art. 42 b (25 % des cotisations maternité pour des programmes) ; art. 52 c (retraits du compte chômage) | ajustements | lus |
| Loi 11/2023, art. 44 a (maternité) ; art. 66 (décès hors service) | ajustements | lus |
| Règl. 74/2024 (maternité) | ajustement, inchangé | — |
| Loi 34/1959 retraite civile | hors épine SSC ; ligne « annonce » dans la section A4 ; **aucune rupture** | intitulé et date par source secondaire, texte non lu |
| Loi de retraite militaire (numéro inconnu), amendements de mars 2003 | hors épine ; annonce | lettre du gouvernement au FMI ; loi non lue |
| Fermeture aux nouveaux entrants : civil 1995, militaire 2002-2003 | **serait une rupture**, puisqu'elle ouvre un nouveau public à la SSC. Elle n'en porte pas tant qu'aucun article n'est lu ; écrite comme annonce, dates de sources discordantes | BM, SSA, FMI |
| Loi de défense 13/1992, ordonnances 1, 6, 9, 14, 24 (2020-2021), circulaire 30/2021, ordonnance 52 | **seraient une rupture d'un dispositif secondaire** (nouvel objet : soutien de revenu financé par l'assurance chômage). Aucune ne porte de rupture faute de texte lu. Les ordonnances 9 et 14 et l'activation de la loi sont écrites d'après la BM ; la circulaire 30, l'ordonnance 52 et Tadamon ne le sont pas | BM et MoP (non nationales), presse |
| Décisions du Conseil des ministres sur le minimum de pension (2019, 2020) | ajustements possibles ; **non écrites** | presse seulement |
| Projet de loi SSC 2026 | aucun classement (pas une loi) ; encadré « annonce » | presse |
| Règlement 83/2004 d'assurance maladie civile | hors sujet du dispositif ; existence par renvoi à cash-transfers | non lu ici |

**Étapes à proposer pour `dispositifs/social-security.yml`** : je ne les ai pas écrites, cela revient au documentaliste.
Il faudrait ajouter à l'étape 2019 l'art. 90 (indexation), en `portee: etape`, et à l'étape 2023 les art. 44 a et 66.
Il faudrait aussi une étape « 2020-2021, defence orders », `statut: annonce`, `portee: ajustement`, en attendant les
textes. Sans ces ajouts, le registre et le bloc des réformes n'en montrent rien.

## 5. Ce qui ATTEND (le rédacteur ne l'écrit pas)

- Valeurs du minimum de pension (100, 125, 160 JD) : on écrit la règle de l'art. 89 a, sans montant.
- Plafond de salaire et plafond chômage 2014-2024 : seuls 2025 et 2026 sont écrits, comme annonce.
- Salaire et pension moyens des assurés (rapport SSC via la presse) ; population couverte ; rendement de la SSC.
- Durée du congé de maternité (Code du travail non lu).
- Valeurs intermédiaires des tables 5, 6 et 7 (seules les bornes sont écrites) ; table 4 (parts des survivants).
- Assiette de la majoration pour charges, donc pas de colonne « avec conjoint » dans les cas-types.
- Calendrier des paliers 2014-2017 ; taux avant 2014.
- C4 : montants par travailleur de l'ordonnance 9, circulaire 30/2021, ordonnance 52, Tadamon, dépenses et
  bénéficiaires par programme.
- A4 : articles et JO des lois de fermeture ; règles de pension des régimes civil et militaire ; série budgétaire
  2009-2026 hors 2010-2014.
- A5 : statut 2026 de la branche santé hors corpus ; taux et bénéficiaires de l'assurance maladie civile ; montants du
  fonds 8113 et du programme 4625.
- Projet 2026 : rien au-delà des trois mesures de l'encadré.

## 6. Figures et tableaux attendus

| Objet | Série et source | Nature → vue rapportée | État |
|---|---|---|---|
| tbl-ss-pension-cases (W × années) | règle, art. 62 b, 89 b, 91 a | montant individuel. Cas-types en JD de l'année du droit (2024), sans série | **faisable** : script versionné et instantané (backlog socle : calculateur de cas-types), pas de calcul à la main |
| tbl-ss-benefits | texte | règles (taux) | faisable |
| tbl-ss-crisis | BM, Box III.2 | règles | faisable, attribué |
| fig-ss-pension-bill (2014-2023) et nombre de pensionnés | MoF, rapports semestriels, tableau des retraités → `jo-mof-pension-bill` | agrégat : part des dépenses totales et courantes (`jo-cbj-depenses`, `jo-cbj-depenses-courantes`) et du PIB (`jo-pib-courant`, base dite), jamais de JD constants. Effectif : part de la population (`jo-population`) | **après travail de données** : entrée de catalogue et instantané. Réformes à marquer : aucune réforme datée du périmètre dans 2014-2023 (la fermeture de 2003 est hors fenêtre) |
| Escalier du plafond de salaire 2014-2026 | communiqués SSC | montant individuel : JD courants et constants (`jo-ipc`) | **à documenter d'abord** (2014-2024 non lus) ; réformes à marquer : 2014 (3 000 JD) |
| Escalier des réductions de la retraite anticipée, 2014 contre 2019 | tables de l'art. 64 | taux, sans rapport | **à documenter d'abord** (table 5 complète) |
| Callout « ligne budgétaire 2010-2014 » | loi de budget 2012, tableau 6 | agrégat de la famille budgétaire ; tableau court replié, non raccordé à la série MoF | faisable (5 valeurs, dont 4 estimations) |
| Recettes et dépenses de la SSC (yield) | rapports annuels SSC | agrégat | **à documenter d'abord** |

Aucun tableau brut de barème : les tables 5, 6 et 7 vont dans un callout ou un escalier.

## 7. Glossaire : ancres par section

Toutes les entrées existent, avec le statut `provisoire` sauf deux qui sont `valide`.

| Section | Ancres |
|---|---|
| ouverture, overview | #g-wage-ceiling, #g-old-age-pension, #g-civil-retirement-law, #g-military-retirement-law, #g-health-insurance-branch |
| calculation | #g-wage-ceiling |
| pensions | #g-old-age-pension, #g-dependant-increase, #g-minimum-pension, #g-pension-indexation, #g-early-pension |
| branches | #g-natural-disability-pension, #g-lump-sum-compensation, #g-daily-allowance, #g-maternity-allowance, #g-unemployment-allowance, #g-unemployment-insurance-fund |
| reforms | #g-early-pension, #g-pension-indexation |
| crisis-2020 | #g-defence-law, #g-istidama, #g-unemployment-insurance-fund |
| health | #g-health-insurance-branch, #g-civil-health-insurance |
| civil-military | #g-civil-retirement-law, #g-military-retirement-law, #g-pension-bill |

Entrées manquantes à créer avant la rédaction : himaya, musaned, tamkeen-iqtisadi, mandatory (deferred) old-age
pension (art. 63), Medical Reference.

## 8. Questions au documentaliste

1. Table 5 (art. 64) en entier ; tables 6 et 7 ; table 4.
2. Plafond de salaire et plafond chômage 2014-2024 : ouvrir les communiqués SSC.
3. RF-A4-1 : lois de fermeture et réconciliation des dates (1995 contre 2003). Recommandation : chercher d'abord
   l'amendement de mars 2003 de la loi militaire, que la lettre au FMI désigne.
4. RF-C4-1 : ordonnances 9, 14 et 24 au JO ou sur pm.gov.jo. Elles feraient de 2020 une rupture du dispositif secondaire.
5. RF-A5-1 : décision du Conseil des ministres sur la branche santé, ou absence établie sur le site SSC.
6. Rapports annuels de la SSC (yield, population couverte, salaire moyen des cas-types).

## 9. Désaccords possibles et risques

- **Art. 90 (2019)** : étape ou ajustement. Je retiens l'étape, parce que le mécanisme d'indexation change de forme
  (montant égal, plafond) ; la revue tranche.
- **Fermeture civile et militaire** : elle serait la deuxième rupture du chapitre si les lois sont lues, et le tableau
  des ruptures changerait alors de forme. Le risque est de la sous-présenter : la section A4 la place donc au premier
  plan, comme annonce.
- **C4 entièrement attribué à la Banque mondiale** : le lecteur pourrait prendre les paramètres pour du droit. Le
  titre du tableau et la phrase d'ouverture doivent dire « as described by the World Bank ».
- **Facture de retraites MoF** : son périmètre inclut les militaires assurés à la SSC. La présenter comme « coût des
  régimes fermés » serait faux ; la légende doit dire le périmètre.
- **Encadré du projet 2026** : il pourrait passer pour du droit. Il n'est pas replié mais titré « bill », et il est
  exclu des tableaux et de l'état du droit.
- **Le callout des tables de l'anticipée** cache les valeurs intermédiaires. Le texte principal garde les bornes et
  le barème 2019 complet (r. 21).

## 10. Lignes de backlog proposées

Je ne les ai pas écrites : d'autres chantiers sont ouverts.

- [ ] Plan social-security 2026-12-22 : décider le titre du chapitre ; ajouter au dispositif l'art. 90 (2019), les
  art. 44 a et 66 (2023) et une étape « defence orders 2020-2021 » (annonce).
- [ ] Données : série `jo-mof-pension-bill` 2014-2023 (et pensionnés), entrée de catalogue et instantané ; script de
  cas-types de la pension (tbl-ss-pension-cases).
- [ ] Glossaire : créer himaya, musaned, tamkeen-iqtisadi, deferred old-age pension, medical-reference (provisoire).
- [ ] cash-transfers : phrase de renvoi de @sec-ct-programmes vers @sec-ss-crisis-2020.
