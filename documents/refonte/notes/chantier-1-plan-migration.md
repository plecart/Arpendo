# Chantier 1 — plan de migration vers la pipeline du Boilerplate

Soumis au mainteneur le 01/12/2026, avant tout changement. Boilerplate lu à `b0ca9ba` (2026-11-09).

## Écart constaté

- Les 20 skills du Boilerplate existent tous dans Arpendo sauf `schema-architecture` ; tous les
  autres sont plus anciens (de +90 à +1534 lignes côté Boilerplate, aucun fichier propre à Arpendo).
  `ponytail-audit`, `ponytail-help` et `task-observer` n'en diffèrent que par
  `disable-model-invocation: true` (et, pour `task-observer`, la cadence d'écriture).
- Les fichiers d'Arpendo sont en CRLF (autocrlf=true), ceux du Boilerplate en LF : comparer avec
  `diff --strip-trailing-cr`.
- `.claude/commands/` : 13 fichiers homonymes de skills, à retirer.
- Règles : le nouveau `contraintes.md` remplace la « Règle d'or — poser un maximum de questions »
  par « toute question a une voie, et une seule bloque », et ne garde qu'une zone sensible par
  défaut (l'UI), à la cadence « une fois par PR ». Le nouveau `taille-pr.md` lève la borne
  ~10 fichiers / ~500 lignes.
- `api/tests/test_images.py` lit `ci.yml` : le job doit rester nommé `ci` et ses `services:`
  égaux à ceux du compose.
- Les sessions 3 et 4 de la refonte travaillent dans le checkout partagé, liées à la PR #115.

## Plan

0. **Worktree**, pas de bascule du checkout partagé : `.claude/worktrees/reequipement-pipeline`,
   branche `chore/reequipement-pipeline` depuis `origin/main`. Commit vide d'amorce, push, PR draft.
1. **Retirer** `.claude/commands/`, les anciens dossiers des 20 skills du socle, les 4 règles, les
   2 agents. **Mettre de côté** `CLAUDE.md`, `.claude/settings.json`, `CONTRIBUTING.md`.
2. **`amorcage.py copie`** du Boilerplate.
3. **Fusionner** :
   - `CONTRIBUTING.md` : template tel quel ;
   - `CLAUDE.md` : template + sections Arpendo (Vocabulaire, context7/mapbox-devkit/Windows,
     cadrage §13.10, Design et UI, Carte et navigation) + section plugin `engineering` ;
   - `settings.json` : template + 2 hooks sonores (+ allows anciens à faible risque, si accord) ;
   - `pipeline.config.md` : reconfiguration, valeurs reconduites, structure du gabarit.
4. **CI** : `ci` et `image` gardés ; ajouts `permissions`, `concurrency`, fusion explicite du
   trunk, job `auteurs`, actions épinglées par empreinte à la version utilisée aujourd'hui.
   Reportés au chantier 12 : horloge Trivy, `dependabot.yml`.
5. **Vérifier** : grep des noms retirés, `valide` du ci.yml, lint / fmt-check / typecheck / tests.
6. **Hors PR** : ruleset de `main` (au oui), une observation `task-observer` si la migration a
   coûté des gestes manuels.
