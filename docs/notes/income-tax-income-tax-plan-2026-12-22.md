# Fiche du plan révisé — « Personal income tax » (volume income-tax), 2026-12-22

Plan structuré : `income-tax-income-tax-plan-2026-12-22.yml` (contrôle `ppg-scaffold --dispositif
dispositifs/income-tax.yml` : passe, sans avertissement). Remplace, pour la suite, le plan du
2026-12-06 (`income-tax-income-tax-plan.{md,yml}`, conservé). Cible : `site/en/income-tax/_income_tax.qmd`.
Matériau : `income-tax-research-note.md` et `income-tax-research-note-2026-12-22.md` (§ cités « N2 »).
Aucun fait ajouté ; aucun `.qmd`, glossaire, bibliographie ni dispositif touché.

## 1. Frontière et type de chapitre

Inchangée : cœur = impôt des personnes physiques (barème art. 11, exemptions art. 9) ; secondaire =
contribution de solidarité (38/2018). Les ajouts de 2026-12-22 relèvent **du cœur** (exemptions,
recouvrement, revenus exonérés), pas d'un dispositif secondaire : ils vont en **sous-sections**, non
en sections `secondaire`. Le règlement de facturation 34/2019 relève de l'administration fiscale
(art. 23 F, ventes et services) : mentionné une fois, hors cœur. Chapitre de dispositif ; une seule
épine ; 167 lignes → pas de scission (le plan ajoute ~4 sous-sections courtes).

## 2. Ordre des sections (ancres existantes toutes conservées)

| # | Section (ancre) | Type | Changement | Premier plan | Replié |
|---|---|---|---|---|---|
| 1 | Overview (`sec-it-overview`) | en_bref | plan du chapitre étendu aux 4 sous-sections ; 4ᵉ point gras facultatif (couple / célibataire, illustratif) | tbl-it-breaks **inchangé** (aucune rupture nouvelle) | — |
| 2 | Origins (`sec-it-origins`) | mise_en_place | aucun | — | registre 1933-2018 |
| 3 | How the tax is computed (`sec-it-calculation`) | calcul | étape 4 renvoie à `sec-it-exemptions` ; renvoi aux cas-types | chaîne, formule | — |
| 3.1 | **Withholding from wages and pensions** (`sec-it-withholding`, nouveau) | sous-section | instr. 2/2019 | qui retient, sur quoi, barème mensuel (1/12 des exemptions), régularisation par la déclaration | callout « Who need not file a return, 2019 and 2020 onwards (regulation No. 59 of 2015 as amended, announced) » |
| 4 | The major reforms (`sec-it-reforms`) + 4 sous-sections | reformes | phrase d'entre-temps « Since 2019 » ; dans `reform-2018`, phrase sur l'étape du 1/1/2020 programmée par la loi | tableau des réformes | barème 1985 |
| 5 | The law on 1 January 2020 (`sec-it-state-of-law`) | etat_du_droit | titre et `date_etat` **gardés** (voir § 3) ; paragraphe « Since 2020 » (annonce) ; exemptions réduites à 2 phrases + renvoi | tbl-it-schedule-2020 (gardé), état du droit | registre des exemptions 2015-2020 |
| 5.1 | **Personal and family exemptions (art. 9)** (`sec-it-exemptions`, nouveau) | sous-section | art. 9 en détail | tbl-it-exemptions-2020 (une date, 3 col. : exemption, JD, article) ; dépenses justifiées ; couples ; femme soutien ; non-résident ; handicap (art. 4 A.20) | callout « Exemptions of art. 9, 2019 and 2020 onwards » |
| 5.2 | **Exempt pensions and end-of-service benefits** (`sec-it-pensions`, nouveau) | sous-section | art. 4 A.13-14, 6 K | 2 500 JD/mois exonérés ; indemnité de fin de service (9 % hors barème) | callout « Other exempt employment income (art. 4) » |
| 5.3 | **Three households: tax due under the 2020 law** (`sec-it-typical-cases`, nouveau) | sous-section | cas-types N2 § 3 | tbl-it-typical-cases, étiqueté *illustrative*, hypothèses en note | — |
| 6 | National solidarity account contribution (`sec-it-solidarity`) | secondaire | aucun | — | registre |
| 7 | What the tax yields (`sec-it-yield`) | rendement | aucun | fig-it-yield | — |

Pourquoi la retenue sous « How the tax is computed » : c'est le recouvrement du cœur (mécanisme), non
un dispositif ; placée après la chaîne, la procédure reste après l'économique. Pourquoi exemptions,
pensions et cas-types sous l'état du droit : ils décrivent le droit à partir de 2020 ; les cas-types
viennent après les règles qu'ils appliquent.

## 3. Titre « The law in force (2020-2025) » : refusé pour l'instant

Faits : arts 9 et 11 identiques dans la version EN 38/2018 (vu) et dans une consolidation arabe « jusqu'à
2026 » d'un site privé (secondaire) ; aucune loi modificative 2020-2025 trouvée ; JO et lob.gov.jo non
consultés ; pages ISTD non chargées (N2 § 1.1, § 5) → l'absence de modification n'est **pas prouvée**.
Options : (a) garder « The law on 1 January 2020 » + paragraphe « Since 2020 » marqué annonce —
exact, rien d'affirmé au-delà ; (b) « The law in force (2020-2025) » — affirme une stabilité non
établie ; (c) « The law from 1 January 2020 » — glisse vers (b) sans l'avouer.
**Recommandation (a)** ; passer à (b), ancre inchangée, quand la fiche `it-amendements-2020-2025` aura lu
une édition officielle consolidée.

## 4. Classement des textes nouveaux (aucune rupture nouvelle ; les 4 ruptures restent)

| Texte | Classement | Statut / remarque |
|---|---|---|
| Passage au 1/1/2020 (9 000 ; 1 000 contribuable et conjoint) | **étape** de la rupture `loi-2018` (programmée dans l'art. 9 de 38/2018) | vu (EN pp. 11-12) |
| Instructions exécutives 2/2019 (retenue, art. 12 F ; en vigueur 1/1/2019) | **étape** de `loi-2018` (mise en œuvre mensuelle du barème et des exemptions) | texte lu dans une republication privée (Sarh) ; JO non trouvé → **annonce** ; ne porte rien seul |
| Règlement 59/2015 modifié (dispense de déclaration, seuils 2019 / 2020+) | **ajustement** (seuils) d'un texte d'application de 34/2014 ; modification non datée | secondaire, JO non cité → **annonce**, replié |
| Règlement 34/2019 sur la facturation (JO 5572, p. 2517, 1/5/2019) | **hors sujet** du cœur (administration de la facturation, art. 23 F) ; une phrase | texte lu (Adaleh) ; JO **annonce** |
| Art. 4 A.13, A.14, A.20, B ; art. 6 K (loi 34/2014 modifiée) | règles du droit en vigueur (pas des textes nouveaux) | vu (EN pp. 7-8, 20) |
| Déclaration ISTD, Roya News 16/12/2019 | **contexte** de l'étape 2020 (pas un texte) | presse, vu |
| JoFotara (phases 2025), Fawateri | **non classés** : connus par blogs / extrait de recherche | ne portent rien ; attendent |
| Page « 2026 Income Tax Reform » (beaumont-capitalmarkets) | **écartée** | source commerciale |

Désaccord possible : l'instruction 2/2019 pourrait se lire comme naissance d'un dispositif (« retenue à
la source ») ; je la tiens pour une étape, la retenue existant avant 2019 selon toute vraisemblance, mais
**l'antécédent n'est pas dans le matériau** (question 3). Revue humaine.

Étapes à verser au dispositif par le documentaliste (le plan ne l'écrit pas) : `2020-exemptions`
(étape, `rupture_de: loi-2018`, `date_effet: 2020-01-01`, statut verifie) ; `instructions-2-2019`
(étape, `rupture_de: loi-2018`, statut annonce) ; `reglement-59-2015-seuils` (ajustement, annonce, date
inconnue). `ce_que_cherche` : « objet non relevé » pour les trois. Le registre d'origine (« 1933-2018 »)
devra alors changer de titre pour dire son contenu.

## 5. Registre de destination (chapitre existant)

- `sec-it-state-of-law`, alinéa « Art. 9 sets the exemptions from 2020… » : **déplacé** en `sec-it-exemptions`
  (développé) ; il en reste deux phrases + renvoi. La proposition « and at 23,000 JD for each taxpayer
  or spouse (art. 9 C) » est **à corriger** : elle interprète 9 C (« différence d'exemption »), dont le
  sens n'est pas établi (N2 § 2) ; citer l'article sans l'interpréter.
- `tbl-it-schedule-2020`, blocs `_gen/it-state-of-law-*`, TODO population : **gardés en place**.
- `sec-it-calculation`, étape 4 (« which the section on the law in 2020 sets out ») : renvoi repointé vers
  `@sec-it-exemptions` ; définitions *resident* / *dependant* gardées (liens glossaire ajoutés).
- `sec-it-reform-2018` : gardé ; une phrase ajoutée sur l'étape 2020. Aucun autre élément déplacé ni
  supprimé ; tous les TODO hérités restent.

## 6. Ancres du glossaire par section (entrées existantes seulement)

| Section | Ancres |
|---|---|
| overview | `#g-taxable-income`, `#g-national-solidarity-contribution` (déjà) |
| calculation | `#g-taxable-income`, `#g-personal-exemption`, `#g-resident-natural-person`, `#g-dependant` |
| withholding | `#g-withholding-tax` |
| state-of-law | `#g-personal-exemption`, `#g-dependant`, `#g-family-exemption-ceiling` |
| exemptions | `#g-personal-exemption`, `#g-dependant`, `#g-family-exemption-ceiling`, `#g-breadwinner`, `#g-resident-natural-person` ; `#g-electronic-invoicing-system` à la seule phrase sur le règlement 34/2019 |
| pensions | aucune entrée existante |
| typical-cases | `#g-personal-exemption`, `#g-dependant`, `#g-family-exemption-ceiling` |
| solidarity | `#g-national-solidarity-contribution` |

Première occurrence seulement par section. Entrées provisoires : `dependant` (degrés à relire),
`family-exemption-ceiling` (9 C non éclairci) — le lien ne doit pas en dire plus que l'article.
À proposer (non créées) : `documented-expenses-exemption`, `murabaha`, `gross-monthly-pension`,
`end-of-service-benefit`, `filing-exemption`.

## 7. Tableaux et figures

| Objet | Série / source | Nature → vue | État |
|---|---|---|---|
| tbl-it-schedule-2020 (existant) | art. 11 A.1 | taux → rien | gardé |
| tbl-it-exemptions-2020 (nouveau, une date) | art. 9, EN pp. 11-12 | montant individuel, à une date → JD courants (une seule date, pas de série) | faisable ; à remplacer par un bloc `valeurs` quand le dispositif aura ses paramètres |
| tbl-it-typical-cases (nouveau) | N2 § 3 (calcul refait) | simulation ; impôt en JD + taux moyen (calculé) ; pas de déflation (une seule législation) | faisable ; étiquette *illustrative* et hypothèses en note |
| fig-it-average-rate (TODO) | taux moyen selon le revenu, 3 ménages, loi 2020 | taux → rien | **après travail de données** : paramètres `bareme` et exemptions dans `dispositifs/income-tax.yml`, script versionné |
| fig-it-bareme-reel (non inscrit au YAML) | barèmes 2010, 2015, 2019 ; `jo-ipc` (2006-2025) | seuils et exemptions = montants individuels → monnaie constante 2025 ; marquer 2010, 2015, 2019, 2020 | **après travail de données** (paramètre barème au dispositif ; 1985-2009 exclu tant que l'art. 17 B de 57/1985 n'est pas tranché) |
| Registre des exemptions 2015-2020 (existant) | dispositif | — | gardé ; s'étendra avec l'étape 2020 |

Pas de tableau des seuils de dispense (règlement 59/2015) en série : quatre valeurs dans un callout.

## 8. Ce qui ATTEND (non écrit, ou écrit « announced »)

Non écrit : toute modification 2020-2025 et la « réforme 2026 » ; répartition de l'exemption des
personnes à charge entre conjoints ayant chacun un revenu et sens de 9 C ; cas-type couple à deux
salaires ; lien JoFotara / Fawateri / factures de l'art. 9 et dates de JoFotara ; traitement de la
cotisation salariale à la Sécurité sociale (hypothèse « non déduite » dite comme hypothèse dans les
cas-types) ; écart retenue mensuelle / impôt annuel ; régime des pensions de la Sécurité sociale ;
population couverte. Écrit avec la mention « announced » ou « according to the ISTD » : instructions
2/2019 (republication privée, JO absent), règlement 59/2015 (callout), « hors plafond » des 2 000 JD
(déclaration ISTD), arts 9 et 11 inchangés depuis 2020.

## 9. Questions au documentaliste, risques

1. **Amendements 2020-2025** (fiche `it-amendements-2020-2025`) : lob.gov.jo, JO. Décide du titre § 3.
2. **Art. 9 C et couples à deux revenus** : instruction ISTD ou « دليل المكلف ». Options : écrire la lettre
   de l'article seule (recommandé, déjà au plan) / attendre la règle pour tout le paragraphe couples.
3. **Antécédent de la retenue** (avant 2/2019) : absent du matériau ; nécessaire pour classer 2/2019.
4. Références JO de 2/2019 et 59/2015 ; art. 12 de la loi à relire ; texte arabe officiel de l'art. 9 à l'image.
5. Ancrage statistique des trois niveaux de revenu (DoS, SSC).

Risques : le callout « dispense de déclaration » peut cacher que les seuils sont de source secondaire
(le titre dit « announced ») ; les cas-types, sans ancrage, peuvent passer pour représentatifs (le dire) ;
le paragraphe « Since 2020 » peut se lire comme une absence prouvée (dire « in the sources consulted »).
