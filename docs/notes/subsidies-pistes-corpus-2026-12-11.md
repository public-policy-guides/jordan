# Pistes « non suivies » du chapitre Price subsidies — lecture du corpus local (2026-12-11)

Périmètre : corpus `${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie/` uniquement (sites .gov.jo injoignables, web coupé).
Méthode : couche texte (`pdftotext`, normalisation NFKC des formes de présentation arabes) pour localiser, puis
**relecture à l'image** (`pdftoppm -r 80–170` + lecture) pour toute valeur citée. « Page PDF » = rang dans le PDF
(la pagination imprimée est donnée entre parenthèses quand elle diffère).
Statuts : **verifie** (lu à l'image) ; **a_verifier** (couche texte seule) ; **non trouvé** (requêtes indiquées).

## 1. Fonds national d'aide (NAF) — programme de soutien au pain

Terminologie réelle du rapport : « برنامج دعم الخبز » (pas « بدل دعم الخبز » ni « الدعم النقدي » pour le pain).
Requêtes faites : index `دعم الخبز` (6 occurrences, toutes 2020 + un document MoP), `بدل الخبز` (0), `تعويض الخبز` (0) ;
grep NFKC `الخبز` sur 2015–2022 : 15 occurrences en 2020, 0 en 2015/16/17/18/21, 0 en 2022.

| Point | Fichier, page PDF | Citation | Valeur | Statut |
|---|---|---|---|---|
| Ouverture inscription | naf-rapport-annuel-2020-ar.pdf p.40 (impr. 38) | « تم فتح باب التسجيل للاستفادة من برنامج دعم الخبز مع بداية عام ٢٠٢٠ » | début 2020 | verifie |
| Éligibilité | idem | « لجميع الأسر باستثناء أرباب الأسر من منتسبي القوات المسلحة والأجهزة الأمنية [payés via leurs organismes]… الأسر المنتفعة من المعونات الشهرية والدعم التكميلي… مستحقة… دون الحاجة لتقديم طلب » | NAF + Supplementary : automatiques ; autres : inscription en ligne, ciblage par le système NAF (57 indicateurs) vérifié sur le Registre national unifié (NUR) | verifie |
| Phase | idem | « قررت الحكومة تنفيذ المرحلة الثالثة من برنامج دعم الخبز من خلال صندوق المعونة الوطنية » | 2020 = **3e phase** ; les phases 1–2 ne sont pas décrites dans le rapport | verifie |
| Ampleur | idem | « ما يزيد عن مليون ونصف أسرة » ont fait une demande ; « ما يقارب من مليون و١٠٠ ألف أسرة » bénéficiaires | 1 096 821 ménages (tableau) | verifie |
| Montant par personne | — | — | **non cité** dans les rapports NAF. Seul agrégat : 102 213 072 « المبلغ المصروف/د » (JD), période non précisée ; ÷4 369 469 personnes = 23,4 JD/personne ; ÷1 096 821 ménages = 93,2 JD/ménage (calculs mien, **à ne pas** présenter comme tarif officiel) | verifie (tableau) / calcul dérivé |
| Décision de 2018 : numéro/date | — | — | **non trouvé** dans naf-2018 (couche texte arabe dégradée : lettres permutées, aucun « خبز/اخلبز » ; non relu page à page), ni dans 2020/21/22. Aucune décision du Conseil des ministres citée pour le pain. Le seul rappel 2018 : décision NAF fin 2018 d'élargir le ciblage (programme « الدعم التكميلي ») — naf-2020 p.42 | non trouvé |
| Lancement 2019 (source tierce) | mop-ect-rsa-additional-financing-ar-2021.pdf p.28 | « برنامج دعم الخبز مؤخراً الذي أطلق في 2019 » | 2019 (contredit/complète « début 2020 » : phase antérieure hors NAF ?) | a_verifier |
| Sort après 2020 | naf-2021 (26 p.), naf-2022 (52 p.) | aucune occurrence | Le programme n'apparaît plus ; 2021 : « الدعم النقدي المؤقت تكافل 3 » ; 2022 : « الدعم النقدي الموحد » (successeur du Supplementary, cf. ci-dessous), **jamais présenté comme successeur du pain** | non trouvé (explicite) |

### Tableau des 7 groupes (naf-2020, p.40 ; histogramme p.41, impr. 39) — verifie (image)

| # | Groupe (arabe) | Ménages | Personnes | Montant (JD) |
|---|---|---:|---:|---:|
| 1 | المتقاعدين العسكريين والمدنيين ومتقاعدي الضمان | 175 071 | 768 397 | 16 996 581 |
| 2 | العاملين بشكل منتظم في القطاع الخاص وأسرهم | 92 486 | 403 307 | 8 920 962 |
| 3 | منتسبي القوات المسلحة والأجهزة الأمنية وأسرهم | 280 000 | 806 409 | 21 773 043 |
| 4 | منتفعي صندوق المعونة من برنامج المعونات الشهرية | 105 000 | 333 333 | 9 000 000 |
| 5 | العاملين في القطاع العام وأسرهم | 71 710 | 348 150 | 7 700 913 |
| 6 | العاملين بشكل غير منتظم في القطاع الخاص وأسرهم | 333 601 | 1 425 865 | 31 539 456 |
| 7 | منتفعي صندوق المعونة من برنامج الدعم التكميلي | 38 953 | 284 008 | 6 282 117 |
| | المجموع | 1 096 821 | 4 369 469 | 102 213 072 |

Sommes recalculées : 1 096 821 / 4 369 469 / 102 213 072 — conformes au total imprimé. Groupes 3 (280 000 ménages) et 4 (105 000 ménages ; 333 333 personnes ; 9 000 000 JD) sont des chiffres ronds → probablement estimés/fournis par d'autres organismes (déduction, non affirmé par le rapport).
Ventilation p.41 : hommes 85 % / femmes 15 % ; versement : compte bancaire 56 % / portefeuille électronique 44 % (verifie).

### Éléments voisins utiles (NAF)
- naf-2022 p.22 (impr. 22) : « برنامج الدعم النقدي الموحد » — 120 266 ménages, 711 915 personnes, 11 629 145 JD « مبلغ الدعم الشهري » total (verifie). Texte : budget annuel ≈ 140 M JD pour 120 000 ménages ; renommage du Supplementary (verifie, lecture image).
- naf-2022 p.31 : **aide carburant** (دعم المحروقات) 2022 pour les ménages NAF, 6 mois (juillet → janvier) : 8 / 11 / 14 JD par ménage selon la taille ; 219 473 ménages ; total **14 761 898 JD** ; aide d'hiver 12/15/18 JD, total 3 290 521 JD (verifie ; sommes recalculées OK).

## 2. Rapports semestriels du MoF — NEPCO / WAJ et subventions

Formule : « مديونية (شركة الكهرباء الوطنية وسلطة المياه) تبلغ نحو X مليار دينار », section 6 « المديونية الخارجية والداخلية ».
Toutes les valeurs ci-dessous relues à l'image (verifie). Chaque rapport = fin juin de l'année.

| Fichier (page PDF) | Échéance | Dette NEPCO+WAJ (Md JD) |
|---|---|---:|
| mof-rapport-semestriel-2017-ar.pdf p.14 | juin 2017 | 6,7 (« ما يقارب 6.7 مليار دينار ») |
| mof-rapport-semestriel-2018-ar.pdf p.12 | **juin 2018** | **7,3** (« مديونية شركة الكهرباء الوطنية وسلطة المياه تبلغ حوالي 7.3 مليار دينار ») |
| …-2019-ar.pdf p.12 | juin 2019 | 7,4 |
| …-2020-ar.pdf p.12 | juin 2020 | 7,6 (incluse dans la dette 2019 = 95,2 % PIB) |
| …-2021-ar.pdf p.12 | juin 2021 | 7,9 (inclus dans la dette 2020 = 85,4 % PIB) |
| …-2022-ar.pdf p.10 | juin 2022 | 7,5 |
| …-a-dater-0-ar.pdf p.12 (= juin 2023) | juin 2023 | 8,4 |
| …-2024-ar.pdf p.12 | juin 2024 | 7,8 |
| …-2025-ar.pdf p.12 | juin 2025 | 8,9 (la phrase imprimée dit « لعام 2023 » : coquille de la source) |
| …-a-dater-1-ar.pdf p.12 (= juin 2026) | juin 2026 | 9,6 |

- Les fichiers « a-dater-0/-1 » sont mid-2023 et mid-2026 (lus à l'image). La couche texte de a-dater-0 donne « 5.. » : illisible, l'image dit 8,4.
- 2017 et 2018 : les rapports expliquent la hausse de la dette nette par le financement du déficit budgétaire **et des prêts garantis à NEPCO et WAJ** (p.14 / p.12) — 2018 : hausse de 1 128,5 M JD depuis fin 2017.
- **Subventions sur les produits** : les rapports 2018, 2019, 2020 (p.10, tableau 5, dépenses courantes par fonction) ont la note « *تتضمن دعم السلع » sur la ligne « الحماية الاجتماعية » (M JD, verifie) : 2014 1 628,5 ; 2015 1 488,1 ; 2016 1 560,3 ; 2017 1 717,6 ; **2018 budget 1 662,2 → réel 1 698,0** ; 2019 budget 1 731,1 → réel 1 707,7 ; 2020 budget 1 831,6. Ni le pain ni les carburants ne sont nommés. Les rapports 2021+ n'ont plus cette note. Mention « دعم مشاريع سلطة المياه » (code 4115) = ligne de transferts en capital du budget ; montants non extraits (colonnes à vérifier) → a_verifier.
- Requêtes : NFKC grep `الخبز`, `المحروقات`, `المشتقات`, `التموين` : 0 occurrence de pain/carburant dans les 10 rapports (« التموين » apparaît seulement dans le nom du ministère).

## 3. Bulletin mensuel MoF, octobre 2026 (données jan.–sept. 2026)

### Tableau 29 (dépenses publiques du gouvernement central, budget) — PDF p.41 (impr. -36-/-37-) — verifie (image)
Colonnes : janv–sept 2026 ; janv–sept 2025 ; mois sept→janv 2026 ; déc, nov, oct, sept 2025 ; budget 2026 ; 2025, 2024, 2023, 2022.

| Ligne | Jan–Sep 26 | Sep | Aoû | Jul | Jun | Mai | Avr | Mar | Fév | Jan | Budget 26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Subsidies / الاعانات | 315,8 | 48,5 | 22,9 | 28,5 | 73,0 | 31,6 | 38,1 | 21,9 | 29,6 | 21,7 | 525,2 |
| Non-financial public inst. | 215,1 | 18,6 | 22,8 | 28,3 | 23,0 | 21,6 | 28,0 | 21,6 | 29,6 | 21,6 | 270,8 |
| Goods subsidies / دعم السلع (= strategic food) | 99,9 | 29,9 | 0 | 0 | 50,0 | 10,0 | 10,0 | 0 | 0 | 0 | 251,0 |
| **Provincial councils maintenance / إدامة عمل مجالس المحافظات** | 0,8 | 0,1 | 0,1 | 0,1 | 0,0 | 0,0 | 0,1 | 0,2 | 0,0 | 0,1 | 3,4 |

**Explication de l'écart** : la somme des deux lignes « institutions publiques non financières » + « subventions aux biens » (215,1 + 99,9 = 315,0) ne donne pas 315,8 ; la différence (0,8) est la **troisième sous-ligne**, « إدامة عمل مجالس المحافظات », que la couche texte omet/fusionne. Avec elle : 215,1 + 99,9 + 0,8 = 315,8 (✔) ; budget 270,8 + 251,0 + 3,4 = 525,2 (✔) ; 2025 : 248,9 + 242,0 + 3,2 = 494,1 (✔) ; 2024 : 211,4+217,6+3,1 = 432,1 ≈ 432,0 (arrondi). La somme des 9 mois (48,5+22,9+28,5+73,0+31,6+38,1+21,9+29,6+21,7 = 315,8) est exacte ; les écarts mensuels de 0,1–0,3 s'expliquent par cette ligne et les arrondis. Autre piège : la ligne « الاعانات لمؤسسات خاصة غير مالية » est à 0,0 (1,6 en 2022).
- Goods subsidies = « دعم السلع الغذائية الإستراتيجية » (blé/orge, pain) — 2022 : 60,0 sur la ligne mère mais 0,0 sur la ligne « strategic food » (verifie) ; 2023 157,0 ; 2024 217,6 ; 2025 242,0 ; budget 2026 251,0. Décaissements irréguliers (par tranches : 2025 = 79,0 + oct 0 + nov 70,0 + déc 93,0 ; recalculé = 242,0 ✔).
- Mémo p.41 : Subsidies / PIB 3,4 % (janv–sept 26), 3,1 % (2025 jan–sept), 4,0 % (budget 26), 4,0 % (2025), 3,7 % (2024), 3,2 % (2023), 2,3 % (2022) — lecture image des lignes « % PIB » ; **a_verifier** pour l'alignement colonne par colonne (en-têtes de tableau mémo différents).
- Tableau 30 (p.42), fonction « الحماية الاجتماعية* (تتضمن دعم السلع) » : 1 706,2 (jan–sept 26) ; 1 672,1 (2025 jan–sept) ; budget 2026 2 453,6 ; 2025 2 341,5 ; 2024 2 090,7 ; 2023 2 044,7 ; 2022 2 022,0 M JD (couche texte, a_verifier).
- Social Benefits (p.41) : 1 751,4 jan–sept 26 ; National Aid Fund 198,0 (2025 : 193,5 ; budget 280,0) — verifie.

### Tableaux 53–58 (NEPCO, WAJ) — PDF p.69–74 (impr. -72- à -77-)
- **Subventions : 0,0** sur toutes les années (2022–2025) dans les tableaux 55 (NEPCO) et 58 (WAJ) : verifie (images p.71 ; p.74 couche texte : a_verifier pour WAJ). Le budget central **ne subventionne pas** NEPCO/WAJ par la ligne « Subsidies » ; l'appui passe par les prêts garantis/avances.
- Tableau 53 (NEPCO, 2025/2024/2023/2022, M JD) : recettes intérieures −126,3 / −190,8 / −204,6 / −101,5 (**négatives**) ; dépenses totales 344,9 / 306,4 / 202,5 / 147,9 ; dont intérêts 254,9 / 217,3 / 127,5 / 93,0 (tableau 55) ; déficit après dons −470,1 / −488,6 / −401,0 / −249,4 (≈ 1,07 / 1,17 / 1,01 / 0,66 % PIB) ; sources de financement 1 374,9 (2025) dont prêts intérieurs 1 367,4 (verifie p.69/71).
- Tableau 56 (WAJ) : dépenses 371,2 / 245,3 / 300,2 / 248,8 ; recettes intérieures 32,4 / 25,3 / 24,3 / 28,4 ; dons étrangers 42,2 / 30,5 / 29,9 / 37,8 ; déficit après dons −296,6 / −189,5 / −246,0 / −182,6 (verifie p.72) ; achats de biens et services 57,0 / 35,2 / 25,9 / 11,8 (tableau 58, a_verifier).
- Interprétation (mienne) : le « subventionnement » de l'électricité/eau est financé par endettement garanti, pas par la ligne subventions ; ordre de grandeur de la dette garantie : p.52, graphique « Domestic guaranteed debt by beneficiary » : NEPCO ≈ 4,2 Md JD (sept. 2026), WAJ ≈ 0,1–0,2 — **lecture de barres non étiquetées, indicative** ; p.62 dette extérieure garantie, idem non chiffrée de façon fiable.

## Reports et lacunes
- Rapport NAF 2018 : texte illisible ; pas relu page à page (36 p.) — décision de 2018 non confirmée ni infirmée.
- NAF 2019 absent du corpus (liste : 2015–2018, 2020–2022) → phases 1–2 du programme pain et montant par personne introuvables ici.
- Lignes « دعم مشاريع سلطة المياه » (4115) des rapports semestriels non extraites.
- Chiffres du chapitre NAF sur le pain : le montant 102,2 M JD n'a pas de période ni d'unité (JD) explicitement rattachées dans le rapport — l'en-tête dit « المبلغ المصروف/د ».
- Dette garantie NEPCO/WAJ (bulletin p.52, p.62) : seulement des graphiques.

## Contre-relecture (session principale, 2026-12-11)

- Vu à l'image : tableau des 7 groupes (NAF 2020, p. 40 du PDF) ; dette 7,3 Md JD (semestriel 2018,
  p. 12) ; tableau 29 du bulletin d'octobre 2026 (ligne Goods subsidies : avril 10,0, mai 10,0, juin 50,0,
  sept. 29,9 ; nov. 2025 70,0, déc. 2025 93,0) ; tableaux 53 et 55 (NEPCO).
- **Correction** : les pourcentages du mémo du tableau 29 (Subsidies 3,4 / 3,1 / 4,0 / 4,0 / 3,7 / 3,2 /
  2,3) sont « In percent of Total Expenditure », pas en % du PIB (315,8 / 9 260,7 = 3,4 %).
- **Correction d'interprétation** : la ligne « Subsidies » = 0,0 du tableau 55 est une dépense de NEPCO
  (subventions versées par la société), pas une subvention reçue du budget central ; elle ne dit rien
  du soutien de l'État à NEPCO. Non publiée.
