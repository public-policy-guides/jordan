# Consignes pour les agents — Jordan tax-benefit guide (repères socio-fiscaux, Jordanie, édition anglaise)

Renvois seulement : le contenu vit dans le README, les notes et le socle.

- **Démarrer une session** : `uv run --project ../../socle-socio-fiscal ppg-session start .`
- **Backlog** : `docs/notes/backlog-2026-12-06.md`. Tout report y va, jamais seulement dans la conversation.
- **Sources** : le registre et le corpus sont dans `${POLICY_GUIDES_SOURCES}/mena` (section `jordanie` de
  `sources/registre.yml`, PDF dans `corpus/jordanie/`, index plein texte :
  `${POLICY_GUIDES_SOURCES}/mena/scripts/session.sh index chercher '<mot>' --pays jordanie`). Rien n'est copié ici.
- **Langue** : le site est en **anglais** (`structure-en.yml`, `site/en/`). Les textes de loi font
  foi en **arabe** ; les traductions anglaises de l'ISTD sont non officielles : citer l'arabe,
  donner l'anglais comme aide.
- **Agents** : génériques du socle, câblés par `socle.toml` (`ppg-agents --configure .`) ;
  ne jamais éditer les fichiers générés. Modèles les moins coûteux d'abord ; pas d'agent opus
  (architecte, rédacteur) sans accord de l'humain.

## Mode par défaut pour enrichir le guide (consigne de l'humain, 2026-12-23)

Quand la session ajoute des éléments au guide (plan d'ajouts, nouvelles sections, sources, figures) :
**mode handoff et autonomie maximale** (règle « Mode handoff autonome » des consignes utilisateur).
- Enchaîner sans demander tout ce qui ne requiert pas de décision ; déléguer recherche, extraction et
  vérification à des **sous-agents** bornés (temps, critère d'arrêt), vérifier leur travail avant de le
  reprendre.
- **Rassembler les questions à la fin** : chaque décision (push, classement d'un texte, choix de fond)
  est notée avec options, avantages, inconvénients et recommandation, sans bloquer le reste.
- À chaque point d'arrêt : backlog et `.claude/reprise.md` à jour, puis `handoff` pour repartir seul.
- L'autonomie n'élargit aucune autorisation : push et publication restent soumis à accord explicite ;
  pas d'agent opus (architecte, rédacteur) sans accord.

## Invariants

- Toujours `uv run` pour Python.
- Aucune affirmation sans source vérifiée ; chaque texte rattaché à sa publication au Journal
  officiel (numéro, date, page). L'archive du JO jordanien n'est pas en ligne : référence au JO
  telle que citée par le texte lui-même, statut `annonce` tant qu'elle n'est pas vue.
- Aucune donnée ni PDF versionnés.
- Ne pas committer sans relecture humaine, sauf consigne explicite.
