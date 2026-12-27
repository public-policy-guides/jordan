# Fiche du plan — chapitre « Price subsidies » (volume subsidies)

Plan structuré : `subsidies-subsidies-plan.yml`. Cible : `site/en/subsidies/_subsidies.qmd` (préfixe `sub`).
Matériau : `subsidies-research-note.md`, `subsidies-legal-note.md`, section `sec-fw-subsidies` du
framework, séries `jo-budget-subv-*`, `jo-budget-compensation-carburants`, `jo-budget-filet-social-*`.
Aucun fait ajouté. Projet de dispositif : `subsidies-dispositif-draft.yml` (validé par le schéma).
Contrôle : `uv run ppg-scaffold --plan docs/notes/subsidies-subsidies-plan.yml --measure
docs/notes/subsidies-dispositif-draft.yml --sortie /tmp/y/_subsidies.qmd` passe sans avertissement
(45 emplacements de prose, 5 blocs). Sans `--dispositif`, échec attendu (registres).

## Type, livre, domicile
Chapitre de dispositif, une seule épine : la subvention sur les biens du budget général (article 253
« إعانات لدعم السلع ») et son remplacement, trois fois, par une compensation en espèces. Volume
`subsidies`, partie III (D.31), après `sales-tax`. Pas de scission maintenant (matière mince). Si les
textes arrivent et que le chapitre dépasse ~25 000 mots, deux chapitres : denrées / énergie.
- **Domicile ici** : article 253 et intitulés successifs, compensation carburants 2012-2014,
  programme du pain 2018-2020 (phase 3 par le NAF comprise), électricité et eau hors budget.
- **Cash-transfers** garde la loi du NAF, Takaful, l'UCT et l'aide récurrente. Il reçoit une phrase et
  un lien vers `sec-sub-cash-compensation` (sa phrase actuelle « separate chapter » suffit, lien à ajouter).
- **Sales-tax** garde l'exonération du pain (tableau 3) et la taxe spéciale sur les produits pétroliers. Ici, une
  phrase et un lien.
- **Framework** (`sec-fw-subsidies`) : voir le registre de destination.

## Frontière cœur / secondaire
- **Cœur** : la subvention sur les biens payée par le budget (article 253), en deux composantes,
  denrées (blé, pain, farine, fourrage) et produits pétroliers. Sans elle, le dispositif n'existe pas.
  Le bulletin du MoF de 2008 la définit ainsi (« Goods = Foods + Oil »).
- **Secondaire 1** : les compensations en espèces. Elles aménagent la suppression pour un public, les
  ménages. Elles naissent dans les réformes de 2012 et 2018.
- **Secondaire 2** : l'électricité et l'eau. Subvention hors budget général (NEPCO, WAJ), autre
  financeur, mesurée par le FMI.
- Le **GPL** n'a pas de section : une seule phrase du FMI. Il est traité dans le calcul et dans la
  réforme de 2012.
- Le **fourrage** reste dans le cœur (article 253).

## Classement des étapes
| Étape | Classement retenu | Lecture concurrente | Texte |
|---|---|---|---|
| 1988-89 subventions ouvertes | rupture **candidate** (naissance) ; mise en place | — | non vu (FMI IEO) |
| fin 1990 rationnement | étape de 1988-89 | ajustement | non vu |
| 1994 tests de ressources | étape de 1988-89 | rupture (nouveau public) | non vu |
| 1996 prix au coût, compensation NAF | rupture **candidate** (nouvel instrument, financeur NAF) | — | non vu |
| 2005-fév. 2008 ajustements par paliers | étape (préparation de 2008) | rupture datée de 2005 | non vu |
| fév. 2008 mécanisme automatique | rupture **candidate** (nouvel objectif : prix mondiaux) | — | non vu |
| janv. 2011 gel | étape de 2008 (suspension) | ajustement (prix figés) | non vu |
| 14 nov. 2012 suppression + transfert | **rupture** (nouvel instrument, nouveau public) | — | loi de budget 2014 (tabl. 6), discours 2013 ; décision non vue |
| 1er janv. 2013 ajustement mensuel | étape de 2012 | étape de 2008 (rétablissement) | non vu |
| 2015 fin de la compensation | étape de 2012 | — | loi de budget 2016 (ligne à 0) |
| 2018 art. 253 réduit, art. 255 créé | **rupture** (rubrique de l'art. 255) | — | loi de budget 2018 ; décision sur le pain non vue |
| 2019-2020 programme du pain par le NAF | étape de 2018 | 2019 (MOP) / 2020 phase 3 (NAF) | rapport NAF 2020 |
| 2021-2026 art. 253 « blé et fourrage », « denrées stratégiques », « biens » | ajustements (intitulé ; objet non relevé) | rupture si la hausse de 2023 répond à un nouvel objet | lois de budget |
| 2015 régulateur (EMRC, ch. 8180) | ajustement (électricité) | — | lois de budget des unités |
| nov. 2016 mécanisme tarifaire | étape (électricité) | — | non vu (déclaration FMI) |
| Électricité hors budget, NEPCO | constat, pas d'étape | — | FMI, bulletin MoF |

**Bilan** : deux ruptures reposent sur un texte lu (2012, 2018). Trois sont candidates, connues
seulement par le FMI (1988-89, 1996, 2008) : leur `portee` reste vide dans le dispositif. La vue
d'ensemble les présente quand même en cinq lignes, avec les cellules « Text not seen » et « not
recorded » (r. 15). Pour cette raison, le plan n'a pas de bloc `reformes` engendré : il ne donnerait
que deux lignes et contredirait le récit.

**Ne jamais publier** :
- le mois de la décision de 2018 ;
- les lois citées de mémoire par la note juridique (18/1998, 13/1992, 64/2002, 10/2018) ;
- 27 JD et 22,12 JD par personne (quotients calculés) ;
- les « émeutes du pain » ;
- le seuil de 0,5 % du PIB de 1989 ;
- la dette NEPCO+WAJ de mi-2018 ;
- les tarifs d'électricité.

Les décisions non vues s'écrivent toujours « decision (text not seen; reference forthcoming) ». Les
textes de la note juridique proposés sans lecture n'entrent qu'en question au documentaliste.

## Sections, premier plan et replié
1. **Overview**. Ouverture avec l'encadré de lecture des dates (réalisé N−2, estimations). Tableau
   `tbl-sub-breaks` en prose, cinq lignes. Quatre points. Poids : 217,6 M JD en 2024, part des
   dépenses à calculer. Frise en TODO.
2. **Open-ended food subsidies, 1988-1995** (mise en place). Antécédent avant 1988 : TODO.
3. **What the budget pays and how prices are set** (calcul) : chaîne article 253 / tableau 6 ;
   régimes de prix des carburants (FMI) ; GPL ; taxes (renvoi). Pas de formule.
4. **The major reforms** : quatre sous-sections (1996, 2005-2008, 2012, 2018), chacune suivie d'un
   entre-temps. Replié : deux registres, « Food subsidies, 1988-2026 » et « Fuel subsidies and fuel
   prices, 2005-2015 » (régimes `food` et `fuel`, un registre par élément du cœur).
5. **Subsidies in force on 1 January 2026** : article 253, 251 M JD estimés. Carburants : « dernier
   régime documenté ». Population : la dernière mesurée (2020), datée. Le bloc `etat_du_droit` sera
   ajouté avec le dispositif.
6. **Cash compensation for the removal of subsidies** (secondaire) : transfert carburants 2012-2014 ;
   programme du pain 2018-2020.
7. **Electricity and water** (secondaire). Replié : registre `electricity`.
8. **What the subsidies cost, 2003-2026** : une sous-section par famille et par source. Lois de
   budget (`tbl-sub-goods`, `tbl-sub-compensation`) ; MoF 2003-2008 ; article 253 de 2016 à 2026 ;
   versements mensuels 2025-2026 ; FMI 2011-2016.
9. **Who gains from fuel subsidies: the IMF assessment of 2012** (autre, place « économie »).
10. **In the national accounts** (comptes) : D.31. Les compensations en espèces n'en relèvent pas.
    Comparateur : impôts nets sur les produits.

Réformes à marquer sur toute figure : 1996, 2008, 2011, nov. 2012, 2018.

## Figures et tableaux
| Objet | Séries | État |
|---|---|---|
| `tbl-sub-goods` (denrées, denrées+carburants, fourrage, blé+fourrage, biens) | existantes | **faisable** (engendré) |
| `tbl-sub-compensation` (compensation carburants, filet social ×3) | existantes | **faisable** (engendré) |
| `tbl-sub-breaks` (vue d'ensemble) | aucune (prose) | faisable |
| JD de 2025, part des dépenses générales et du PIB (base 2023), 2008-2024 | existantes + déflateur | après travail de données : calcul par `scripts/constant_dinars.py`. La figure multi-intitulés sans raccord n'est pas prise en charge par le bloc `serie` (cellule ou évolution du socle) |
| Denrées / pétrole 2003-2008 (MoF) | **nouvelle** `jo-mof-subv-*-2003-2008` | après relevé ; en-têtes à relire |
| Article 253, 2016-2026 | **nouvelle** `jo-budget-art-253` | après relevé |
| Versements mensuels 2025-2026 | **nouvelle** `mof-subv-produits-mensuel` | à documenter d'abord (somme incohérente) |
| FMI carburants / denrées 2011-2016 | **nouvelles** `imf-subv-*` | après relevé (famille rapport extérieur) |
| Bénéficiaires du pain 2020, 7 groupes | tableau NAF | à documenter d'abord (relire l'image) ; totaux seuls d'ici là |
| Prix du diesel intérieur et international (FMI, fig. 2) | aucune | à documenter d'abord |
| Recettes de NEPCO (bulletin, tableau 54) | aucune | à documenter d'abord (lecture « résultat net ») |
| Frise 1988-2026 | dispositif | après création du dispositif |

## Registre de destination (matière existante du framework)
- `sec-fw-subsidies` : le **tableau `tbl-fw-subsidies-goods` est déplacé** ici (`tbl-sub-goods`) ;
  la colonne « Fuel compensation » passe dans `tbl-sub-compensation`. Le framework garde une phrase et
  un lien.
- **`tbl-fw-subsidies-support`** reste au framework (unités, institutions, aide du NAF). Ses trois
  colonnes du filet social sont reprises ici dans `tbl-sub-compensation` : un tableau court tiré des
  mêmes données, r. 31.
- **Alinéa « From 2009 to 2012 … »** : déplacé ici (rendement, lois de budget). Au framework, il est
  réduit à la phrase sur les unités et l'aide du NAF, avec un renvoi.
- **TODO « relire à l'image »** : reste au framework (il porte aussi les unités).
- **TODO « دعم السلع / rapprochement »** : déplacé ici (`cost-article-253`). L'identité de l'article
  est désormais `verifie` (tableau 15 de la loi 2022, p. 28 : « إعانات لدعم السلع ») ; le contenu
  de la ligne, produit par produit, n'est pas enregistré (dit dans le chapitre).
- Ces changements du framework se font dans un **second temps**, après la revue humaine de ce plan.

## Dispositif : créer maintenant, forme minimale
Le dispositif est à créer **au démarrage du volume**, avant `ppg-scaffold` :
- le plan a des registres, donc le squelette exige un dispositif ;
- en revanche, une clé `dispositif` pointée vers un fichier absent ferait échouer
  `ppg-generate`, que lance `ppg-verify-all`.

Marche à suivre :
1. Copier `subsidies-dispositif-draft.yml` en `dispositifs/subsidies.yml`. Le projet compte 16
   étapes, les régimes `food`, `fuel` et `electricity`, et ni paramètre ni `chemin`, donc aucun
   effet sur l'inventaire.
2. Décommenter la clé dans le plan.
3. Ajouter le bloc `etat_du_droit` à `in-force`.

Il corrige la proposition de la note juridique :
- pas de mois pour 2018 ;
- pas de quotient par personne ;
- la rupture 1996 n'est plus marquée ;
- l'étape 2018 est en `annonce` (JO des lois de budget non vu).

## Questions au documentaliste
- Décisions de 1988-89, 1996, février 2008, janvier 2011, 14 novembre 2012 et 2018 (pain) : textes et JO.
- Comité de tarification.
- Prix du pain, de la farine et du GPL.
- Bénéficiaire du versement de l'article 253 et sous-lignes par produit.
- Sort du programme du pain après 2020. Discordance 2019/2020.
- Période des 102,2 M JD.
- NAF 2020 p. 40-41 à l'image. IEO p. 61 à l'image.
- Tarifs et décisions de l'EMRC.
- Dette NEPCO+WAJ 2018 : 7,3 Md ou ~3 Md JD, les deux notes divergent sur la même page.
- Intitulé 2019-2020 : tableau 6 (« الدعم بما فيه… ») ou article 256 (« شبكة الأمان… ») ; un seul par phrase.
- Inclusion de la compensation 2012 dans l'intitulé regroupé.

## Risques du plan
- **Le repli peut cacher** que trois des cinq tournants n'ont aucun texte jordanien. La vue
  d'ensemble doit le dire en clair, pas seulement le registre.
- **Lier la ligne de 2018 au pain** est une lecture. Elle doit rester présentée comme telle.
- **« In force 2026 »** pour les carburants repose sur le FMI de 2013 : écrire « dernier régime
  documenté ».
- **Les intitulés successifs** invitent à une série continue : ne jamais additionner ni raccorder, et
  mettre les familles budgétaire et FMI côte à côte sans les identifier.
