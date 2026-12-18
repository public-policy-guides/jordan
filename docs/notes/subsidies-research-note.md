# Note documentaire — nouveau volume « Subsidies » (subventions aux prix / compensation), Jordanie


Statuts : **verifie** = lu dans la source citée ; **annonce** = cité par un texte secondaire ou d'après une source non nationale ; **a_verifier** = déduction, appariement ou information non confirmée.

Familles de chiffres (règle 10 de `rediger-un-chapitre.md`) :
- **Budgétaire** : lois de budget et bulletin de finances publiques du ministère des Finances (MoF).
- **Rapport extérieur** : FMI.
- **Administratif** : rapport annuel du Fonds national d'aide (NAF).

Je ne les additionne jamais entre familles.

## 0. Synthèse : ce qui change par rapport aux notes déjà faites

1. **Lacune « دعم السلع » (2023) / « دعم السلع الغذائية الاستراتيجية » levée (verifie pour l'identité de l'article, a_verifier pour le contenu).** Les trois intitulés sont **le même article économique 253 « إعانات لدعم السلع »** de la classification de la dépense courante, groupe 25 « الإعانates ». La loi 2024 imprime la ligne « دعم السلع الغذائية الاستراتيجية ». Les lois 2025 et 2026 l'appellent « دعم السلع ». Les lois 2021-2023 l'appellent « دعم القمح والأعلاف ». Le bulletin du MoF d'octobre 2026 donne les deux niveaux en anglais : « Goods Subsidies, of which: Strategic food Subsidies » (détail § 2.4). Voir § 2.3 et 2.4.
2. **Montants du FMI croisés avec la loi de budget.**
   - Le FMI donne, pour les subventions de carburants + denrées : 2011 = 567 + 217 = 784 M JD ; 2012 (préliminaire) = 674 + 210 = 884 M JD.
   - La loi de budget donne 778,2 M JD (2011) et 889,3 M JD (2012) sur la ligne regroupée « دعم المواد التموينية والمحروقات ».
   - L'écart est de +0,7 % et −0,6 % : arithmétique verifie, lecture de concordance a_verifier (§ 2.2).
3. **Antécédents au-delà de 2008.** L'annexe 9 du Bureau d'évaluation indépendant du FMI (IEO, 2005), déjà au corpus, décrit un système de subventions alimentaires ouvertes né en 1988-1989. Il a été rationné fin 1990, ciblé en 1994, puis remplacé en 1996 par des prix au coût économique et des paiements compensatoires par le NAF (§ 3.1).
4. **Citation primaire de l'exposé des motifs du budget 2013** : le gouvernement veut remplacer la subvention aux produits par un soutien aux ayants droit (§ 3.3).
5. **Le transfert compensatoire de carburants (nov. 2012)** est documenté de près par le FMI : seuil de revenu, plafond de membres, montant, nombre de bénéficiaires, calendrier, effet de « sur-compensation » (§ 3.4).
6. **Bénéficiaires de la compensation du pain en 2020** (rapport annuel du NAF 2020, p. 40-41) : 1 096 821 ménages, 4 369 469 personnes, 102 213 072 JD (§ 5).

## 1. Corpus local utilisé et vérifié

| Fichier (`${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie/`) | Contenu utile | Famille |
|---|---|---|
| `gbd-loi-budget-2009-articles-ar.pdf` (images du Journal officiel, pages 6530 et suivantes) | Loi n° 1 de 2009, budget FY2009 ; art. 12 sur le programme « شبكة الأمان الاجتماعي ودعم السلع » | budgétaire |
| `gbd-loi-budget-{2009…2026}-tableaux-ar.pdf` | Tableau 6 (récapitulatif) et classification économique par article (groupe 25) | budgétaire |
| `gbd-loi-budget-2013-tableaux-ar.pdf` p. 2 (image ; p. 11 du discours imprimé) | Exposé des motifs : de la subvention aux produits au soutien aux ayants droit | budgétaire |
| `mof-bulletin-mensuel-2008-12-en.pdf` p. 18 | Tableau 4 : « Goods Subsidies » = « Foods Subsidies » + « Oil Subsidies », 2003-2008 | budgétaire (MoF) |
| `mof-bulletin-mensuel-2026-10-ar.pdf` p. 41 (tableau 29), p. 70 (tableau 54) | Subventions aux produits janv.-sept. 2026 ; recettes de NEPCO | budgétaire (MoF) |
| `naf-rapport-annuel-2020-ar.pdf` p. 14, 15, 40-41 (pages imprimées 38-39) | Programme « دعم الخبز » | administratif |
| `mop-ect-rsa-additional-financing-ar-2021.pdf` p. 28 | Programme de soutien du pain lancé en 2019 | administratif |
| `fmi-ieo-2005-jordanie-annexe-9-en.pdf` pp. 61-62 (PDF p. 3-4) | Histoire des subventions alimentaires 1988-1998 | FMI (rétrospectif) |

Index plein texte, recherches lancées avec `--pays jordanie` :

| Terme | Résultat |
|---|---|
| دعم الخبز | 6 hits (NAF 2020, MOP 2021) |
| بدل دعم الخبز | **0 hit** |
| الخبز | idem, plus la loi de TVA (taux sur le pain) |
| المحروقات | tableaux des lois ; 2014 (art. 205 = carburants, ligne « تعويض دعم المحروقات ») |
| المشتقات النفطية | exposé des motifs 2013 ; TVA ; dépenses fiscales |
| الأعلاف, القمح | lois 2018-2024 |
| لجنة تسعير, التسعير | **0 hit** |
| أسطوانة, الغاز | **0 hit** |
| NEPCO / الكهرباء الوطنية | bulletin MoF 2026, cadre budgétaire 2023, rapports semestriels 2017-2018 |
| سلطة المياه | idem |
| subsid, bread | seulement HEIS et MoF 2008 ; **aucune source juridique du pain ni des carburants au corpus** |

## 2. Faits sourcés — montants budgétaires

### 2.1 Séries déjà faites (à ne pas refaire ; pour mémoire)

Les 12 séries de `scripts/series_budget.py` (dict `SUBVENTIONS`), `data/seriescache/jo-budget-*.csv`, en M JD courants et réalisé. Ne jamais les raccorder entre intitulés :
- **Denrées** (« دعم المواد التموينية ») : 2007 = 200,357 ; 2008 = 220,983 ; 2013 = 260,235 ; 2014 = 218,367 ; 2015 = 195,402 ; 2016 = 131,336 ; 2017 = 119,199.
- **Denrées + carburants regroupés** : 2009 = 186,056 ; 2010 = 192,659 ; 2011 = 778,2 ; 2012 = 889,349.
- **Compensation des carburants** (« تعويض دعم المحروقات ») : 2012 = 106,481 ; 2013 = 193,353 ; 2014 = 176,642.
- **Filet social** : 2007 = 71,05 ; 2008 = 95,816 ; 2018 « الدعم النقدي لمستحقيه » = 161,13 ; 2019 = 160,0 ; 2020 = 113,122.
- **Fourrage** (« دعم الأعلاف ») : 2018 = 55,694.
- **Blé et fourrage** (« دعم القمح والأعلاف ») : 2021 = 55,0 ; 2022 = 60,0.
- **« دعم السلع »** : 2023 = 157,0 ; 2024 = 217,6.

### 2.2 Recoupement FMI ↔ loi de budget — verifie (arithmétique), a_verifier (concordance)

Source : FMI, IMF Country Report (CR) n° 13/130, tableau 2a « Jordanian Central Government: Summary of Fiscal Operations, 2011–18 », PDF p. 37, M JD.

| | 2011 | 2012 prog. | 2012 prél. | 2013 prog. | 2013 révisé | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|
| Fuel subsidies | 567 | 626 | 674 | 166 | 0 | 0 | 0 | 0 |
| Food subsidy | 217 | 185 | 210 | 225 | 225 | 227 | 223 | 203 |

- 2011 : 567 + 217 = 784, contre 778,2 (loi) → écart +0,7 %.
- 2012 : 674 + 210 = 884, contre 889,349 (loi) → écart −0,6 %.
- Ce recoupement tend à confirmer que la ligne regroupée de la loi couvre bien l'ensemble carburants + denrées du FMI. Je n'ai pas vérifié le périmètre exact du FMI (taux de change du programme).
- Notre ligne « تعويض دعم المحروقات » (106,481 en 2012) paraît donc **ne pas** être incluse dans le 889,349. À vérifier (lacune « 2012 : inclusion non confirmée » du backlog).
- Le FMI prévoyait un transfert en espèces de ~300 M JD en 2013 (§ 3.4). La loi n'en imprime que 193,353 en 2013 : écart non expliqué, a_verifier.

### 2.3 Article 253 « إعانات لدعum السلع » — rapprochement des intitulés (verifie)

Classification économique par article, groupe 25 (« الإعانات »). Le numéro du tableau reste à confirmer ; pages de chaque loi indiquées. Colonnes : estimation N+2, N+1, N | réestimé N−1, budget N−1 | **réalisé N−2**. Le groupe 25 est donc lu **avec le réalisé de l'année N−2**.

| Loi (page) | Article 253 | Réalisé (dernière colonne) |
|---|---|---|
| 2018 (p. 18) | 20 000 ×3 (2018-20) ; 2017 : réestimé 135 000, budget 177 500 | 2016 = 131 336 |
| 2018 (p. 18), art. 255 « شبكة الأمان الاجتماعي / الدعم النقدي لمستحقيه » | 171 000 ×3 | 2016 = 0 |
| 2020 (p. 25) | 0 ×3, 0, 0 | 2018 = 55 693 611 |
| 2020 (p. 25), art. 255 | 0 ×3, 0, 0 | 2018 = 161 130 000 |
| 2020 (p. 25), art. 256 « شبكة الأمان الاجتماعي ودعم السلع » | 130 000 000 ×3 (2020-22) ; 175 000 000 ×2 (2019) | 2018 = 0 |
| 2021 (p. 27) | art. 253 = 55 M (2021-23) ; art. 256 = 130 M ×2 | art. 256, 2019 = 160 000 000 |
| 2022 (p. 28) | art. 253 = 60 M ×3 ; 55 M ×2 (2021) | 2020 = 0 ; art. 256, 2020 = 113 121 660 |
| 2023 (p. 28) | art. 253 = 277 M ×3 ; 60 M ×2 (2022) | 2021 = 55 000 000 |
| 2024 (p. 28 ; p. 9) | 351 M, 351 M, 288,5 M ; 257 M ×2 (2023) | 2022 = 60 M (ligne « دعم القمح والأعلاف ») ; 0 (ligne « السلع الغذائية الاستراتيجية ») |
| 2025 (p. 28 ; p. 8) | 255, 250, 242,5 M ; 258,5 M ×2 (2024) | 2023 = 157 000 000 |
| 2026 (p. 29 ; p. 8) | 255, 253, 251 M ; 242,5 M ×2 (2025) | 2024 = 217 600 000 |

**Lecture, à confirmer** (identité de l'article = verifie ; contenu = a_verifier) :
- « دعم السلع » (lois 2025-26), « دعم السلع الغذائية الاستراتيجية » (loi 2024) et « دعم القمح والأعلاف » (lois 2021-23) sont le même article 253.
- En 2018, la loi **réduit l'article 253** (20 M estimé contre 177,5 M au budget 2017) et **crée l'article 255** (171 M). Cette double écriture est la trace budgétaire de la suppression de la subvention du pain et de son remplacement par un transfert (§ 4). Je ne l'attribue pas à une décision précise : le texte de la décision (Conseil des ministres) n'est pas vu.
- Le tableau 6 de la loi 2024 (p. 9) imprime pour 2022 (réalisé) « دعم القمح والأعلاف » = 60 M et « دعم السلع الغذائية الاستراتيجية » = 0, preuve d'un simple changement d'intitulé.

### 2.4 Bulletin du MoF d'octobre 2026 — verifie

`mof-bulletin-mensuel-2026-10-ar.pdf`, p. 41, tableau 29 (dépenses publiques du gouvernement central), M JD. Le bulletin porte la mention « Vol. 28, n° 9, octobre 2026 ». Les données vont de janvier à septembre 2026.

| Ligne | Janv.-sept. 2026 | Janv.-sept. 2025 |
|---|---|---|
| Subsidies | 315,8 | 271,1 |
| de quoi : Subsidies for Non Financial Public Institutions | 215,1 | 190,2 |
| de quoi : **Goods Subsidies, of which: Strategic food Subsidies** | **99,9** | **79,0** |

Par mois en 2026 :

| Déc. 2025 | Nov. 2025 | Mai 2026 | Juin 2026 | Sept. 2026 | Autres mois |
|---|---|---|---|---|---|
| 93,0 | 70,0 | 10,0 | 50,0 | 29,9 | 0 |

Les versements sont donc irréguliers, par à-coups. Le bénéficiaire du versement (par exemple la société de silos) n'est pas nommé : a_verifier.

### 2.5 Détail denrées / carburants avant 2009 — verifie, colonnes a_verifier

`mof-bulletin-mensuel-2008-12-en.pdf` p. 18, tableau 4 « Budgetary central government expenditures (Cont.) », M JD. Colonnes lues : Budget 2008 / Actual 2007 / Actual 2006 / 2005 / 2004 / 2003. L'en-tête a des astérisques non déchiffrés.

| | Budget 2008 | 2007 | 2006 | 2005 | 2004 | 2003 |
|---|---|---|---|---|---|---|
| Goods Subsidies (اعانات دعم السلع) | 535,0 | 506,4 | 292,1 | 600,1 | 262,4 | 88,7 |
| dont Foods Subsidies (دعم المواد التموينية) | 375 | 200,4 | 78,1 | 69,3 | 0,0 | 0,0 |
| dont Oil Subsidies (دعم المحروقات) | 160,0 | 306,0 | 214,0 | 530,8 | 262,4 | 88,7 |

- Vérifications : 200,4 + 306,0 = 506,4 pour 2007 ; 200,4 concorde avec la série `jo-budget-subv-denrees` 2007 (200,357).
- Janvier-novembre 2008 : Goods = 360,0 (Foods 240,0 ; Oil 120,0). Le pétrole se concentre sur août (85,0) et septembre (35,0), donc la subvention pétrolière s'éteint de fait en 2008 : cohérent avec l'automatisation de février 2008 (§ 3.2).
- La ligne anglaise « Goods Subsidies » correspond à l'intitulé arabe « اعانات دعم السلع » = article 253.
- Ces séries (2003-2008, deux postes distincts) sont **la seule décomposition denrées/carburants hors loi regroupée 2009-2012**. Proposition de série : `jo-budget-subv-detail-2003-2008` (source de rang 1 pour la période).

### 2.6 Électricité et eau

- La **subvention à l'électricité n'est pas dans le budget du gouvernement central** (FMI, CR 12/120, note 2, PDF p. 4). Le FMI la calcule comme l'écart entre le prix de recouvrement des coûts de la Compagnie nationale d'électricité (NEPCO) et le prix de gros facturé aux distributeurs.
- Chiffres FMI : 161 M JD en 2010, estimation 1,1 Md JD en 2011 (3,8 % du PIB). La dette de NEPCO passe de 453 M JD (fin 2010) à 1,3 Md JD (fin 2011, estimation). Cause : interruptions du gaz égyptien (13 explosions de gazoduc depuis janvier 2011).
- La dette combinée NEPCO + Autorité de l'eau (WAJ) est d'environ 6,7 Md JD à mi-2017 (MoF, rapport semestriel 2017, p. 14) et d'environ 7,3 Md JD à mi-2018 (rapport semestriel 2018, p. 12). Les chiffres de 2018 viennent d'un texte OCR dont les chiffres sont altérés ; à relire à l'image.
- Le cadre budgétaire 2023 (`mof-cadre-budgetaire-moyen-terme-2023-ar.pdf`, p. 7 et 11) publie un « déficit primaire incluant NEPCO et l'eau ».
- `mof-bulletin-mensuel-2026-10-ar.pdf` p. 70, tableau 54 : « Total revenues » de NEPCO négatives : (101,5) en 2022 ; (198,4) en 2023 ; (182,2) en 2024 ; (125,2) en 2025, M JD. Je lis ces négatifs comme le résultat net de l'entreprise, présenté en recettes négatives : a_verifier.
- Tableaux 53, 55, 56-58 (budgets et recettes de NEPCO et de WAJ) : non lus (pistes).

## 3. Antécédents, contexte et mécanismes

### 3.1 Avant 2005 : subventions alimentaires ouvertes, rationnement, ciblage — verifie (FMI, IEO 2005, annexe 9, PDF p. 3-4, pages imprimées 61-62)

- **Origine** : « A system of open-ended food subsidies that developed in the aftermath of the large devaluations in 1988–89 ». Les autorités ont laissé inchangés les prix de vente intérieurs d'une série de produits malgré la hausse des coûts d'importation, pour protéger les pauvres de l'ajustement.
- **Produits initiaux** : blé, orge, sorgho, riz, sucre, viande fraîche, poulet congelé, huile d'olive, lentilles (note 1).
- **Coût** : les dépenses passent de moins de 0,5 % du PIB en 1989 à 3 % en 1989 et 1990 (le texte dit « 3 percent in 1989 and 1990 », avec une rupture de phrase par colonne ; lecture a_verifier).
- **Rationnement** (sucre, riz, lait en poudre) : introduit fin 1990 pour limiter le coût et la régressivité.
- **Ciblage** : tests de ressources introduits en 1994.
- **Réforme de 1996** (avec l'aide du FMI) : prix relevés au coût économique, **paiements compensatoires en espèces aux pauvres par le NAF**.
- **1998** : le NAF élargit son soutien à tous les pauvres, en emploi ou non, dans le cadre du « Social Productivity Program ».
- **Régime colonial et période 1946-1988** : non couvert. Le corpus n'a rien de lisible sur les subventions avant 1988. À consulter : archives du Journal officiel, `lob.gov.jo` / `pm.gov.jo` (injoignables), thèses sur l'économie jordanienne.
- Non sourcé mais classique : les troubles de 1989 et 1996 liés aux prix du pain. À sourcer (a_verifier, aucune source retenue).

### 3.2 2005-2011 : libéralisation, mécanisme automatique, gel — verifie (FMI, CR 12/119, note 5 p. 11 du rapport, PDF p. 12)

« Beginning in 2005, Jordan implemented a gradual phasing out of fuel price subsidies. By February 2008 all domestic fuel prices (excepting LPG) followed international prices, as Jordan had adopted an automatic fuel pricing mechanism, which instituted full pass through. Pass through under the mechanism ceased in January 2011, with domestic fuel prices based on the then international price of oil of about $100 per barrel. »

- CR 12/120 (Selected Issues), chap. I, figure 2 « Jordan Domestic and International Diesel Prices » : trois régimes, « Stepped Price Adjustment » (2005-fév. 2008), « Automatic Price Adjustment » (fév. 2008-déc. 2010), « No pass through » (déc. 2010 →). Source citée : ministère de l'Énergie et des Ressources minérales, et EIA américaine.
- CR 12/120, p. 4 : le coût des subventions énergétiques passe de 1⅓ % du PIB en 2010 à près de 6¼ % en 2011, à cause de la hausse des cours sur les subventions de gaz de pétrole liquéfié (GPL), du gel des prix début 2011 et de l'arrêt de l'ajustement mensuel automatique de 2008, et des interruptions du gaz égyptien.
- **Concordance avec la loi** : la ligne regroupée de la loi grimpe de 192,7 M JD (2010) à 778,2 M JD (2011).
- Le comité de tarification : **non retrouvé dans le corpus** (index : 0 hit « لجنة تسعير »). À sourcer au ministère de l'Énergie (`memr.gov.jo`, injoignable) : composition, acte instituant, règle de calcul. Piste non suivie ; voir fiche § 8.

### 3.3 Citation primaire — exposé des motifs du budget 2013 — verifie

`gbd-loi-budget-2013-tableaux-ar.pdf`, PDF p. 2 (p. 11 du discours imprimé), relu à l'image :

> « وبالتوازي مع تنفيذ سياسات الانضباط المالي ومعالجة التشوهات في الموازنة العامة التي باتت تثقل كاهلها ومن أبرزها دعم المشتقات النفطية، سوف يعتلي أولويات الحكومة العمل على تعزيز شبكة الأمان الاجتماعي من خلال تقديم الدعم لمستحقيه من المواطنين بدلاً من تقديم الدعم للسلع بحيث يشمل جميع المواطنين من ذوي الدخل المحدود والمتوسط بما يضمن الحياة الكريمة لهم ويقوي الطبقة الوسطى… »

- Le texte cite l'objectif du gouvernement (soutien ciblé plutôt que subvention des produits), pas la loi elle-même. Ce sont les mots de l'époque : à distinguer de ce que fait la loi.
- Le FMI, dans le rapport de 2012 (CR 12/119, ¶ 21), formule la même idée : les subventions universelles aux produits seraient « replaced by well-targeted compensatory transfers — these could take the form of cash transfers to low-income households (Selected Issues, Chapter 1) ».

### 3.4 Novembre 2012 : retour à la vérité des prix et transfert compensatoire — verifie (FMI, CR 13/130, Box 2, PDF p. 30 ; MEFP ¶ 8-9, PDF p. 58-59)

- **Chronologie** (PDF p. 8, ¶ 9) : « After a failed attempt to raise prices for fuel products in September, the authorities liberalized all fuel prices except for LPG in mid-November and reinstated the monthly fuel price adjustment in January 2013, effectively eliminating the subsidy ».
- **Date** : « The authorities removed the general fuel subsidy on November 14, 2012 » ; prix de détail : essence 90 +14 % ; GPL +54 % ; diesel et kérosène +33 %. Tous les produits reviennent au coût de recouvrement **sauf le GPL**, qui garde « a small subsidy » (la bouteille de gaz). Le mécanisme d'ajustement mensuel suspendu début 2011 reprend le 1ᵉʳ janvier 2013.
- **Transfert** : « A cash transfer (estimated at 1.1 percent of GDP in 2013) is compensating families with an annual income below JD 10,000 ($14,100) (70 percent of the population) if the oil price is above $100 per barrel. The transfer amounts to about $100 per person per year; it is capped at a maximum of six family members. The transfer is paid in three installments, the first of which was disbursed in the last few weeks of 2012. »
- **Version des autorités** (MEFP ¶ 9, PDF p. 59) : « JD 300 million or 1.1 percent of GDP in 2013 … The transfer amounts to JD 70 per person per year … About 862,000 families or 4.6 million individuals (over 70 percent of the population) will benefit. » La condition est un cours du Brent supérieur à 100 $.
- **Écart de formulation** : « about $100 » dans l'encadré FMI, « JD 70 » dans le MEFP (environ 100 $ au taux de 1,41). Les deux sont donc cohérents, mais je cite les deux.
- **Épargne brute attendue** : environ 2½ % du PIB pour un cours de 100 $ ; 800 M JD (3,5 % du PIB) d'économie sur la dépense en 2013 (MEFP ¶ 8). La subvention de 2012 « absorbed 2.4 percent of GDP » (¶ 13).
- **Ciblage** (¶ 17, PDF p. 14 du rapport) : le transfert était « more broad-based than expected » ; selon la Banque mondiale, « all households receiving the transfer are, on average, overcompensated ». Les autorités proposent d'ajouter la propriété (terrain, voitures) aux critères et de créer un « unified registry » (jalon d'octobre 2013, ¶ 14 : « program unit » au ministère des Finances et « national unified registry for targeting of subsidies »). Économie visée : 0,2 % du PIB.
- **Contexte FMI** : accord de confirmation (SBA) de 36 mois, **approuvé le 3 août 2012** (SDR 1,364 Md, environ 2,06 Md $, 800 % de la quote-part), communiqué n° 12/288 ; accord de principe du 25 juillet 2012 (n° 12/275). Premier examen achevé le 10 avril 2013 (n° 13/113) ; deuxième le 8 novembre 2013 (n° 13/435). Les autorités y décrivent un meilleur ciblage « of fuel and food subsidies ».
- **Mots d'époque du FMI** : en 2013 le communiqué parle de « the 2012 removal of fuel subsidies accompanied by a cash transfer to compensate lower and middle income groups … an important step toward a stronger fiscal position and improved social equity » (n° 13/113).
- **Budget** (loi, § 2.1) : la ligne « تعويض دعم المحروقات » (réalisé 106,5 M JD en 2012 ; 193,4 en 2013 ; 176,6 en 2014). Voir § 2.2 pour l'écart avec les 300 M JD prévus.
- Les textes jordaniens (décision du Conseil des ministres, instructions du transfert, cartes d'éligibilité) : **non trouvés** ; fiche § 8. La loi 2014 distingue en outre « دعم المواد التموينية والمحروقات * » ; la note de bas de page n'a pas été lue.

### 3.5 2016 : programme FMI (facilité élargie de crédit, EFF) — verifie (communiqué), contenu subventions : lacune

- Le conseil d'administration approuve le **24 août 2016** un accord élargi (EFF) de trois ans, **SDR 514,65 M (environ 723 M $, 150 % de la quote-part)** ; décaissement immédiat de 72,3 M $ (communiqué n° 16/381 du 25 août 2016, via Wayback).
- Premier examen, déclaration de fin de mission du 14 novembre 2016 : adoption d'un « electricity tariff adjustment mechanism » ; étude sur les subventions croisées de l'électricité ; baisse des tarifs des gros consommateurs ; « the Energy and Mineral Regulatory Commission » doit appliquer le mécanisme de façon indépendante ; NEPCO redresse ses comptes grâce au gaz naturel liquéfié (GNL) ; WAJ doit consolider ses comptes. Rien sur le pain dans ces textes.
- Rapports complets de 2016-2024 (staff reports, MEFP) : **non obtenus** (IMF.org renvoie 403 ; § 7).

### 3.6 Pain, blé et orge — verifie (NAF 2020 ; MoF) ; pour le reste a_verifier

- Pour les textes de décision de 2018 : lacune. Ce que le corpus permet de dire : la loi de budget **2018** (voir § 2.3) réduit l'article 253 et crée l'article 255 ; les lois ultérieures montrent une « شبكة الأمان الاجتماعي ودعم السلع » (art. 256 : 175 M JD estimés pour 2019 ; réalisé 2019 = 160 M ; réalisé 2020 = 113,1 M).
- Le NAF décrit le programme en trois étapes (§ 5). Le plan de l'organisation du volume doit présenter ensemble : 2018 (loi), 2019 (lancement du programme sur la plateforme du NAF, d'après le MOP), 2020 (3ᵉ phase).
- Blé et orge : les lois 2021-2024 nomment « دعم القمح والأعلاف » puis « السلع الغذائية الاستراtégiques » (§ 2.3). L'acteur public (société de silos, ministère de l'Industrie et du Commerce) n'est pas sourcé.
- Le prix du pain après 2018 (relèvement) : **non sourcé** (la presse locale est inaccessible : Jordan Times renvoie 403).

## 4. Impacts sur les ménages — FMI, Selected Issues (CR 12/120, chap. I, PDF p. 4-6) — verifie

- Enquête de référence : enquête sur les ménages de 2008 (figure 4). Dépenses d'énergie ≈ 10 % de la consommation totale des ménages ; l'essence pèse le plus, puis l'électricité et le GPL (¶ 3, figure 3).
- Les subventions sont « pro-rich » (¶ 4) : le quintile le plus riche reçoit **plus de 25 % de plus** en subventions que le plus pauvre ; pour l'essence environ **6½ fois** et pour le diesel environ **2½ fois** les montants du quintile le plus pauvre.
- ¶ 5 : « Every dinar transferred to the bottom two income quintiles through gasoline subsidies costs the budget about JD 5 » (leur part dans la subvention à l'essence ≈ 20 %).
- Risque projeté : si les cours montaient et les prix intérieurs restaient figés, les subventions atteindraient **18 % du PIB en 2014** (¶ 2).

## 5. Bénéficiaires du transfert « دعم الخبز » (NAF, rapport annuel 2020) — verifie (somme), a_verifier (appariement par ligne)

`naf-rapport-annuel-2020-ar.pdf`, PDF p. 40-41 (pages imprimées 38-39), section « برامج الدعم الحكومي » → « برنامج دعم الخبز ». Le tableau est extrait en texte désordonné ; l'appariement ci-dessous est lu sur la mise en page, et les sommes recoupent.

- Phrases de la source : l'inscription au programme est ouverte « مع بداية عام 2020 » à toutes les familles, sauf les familles des militaires et des services de sécurité (payées par leurs administrations) ; les bénéficiaires des aides mensuelles et du soutien complémentaire sont réputés éligibles sans demande. Plus d'un million et demi de familles ont déposé une demande ; les ayants droit sont identifiés par le **système de ciblage du NAF** après vérification dans le Registre national unifié (NUR). En 2020, le gouvernement décide « المرحلة الثالثة من برنامج دعم الخبز » via le NAF, avec 57 indicateurs de niveau de vie.
- Bénéficiaires : « ما يقارب مليون و100 ألف أسرة ».

| Groupe | Ménages | Personnes | Montant versé (JD) |
|---|---|---|---|
| Retraités militaires, civils et de la sécurité sociale | 175 071 | 768 397 | 16 996 581 |
| Salariés réguliers du secteur privé et familles | 92 486 | 403 307 | 8 920 962 |
| Militaires et forces de sécurité et familles | 280 000 | 806 409 | 21 773 043 |
| Bénéficiaires du NAF (aides mensuelles) | 105 000 | 333 333 | 9 000 000 |
| Salariés du secteur public et familles | 71 710 | 348 150 | 7 700 913 |
| Travailleurs irréguliers du secteur privé et familles | 333 601 | 1 425 865 | 31 539 456 |
| Bénéficiaires du NAF (soutien complémentaire) | 38 953 | 284 008 | 6 282 117 |
| **Total** | **1 096 821** | **4 369 469** | **102 213 072** |

- Les sommes de colonnes recoupent exactement (verifie). Mais la **période couverte** par les 102,2 M JD n'est pas lue (2020 seule ? paiements depuis le lancement ?), et l'écart avec les 113,1 M JD du réalisé 2020 de la loi (art. 256) n'est pas expliqué : **ne pas diviser** 102,2 M par 4,37 M de personnes pour en tirer un montant par tête avant lecture de la méthode (le quotient brut est 23,4 JD par personne, a_verifier).
- Répartition par sexe (graphique p. 41) : 85 % / 15 % (hommes/femmes, ordre incertain) ; par mode de paiement : 44 % compte bancaire / 56 % portefeuille électronique (ordre incertain). À relire à l'image.
- MOP 2021 (`mop-ect-rsa-additional-financing-ar-2021.pdf` p. 28) : la plateforme du NAF contient une base de données d'environ 1 million de familles (≈ 5 millions de personnes, la moitié de la population) et sert à déposer les demandes pour plusieurs projets d'aide, dont le programme de soutien du pain « lancé en 2019 ».
- Le rapport 2020 date le début du programme sur la plateforme du NAF au 1ᵉʳ janvier 2020 ; le MOP parle de 2019. **Discordance de date à lever** (a_verifier ; peut-être 2019 = 1ʳᵉ et 2ᵉ phases hors NAF).

## 6. Références candidates (CSL-JSON, pour `references.json`)

Aucune entrée n'existe dans les `references.json` de `site/en/*` (tous vides, 0 entrée). Toutes sont donc nouvelles. Tous les PDF cités sont à copier en `corpus/jordanie/` avec une ligne dans `sources/jordanie-provenance.csv` (url, date, taille, empreinte). Le corpus est **non versionné** ; je ne l'ai pas modifié.

```json
[
 {"id":"imf-cr-12-119-2012","type":"report","title":"Jordan: 2012 Article IV Consultation — Staff Report; Staff Statement; Public Information Notice","author":[{"literal":"International Monetary Fund"}],"issued":{"date-parts":[[2012,5]]},"number":"12/119","collection-title":"IMF Country Report","URL":"https://www.imf.org/external/pubs/ft/scr/2012/cr12119.pdf","note":"source non nationale ; sha256 f55fe4d1309744ff2c932f415e36f388d39081e855385fb5a31363ceb186457d ; 1 540 386 o"},
 {"id":"imf-cr-12-120-2012","type":"report","title":"Jordan: Selected Issues (chap. I, Energy Subsidies: Fiscally Burdensome and Inequitable, M. El-Said)","author":[{"literal":"International Monetary Fund"}],"issued":{"date-parts":[[2012,5]]},"number":"12/120","collection-title":"IMF Country Report","URL":"https://www.imf.org/external/pubs/ft/scr/2012/cr12120.pdf","note":"sha256 324324fa67a1b1c0e38b6fad711f0d29b0f01c659ae8e0c01592c3003883996c ; 1 144 509 o"},
 {"id":"imf-cr-13-130-2013","type":"report","title":"Jordan: First Review Under the Stand-By Arrangement, Request for Waivers of Nonobservance of Performance Criteria, Modification of Performance Criteria, and Rephasing of Access — Staff Report","author":[{"literal":"International Monetary Fund"}],"issued":{"date-parts":[[2013,4]]},"number":"13/130","collection-title":"IMF Country Report","URL":"https://www.imf.org/external/pubs/ft/scr/2013/cr13130.pdf","note":"sha256 fa561539def3de09836da28d119274a2e08cad41258fa66217344046843f230b ; 1 503 184 o ; rapport complété le 27 mars 2013"},
 {"id":"imf-pr-12-288-2012","type":"webpage","title":"IMF Executive Board Approves US$2.06 Billion Stand-By Arrangement for Jordan (Press Release No. 12/288)","author":[{"literal":"International Monetary Fund"}],"issued":{"date-parts":[[2012,8,3]]},"URL":"https://web.archive.org/web/2012/http://www.imf.org/external/np/sec/pr/2012/pr12288.htm"},
 {"id":"imf-pr-13-113-2013","type":"webpage","title":"IMF Executive Board Completes First Review Under the Stand-By Arrangement with Jordan (Press Release No. 13/113)","author":[{"literal":"International Monetary Fund"}],"issued":{"date-parts":[[2013,4,11]]},"URL":"https://web.archive.org/web/2013/http://www.imf.org/external/np/sec/pr/2013/pr1370.htm","note":"URL de la page 13/113 : .../pr/2013/pr13113.htm ; à confirmer"},
 {"id":"imf-pr-16-381-2016","type":"webpage","title":"IMF Executive Board Approves US$723 million Extended Arrangement Under the Extended Fund Facility for Jordan (Press Release No. 16/381)","author":[{"literal":"International Monetary Fund"}],"issued":{"date-parts":[[2016,8,25]]},"URL":"http://www.imf.org/en/News/Articles/2016/08/25/PR16381-Jordan-IMF-Executive-Board-Approves-US-723-million-Extended-Arrangement","note":"lu via Wayback 2017-02-10"},
 {"id":"imf-ieo-2005-annex9","type":"report","title":"Evaluation of the IMF's Support to Jordan, 1989-2004 — Annex 9: Review of Fiscal Outcomes","author":[{"literal":"IMF Independent Evaluation Office"}],"issued":{"date-parts":[[2005]]},"URL":"https://ieo.imf.org/en/-/media/ieo/files/evaluations/completed/12-06-2005-evaluation-report-imf-support-to-jordan-19892004/jordan-annex-9.pdf","note":"déjà au registre ; fichier fmi-ieo-2005-jordanie-annexe-9-en.pdf"},
 {"id":"jo-budget-law-2009","type":"legislation","title":"قانون رقم (1) لسنة 2009 — قانون الموازنة العامة للسنة المالية 2009","authority":"المملكة الأردنية الهاشمية","issued":{"date-parts":[[2009]]},"container-title":"الجريدة الرسمية","page":"6530-","note":"numéro et date du JO non lus sur la page ; fichier gbd-loi-budget-2009-articles-ar.pdf ; statut annonce"},
 {"id":"jo-budget-speech-2013","type":"speech","title":"خطاب الموازنة العامة 2013 (exposé des motifs), p. 11 du discours","author":[{"literal":"وزارة المالية"}],"issued":{"date-parts":[[2013]]},"note":"gbd-loi-budget-2013-tableaux-ar.pdf, PDF p. 2"},
 {"id":"mof-ggf-bulletin-2008-12","type":"report","title":"General Government Finance Bulletin, December 2008 (Table 4)","author":[{"literal":"Ministry of Finance, Jordan"}],"issued":{"date-parts":[[2008,12]]},"note":"mof-bulletin-mensuel-2008-12-en.pdf p. 18"},
 {"id":"mof-ggf-bulletin-2026-10","type":"report","title":"نشرة مالية الحكومة العامة، المجلد 28، العدد 9 (تشرين الأول 2026)","author":[{"literal":"وزارة المالية، مديرية الدراسات والسياسات الاقتصادية"}],"issued":{"date-parts":[[2026,10]]},"note":"mof-bulletin-mensuel-2026-10-ar.pdf"},
 {"id":"naf-annual-report-2020","type":"report","title":"التقرير السنوي 2020 — صندوق المعونة الوطنية","author":[{"literal":"صندوق المعونة الوطنية"}],"issued":{"date-parts":[[2021]]},"note":"naf-rapport-annuel-2020-ar.pdf p. 40-41 (imprimé 38-39) ; année de publication à vérifier"},
 {"id":"mop-ect-rsa-2021","type":"report","title":"Emergency Cash Transfer / RSA Additional Financing (version arabe)","author":[{"literal":"Ministry of Planning and International Cooperation, Jordan"}],"issued":{"date-parts":[[2021]]},"note":"mop-ect-rsa-additional-financing-ar-2021.pdf p. 28"}
]
```

Le titre exact du document MOP est à confirmer (ligne du registre `sources/registre.yml`). Le jour de la date de rapport FMI CR 13/130 n'est pas lu (« completed on March 27, 2013 », publication en avril-mai 2013 ?).

## 7. Notions candidates pour le glossaire (`glossaire.yml`, aujourd'hui `entries: []`)

| Notion (en) | Arabe | Source canonique pressentie |
|---|---|---|
| Subsidy (subvention) | الدعم / الإعانات (groupe 25) | classification budgétaire (lois, art. 251-256) |
| Goods subsidy / subsidy on goods | دعم السلع / إعانات لدعم السلع (art. 253) | lois 2018-2026 ; bulletin MoF « Goods Subsidies » |
| Strategic food subsidy | دعم السلع الغذائية الاستراتيجية | loi 2024 ; bulletin MoF « Strategic food Subsidies » |
| Staple foodstuffs subsidy | دعم المواد التموينية | lois 2009-2019 ; bulletin MoF 2008 « Foods Subsidies » |
| Wheat and fodder subsidy | دعم القمح والأعلاف | lois 2021-2023 |
| Fodder subsidy | دعم الأعلاف | lois 2018-2020 |
| Oil subsidy (fuel subsidy) | دعم المحروقات / دعم المشتقات النفطية | bulletin MoF 2008 ; exposé 2013 |
| Fuel compensation | تعويض دعم المحروقات | loi 2014, tableau 6 |
| Bread subsidy (cash) | دعم الخبز (programme du NAF) | NAF 2020 p. 40 ; « بدل دعم الخبز » **non trouvé** |
| Cash support to beneficiaries / safety net | شبكة الأمان الاجتماعي / الدعم النقدي لمستحقيه | lois 2018-2020 (art. 255) |
| Social safety net and goods subsidy | شبكة الأمان الاجتماعي ودعم السلع (art. 256) | lois 2009 ; 2019-2022 |
| Automatic fuel pricing mechanism | آلية التسعير التلقائي للمحروقات | FMI CR 12/119 (traduction à sourcer à l'arabe : comité de tarification) |
| Cost-recovery tariff | سعر / تعرفة كلفة الاسترداد | FMI CR 12/120 (arabe à sourcer à l'EMRC) |
| Liquefied petroleum gas (cylinder) | غاز البترول المسال (أسطوانة الغاز) | FMI CR 13/130 « LPG » ; arabe : 0 hit dans le corpus |
| National Electric Power Company (NEPCO) | شركة الكهرباء الوطنية | MoF bulletin 2026, cadre 2023 |
| Water Authority of Jordan (WAJ) | سلطة المياه | MoF bulletin 2026 |
| Energy and Minerals Regulatory Commission | هيئة تنظيم قطاع الطاقة والمعادن | FMI 2016 (arabe à confirmer) |
| Unified national registry (NUR) | السجل الوطني الموحد | NAF 2020 ; FMI CR 13/130 ¶ 14 |
| Targeting / leakage | الاستهداف / التسرب | FMI CR 12/120 |

## 8. Lacunes, recherches infructueuses et fiche proposée

La fiche n'est tenue par aucun outil connu du dépôt : `docs/notes/introuvables.md` existe, sans fiche pour les subventions. Je propose deux fiches à y ajouter. Ma passe : le 2026-12-11.

**Fiche proposée `JO-SUBV-001` — textes de la suppression de la subvention du pain (2018) et du « بدل دعم الخبز »**
- Où : JO, pm.gov.jo, lob.gov.jo, presse (Petra, Jordan Times, Roya, al-Ghad), IMF.org, Wayback.
- Requêtes lancées : index local `دعم الخبز`, `بدل دعم الخبز` (0), `الخبز`, `القمح`, `دعم القمح`, `الأعلاف`, `الدعم النقدي`, `النقدي لمستحقيه`, `المواد التموينية`, `bread`, `Subsid`, `الطحين` ; web (recherche Brave : crédit épuisé, erreur 402) ; Jordan Times (403) ; IMF.org pages `/en/...` (403) ; mof.gov.jo, memr.gov.jo, lob.gov.jo (aucune réponse) ; petra.gov.jo : joignable, mais la recherche du site n'est pas exploitable en HTML statique ; Wayback CDX : hors service (« Temporarily Offline », 2026-12-11).
- Couverture : corpus au 2026-12-11 (NAF 2020-2021, MOP 2021, lois 2009-2026).

**Fiche proposée `JO-SUBV-002` — comité de tarification des carburants, ajustement mensuel, GPL, électricité (tarifs)**
- Mêmes requêtes avec `لجنة تسعير` (0), `التسعير` (0), `أسطوانة` (0), `الغاز` (0), `المحروقات`, `المشتقات النفطية`.
- Couverture : aucune source primaire jordanienne trouvée sur le mécanisme ; seul le FMI le décrit.

**Lacunes de fond** :
1. **Décision de 2018 sur le pain** : date, texte, prix du pain avant/après, montant du transfert par personne et par mois, critère d'éligibilité des premières phases (2018, 2019). Aucun texte jordanien, aucune presse.
2. **Mécanisme actuel des prix des carburants** : comité de tarification (composition, acte instituant), formule, dates des changements ; la remise en place de 2013 n'est vue que par le FMI. Le comité et l'indexation mensuelle sont **non sourcés** hors FMI.
3. **Gaz domestique (bouteille de GPL)** : subvention maintenue après 2012 (« small subsidy », FMI) ; prix de la bouteille et mode de financement (la Jordan Petroleum Refinery Company ?) non sourcés.
4. **Électricité** : tarifs, règle de recouvrement des coûts, évolution de la subvention après 2013 (FMI 2016 sur le mécanisme d'ajustement) ; dette de NEPCO après 2017 ; lecture des tableaux 53-55 du bulletin du MoF.
5. **Eau** : aucune subvention chiffrée ; seul « دعم مشاريع سلطة المياه » (art. 4115 : dépense en capital, MoF rapports semestriels 2018-2025). Tarifs et subvention implicite de l'eau non sourcés.
6. **Fourrage** : lignes budgétaires seulement (2018-2020 ; puis fusion dans « القمح والأعلاف »). Mécanisme et bénéficiaires (éleveurs, orge) non sourcés.
7. **Programmes FMI 2016-2024 (EFF 2016, 2020 ; accord 2024)** : rapports complets non obtenus (403) ; 2016 vu seulement par communiqué et déclaration de mission. Le rapport CR 21/… (Second Review, 2021) est repéré via Wayback : `.../Publications/CR/Issues/2021/08/24/Jordan-Second-Review-Under-the-Extended-Arrangement-Under-the-Extended-Fund-Facility-464551`, PDF `https://www.imf.org/-/media/Files/Publications/CR/2021/English/1JOREA2021002.ashx` (403 en direct, 429 sur Wayback). Autre piste : la page `.../2024/12/17/jordan-2024-article-iv-consultation-second-review-under-the-extended-arrangement-under-the-559656`. Le rapport de 2012 sur l'accord de confirmation lui-même (demande, août 2012) : numéro IMF CR non trouvé ; scan par tâtonnement 12/230-12/300 : échec (aucun fichier lisible en lecture partielle).
8. **Banque mondiale** : non consultée (aucune recherche web possible).
9. **Réalisé 2015 de « تعويض دعم المحروقات »** et inclusion en 2012 : toujours non résolus (§ 2.2).
10. **Tableau 8 « détail par article »** : l'article 253 est identifié (§ 2.3), pas les sous-lignes par produit (pain, farine, orge). Table non présente à ce niveau dans les lois 2023-2026 (hypothèse : tableau non détaillé) ; piste : budgets détaillés du ministère de l'Industrie et du Commerce.
11. **Montant de la compensation par personne (pain)** et **période de 102,2 M JD** (§ 5) ; discordance 2019/2020 (§ 5).
12. **Texte de la loi 1 de 2009, art. 12** : lu à l'image (JO p. 6536) ; numéro et date du JO non lus (statut annonce). Les articles des lois 2012-2019 (images, 8-9 pages chacune) n'ont pas été relus : une OCR utile pour retrouver les articles sur « شبكة الأمان الاجtmاعي ودعم السلع » et les règles de virement.
13. **Antécédents avant 1988 et époque coloniale (mandat, Émirat de Transjordanie)** : non couverts.
14. **Ménages bénéficiaires du transfert carburants** (2012-2014) : seulement les chiffres prévus du FMI (862 000 familles, 4,6 millions de personnes) ; les chiffres réalisés et les instructions du ministère des Finances sont à chercher.

## 9. Reports et lacunes (à verser dans `docs/notes/backlog-*.md`)

**Ce que je n'ai pas pu faire**
- Aucune recherche web générale possible (crédit du moteur épuisé) : pas de presse, pas de Banque mondiale, pas de documentation institutionnelle jordanienne (`mof.gov.jo`, `memr.gov.jo`, `lob.gov.jo` injoignables ; Jordan Times et `imf.org/en` en 403 ; `petra.gov.jo` joignable mais sans recherche exploitable).
- Rapports FMI de 2016 à 2024 et rapport de demande de l'accord de 2012 : non lus (seuls CR 12/119, 12/120, 13/130 et trois communiqués).
- Pas relu à l'image : le tableau du NAF 2020 (p. 40-41) ; les en-têtes du tableau 4 du bulletin MoF 2008 (colonnes 2003-2006) ; les articles des lois 2012-2019.

**Données manquantes**
- Texte et JO de la décision de 2018 ; instructions du transfert de 2012 ; comité de tarification ; GPL ; tarifs de l'eau et de l'électricité ; mécanisme de fourrage et de blé.
- Séries chiffrées à proposer pour `catalog.yml` (familles distinctes, jamais raccordées) :
  1. `jo-budget-subv-detail-2003-2008` (MoF 2008, § 2.5) : denrées et carburants séparés, 2003-2007 (réalisé) ;
  2. `imf-subv-carburants-2011-2013` et `imf-subv-denrees-2011-2018` (FMI CR 13/130, tableau 2a, famille « rapport extérieur », prévisions marquées) ;
  3. `mof-subv-produits-mensuel-2025-2026` (bulletin MoF, tableau 29, famille budgétaire) ;
  4. `naf-pain-beneficiaires-2020` (NAF, § 5, famille administrative) ;
  5. `jo-budget-art-253` : classification par article 253 (réalisé 2016, 2018, 2020-2024), pour fermer le rapprochement des intitulés.

**Pistes non suivies**
- Lire le rapport annuel du NAF 2021 (`naf-rapport-annuel-2021-ar.pdf`) pour le programme du pain.
- Lire `mof-depenses-fiscales-ar.pdf` p. 5 (exception de TVA sur les produits pétroliers) et la loi de TVA (taux zéro ou exonération du pain, `istd-gst-tableaux-modifies-ar.pdf` p. 5 : « الخبز ما عدا الخبز الهش ») : lien avec le prix du pain, non traité.
- Exploiter les rapports semestriels du MoF (2017-2025) pour la dette de NEPCO et de WAJ.
- Les dépenses des ménages en pain/farine (HEIS 2010, 2013-2014, questionnaire 2017) : disponibles au corpus ; non exploitées.
- Obtenir le texte arabe du FMI à l'EMRC (« تعرفة ») et le glossaire arabe de la tarification.
- Un accès depuis la Jordanie ou un VPN jordanien (comme le note `introuvables.md`) débloquerait JO, DocuWare, `mof.gov.jo`, `memr.gov.jo`.

**Résumé des corrections d'intitulé à porter dans le dépôt** : mentionner dans `catalog.yml` que `jo-budget-subv-produits` (« دعم السلع ») et `jo-budget-subv-ble-fourrage` (« دعم القمح والأعلاف ») relèvent du même article 253 de la loi, tout en laissant les séries séparées (rupture d'intitulé, non de périmètre vérifié).
