# Fiche du plan révisé — chapitre « Cash transfers » (volume cash-transfers), 2026-12-22

Plan structuré : `cash-transfers-cash-transfers-plan-2026-12-22.yml` (contrôle : `uv run ppg-scaffold --plan … --sortie /tmp/ct-plan.qmd`
passe sans avertissement, 32 emplacements de prose, 2 blocs). Remplace le plan du 2026-12-06 (conservé).
Matériau : chapitre existant, `dispositifs/national-aid-fund.yml`, notes C1 (`cash-transfers-research-note-2026-12-22.md`)
et C3 (`…-2026-12-22-b.md`). Aucun fait ajouté ; aucun `.qmd` écrit.

## 1. Type de chapitre, frontière, livre et dépôt

- Chapitre de dispositif, une seule rupture (loi n° 36 de 1986) : tableau « loi fondatrice et principales étapes » (r. 15), pas de
  section `reformes`. Fichier de 233 lignes : pas de scission ; il en comptera environ 300 après révision.
- **Cœur** : ce que le Fonds paie chaque mois en vertu de l'art. 8 — aide financière mensuelle et lignée Takaful-1 → UCT, avec
  les transferts d'urgence qui l'ont élargie. **Secondaire** : ce qui aménage le cœur pour un événement, un besoin ou un groupe
  (aides d'urgence, immédiate, de réhabilitation, complémentaire trimestrielle, aide d'hiver, Takaful+, assurance maladie).
- **Hors du Fonds, avec renvoi** : programme du pain (le Fonds prête son ciblage ; domicile : volume subsidies,
  `#sec-sub-bread-programme`) ; prestations de crise de la SSC et Istidama (domicile : social-security, `#sec-ss-crisis-2020`, en cours) ;
  alimentation scolaire (ministère de l'Éducation et PAM, ciblage géographique) : un alinéa de frontière seulement, pas de section.
  Le programme 4625 « assurance maladie » du ministère de la Santé n'est pas imputé au Fonds.

## 2. Sections (ordre du plan type) — premier plan / replié

| Section (ancre) | Type | Établit | Premier plan | Replié |
|---|---|---|---|---|
| Ouverture `#sec-cash-transfers` | — | objet, loi de 1986 art. 6 et 8 | inchangée | — |
| Overview `#sec-ct-overview` | en_bref | deux programmes, lignée, une rupture, 284 M JD | `tbl-ct-breaks` (4 col.) + 2 lignes d'étape (2019 Takaful-1 ; 2020-2021 Takaful-2/3, « instructions not found ») ; 4 points | — |
| The National Aid Fund and its law `#sec-ct-fund-and-law` | mise_en_place | art. 6 et 8 ; instructions 3/2022 « modifiant » des instructions originales introuvables | prose | bloc `reformes` (engendré) |
| The programmes and the households covered `#sec-ct-programmes` | calcul | la lignée : nature, dates, base, ménages, fréquence | `tbl-ct-programmes` élargi (5 col. : programme, nature et fréquence, période, ménages, base juridique) ; écarts en note de tableau | — |
| ↳ Takaful-1, 2019-2021 `#sec-ct-takaful-1` (nouvelle) | | antécédent 2018, conception, formule, cohortes, trimestriel, crédits, financement | prose | — |
| ↳ The emergency transfers of 2020 and 2021 `#sec-ct-emergency` (nouvelle) | | Takaful-2/3, pic, clôture ; renvoi SSC | prose ; `tbl-ct-amounts` **déplacé ici** (ancre gardée) | — |
| ↳ Households and amounts since 2015 `#sec-ct-series` | | séries 2015-2022 | `fig-ct-monthly-aid`, `fig-ct-takaful` | `tbl-ct-series-monthly` (déjà `.controle-source`) |
| ↳ Eligibility and targeting of the UCT `#sec-ct-uct-targeting` | | critères 2022, mensualité, portefeuilles | `tbl-ct-uct-poverty-line` | — |
| Amounts `#sec-ct-amounts` | calcul | barèmes en vigueur 2022, 2023, 2026 | `tbl-ct-coverage`, `tbl-ct-special-cases` | — |
| Targeted aid and additional services `#sec-ct-other-aid` (**promue au niveau 2**, ancre gardée) | secondaire | ce que le Fonds paie ou donne en plus | intro | — |
| ↳ Emergency, immediate and rehabilitation aid `#sec-ct-targeted-aid` (nouvelle) | | 4 aides, 2015-2022 ; règle des 5 ans | `fig-ct-targeted` | — |
| ↳ Winter aid and fuel support `#sec-ct-winter-aid` (nouvelle) | | 2022 | `tbl-ct-winter` | — |
| ↳ Services in kind and health insurance `#sec-ct-services` (nouvelle) | | Takaful+, assurance maladie | prose | — |
| ↳ Bread support and school feeding `#sec-ct-bread-school` (nouvelle) | | frontière | 2 phrases + 1 alinéa | — |
| What the Fund costs `#sec-ct-cost` | rendement | famille budgétaire | `fig-ct-yield` (bloc), `tbl-ct-cost` | — |
| ↳ The World Bank project P173974 `#sec-ct-world-bank` (nouvelle) | | financement extérieur, chiffres de projet | `tbl-ct-world-bank` (court, nouveau) | — |

Rien n'est replié de neuf : les tableaux sont courts ou en vigueur (r. 19). L'économique d'abord : ménages, montants et coût
avant les critères ; le financement BM sous le coût, famille « rapport extérieur » séparée de la famille budgétaire (r. 10).

## 3. Grandes réformes et classement des textes

Une rupture ; aucune grande réforme nouvelle. Classement (lecture recommandée, A) :

| Texte | Classement | Statut / remarque |
|---|---|---|
| Loi n° 36 de 1986, art. 6, 8 | **rupture** (création, financement budgétaire) | JO `annonce` |
| Instructions de 2016 de l'aide complémentaire trimestrielle | ajustement (secondaire) | connues par le rapport seul |
| Modification 2017 des instructions (divorcées : récurrente → temporaire) | ajustement (aide mensuelle) | rapport 2018 seul ; numéro, date non relevés |
| Modification 2018 des instructions de l'aide d'urgence (nouvelles catégories) | ajustement (secondaire) | idem ; relèvement à 110 JD/trimestre de l'aide complémentaire 2018 : ajustement |
| Programme de soutien complémentaire Takaful-1 (décision fin 2018, lancement mai 2019) | **étape** (de la loi de 1986) | **aucun texte lu** : ligne de registre signalée, pas de rupture |
| Takaful-2 (avril-juin 2020), Takaful-3 (2021) | étapes temporaires | aucun texte lu (rapports NAF, BM) |
| Accords de prêt BM P173974 (2020, 2021, 2022) | hors classement juridique : financement | documents BM lus, pas de texte jordanien |
| Instructions modifiées n° 3 de 2022 (UCT) | **étape** | lues (art. 1, 14-20) ; JO non relevé |
| Instructions modifiées n° 5 de 2023 | étape | lues |
| Instructions de 2026, cas particuliers | étape | lues, JO 6043 |
| Système 83/2004 d'assurance maladie civile, art. 42 | texte d'un autre dispositif (santé) | `annonce`, non lu |
| Stratégie nationale de protection sociale 2019-2025 | contexte | annonce (BM 2021) |
| Programme du pain 2019/2020 ; alimentation scolaire | hors sujet (renvoi / frontière) | — |

**Lecture B (désaccord possible)** : Takaful-1/UCT comme seconde rupture — nouveau public (pauvres hors des catégories de l'aide
mensuelle), nouvel instrument (formule de ciblage), nouveau financeur (BM, 2020). Pour : c'est ce que disent les rapports du
Fonds et la BM. Contre : le texte fondateur de 2019 n'est pas lu, et l'instruction 3/2022 se dit « modificative ». Recommandation :
A tant que les instructions originales manquent ; basculer en B dès qu'elles sont lues (le tableau `tbl-ct-breaks` deviendrait
alors un tableau de ruptures à deux lignes de tête). La revue humaine tranche.

**Proposition pour `dispositifs/national-aid-fund.yml`** (non modifié) : scinder l'étape « 2020-2021 » en `takaful-1-2019`
(portee etape, statut annonce, textes : rapports NAF 2018 p. PDF 11, 2020 p. PDF 42) et `emergency-2020-2021` ; `ce_que_cherche` :
« objet non relevé » partout sauf les titres d'instructions lus ; `avant`/`apres` comme dans `tbl-ct-breaks`.

## 4. Écarts à écrire (pas à trancher)

1. Nom UCT : 2022 (instructions, manuel) / 2024 (aide-mémoire BM 2025) — une fois, dans `#sec-ct-programmes` (déjà fait).
2. Takaful-2 : 241 332 (BM 2025) / 246 000 (BM 2021) / 236 001 (somme des gouvernorats, NAF 2020) — trois bases.
3. Takaful-3 : 155 376 (BM) / 154 690 (NAF) ; cible 100 000 + ~60 000 ; « six paiements bimestriels » / « trimestriel » (NAF 2021).
4. Takaful-1 2020 : 65 M JD annoncés (rapport 2018) / 70 M alloués (manuel) / 60 M coût annuel (rapport 2020).
5. Ménages : indicateur PBC 251 059 (projet) / 194 137 UCT (mai 2025) ; 234 372 → 171 837 non publié (sens inexpliqué).
6. 396 700 = 241 332 + 155 376 : double compte inconnu.

## 5. Figures et tableaux

| Objet | Série / source | Nature → vue | État |
|---|---|---|---|
| `fig-ct-monthly-aid` (existante) | rapports NAF | montant individuel → JD constants (fait) ; total → courant + poids via `fig-ct-yield` | faisable ; **marquer 2017** (modification des instructions) et 2019/2022 (déjà) |
| `fig-ct-takaful` (existante) | rapports NAF | effectifs → part des ménages (dénominateur DoS à ajouter) ; montants agrégés → part de la dépense | après travail de données (nombre de ménages, DoS) |
| `fig-ct-targeted` (existante) | rapports NAF | agrégats → part de la dépense du Fonds ; effectifs | faisable ; **marquer 2017 et 2018** (r. 27c) |
| `fig-ct-yield` (bloc) | lois de budget | agrégat → part de la dépense et du PIB | fait |
| Crédits Takaful-1 2019-2022 (30/70/100/140 M JD) | manuel UCT p. 4 | agrégat → part de la dépense de l'État et du PIB, pas de JD constants | phrase maintenant ; panneau de `fig-ct-takaful` après travail de données (dénominateurs 2019-2022) |
| Frise des programmes 2019-2025 (TODO existant) | rapports NAF + BM | effectifs, deux familles séparées par le trait | à documenter d'abord (instructions Takaful) |
| `tbl-ct-programmes` élargi, `tbl-ct-world-bank` (nouveau) | NAF, BM | tableaux courts de faits, non des séries | faisables |
| `tbl-ct-amounts` déplacé | MOPIC p. 26 / NAF 2020 p. 32 | barème court | titre à régler (question 1) |

## 6. Registre de destination (chapitre existant)

- Overview : tout conservé ; `tbl-ct-breaks` +2 lignes ; 4ᵉ point enrichi ; phrase de plan mise à jour ; 3 TODO conservés (+1).
- `#sec-ct-fund-and-law` : conservé ; +1 phrase ; TODO conservé (+1).
- `#sec-ct-programmes` : intro et `tbl-ct-programmes` conservés (élargis) ; alinéa 2022 conservé ; phrase 455 913 / 19,3 % /
  109 327 **déplacée** vers `#sec-ct-world-bank` ; alinéa Takaful-2/3 **déplacé** vers `#sec-ct-emergency`.
- `#sec-ct-series` : conservée ; alinéa Takaful-1 (annonces 2018, coûts 60/100 M, trimestriel) **déplacé** vers `#sec-ct-takaful-1`,
  `fig-ct-takaful` et ses sources restent ; TODO Internet Archive conservé (dans `#sec-ct-programmes`).
- `#sec-ct-uct-targeting` : conservée ; TODO conservé.
- `#sec-ct-other-aid` : promue au niveau 2 ; ses alinéas répartis dans 4 sous-sections ; renvoi `#sec-sub-cash-compensation` dans
  `#sec-ct-winter-aid` ; TODO carburants dans `#sec-ct-winter-aid`, TODO Internet Archive conservé au programme.
- `#sec-ct-amounts` : 1ᵉʳ alinéa et `tbl-ct-amounts` **déplacés** vers `#sec-ct-emergency` (phrase de renvoi à la place) ; le reste
  et le TODO conservés. Formule de 2023 conservée.
- `#sec-ct-cost` : inchangé ; 2 TODO conservés ; + phrase de renvoi aux crédits Takaful-1.
- Aucune ancre `RECHERCHE` au chapitre actuel. Rien de supprimé.

## 7. Glossaire (`glossaire.yml`) — ancres à utiliser

`#g-national-aid-fund`, `#g-monthly-financial-aid`, `#g-unified-cash-transfer` (synonymes Takaful-1, Takaful), `#g-emergency-cash-transfer`,
`#g-daily-wage-workers`, `#g-targeting`, `#g-performance-based-condition`, `#g-unified-national-registry`, `#g-estimated-income`,
`#g-istidama`, `#g-emergency-aid`, `#g-civil-health-insurance`, `#g-bread-support-programme`, `#g-national-school-feeding-programme`,
`#g-poverty-pockets`. **Absentes (au terminologue)** : immediate aid (معونة فورية), physical rehabilitation aid (معونة التأهيل الجسماني),
quarterly additional aid, winter aid, Takaful+, electronic wallet, Jordan Social Registry.

## 8. Questions au documentaliste (instruites)

1. **`tbl-ct-amounts`** : MOPIC p. 26 rattache 50/70/136 JD sur six mois au complément de la composante 1.3, annulée à l'AF1 ; le
   même barème est celui de Takaful-2 (NAF 2020 p. 32, mensuel, trois mois). Options : (a) retitrer « Takaful-2, 2020 » sur NAF 2020
   — pour : source primaire du Fonds ; contre : perd la durée de six mois ; (b) garder « 2021 » avec la mise en garde — pour : rien
   à relire ; contre : risque de décrire un transfert jamais versé ; (c) retirer le tableau, phrase seule. **Recommandation** : (a)
   après relecture de MOPIC p. 26 et NAF 2021 p. 22-23 ; d'ici là, (b) avec les deux lectures écrites.
2. Instructions originales de Takaful-1 (2019) et des transferts d'urgence (fiche `naf-instructions-takaful1-2019`) : commandent le
   classement (§3, lecture B) et le barème avant 2022.
3. Cohortes : « 85 000 (25 000 de plus) » contre 85 000 − 55 000 = 30 000 ; MOPIC « 25 000 sur 85 000 ».
4. Système 83/2004 (art. 42, catégories, JO) ; article de la loi de 1986 qui porte l'objectif « assurance maladie ».
5. Barème en JD de Takaful-3 ; instructions modifiées de 2017 et 2018 ; instructions de l'aide d'hiver.
6. Verser au corpus le Restructuring Paper RES01164 et le RSA AF 2021.

## 9. Risques du plan

- Le chapitre gagne cinq sous-sections : risque de dispersion ; chaque fait n'est raconté qu'une fois (r. 17), les autres lieux renvoient.
- Le lien `#sec-ss-crisis-2020` est cassé tant que la section social-security n'est pas écrite (TODO rédacteur).
- Les chiffres de projet BM (USD, 251 059, 455 913) pourraient être lus comme chiffres du Fonds : ils restent dans `#sec-ct-world-bank`.
- L'alimentation scolaire, hors Fonds, pourrait brouiller la frontière : un alinéa, explicitement « outside the Fund ».
- Promouvoir `#sec-ct-other-aid` au niveau 2 change la numérotation des sections (pas les ancres).
