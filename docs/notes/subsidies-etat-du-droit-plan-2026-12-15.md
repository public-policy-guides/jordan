# Subsidies : plan du bloc « état du droit au 1er janvier 2026 » (architecte, 2026-12-15)

Intervention sur accord humain (option A). Aucun `.qmd` écrit, aucun fichier du dépôt modifié :
la proposition a été essayée sur des copies (`/tmp/subsidies.yml`, `/tmp/plan.yml`). Matériau :
`dispositifs/subsidies.yml`, `subsidies-research-note.md` (§ 2.3, § 3.4-3.6), `subsidies-legal-note.md`
(l. 36-46, 70-74), backlog 2026-12-06 l. 481-484 et 696-698, socle `dispositif.etapes_en_vigueur`
(cumul par régime depuis la dernière rupture, dans l'ordre du fichier ; exclusion si `fin < date`).

## 1. Diagnostic : ce que le tableau afficherait aujourd'hui

`etapes_en_vigueur(x, "2026-01-01")` sur le fichier actuel retient :
food-2018, food-2024 | fuel-2012, fuel-2013, fuel-2015 | electricity-2015, electricity-2016.
(food-2020 et food-2021 sont bien exclues par leur `fin`.)

| Régime | Ligne | Ce qui est faux ou trompeur |
|---|---|---|
| food | food-2018 | `apres` = estimations 2018 (20 M ; 171 M). Faux en 2026 : l'art. 253 vaut 251 M estimés en 2026 ; l'art. 255 vaut 0 dès la loi 2020 (note de recherche § 2.3). |
| food | food-2024 | pas d'`apres` : la cellule prend `nature`, avec des réalisés 2023 et 2024. Ce n'est pas faux, mais c'est hors de propos pour un état à une date. |
| fuel | fuel-2012 | `apres` dit le transfert aux familles < 10 000 JD en vigueur : **faux** (ligne nulle dès 2015). |
| fuel | fuel-2013 | « resumes on 1 January 2013 » : présenté comme en vigueur en 2026, sans réserve. Or seul le FMI 2013 le dit ; la suite n'est pas vérifiée. |
| fuel | fuel-2015 | décrit un événement budgétaire de 2015 (ligne nulle) ; la série s'arrête en 2014 et la loi 2016 est la dernière lue. Le présenter comme « en vigueur en 2026 » est trompeur. |
| electricity | -2015, -2016 | aucune rupture : tout est cumulé. Le changement de nom du régulateur (2015) n'est pas une règle de subvention ; le mécanisme tarifaire (FMI 2016) n'est pas vérifié en 2026. |

## 2. Modifications proposées de `dispositifs/subsidies.yml` (à coller ; diff vérifié)

Principe : la rupture porte dans `apres` l'**état durable** qu'elle installe, sans chiffres datés.
Ce qui a pris fin devient une étape munie de sa `fin`. Ce que le dépôt ne sait pas pour 2026 se dit
dans la cellule (« not recorded », « not verified ») : c'est le niveau de connaissance, pas un fait.
Tous les éléments viennent du fichier ou des deux notes.

**food-2018** (remplace `apres` ; ajoute un texte, d'après la note de recherche § 2.3, lois 2020-2022 p. 25-28) :

```yaml
    apres: >-
      cash support to those entitled paid from a budget article separate from the subsidy on
      goods (article 253): article 255 in the law for 2018, then article 256 « شبكة الأمان
      الاجتماعي ودعم السلع » from 2019; its budget line after 2020 not recorded
    textes:
      - titre: General budget law for 2018, economic classification of expenditure
        article: art. 253 and 255
      - titre: General budget laws for 2020 to 2022, economic classification of expenditure
        article: art. 256
      - titre: Government decision on bread (text not seen; reference forthcoming)
```

(« after 2020 not recorded » : note juridique l. 73, « les tableaux budgétaires 2021-2026 ne répondent pas ».)

**food-2024** (ajoute `apres`, qui reprend la `nature` réduite à 2026) :

```yaml
    apres: >-
      article 253 headed « دعم السلع » (subsidy on goods) in the budget law 2026, 251 million JD
      estimated for 2026; content of the line not recorded
```

**fuel-2012 scindée** : la rupture (prix), puis une étape « transfert » close.

```yaml
  - id: fuel-2012
    regime: fuel
    periode: November 2012
    date_effet: "2012-11-14"
    portee: rupture
    nature: >
      The general fuel subsidy is removed on 14 November 2012: all products return to cost
      recovery except liquefied petroleum gas, which keeps a small subsidy.
    statut: annonce
    ce_que_cherche:
      citation: تقديم الدعم لمستحقيه من المواطنين بدلاً من تقديم الدعم للسلع
      texte: Budget speech for 2013, p. 11
    contexte: >
      Stand-By Arrangement with the IMF approved on 3 August 2012; failed attempt to raise fuel
      prices in September 2012 (IMF).
    avant: "fuel prices frozen since January 2011"
    apres: >-
      fuel prices at cost recovery, except liquefied petroleum gas (a small subsidy kept in
      2012; its level after 2012 not recorded)
    textes:
      - titre: Government decision (text not seen; reference forthcoming)
      - titre: Budget speech for 2013
        article: p. 11
      - titre: IMF, Country Report 13/130
        article: Box 2; MEFP ¶ 8-9

  - id: fuel-2012-transfer
    regime: fuel
    periode: November 2012 - 2014
    date_effet: "2012-11-14"
    # fin : ligne « تعويض دعم المحروقات » réalisée 176,6 M JD en 2014, nulle dès 2015 (loi de budget
    # 2016, tableau 6) ; silence budgétaire, pas un texte de clôture (texte de fin non vu).
    fin: "2014-12-31"
    portee: etape
    rupture_de: fuel-2012
    nature: >
      A cash transfer compensates families with an annual income below 10,000 JD. The budget
      carries it on the fuel compensation line from 2012; the line is zero from 2015 (actual
      176.6 million JD in 2014). The text ending the transfer is not seen.
    statut: annonce
    textes:
      - titre: Government decision (text not seen; reference forthcoming)
      - titre: General budget law for 2014, table 6
        article: line « تعويض دعم المحروقات »
      - titre: General budget law for 2016, table 6
        article: line « تعويض دعم المحروقات »
      - titre: IMF, Country Report 13/130
        article: Box 2; MEFP ¶ 8-9
```

Le discours du budget 2013, déjà cité par `ce_que_cherche`, entre dans `textes`, sinon la colonne
« Text » ne citerait que le FMI. La loi 2014 (tab. 6) passe à l'étape « transfert » : elle documente la
ligne de compensation, pas les prix.

**fuel-2013** (ajoute `apres`) :

```yaml
    apres: >-
      monthly adjustment of fuel prices (last regime documented, by the IMF in 2013; its
      application in 2026 not verified)
```

**fuel-2015 supprimée.** Son contenu (ligne nulle dès 2015, texte de fin non vu, loi 2016 tab. 6)
passe dans la `nature`, la `fin` et les `textes` de fuel-2012-transfer. Aucun lien `#r-fuel-2015` dans
le chapitre. *Variante B, si l'humain veut garder la marque « compensation line at zero » sur la
frise* : conserver fuel-2015 avec un `apres` du type « no fuel compensation line in the budget laws
read (2015-2016) ». La ligne resterait au tableau 2026 avec une portée limitée à 2016 : je ne la
recommande pas.

Électricité : rien à changer dans le fichier. Le régime n'entre pas au bloc (voir § 3).

## 3. Blocs du plan (`docs/notes/subsidies-subsidies-plan.yml`, section `in-force`)

Ils remplacent le premier `todo` (architecte) de la section. Le `todo` documentaliste est conservé.

```yaml
    blocs:
      - type: etat_du_droit
        id: in-force-food
        regime: food
        legende: "Foodstuffs and bread: budget rules in force on 1 January 2026, by the step that set them"
      - type: etat_du_droit
        id: in-force-fuel
        regime: fuel
        legende: "Fuels: pricing rules in force on 1 January 2026, as last documented"
    todo:
      - "(documentaliste) mécanisme de prix des carburants en vigueur en 2026 et prix de la bouteille de GPL"
```

Je prévois deux blocs filtrés plutôt qu'un seul. Le tableau n'a pas de colonne « régime », et un
bloc unique mêlerait les lignes des trois régimes. Pas de bloc électricité : aucune de ses deux
étapes n'est une règle de subvention vérifiée en 2026. La section secondaire
`sec-sub-electricity-water` garde son registre replié.

**Emplacement** : `site/en/subsidies/_subsidies.qmd`, § `## Subsidies in force on 1 January 2026
{#sec-sub-in-force}`, juste après le premier alinéa (article 253, 251 M JD ; carburants « last
documented »), avant l'alinéa « No current figure gives the population covered ». C'est la règle 18 :
l'essentiel en une phrase, puis les blocs de premier plan. Les deux inclusions
`{{< include _gen/sub-in-force-food.md >}}` et `{{< include _gen/sub-in-force-fuel.md >}}` remplacent
le commentaire `TODO (architecte) bloc etat_du_droit`. La prose existante ne change pas : elle dit déjà
« last documented » et « no document after 2020 » pour le pain.

## 4. Contrôle (sur copies /tmp)

`uv run --no-sync python -c "from socle import dispositif as d; x=d.charger('/tmp/subsidies.yml'); …"` :

```
etapes_en_vigueur(x, '2026-01-01') -> food-2018, food-2024, fuel-2012, fuel-2013, electricity-2015, electricity-2016
etapes_en_vigueur(x, '2014-06-01', 'fuel') -> fuel-2012, fuel-2012-transfer, fuel-2013
```

`etat_du_droit_md(x, '2026-01-01', regime='food'|'fuel', langue='en')` :

| Since | What applies on 1 January 2026 | Text |
|---|---|---|
| 2018 onwards | cash support to those entitled paid from a budget article separate from the subsidy on goods (article 253): article 255 in the law for 2018, then article 256 « شبكة الأمان الاجتماعي ودعم السلع » from 2019; its budget line after 2020 not recorded | General budget law for 2018, economic classification of expenditure, art. 253 and 255; General budget laws for 2020 to 2022, …, art. 256; Government decision on bread (text not seen; reference forthcoming) |
| 2024 onwards | article 253 headed « دعم السلع » (subsidy on goods) in the budget law 2026, 251 million JD estimated for 2026; content of the line not recorded | General budget laws for 2024 to 2026, economic classification of expenditure, art. 253 |

| Since | What applies on 1 January 2026 | Text |
|---|---|---|
| November 2012 | fuel prices at cost recovery, except liquefied petroleum gas (a small subsidy kept in 2012; its level after 2012 not recorded) | Government decision (text not seen; reference forthcoming); Budget speech for 2013, p. 11; IMF, Country Report 13/130, Box 2; MEFP ¶ 8-9 |
| January 2013 | monthly adjustment of fuel prices (last regime documented, by the IMF in 2013; its application in 2026 not verified) | Government decision (text not seen; reference forthcoming); IMF, Country Report 13/130, ¶ 9 |

`uv run --no-sync socle-squelette --plan /tmp/plan.yml --dispositif /tmp/subsidies.yml --sortie /tmp/x.qmd --forcer`
→ « 46 emplacement(s) de prose ; 10 bloc(s) engendré(s) », **sans avertissement**. Fichiers produits :
`_gen/sub-in-force-food.md` et `_gen/sub-in-force-fuel.md`. Sans `id` explicite, le nom serait
`sub-in-force-etat_du_droit(-2)` ; un `id` préfixé `sub-` donnerait `sub-sub-…`.

## 5. Effets à reporter si la proposition est adoptée

- `site/en/subsidies/figures/timeline.py` : dans `COURT` et `POSITION`, retirer `fuel-2015`. Ajouter
  `fuel-2012-transfer` (libellé tiré de la `nature`, par ex. « cash transfer to families »). Réécrire le
  libellé de `fuel-2012` (« subsidy removed, cash transfer » → « subsidy removed, except LPG »).
  Placer la nouvelle marque, qui tombe à la même date que la rupture, à un niveau libre.
  `tests/test_timeline.py` exige un libellé court pour chaque étape : il échouera tant que ce n'est pas
  fait. Les tournants (5 dates) ne changent pas.
- Le registre carburants de `sec-sub-reforms` gagne une ligne (transfert) et en perd une (2015) :
  relancer `socle-engendrer`, puis `socle-verifier-tout`.
- Backlog : clore l. 481-484 et 696-698 une fois le bloc posé.

## 6. Lacunes et points à trancher

1. **Fin du transfert carburants** : `fin: 2014-12-31` repose sur le silence budgétaire (loi 2016, tab. 6),
   comme food-2020. Le texte de clôture n'est pas vu (documentaliste).
2. **Statut** de fuel-2012-transfer : `annonce` (FMI), alors que fuel-2015 était `verifie` (loi lue).
   À trancher : `verifie` pour la seule ligne budgétaire ?
3. **Date d'effet du transfert** : reprise de la décision (2012-11-14). Le premier versement est dit
   « dans les dernières semaines de 2012 » (FMI), sans date précise.
4. **Aide en espèces après 2020** (art. 256 et suivants) : non relevée (lois 2023-2026, rapports NAF
   2021-2024). La ligne food-2018 du tableau le dit. C'est le principal risque du bloc : la rupture
   de 2018 y figure comme « en vigueur », alors que son volet « espèces » n'est pas documenté après 2020.
   Elle ne peut recevoir de `fin` sans source.
5. **Carburants 2026** : mécanisme (comité de tarification, ajustement mensuel) et niveau de la
   subvention du GPL non sourcés après 2013 (note de recherche § 8, fiche JO-SUBV-002). Le bloc les signale
   sans les combler. Si l'humain juge une ligne « not verified » indigne d'un tableau d'état, retirer
   le bloc carburants et s'en tenir à la prose.
6. **Électricité** : faut-il un bloc ? Il faudrait une règle tarifaire en vigueur sourcée (décision de
   l'EMRC). Lacune documentaire.
7. **Classement** : fuel-2012-transfer pourrait se lire comme la naissance d'un dispositif secondaire
   (le transfert, `sec-sub-fuel-transfer`), plutôt que comme une étape de la rupture. Le schéma n'a
   pas de dispositif séparé : je garde `etape` + `rupture_de`, et la naissance s'annonce dans la
   réforme de 2012 avec renvoi (déjà le cas).
