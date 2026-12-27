# GUI-47 — Plan de découpage en chapitres de quatre volumes (proposition, à valider)

Architecte, 27/12/2026. Décision de principe : roadmap Q168 a (découper les volumes de plus de
9 000 mots). Ce document **propose** ; rien n'est découpé. Aucune section n'est réécrite : on
déplace des sections existantes, on garde **toutes les ancres actuelles** (`sec-…`, `tbl-…`,
`fig-…`, `r-…`), et l'on ne crée de prose que là où c'est signalé **[chapeau à écrire]** (une à
trois phrases d'ouverture d'un chapitre neuf) ou **[entrée de plan à écrire]** (`index.qmd`).

Mots : comptés par section sur le `.qmd` (`awk`, mots séparés par des blancs, commentaires et
tableaux compris, blocs `_gen/` non comptés) ; ordres de grandeur, ± 5 %.

## 0. Principes communs

1. **Le chapitre cœur garde le fichier, le titre de niveau 1 et l'ancre actuels**
   (`_social_security.qmd` / `sec-social-security`, etc.). Raison : les liens d'autres volumes et
   de `budget` vers `_<volume>.html#sec-…` restent valides pour tout ce qui ne bouge pas ; la page
   d'entrée du chapitre ne change pas d'URL. Le cœur garde aussi l'ouverture, la vue d'ensemble
   (tableau des ruptures) et le paragraphe « The chapter first sets out… » : ses `@sec-` deviennent
   des renvois inter-chapitres, que Quarto résout dans un même livre.
2. **Deux façons d'ouvrir un chapitre secondaire, sans réécrire** :
   - *promotion* : quand le chapitre reçoit **une seule** section `##` qui a déjà son alinéa
     d'introduction, son titre passe au niveau 1 (ancre conservée) et ses `###` passent au niveau 2.
     Aucun texte neuf.
   - *titre neuf* : quand le chapitre reçoit plusieurs sections sœurs, un titre de niveau 1 neuf
     (`# … {#sec-<préfixe>-<id>}`) et un **[chapeau à écrire]** ; les sections gardent leur niveau.
3. **Le préfixe reste celui du volume** (`ss`, `sub`, `ct`, `cit`) dans tous les plans scindés :
   les noms des blocs engendrés (`_gen/<préfixe>-<id de section>-<type>.md`) ne changent pas, rien
   n'est à régénérer sous un autre nom. Les id de section sont déjà uniques dans chaque volume.
   Chaque plan garde `base_legislative: false` (déjà le cas des quatre plans) : sinon deux plans
   de même préfixe écriraient le même `<préfixe>-base-legislative.md`.
4. **Ordre des chapitres** : cœur, puis dispositifs secondaires dans l'ordre actuel du fichier,
   puis (subsidies seulement) le chapitre des coûts. Les glossaires restent en annexe.
5. **Hors seuil du socle** : la règle 33 (`rediger-un-chapitre.md`, § 5) ne scinde qu'au-delà
   d'environ 25 000 mots *ou* de plusieurs épines. Aucun des quatre volumes n'atteint le seuil ; la
   scission est une décision de lisibilité de l'auteur (Q168 a). Chaque découpe ci-dessous s'appuie
   donc sur une frontière cœur / secondaire ou sur une épine distincte, jamais sur la seule taille.

## 1. Social security (11 500 mots → 3 chapitres)

Note : le volume compte 11 sections `##` à ancre ; les trois autres `##` vus par `grep` sont des
**titres d'encadrés** (`::: callout`) sans ancre — deux dans `sec-ss-pensions` (« The old-age
pension formula… », « Early pension: reductions by age… »), un dans `sec-ss-reforms` (« A bill
under discussion, December 2026 », après `sec-ss-reforms-2019-2024`). Ils suivent leur section.

| # | Chapitre (titre anglais) | Fichier | Ancre | Sections reçues | Mots |
|---|---|---|---|---|---|
| 1 | Social security: contributions, benefits and pensions *(inchangé)* | `_social_security.qmd` | `sec-social-security` | ouverture ; `sec-ss-overview` ; `sec-ss-calculation` ; `sec-ss-pensions` (avec ses deux encadrés) ; `sec-ss-branches` (+ `sec-ss-disability-death`, `sec-ss-work-injury`, `sec-ss-maternity`, `sec-ss-unemployment`) ; `sec-ss-reforms` (+ `sec-ss-law-2014`, `sec-ss-reforms-2019-2024`, encadré du projet de loi 2026) ; `sec-ss-state-of-law` ; `sec-ss-yield` | ≈ 6 700 |
| 2 | Young workers and the Covid-19 crisis: reduced contributions and temporary benefits | `_social_security_measures.qmd` | `sec-ss-measures` (titre neuf) | `sec-ss-young-workers` ; `sec-ss-crisis-2020` | ≈ 2 550 + chapeau |
| 3 | Health insurance and the civil and military pension schemes | `_social_security_outside.qmd` | `sec-ss-outside` (titre neuf) | `sec-ss-health` ; `sec-ss-civil-military` | ≈ 2 250 + chapeau |

**Raisons.**
- *Ch. 1 = le cœur et son épine unique* (loi n° 1 de 2014, amendée en 2019, 2023, 2024) : ce que
  l'on cotise, ce que l'on touche dans les cinq branches appliquées, les réformes, l'état du droit
  au 1/9/2024 et le rendement (cotisations vieillesse 4,5 % du PIB contre pensions 4,4 %). Le plan
  type r. 16 y reste entier (vue d'ensemble → calcul → réformes → état du droit → rendement).
- *Ch. 2 = dérogations au régime ordinaire pour un public ou une situation* : les trois réductions
  de la part patronale vieillesse pour les jeunes (2019, 2023, 2024) et les programmes de 2020-2021
  pris sous la loi de défense, qui suspendent eux aussi l'assurance vieillesse (ordre de défense
  n° 1, mars-mai 2020) et versent des aides temporaires (Himaya, Tadamon, Musaned, Estidama…). Même
  objet : moduler cotisations et prestations hors règle générale.
- *Ch. 3 = ce qui n'est pas servi par les cinq branches de la Corporation* : la branche santé
  prévue mais non appliquée (art. 3 de la loi de 2014) et l'assurance maladie civile ; les
  pensions civiles et militaires payées par l'État (facture des pensions, fig. `fig-ss-pension-bill`).

**Variante (à trancher, point S1).** Garder `sec-ss-young-workers` dans le cœur (réduction de
cotisation née des lois de 2019 et 2023, que la vue d'ensemble range parmi « What it creates ») :
ch. 1 ≈ 7 000, ch. 2 = la crise seule, ≈ 2 250, titre par promotion de `sec-ss-crisis-2020` (pas de
chapeau). **Variante S2**, si l'auteur veut des chapitres plus égaux : scinder le cœur en
« contributions » (ouverture, overview, calculation, reforms, state-of-law, yield ≈ 3 550) et
« Pensions and benefits » (`sec-ss-pensions`, `sec-ss-branches` ≈ 3 150) ; déconseillé : les deux
chapitres partageraient la même épine de réformes (r. 33), et l'état du droit renverrait au
chapitre suivant pour le calcul des pensions. **Recommandation : la découpe du tableau.**

**Renvois qui deviennent inter-chapitres** : depuis la vue d'ensemble vers `sec-ss-young-workers`,
`-crisis-2020`, `-health`, `-civil-military` ; `sec-ss-branches` → `sec-ss-health` ;
`sec-ss-law-2014` → `-health`, `-civil-military` ; `sec-ss-state-of-law` → `-health` ;
`sec-ss-crisis-2020` → `-unemployment`, `-yield` ; `sec-ss-civil-military` →
`-reforms-2019-2024` ; `sec-ss-yield` → `-crisis-2020`. Tous `@sec-`, résolus par Quarto.

**Blocs et figures** : les trois blocs `_gen/` (`ss-reforms-reformes`, `ss-law-2014-registre`,
`ss-state-of-law-etat-du-droit`) restent au ch. 1 ; `tbl-ss-young` et `tbl-ss-crisis` (saisis)
vont au ch. 2 ; `fig-ss-pension-bill` (cellule) au ch. 3 ; `fig-ss-coverage` reste au ch. 1.

## 2. Subsidies (11 600 mots → 4 chapitres)

| # | Chapitre | Fichier | Ancre | Sections reçues | Mots |
|---|---|---|---|---|---|
| 1 | Price subsidies *(inchangé, garde `.domicile-unique`)* | `_subsidies.qmd` | `sec-subsidies` | ouverture et encadré « How dates and amounts are read » ; `sec-sub-overview` ; `sec-sub-open-food-subsidies` ; `sec-sub-how-it-works` ; `sec-sub-reforms` (+ `sec-sub-reform-1996`, `-2008`, `-2012`, `-2018`) ; `sec-sub-in-force` | ≈ 6 650 |
| 2 | Cash compensation for the removal of subsidies *(titre existant)* | `_subsidies_compensation.qmd` | `sec-sub-cash-compensation` (promotion) | `sec-sub-cash-compensation` et ses `###` devenus `##` : `sec-sub-fuel-transfer`, `sec-sub-bread-programme` | ≈ 1 200 |
| 3 | Electricity and water: subsidies outside the general budget *(titre existant)* | `_subsidies_electricity_water.qmd` | `sec-sub-electricity-water` (promotion) | `sec-sub-electricity-water` | ≈ 1 400 |
| 4 | What the subsidies cost, 2003-2026 *(titre existant ; retouche proposée : « What the subsidies cost and who gains from them, 2003-2026 »)* | `_subsidies_cost.qmd` | `sec-sub-cost` (promotion) | `sec-sub-cost` et ses `###` devenus `##` : `-cost-budget-headings`, `-cost-mof-2003-2008`, `-cost-article-253`, `-cost-monthly-2026`, `-cost-imf` ; puis `sec-sub-who-gains`, `sec-sub-accounts` (en `##`) | ≈ 2 200 |

**Raisons.**
- *Ch. 1* : le cœur, subventions sur biens du budget général (denrées, puis carburants jusqu'en
  2012) avec ses ruptures 1988, 1996, 2005-2008, 2012, 2018 et l'état du droit au 1/1/2026.
- *Ch. 2* : dispositifs secondaires nés des grandes réformes de 2012 et 2018 (le transfert
  carburant 2012-2014, le programme de soutien du pain 2018-2020), nouveau public et nouvel
  instrument (le transfert en espèces) ; le cœur les annonce déjà avec renvoi (`sec-sub-reform-2012`
  → `sec-sub-fuel-transfer`, `-2018` → `-bread-programme`), ce qui est la règle des naissances
  groupées.
- *Ch. 3* : une épine distincte, hors budget général (tarifs, NEPCO, eau), avec son propre registre
  (`sub-electricity-water-registre`) et ses ancres `r-electricity-*` — toutes dans la même section,
  donc pas de lien `(#r-…)` cassé.
- *Ch. 4* : la longue période par famille et par source (cinq sous-sections, cinq tableaux de
  séries engendrés), l'étude d'incidence du FMI 2012 (« économie », r. 16) et les comptes nationaux.

**Points à trancher.** *U1* — le plan type r. 16 met le rendement dans le chapitre du dispositif ;
le type « longue période du livre » (r. 32) est réservé au budget. La sortie des coûts en chapitre
propre se défend ici parce que le volume *est* une dépense du budget (article 253) et que le cœur
monterait sinon à ≈ 8 300 mots. Option B : coûts, incidence et comptes restent au cœur (ch. 1
≈ 8 850) — ne règle pas la taille. **Recommandation : ch. 4 séparé.** *U2* — le ch. 2 pourrait
rester au cœur (≈ 7 850) ; déconseillé pour la même raison. *U3* — découpe par produit (denrées /
carburants) **refusée** : `sec-sub-how-it-works`, `sec-sub-in-force` et l'introduction des
réformes mêlent les deux et devraient être réécrits. *U4* — la classe `.domicile-unique` : à
porter aussi par le ch. 2 (le volume cash-transfers renvoie au programme du pain et à la
compensation) ? Le socle la prévoit sur « le chapitre domicile » ; à préciser.

**Renvois inter-chapitres (nombreux, tous `@`)** : la vue d'ensemble renvoie à
`-electricity-water`, `-cost-mof-2003-2008`, `-cost-article-253`, `-cash-compensation`,
`-cost`, `-who-gains`, `-accounts` et à `@fig-sub-goods-headings`, `@tbl-sub-goods` (ch. 4) ; les
sous-sections de réformes citent `@tbl-sub-mof-2003-2008`, `@tbl-sub-goods`,
`@tbl-sub-compensation`, `@tbl-sub-article-253` (ch. 4) ; `sec-sub-in-force` → `-cost-monthly-2026`,
`-cost-article-253`, `-electricity-water` ; `sec-sub-how-it-works` → `-electricity-water` ;
`sec-sub-cost-budget-headings` → `sec-sub-overview` ; `sec-sub-cost-article-253` →
`-bread-programme` ; `sec-sub-who-gains` → `-reform-2012`. Les liens `(#r-food-*)`, `(#r-fuel-*)`
restent au ch. 1 avec `sub-reforms-registre*.md` ; `(#r-electricity-*)` partent avec leur registre.

**Blocs et figures** : ch. 1 garde `sub-reforms-registre`, `-registre-2`, `sub-in-force-food`,
`-fuel`, `fig-sub-timeline`, `fig-sub-fuel-prices`, `tbl-sub-breaks` ; ch. 2 : `tbl-sub-bread-groups`
(`tbl-sub-goods` et `tbl-sub-compensation`, que citent le cœur et le ch. 2, sont définis dans
`sub-cost-budget-headings-tableau-series.md` et `-2.md`, donc au ch. 4 — vérifié) ; ch. 3 : `sub-electricity-water-registre`,
`fig-sub-electricity-households` ; ch. 4 : les six `sub-cost-*-tableau-series*.md`,
`fig-sub-goods-headings`.

**Encadré de l'ouverture** « How dates and amounts are read in this chapter » : reste au ch. 1 ;
il vaut surtout pour les chiffres du ch. 4. Le mot « chapter » devient inexact — à signaler à la
revue (changer « chapter » en « volume » serait la seule retouche, une ligne).

## 3. Cash transfers (10 200 mots → 3 chapitres)

| # | Chapitre | Fichier | Ancre | Sections reçues | Mots |
|---|---|---|---|---|---|
| 1 | Cash transfers *(inchangé)* | `_cash_transfers.qmd` | `sec-cash-transfers` | front matter `nocite` ; ouverture ; `sec-ct-overview` ; `sec-ct-fund-and-law` ; `sec-ct-programmes` (alinéas d'intro et `tbl-ct-programmes`) avec `sec-ct-series` et `sec-ct-uct-targeting` ; `sec-ct-amounts` ; `sec-ct-cost` | ≈ 5 500 |
| 2 | Takaful, the emergency transfers and the World Bank project, 2019-2021 | `_cash_transfers_takaful.qmd` | `sec-ct-takaful` (titre neuf) | `sec-ct-takaful-1`, `sec-ct-emergency` (de `###` à `##`) ; `sec-ct-world-bank` | ≈ 2 800 + chapeau |
| 3 | Targeted aid and additional services *(titre existant)* | `_cash_transfers_other_aid.qmd` | `sec-ct-other-aid` (promotion) | `sec-ct-other-aid` et ses `###` devenus `##` : `sec-ct-targeted-aid`, `sec-ct-winter-aid`, `sec-ct-services`, `sec-ct-bread-school` | ≈ 1 800 |

**Raisons.**
- *Ch. 1* : l'aide monétaire mensuelle du Fonds, de la loi n° 36 de 1986 (art. 8 : le conseil fixe
  catégories et montants) au Transfert monétaire unifié (UCT) d'aujourd'hui : barèmes des
  instructions 2019, 2022, 2023, 2026 (`sec-ct-amounts`), conditions et ciblage de l'UCT, ménages
  et montants depuis 2015, coût budgétaire. C'est ce sans quoi le dispositif n'existe pas.
- *Ch. 2* : la vague 2019-2021, ruptures d'un nouveau programme (Takaful-1, 2019, rebaptisé UCT
  en 2022), d'un nouveau public (les travailleurs journaliers et les ménages touchés par la
  fermeture, Takaful-2 et -3) et d'un nouveau financeur hors loi de budget (projet Banque mondiale
  P173974, « Emergency Cash Transfer COVID-19 Response Project »). Les trois sections se citent
  déjà entre elles.
- *Ch. 3* : aides et services secondaires (aides d'urgence et de réadaptation, aide d'hiver,
  services en nature et assurance maladie, pain et cantine), un public ou une situation chacun.

**Point à trancher C1.** `sec-ct-takaful-1` est l'antécédent direct de l'UCT : on peut le laisser
au cœur (ch. 1 ≈ 6 900 ; ch. 2 = urgence + Banque mondiale ≈ 1 400, titre « The emergency
transfers of 2020-2021 and the World Bank project »). Recommandation : le tableau (le cœur garde
l'UCT en vigueur, l'histoire 2019-2021 et son financement extérieur forment une épine).

**Renvois inter-chapitres** : vue d'ensemble → `-world-bank`, `-takaful-1`, `-emergency`,
`-other-aid` ; `sec-ct-programmes` (l. 74) → `-takaful-1`, `-emergency` ; `sec-ct-series` →
`-takaful-1`, `-winter-aid` ; `sec-ct-amounts` → `-emergency`, `-takaful-1` ; `sec-ct-cost` →
`-takaful-1` ; dans l'autre sens `sec-ct-takaful-1` → `-series`, `-fund-and-law`, `-cost`,
`-amounts`, `-uct-targeting` ; `sec-ct-emergency` → `-programmes`, `@tbl-ct-amounts` (défini dans
`-emergency` même) ; `sec-ct-world-bank` → `-cost`, `@tbl-ct-programmes` ; `sec-ct-other-aid` →
`-fund-and-law`. Figures : `fig-ct-monthly-aid`, `fig-ct-takaful` (dans `-series`, ch. 1),
`fig-ct-yield` et `_gen/ct-cost-rendement.md` (ch. 1), `fig-ct-targeted`, `tbl-ct-winter` (ch. 3),
`tbl-ct-world-bank` (ch. 2). `ct-fund-and-law-reformes.md` reste au ch. 1.

**Front matter `nocite`** (lois de budget 2018-2024 citées en forme abrégée) : reste au ch. 1 ;
vérifier, à la découpe, si `sec-ct-world-bank` ou `sec-ct-other-aid` citent ces lois en forme
abrégée (alors dupliquer le `nocite`, ou le laisser au seul ch. 1 si la bibliographie est commune
au livre).

## 4. Corporate tax (9 900 mots → 2 chapitres)

| # | Chapitre | Fichier | Ancre | Sections reçues | Mots |
|---|---|---|---|---|---|
| 1 | Corporate income tax *(inchangé)* | `_corporate_tax.qmd` | `sec-corporate-tax` | front matter `nocite` ; ouverture ; `sec-cit-overview` ; `sec-cit-origins` ; `sec-cit-how-it-works` (+ `sec-cit-rates-by-sector`, `sec-cit-withholding`) ; `sec-cit-reforms` ; `sec-cit-law-in-force` ; `sec-cit-contribution` ; `sec-cit-yield` (+ `sec-cit-yield-budget`, `sec-cit-tax-expenditures`) | ≈ 6 500 |
| 2 | Development zones, free zones and the Aqaba Special Economic Zone | `_corporate_tax_zones.qmd` | `sec-cit-zones-aqaba` (titre neuf) | `sec-cit-zones` ; `sec-cit-aqaba` | ≈ 3 300 + chapeau |

**Raisons.** *Ch. 1* : l'impôt de droit commun, son épine (lois 1985, 2009, 2014, 2018), les taux
par secteur, la contribution nationale (art. 11 F, qui s'ajoute à l'impôt de tous les secteurs,
dans `tbl-cit-rates` : elle reste au cœur), l'état du droit et le rendement. Les dépenses fiscales
(`sec-cit-tax-expenditures`) restent au cœur : l'agriculture en fait les deux tiers et la section
renvoie au calcul ; les zones n'y pèsent que 11,8 M JD (2021). *Ch. 2* : régimes préférentiels
par lieu, avec leur propre épine (lois sur l'investissement 2014 et 2022, ASEZA 2000), leurs
blocs `cit-zones-reformes`, `cit-zones-registre`, `cit-aqaba-registre` et leurs ancres `r-loi-
investissement-*`, `r-aseza-2000`, toutes citées dans ces sections mêmes.

**Point à trancher T1.** Ouvrir le ch. 2 par promotion de `sec-cit-zones` (pas de chapeau,
`sec-cit-aqaba` en `##`) laisserait ≈ 2 900 mots sans sous-titre sous le titre de chapitre (mur,
constat C5/D2) : déconseillé. Recommandation : titre neuf et chapeau.

**Renvois inter-chapitres** : vue d'ensemble → `-zones`, `-aqaba` ; `sec-cit-reforms` (l. 134,
160) → `-zones`. `@tbl-cit-zones` est défini dans `-zones`. Aucun renvoi du ch. 2 vers le ch. 1
relevé par `grep` ; à revoir à la découpe (les régimes de zone se lisent par rapport aux taux par
secteur).

## 5. Ce qu'il faut faire à la découpe, hors chapitres (pour la session qui découpera)

1. **`structure-en.yml`**, clé `chapitres:` des quatre volumes, dans l'ordre des tableaux, après
   `index.qmd` ; puis `uv run ppg-structure --manifest structure-en.yml --root site` (les
   `_quarto.yml` sont engendrés). Ajouter dans `policies` le chapitre du dispositif, p. ex.
   `policies: [{id: subsidies, chapter: _subsidies.qmd}]` : plusieurs plans nommeront le même
   `dispositifs/<id>.yml`, et la carte de `ppg-volume-overview` doit pointer le cœur.
2. **`index.qmd`, bloc « How this volume is organised »** : une entrée `- @sec-x — …` par chapitre
   (jamais `- @sec-x. …`, r. 34). L'entrée actuelle, unique, sert au cœur ; elle se raccourcit en
   ôtant ce qui part, et chaque chapitre neuf reçoit une à trois phrases **[entrée de plan à
   écrire]** — 2 (SS) + 3 (subsidies) + 2 (cash transfers) + 1 (corporate tax) = 8 entrées. Puis
   `ppg-volume-overview --check`.
3. **Plans d'architecte** : un plan par chapitre, `docs/notes/<volume>-<chapitre>-plan.yml`, même
   `chapitre.prefixe`, `qmd` du nouveau fichier, `base_legislative: false`, `dispositif` du volume
   quand le chapitre a des blocs engendrés (subsidies ch. 3 et 4, corporate-tax ch. 2) ; on y
   **déplace** les entrées de section avec leurs `blocs` dans le même changement que le `.qmd`
   (sinon `ppg-generate` cherchera les inclusions dans le mauvais fichier). Les plans actuels sont
   en retard sur les chapitres : à compléter au passage (voir Lacunes). Les plans datés
   (`*-plan-2026-12-22.yml`, `subsidies-etat-du-droit-plan-2026-12-15.md`) sont des archives :
   ne pas les scinder, vérifier que `ppg-generate` ne les lit pas.
4. **Liens d'un volume à l'autre** (Quarto ne les résout pas : ce sont des URL) à corriger :
   - `cash-transfers/_cash_transfers.qmd` l. 124 `_social_security.html#sec-ss-crisis-2020` →
     `_social_security_measures.html` ; l. 293 `#sec-ss-health` → `_social_security_outside.html` ;
     l. 270 `_subsidies.html#sec-sub-cash-compensation` et l. 301 `#sec-sub-bread-programme` →
     `_subsidies_compensation.html` ;
   - `social-security/_social_security.qmd` l. 291 `_cash_transfers.html#sec-ct-other-aid` →
     `_cash_transfers_other_aid.html` (section qui part au ch. 3 de social-security) ;
   - `budget/_budget.qmd` l. 148 `_subsidies.html#sec-sub-cost-article-253` et l. 170
     `#sec-sub-cost-budget-headings` → `_subsidies_cost.html` — **volume budget tenu par une autre
     session : à lui transmettre, ne pas modifier ici** ;
   - inchangés (cible restée au cœur) : income-tax l. 239 (`#sec-ss-pensions`), budget l. 102
     (`#sec-cit-yield`), l. 148 (`#sec-social-security`), l. 210 (`#sec-cit-contribution`),
     subsidies l. 108 et 176 (`sec-ct-fund-and-law`, `sec-ct-programmes`), social-security l. 279.
5. **`plan-macro.yml`** (rattachements, clé `chapitre`/`ancre`) : `sec-sub-cost` →
   `_subsidies_cost` ; `sec-sub-fuel-transfer`, `sec-sub-bread-programme` →
   `_subsidies_compensation`. Les autres ancres (`sec-cit-yield`, `sec-ss-calculation`,
   `sec-ct-cost`) restent au cœur.
6. **`golden/contenu.json`** : ajouter les nouvelles pages ; **`_freeze/`** : `freeze: true`, les
   cellules déplacées (`fig-ss-pension-bill`, `fig-sub-electricity-households`,
   `fig-sub-goods-headings`, `fig-ct-targeted`) s'exécuteront au premier rendu des nouveaux
   fichiers.
7. Contrôles après découpe : `ppg-scaffold --plan … --sortie /tmp/x.qmd` par plan, `ppg-generate`,
   `ppg-check-layout --root .` (les chapitres courts ne doivent pas lever de C3 : chaque `#` neuf
   a son chapeau), `ppg-verify-all`, rendu des quatre livres.

## 6. Récapitulatif

| Volume | Chapitres | Tailles (mots) | Prose neuve |
|---|---|---|---|
| social-security | 3 | 6 700 / 2 550 / 2 250 | 2 chapeaux, 2 entrées de plan |
| subsidies | 4 | 6 650 / 1 200 / 1 400 / 2 200 | 0 chapeau (promotions), 3 entrées ; retouche facultative d'un titre et d'un mot |
| cash-transfers | 3 | 5 500 / 2 800 / 1 800 | 1 chapeau, 2 entrées |
| corporate-tax | 2 | 6 500 / 3 300 | 1 chapeau, 1 entrée |

Contrôle d'affectation : les 11 + 10 + 7 + 9 sections `##` à ancre et toutes leurs `###` sont
affectées une fois (seules coupes à l'intérieur d'une `##` : `sec-ct-programmes`, dont deux `###`
partent au ch. 2 de cash-transfers).

## 7. Points à trancher par l'auteur

S1 (jeunes travailleurs : ch. 2 ou cœur), S2 (scinder le cœur SS : déconseillé), U1 (coûts en
chapitre propre), U2 (compensation au cœur : déconseillé), U4 (`.domicile-unique` sur le ch. 2 de
subsidies), C1 (Takaful-1 au ch. 2 ou au cœur), T1 (titre neuf pour les zones), et la règle
générale : accepter une scission sous le seuil de r. 33, justifiée par la frontière cœur /
secondaire.

## Reports

- Pas de passage de `ppg-check-layout` ni de lecture de `build/lisibilite.csv` : constats de
  lisibilité par chapitre non relevés (le mur de `sec-cit-zones`, ≈ 2 900 mots, et celui de
  `sec-ss-crisis-2020`, ≈ 2 250, sont probables).
- Les renvois du ch. 2 vers le ch. 1 de corporate-tax et les citations abrégées des lois de budget
  hors cœur (`nocite`) n'ont pas été vérifiés ligne à ligne.

## Lacunes et incohérences vues

- **Plans en retard sur les chapitres** : `social-security-social-security-plan.yml` n'a pas de
  section `branches`, `crisis-2020`, `health`, `civil-military`, et range `pensions` en
  `secondaire` après `young-workers` alors que le `.qmd` la place au calcul, avant les réformes ;
  `cash-transfers-cash-transfers-plan.yml` n'a ni `other-aid`, ni `world-bank`, ni les `###` de
  `programmes` (`takaful-1`, `emergency`, `series`, `uct-targeting`) ; `corporate-tax-plan.yml`
  n'a pas `rates-by-sector` sous `how-it-works`.
- Trois titres `##` d'encadrés sans ancre dans social-security, comptés comme sections par un
  `grep '^##'` (d'où « 14 sections ») ; le décompte réel est de 11.
- La vue d'ensemble de social-security parle de « Four secondary topics » ; après découpe, ils
  sont dans deux autres chapitres (la phrase reste vraie, les renvois deviennent inter-chapitres).
