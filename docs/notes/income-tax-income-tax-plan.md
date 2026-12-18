# Fiche du plan — chapitre « Personal income tax » (volume income-tax)

Plan structuré : `income-tax-income-tax-plan.yml`. Cible : `site/en/income-tax/_income_tax.qmd`.
Matériau unique : `income-tax-research-note.md` (2026-12-06). Aucun fait ajouté.

## Frontière
Cœur : l'impôt sur les personnes physiques (barème, exonérations, plafonds). Secondaire : la
contribution au compte de solidarité nationale (née de 38/2018, 1 % au-delà de 200 000 JD). Les
sociétés sont hors chapitre (mentionnées seulement).

## Classement des textes
Ruptures retenues (4) : toutes sur un texte dont l'article a été lu.
1. **57/1985** (art. 13, 17 ; JO p.1409, 1411) : premier barème lu sur la page (12 tranches). Rupture
   par défaut : l'antécédent (1933-1964) n'est pas lu.
2. **28/2009 temporaire** (art. 1, 11) : 7 % / 14 %, en vigueur 1er janvier 2010 (une seule source).
3. **34/2014** (art. 1, 9, 11) : 7 / 14 / 20 %, en vigueur 1er janvier 2015.
4. **38/2018** (art. 2, 9, 11, F.1.f) : six tranches 5-30 %, exonérations 10 000 puis 9 000 JD,
   compte de solidarité. Deux lectures : rupture, ou étape de 34/2014 (loi modificative). La revue
   humaine tranche.

Hors rupture, signalés : 1933, 50/1951, 12/1954, 25/1964 (annonce, chiffres brouillés, n° 25
connu par la consolidée anglaise), 34/1982 (aucun fichier, connue par une citation). Pas de
classement possible en ajustement : les amendements de 57/1985 ne sont pas recensés.
Objet de chaque loi : « non relevé » au-delà de l'intitulé ; contexte : aucune source de l'époque.

## Premier plan / replié
- Premier plan : en bref ; tableau des grandes réformes ; état du droit au 1er janvier 2020 (barème
  à six tranches, exonérations, plafonds).
- Replié : registre des lois 1933-2018 (dans « Origins ») ; barème de 57/1985 par tranche ;
  exonérations 2015-2020 ; compte de solidarité par loi.

## Figures et tableaux attendus
- Tableaux de barèmes : 1985 (12 tranches), 2009, 2015, 2019-2020 ; tableau des exonérations et
  plafonds (2015, 2019, 2020). Faisables depuis la note ; chiffres arabes de 34/2014 à relire.
- Figure du taux marginal supérieur ou des seuils en JD courants et constants : aucune série
  (`data/seriescache`), pas de déflateur ; à documenter d'abord. Non prévue dans le YAML.
- Rendement : aucune donnée ; section vide avec TODO.

## Points ⚠ non tranchés : à ne pas affirmer
- 57/1985, art. 17 B : plafond de progressivité à 45 % contre tranches 50 % et 55 % : dire la
  contradiction, ne donner aucun taux maximal.
- Loi temporaire 34/1982 : aucun texte ; ni date d'entrée en vigueur ni contenu.
- Lois 1933, 1951, 1954 (et année de 1964) : chiffres brouillés ; aucun barème, aucune date autre
  que « avril 1933 » (texte) ne sont repris.
- Aussi : 28/2009 (une source, art. 11 C non vérifié) ; compte de solidarité (consolidée anglaise
  seulement) ; numéros de JO non lus.

## Lacunes et questions au documentaliste
- `dispositifs/income-tax.yml` n'existe pas : étapes datées et classement (`portee`,
  `rupture_de`, `ce_que_cherche`, `avant`/`apres`) à y créer ; les blocs `registre`, `reformes`,
  `etat_du_droit` du plan en dépendent (`ppg-scaffold` exige `--dispositif`). À renseigner dans
  `plan.dispositif` ensuite.
- Articles de la chaîne de liquidation hors art. 9 et 11 ; population couverte ; contexte des
  réformes ; modifications de 57/1985 entre 1985 et 2009.
- Risque : replier le registre 1933-1964 cache que la lignée y est seulement annoncée ; le texte
  principal le dit en une phrase.
