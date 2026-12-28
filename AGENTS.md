# Consignes pour les agents — Jordan tax-benefit guide (repères socio-fiscaux, Jordanie, édition anglaise)

Ce fichier ne garde que les renvois et les particularités du pays. Les règles communes sont ailleurs :
- `~/.pi/agent/AGENTS.md` : suivi, backlog, questions à l'auteur (`roadmap/decisions.yml`), délégation, mémoire,
  données, mode autonome ;
- les conventions de core, sous `../core/docs/conventions/`, dont `rendre-compte.md`,
  `sources-citations-datation.md`, `core-et-surcharges.md` et `corpus-jo.md`.

- **Démarrer une session** : `uv run --project ../core ppg-session start .`
- **Backlog** : `docs/notes/backlog-2026-12-06.md`.
- **Présentation, installation, usage** : `README.md`.
- **Sources** : depuis le 28/12 (INF-16, Q269 d), le corpus vit dans le dépôt de sources du pays,
  `${POLICY_GUIDES_SOURCES}/jordan` (benjello/policy-guides-sources-jordan) ; le registre reste pour l'instant
  dans `${POLICY_GUIDES_SOURCES}/mena` :
  - le registre : section `jordanie` de `${POLICY_GUIDES_SOURCES}/mena/sources/registre.yml` ;
  - les PDF : `${POLICY_GUIDES_SOURCES}/jordan/corpus/national-sources/` (catalogue `provenance.csv`) ;
    l'ancien chemin `mena/corpus/jordanie` est gelé ;
  - l'index plein texte : `uv run --project ../core ppg-index --depot ${POLICY_GUIDES_SOURCES}/jordan chercher '<mot>'`.

  Rien n'est copié ici. Les registres changent par une PR sur le dépôt de sources.
- **Données d'enquêtes** (HEIS/HIES, JLMPS, LFS) : les fiches et les notes d'analyse des lots vont dans le dépôt
  privé `roadmap/docs/notes/donnees/jordanie/` (décision 3 b, Q134 a), jamais dans ce dépôt public.
- **Agents** : les agents génériques de core, câblés par `socle.toml` (`ppg-agents --configure .`). Ne jamais
  éditer les fichiers générés. Les modèles les moins coûteux passent d'abord. Pas d'agent opus (architecte,
  rédacteur) sans l'accord de l'auteur.

## Particularités du pays

- **Langue** : le site est en **anglais** (`structure-en.yml`, `site/en/`). Les textes de loi font foi en
  **arabe**. Les traductions anglaises de l'ISTD ne sont pas officielles : citer l'arabe et donner l'anglais
  comme aide.
- **Journal officiel** : chaque texte est rattaché à sa publication au JO (numéro, date, page). L'archive du JO
  jordanien n'est pas en ligne. On donne donc la référence au JO telle que le texte la cite lui-même, avec le
  statut `annonce` tant que le fascicule n'a pas été vu.
- **Aucune donnée ni aucun PDF versionnés** dans ce dépôt.
