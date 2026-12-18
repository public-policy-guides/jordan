# Note documentaire — cadre (Jordanie)

Établie le 2026-12-06 (agent `sources-jordanie`, chiffres contrôlés sur le PDF), corpus
`${POLICY_GUIDES_SOURCES}/mena/corpus/jordanie/`. Source principale : Department of Statistics, *Statistical
Yearbook of Jordan 2025* (dos-annuaire-statistique-2025-en.pdf). Statut : verifie sauf mention.

## Population (fin d'année, tableau 2.1, p.22)

1995 4 264 000 ; 2000 4 857 000 ; 2005 5 758 000 ; 2010 6 698 000 ; 2014 8 804 000 ; 2015 9 531 700 (recensement ; 9 559 000 réestimé) ; 2016 9 798 000 ; 2020 10 806 000 ; 2023 11 516 000 ; 2024 11 734 000 ; 2025 11 937 000. Série annuelle complète 1995-2025 au tableau (2004 et 2015 : ruptures, notes 5 et 7 non lues).

## PIB (millions de JD ; courants : tableau 23.1, p.284 ; constants base 2023 : tableau 23.4, p.287)

2024 et 2025 provisoires.

| Année | Courant | Constant (2023=100) | Déflateur implicite (calcul, 2023=100) |
|---|---|---|---|
| 2017 | 32 330 | 35 345 | 91.5 |
| 2018 | 33 679 | 36 000 | 93.6 |
| 2019 | 34 535 | 36 668 | 94.2 |
| 2020 | 34 032 | 36 246 | 93.9 |
| 2021 | 35 999 | 37 606 | 95.7 |
| 2022 | 37 997 | 38 639 | 98.3 |
| 2023 | 39 848 | 39 848 | 100.0 |
| 2024 | 41 619 | 40 866 | 101.8 |
| 2025 | 43 743 | 42 021 | 104.1 |

Le déflateur est calculé (courant / constant), pas publié dans l'annuaire : étiqueter « calculé ».
Croissance 2025 : 5,1 % en valeur, 2,8 % en volume (annuaire).

## Prix à la consommation (tableau 22.1.4, p.267, base 2018=100, tous articles)

2021 102,46 ; 2022 106,79 ; 2023 109,02 ; 2024 110,71 ; 2025 112,67.

## Recettes fiscales (MoF, bulletin mensuel octobre 2026, tableau 28, p.40, millions de JD)

Janvier-septembre 2025 / 2026 : total 5 122,0 / 5 158,3 ; impôts sur le revenu et les bénéfices
1 470,0 / 1 521,6 ; biens et services 3 383,9 / 3 338,2 ; commerce international 186,6 / 212,8 ;
transactions financières 81,5 / 85,7.

## Lacunes

- Séries annuelles longues de recettes fiscales ; déflateur avant 2017 ; IPC avant 2021.
- Salaire minimum : 290 JD au 1er janvier 2025 selon la presse (annonce) ; décision officielle à trouver.


## Références candidates

Lois de budget 2009-2026 : 11 déjà présentes dans `site/en/subsidies/references.json` (reprises à l'identique : 2009, 2014, 2017, 2018, 2020-2026) ; 7 nouvelles (2010-2013, 2015, 2016, 2019), numéros lus sur la 1re page (image) ; numéro de la loi 2011 illisible. Les deux bulletins MoF sont aussi repris à l'identique.

```json
[
  {
    "id": "jo-budget-law-2009",
    "type": "legislation",
    "title": "قانون رقم (1) لسنة 2009 — قانون الموازنة العامة للسنة المالية 2009",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2009
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "page": "6530-",
    "note": "numéro et date du JO non lus sur la page ; fichier gbd-loi-budget-2009-articles-ar.pdf ; statut annonce",
    "title-short": "General Budget Law 2009"
  },
  {
    "id": "jo-budget-law-2010",
    "type": "legislation",
    "title": "قانون مؤقت رقم (30) لسنة 2010 — قانون الموازنة العامة للسنة المالية 2010",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2010
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2010/ar/1.pdf",
    "note": "numéro 30 (loi temporaire) lu en image, page 1 ; numéro, date et page du JO non lus (sauf indication) : statut annonce ; tableaux (art. 1111, tableau 8) : gbd-loi-budget-2010-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2010/ar/2.pdf ; articles : gbd-loi-budget-2010-articles-ar.pdf ; sha256 4d470ae915e165a32192b573737455be7ab50d060f88ee53f36120684bd8978b ; 232 190 o ; loi temporaire (art. 31 de la Constitution), conseil des ministres du 8/12/2009",
    "title-short": "General Budget Law 2010"
  },
  {
    "id": "jo-budget-law-2011",
    "type": "legislation",
    "title": "قانون الموازنة العامة للسنة المالية 2011",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2011
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2011/ar/1.pdf",
    "note": "numéro de la loi non lu (cachet manuscrit illisible sur la page 1) ; numéro, date et page du JO non lus (sauf indication) : statut annonce ; tableaux (art. 1111, tableau 8) : gbd-loi-budget-2011-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2011/ar/2.pdf ; articles : gbd-loi-budget-2011-articles-ar.pdf ; sha256 c74aa9d4ea6667593c05ec28eefb02ffaa61f658ca75ef6f1b99a272b49fdd8f ; 2 893 716 o",
    "title-short": "General Budget Law 2011"
  },
  {
    "id": "jo-budget-law-2012",
    "type": "legislation",
    "title": "قانون رقم (8) لسنة 2012 — قانون الموازنة العامة للسنة المالية 2012",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2012
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2012/ar/1.pdf",
    "note": "numéro 8 lu en image ; JO p. 1077 (en-tête de la page 1) ; numéro, date et page du JO non lus (sauf indication) : statut annonce ; tableaux (art. 1111, tableau 8) : gbd-loi-budget-2012-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2012/ar/2.pdf ; articles : gbd-loi-budget-2012-articles-ar.pdf ; sha256 694c2fc4476bb98f55c471297a83be47e7c71c1116894f3ecc554264cc004af1 ; 207 567 o",
    "title-short": "General Budget Law 2012",
    "page": "1077"
  },
  {
    "id": "jo-budget-law-2013",
    "type": "legislation",
    "title": "قانون رقم (4) لسنة 2013 — قانون الموازنة العامة للسنة المالية 2013",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2013
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2013/ar/1.pdf",
    "note": "numéro 4 lu en image (chiffre arabe peu net : à confirmer) ; numéro, date et page du JO non lus (sauf indication) : statut annonce ; tableaux (art. 1111, tableau 8) : gbd-loi-budget-2013-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2013/ar/2.pdf ; articles : gbd-loi-budget-2013-articles-ar.pdf ; sha256 a222c6dd6df34bd71cf03d687969544c7f03983f0b4ec0b8f8e11981ba6d12dc ; 4 429 867 o",
    "title-short": "General Budget Law 2013"
  },
  {
    "id": "jo-budget-law-2014",
    "type": "legislation",
    "title": "قانون رقم (5) لسنة 2014 — قانون الموازنة العامة للسنة المالية 2014",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2014
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2014/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2014-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2014-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2014/ar/2.pdf",
    "title-short": "General Budget Law 2014"
  },
  {
    "id": "jo-budget-law-2015",
    "type": "legislation",
    "title": "قانون رقم (8) لسنة 2015 — قانون الموازنة العامة للسنة المالية 2015",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2015
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2015/ar/1.pdf",
    "note": "numéro 8 lu en image ; numéro, date et page du JO non lus (sauf indication) : statut annonce ; tableaux (art. 1111, tableau 8) : gbd-loi-budget-2015-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2015/ar/2.pdf ; articles : gbd-loi-budget-2015-articles-ar.pdf ; sha256 a4c52f942362869dfd10f37c03d6cbcd96d9f7f920cc21bf4bea1e791ab07429 ; 269 975 o",
    "title-short": "General Budget Law 2015"
  },
  {
    "id": "jo-budget-law-2016",
    "type": "legislation",
    "title": "قانون رقم (3) لسنة 2016 — قانون الموازنة العامة للسنة المالية 2016",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2016
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2016/ar/1.pdf",
    "note": "numéro 3 lu en image ; numéro, date et page du JO non lus (sauf indication) : statut annonce ; tableaux (art. 1111, tableau 8) : gbd-loi-budget-2016-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2016/ar/2.pdf ; articles : gbd-loi-budget-2016-articles-ar.pdf ; sha256 a98fc1c9af63e41c8345cc090a2212f357e4bd6d92c71f911fcdd9fbf5a30518 ; 3 489 255 o",
    "title-short": "General Budget Law 2016"
  },
  {
    "id": "jo-budget-law-2017",
    "type": "legislation",
    "title": "قانون رقم (2) لسنة 2017 — قانون الموازنة العامة للسنة المالية 2017",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2017
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2017/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2017-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2017-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2017/ar/2.pdf",
    "title-short": "General Budget Law 2017"
  },
  {
    "id": "jo-budget-law-2018",
    "type": "legislation",
    "title": "قانون رقم (1) لسنة 2018 — قانون الموازنة العامة للسنة المالية 2018",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2018
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2018/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2018-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2018-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2018/ar/2.pdf",
    "title-short": "General Budget Law 2018"
  },
  {
    "id": "jo-budget-law-2019",
    "type": "legislation",
    "title": "قانون رقم (1) لسنة 2019 — قانون الموازنة العامة للسنة المالية 2019",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2019
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2019/ar/1.pdf",
    "note": "numéro 1 lu en image ; numéro, date et page du JO non lus (sauf indication) : statut annonce ; tableaux (art. 1111, tableau 8) : gbd-loi-budget-2019-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2019/ar/2.pdf ; articles : gbd-loi-budget-2019-articles-ar.pdf ; sha256 3100395191a1ed11612ff7df8b6c8479d58127347638c1c9765719f0673a2321 ; 5 623 394 o",
    "title-short": "General Budget Law 2019"
  },
  {
    "id": "jo-budget-law-2020",
    "type": "legislation",
    "title": "قانون رقم (4) لسنة 2020 — قانون الموازنة العامة للسنة المالية 2020",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2020
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2020/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2020-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2020-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2020/ar/2.pdf",
    "title-short": "General Budget Law 2020"
  },
  {
    "id": "jo-budget-law-2021",
    "type": "legislation",
    "title": "قانون رقم (5) لسنة 2021 — قانون الموازنة العامة للسنة المالية 2021",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2021
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2021/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2021-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2021-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2021/ar/2.pdf",
    "title-short": "General Budget Law 2021"
  },
  {
    "id": "jo-budget-law-2022",
    "type": "legislation",
    "title": "قانون رقم (2) لسنة 2022 — قانون الموازنة العامة للسنة المالية 2022",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2022
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2022/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2022-articles-ar.pdf (couche texte) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2022-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2022/ar/2.pdf",
    "title-short": "General Budget Law 2022"
  },
  {
    "id": "jo-budget-law-2023",
    "type": "legislation",
    "title": "قانون رقم (3) لسنة 2023 — قانون الموازنة العامة للسنة المالية 2023",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2023
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2023/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2023-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2023-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2023/ar/2.pdf",
    "title-short": "General Budget Law 2023"
  },
  {
    "id": "jo-budget-law-2024",
    "type": "legislation",
    "title": "قانون رقم (1) لسنة 2024 — قانون الموازنة العامة للسنة المالية 2024",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2024
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2024/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2024-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2024-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2024/ar/2.pdf",
    "title-short": "General Budget Law 2024"
  },
  {
    "id": "jo-budget-law-2025",
    "type": "legislation",
    "title": "قانون رقم (1) لسنة 2025 — قانون الموازنة العامة للسنة المالية 2025",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2025
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2025/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2025-articles-ar.pdf (image, 2026-12-11) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2025-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2025/ar/2.pdf",
    "title-short": "General Budget Law 2025"
  },
  {
    "id": "jo-budget-law-2026",
    "type": "legislation",
    "title": "قانون رقم (16) لسنة 2025 — قانون الموازنة العامة للسنة المالية 2026",
    "authority": "المملكة الأردنية الهاشمية",
    "issued": {
      "date-parts": [
        [
          2025
        ]
      ]
    },
    "container-title": "الجريدة الرسمية",
    "URL": "https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2026/ar/1.pdf",
    "note": "numéro de la loi lu sur la 1re page du fichier gbd-loi-budget-2026-articles-ar.pdf (couche texte) ; numéro, date et page du JO non lus : statut annonce ; tableaux (pages citées) : gbd-loi-budget-2026-tableaux-ar.pdf, https://www.gbd.gov.jo/Uploads/Files/gbd/law-min/2026/ar/2.pdf",
    "title-short": "General Budget Law 2026"
  },
  {
    "id": "mof-ggf-bulletin-2008-12",
    "type": "report",
    "title": "General Government Finance Bulletin, December 2008 (Table 4)",
    "author": [
      {
        "literal": "Ministry of Finance, Jordan"
      }
    ],
    "issued": {
      "date-parts": [
        [
          2008,
          12
        ]
      ]
    },
    "note": "mof-bulletin-mensuel-2008-12-en.pdf p. 18"
  },
  {
    "id": "mof-ggf-bulletin-2026-10",
    "type": "report",
    "title": "نشرة مالية الحكومة العامة، المجلد 28، العدد 9 (تشرين الأول 2026)",
    "author": [
      {
        "literal": "وزارة المالية، مديرية الدراسات والسياسات الاقتصادية"
      }
    ],
    "issued": {
      "date-parts": [
        [
          2026,
          10
        ]
      ]
    },
    "note": "mof-bulletin-mensuel-2026-10-ar.pdf"
  },
  {
    "id": "dos-statistical-yearbook-2025",
    "type": "report",
    "title": "Statistical Yearbook of Jordan 2025",
    "author": [
      {
        "literal": "Department of Statistics, Jordan"
      }
    ],
    "issued": {
      "date-parts": [
        [
          2025
        ]
      ]
    },
    "URL": "https://dosweb.dos.gov.jo/databank/yearbook/YearBook_2025.pdf",
    "note": "dos-annuaire-statistique-2025-en.pdf ; sha256 cb2490a5cef87e282045986edb568859945aa5c20839ec102592a4432777be60 ; 3 970 288 o ; 307 p. ; population p. 22 (table 2.1), CPI p. 267 (22.1.4), PIB p. 284 et 287 (23.1, 23.4) ; année d'édition = 2025 d'après le titre"
  },
  {
    "id": "dos-national-accounts-databank-2024",
    "type": "dataset",
    "title": "National Accounts, annual series 2008-2024, base 2023 (PX-Web, tables 1-10 and 13: GDP at current and constant prices, deflator)",
    "author": [
      {
        "literal": "Department of Statistics, Jordan"
      }
    ],
    "issued": {
      "date-parts": [
        [
          2025,
          12
        ]
      ]
    },
    "URL": "https://jorinfo.dos.gov.jo/Databank/api/v1/en/NationalAccount/Yearly",
    "note": "dos-pxweb-cn-tableau-<n>-en.csv (n = 1 à 10 et 13) ; mis à jour 2025-12-18/23 selon le registre ; 2024 provisoire ; page : https://dosweb.dos.gov.jo/nationalaccount/annual-accounts/tables_accounts/ ; sha256 du tableau 1 : 887b3625c8b8fc0e488a0f26ea4e1de895c93f654825f8f09a23b1ca7ea89755 ; capture 2026-12-08",
    "title-short": "DoS national accounts databank"
  },
  {
    "id": "dos-national-accounts-base-1994",
    "type": "dataset",
    "title": "National Accounts 1976-2009, base 1994 (table 1: consolidated account of the nation, GDP by income and expenditure)",
    "author": [
      {
        "literal": "Department of Statistics, Jordan"
      }
    ],
    "URL": "https://dosweb.dos.gov.jo/nationalaccount/annual-accounts/tables_accounts/",
    "note": "dos-cn-s1-curr-1-en.xlsx (38 classeurs dos-cn-s<section>-<tableau>-en.xlsx) ; sha256 du tableau 1 : b06341d760e942e73423a32371a3dde808e9257ea5d8d86932976c427e3a9ee2 ; date de publication non lue ; capture 2026-12-08"
  },
  {
    "id": "cbj-annual-statistical-bulletin",
    "type": "report",
    "title": "Annual Statistical Bulletin (tables 17, 35, 45)",
    "author": [
      {
        "literal": "Central Bank of Jordan"
      }
    ],
    "URL": "https://www.cbj.gov.jo/En/List/Annual_Statistical_Bulletin",
    "note": "cbj-bulletin-statistique-annuel-en-ar.xlsx (un classeur, une feuille par tableau) ; sha256 2b43772172cf8c5697cf763a4eb61fc0d66aa0786775b64774b2852e6943c2bc ; 1 350 420 o ; table 17 budget de l'administration centrale 1967-2020 (source MoF), table 35 PIB courant base 1994, table 45 IPC ; année d'édition non lue (classeur modifié le 2026-12-07, capture 2026-12-08) ; à dater dans le classeur"
  },
  {
    "id": "cbj-statistical-database-node-103",
    "type": "dataset",
    "title": "Statistical database, node 103: domestic revenue of the central government, monthly, January 2009 to August 2026",
    "author": [
      {
        "literal": "Central Bank of Jordan"
      }
    ],
    "issued": {
      "date-parts": [
        [
          2026
        ]
      ]
    },
    "URL": "https://statisticaldb.cbj.gov.jo/Browser/index",
    "note": "cbj-statisticaldb-recettes-domestiques-mensuel-2009-2026-ar.json.gz ; sha256 b449ac029e6368e9f8a06f125be0e329a0c449d42321565eca20353bcc0675a7 ; 17 272 o ; API JSON ; capture 2026-12-08 ; sommes annuelles 2025 hors loi de budget (données de 2025 comprises dans la couverture)",
    "title-short": "CBJ statistical database, node 103"
  }
]
```
