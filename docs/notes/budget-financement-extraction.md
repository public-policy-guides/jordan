# Extraction du « موازنة التمويل » (budget de financement) — lois 2009-2026

Script : `scripts/series_budget_financement.py` (reprend les lecteurs de `series_budget.py`).
Sortie : 96 séries `data/seriescache/jo-budget-fin-<src|emp|total>-<clé>-<loi|reest|reel>.csv`
(millions de JD, colonnes periode/valeur/base/source) ; contrôles : `data/diagnostics/budget-financement-controles.csv`
(528 contrôles, 0 échec). Non committé ; non déclaré au catalogue ni testé (à faire).

## Où est le tableau
- Section « موازنة التمويل » du tableau 6 (خلاصة الموازنة العامة) dans **toutes** les lois 2009-2026
  (trouvée par ses titres « المصادر » / « الاستخدامات », jamais par n° de page ; 1 section par loi).
  Unité : milliers de JD jusqu'à la loi 2019, JD depuis 2020.
- Tableau autonome « موازنة التمويل للسنوات » (JD) en plus, lois 2023-2026 : identique au tableau 6 (contrôlé, ligne à ligne).
- Colonnes (gauche→droite) : indicatif N+2, N+1, **loi N**, **réestimé N-1**, loi N-1 votée, **réel N-2**.
  Séries `loi` (période N), `reest` (N-1), `reel` (N-2) ; indicatifs et « loi N-1 votée » non retenus.
- Les fichiers 2010-2013 et 2015 sont ceux « tableaux-principaux » (convention de `pdf_tableaux`).

## Contrôles (par colonne)
total sources = Σ lignes ; total emplois = Σ lignes ; sources = emplois ; ligne « تسديد عجز الموازنة » = déficit après dons du
tableau 6 (0 si excédent) ; tableau 6 = tableau autonome. Tolérance : 0 en JD ; n/2 en milliers de JD.
Résultat : tout dans l'arrondi (écarts de 1 à 4 milliers de JD sur les lois en milliers). Note : le déficit est un *emploi*
financé par les sources, pas la somme des sources.

## Corrections de lecture
- libellé sur deux lignes recollé (سلطة المياه ; المتأخرات…التمويلي) : 14 lignes, signalé dans la source ;
- chiffre de la dernière colonne imprimé derrière le libellé (« تسديد أقساط القروض الخارجية المستحقة 375540 », lois 2013-2016) : conservé par position, signalé ;
- marques `*`, `(1)` et numéros de page écartés ; libellé « المرآزي » (faute d'impression) mappé.

## Libellés → clés (table `LIBELLES`, 38 entrées, clé = (libellé, section S/U))
Clés distinctes quand le libellé change de portée (non reliées) : `emprunts-ext-autres` (2013-2018) ≠
`eurobonds-et-obligations-dollar-emission` (2018-2022) ≠ `eurobonds-emission` + `obligations-locales-dollar-emission` (2023+) ;
idem côté amortissements. « اطفاء سندات اليورو » et « …اليوروبوند » fusionnés (`eurobonds-amortissement`).
« أخرى » : `autres-sources` (S) / `autres-utilisations` (U ; 2024 : « أخرى / وفر مصادر التمويل »).

## À vérifier à l'œil
- Séries multi-loi : la valeur d'une année vient de la loi qui la porte (`loi` = loi N elle-même). La loi N+1 réimprime la loi N
  « votée » avec des révisions (ex. 2010 : déficit 685,1 → 845,1 ; 2012 : 1 027,5 → 1 763,5 — lois rectificatives ;
  2023 : 1 M JD déplacé de `emprunts-ext-projets` à `emprunts-interieurs`). 46 écarts > 0,5 M JD, non repris dans les séries.
- Lois 2010 et 2012 : le `reest` peut être celui d'une loi rectificative (non vérifié sur la page).

## Reports et lacunes
- Non fait : déclaration au catalogue (`catalog.yml`), test figé (valeurs relues, absence d'échec), sondage visuel sur images
  (seul un recoupement texte/texte a été fait : 2011 réel 375,54 ; 2024 table 6 = table autonome).
- Les indicatifs N+1/N+2 et la « loi N-1 votée » sont lus mais non publiés.
- Tableaux des unités gouvernementales (« موازنة التمويل / المصادر المقدرة للوحدات الحكومية », fichiers `unites`) : non traités (autre périmètre).
- 2009 : loi 2009 seule du lot sans page imprimée sur la page 5 → « no page number printed ».

## Sondage sur image (2026-12-24)
Pages rendues à 170 dpi et relues à l'œil, toutes les lignes de la section « موازنة التمويل » dans les colonnes « loi N » et
« réel N-2 » : loi 2011 (PDF p. 6, réel 2009), loi 2016 (PDF p. 6, réel 2014), loi 2019 (p. 8, réel 2017) ; avec la loi 2024
déjà relue (p. 9). 60 valeurs, aucun écart avec les séries. Un point par loi figé dans `tests/test_series.py`.
