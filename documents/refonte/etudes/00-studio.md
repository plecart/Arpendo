# 00 — Studio d'étude Arpendo

État au 3 décembre 2026. Studio de conseil : on y rend des avis, pas de code (bloc « Studio Arpendo » à la fin de `CLAUDE.md`).

## Installé
- Kit Claude-Code-Game-Studios **v1.3.0** (tag, commit `abc0de7`, licence MIT) : **49 agents**, **78 skills**, 14 règles, 54 scripts.
- `project.yaml` : `project.name: "Arpendo"`, `modes.rigor: minimal`, **moteur Unity 6000.3.30f1** déclaré le 4 décembre 2026 après l'étude moteur (`livrables/01-moteur.md`).
- `reference/arpendo/` : 22 fichiers copiés du commit `b9a9de8` de `main`, en lecture seule (voir son `LISEZMOI.md`).

## Désactivé ou modifié
- **Les 15 hooks et le statusLine** : blocs retirés de `.claude/settings.json`. Les fichiers restent, car les skills appellent `yaml-helper.sh`. Les 31 règles allow et les 130 règles deny sont conservées.
- Coupé du même coup : le seul accès réseau du kit (`update-check.sh` vers api.github.com, avec un cache dans `~/.cache`).
- Remote git : `origin` renommé `kit-upstream`, push neutralisé (`DISABLED`) ; le fetch ne suit que le tag `v1.3.0`.
- Le 4 décembre 2026, après le choix d'Unity, les 10 agents Godot et Unreal ont été retirés, avec leurs fiches de test et leurs entrées dans `studio-tests/catalog.yaml`. Il reste 39 agents.
- Audit complet du kit : `audit-kit-v1.3.0.md`, dans le dossier de notes partagé de la session principale.

## Ce qui manque
- `jq` est absent : le kit a un repli sans lui.
- `python3` n'est que le raccourci du Microsoft Store ; `python` et `py` donnent Python 3.12.10, et le kit essaie `python` en premier.
- Git Bash (bash 5.2.37) et git 2.47 sont présents.

## Démarrer une session d'étude
1. Ouvrir une **nouvelle** session Claude Code dont le dossier est `E:\Projets\Arpendo-studio` (ou, dans un terminal : `cd E:\Projets\Arpendo-studio` puis `claude`). Le kit ne se charge qu'au démarrage dans ce dossier.
2. Donner le sujet et le numéro du livrable, par exemple : « Étude 01 — moteur de jeu. Lis `reference/arpendo/LISEZMOI.md`, puis rends `livrables/01-moteur.md`. »
3. Skills utiles, comme grilles de réflexion, sans produire l'arborescence du kit :
   - moteur : `/architecture-decision` ; agents `technical-director`, `unity-specialist` ;
   - game design et équilibrage : `/design-review`, `/review-all-gdds`, `/consistency-check`, `/balance-check`, `/quick-design` ;
   - direction artistique et UX : `/art-bible`, `/asset-spec`, `/ux-design`, `/ux-review` ;
   - architecture et périmètre du MVP : `/create-architecture`, `/architecture-review`, `/scope-check`, `/estimate`, `/release-checklist`.
4. À éviter : `/start` ; `/setup-engine` (installe des paquets, cherche sur le web, déclare un moteur) ; `/cut` (commite, et exige `design/game-brief.md`).
5. Le kit demande « May I write … ? » avant chaque écriture : prévoir d'accorder celle du livrable.
6. Neuf agents ont `WebSearch` et `WebFetch` : chaque requête passe par une invite de permission ; vérifier qu'elle ne cite pas le contenu d'Arpendo avant d'accepter.
