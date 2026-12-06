# Audit du kit Claude-Code-Game-Studios v1.3.0 (lecture seule, 1er décembre 2026)

Kit cloné dans `E:\Projets\Arpendo-studio` au tag `v1.3.0`, commit `abc0de7`. Aucun script du kit n'a été
exécuté : tout ce qui suit vient de la lecture des fichiers et de `grep`.

## Chiffres (écarts avec le brief)

| Élément | Brief | Constaté |
|---|---|---|
| Agents | 49 | 49 (dont 10 Unity/Unreal : 5 `unity-*`, 5 `unreal-specialist` + `ue-*`) |
| Skills | 78 | 78 |
| Fichiers dans `.claude/hooks/` | 18 | 18 : 15 câblés + `log-instructions.sh` (non câblé) + `update-check.sh` (assistant, sourcé) + `yaml-helper.sh` (bibliothèque) |
| Familles d'événements de hooks | 10 | **8** (SessionStart, PreToolUse, PostToolUse, Notification, PreCompact, Stop, SubagentStart, SubagentStop) |
| Règles deny | ~110 | **130** |
| Règles allow | — | 31 |
| Scripts `.claude/scripts/` | 54 | 54 |

## 1. `.claude/settings.json`

- `statusLine` : `bash "$CLAUDE_PROJECT_DIR/.claude/statusline.sh"` (affiche `ctx % | modèle | étape`). Lecture seule,
  aucun réseau ; relance un bash + Python à chaque tour.
- `worktree.baseRef: head`, `permissions.defaultMode: default`.
- Chaque hook est écrit en polyglote bash/PowerShell (`echo \`# <#\` >/dev/null; bash …; exit $? #> ; …`). Sans Git Bash,
  la branche PowerShell affiche un message et sort 0. Bénin.
- **allow (31)** : `dir *`, `python -m pytest *`, `py -m pytest *`, 22 appels `bash .claude/scripts/<x>.sh` en
  lecture/calcul (artifact-check, adr-status, adr-dep-graph, agent-check, compat-inventory, cut-read, game-read,
  gdd-structure-check, md-section list|extract|status, project-coherence, project-state, registry, review-receipts
  check|hash, review-scope, story-facts, story-status, web-detect, write-guard), 7 fonctions lecture seule de
  `yaml-helper.sh`. `config-set.sh`, `cut-apply.sh` et `set-stage.sh` ne sont PAS dans allow : ils demandent.
- **deny (130)** : 20 variantes de `rm` récursif/forcé, 17 de `git push --force/-f/+refspec` (Bash et PowerShell), 4 de
  `git reset --hard`, 78 de `git clean` (39 Bash + 39 PowerShell), `sudo`, `chmod 777`, `Remove-Item -Recurse`, `Read` et `Edit` sur `**/.env*`,
  `Edit` sur `*.uasset`/`*.umap`, `Get-Content *.env*`, `*>.env*`.
  **Trous** : rien contre `curl`/`wget`/`Invoke-WebRequest`, et un `git push` simple (sans force) n'est pas refusé.

## 2. Hooks câblés (15) + non câblés

| # | Événement (filtre) | Script | Ce qu'il fait | Dépend de | Réseau | Écrit (où) | Bloque ? | Reco |
|---|---|---|---|---|---|---|---|---|
| 1 | SessionStart | `session-start.sh` | Bandeau : branche git, 5 derniers commits, mode de revue, schéma YAML, sprint, TODO, reprise de `active.md`. Source `update-check.sh` | git, Python 3 (via yaml-helper), awk | via #3 | rien | non | Désactiver |
| 2 | SessionStart | `detect-gaps.sh` | Détecte docs manquantes ; affiche « NEW PROJECT … Run: /start » tant que le projet est neuf | Python 3 (via yaml-helper) | non | rien | non | Désactiver (pousserait `/start` à chaque session) |
| 3 | (sourcé par #1) | `update-check.sh` | **Seul accès réseau** : GET `https://api.github.com/repos/Donchitos/Claude-Code-Game-Studios/releases/latest` (curl ou wget, 10 s), au plus 1×/jour, en arrière-plan | curl ou wget | **oui** | **`~/.cache/claude-code-game-studios/latest-release` (hors dossier)** | non | Désactiver (avec #1) |
| 4 | PreToolUse (Bash\|PowerShell) | `validate-commit.sh` | Avant `git commit` : **bloque** (exit 2) si un JSON staged sous `assets\|Assets\|Content/**/data/` est invalide ou sans Python ; sinon avertit (sections de GDD, valeurs en dur, TODO) | git, Python 3 | non | fichier temp `mktemp` (supprimé) | **oui**, mais seulement sur ce JSON | Désactiver (aucun asset ; tourne à chaque commande) |
| 5 | PreToolUse (Bash\|PowerShell) | `validate-push.sh` | Avertit sur `git push` vers branche protégée, `git tag`, `git merge`, `gh release`, `butler`, `steamcmd` | awk, jq facultatif | non | rien | non | Désactiver |
| 6 | PreToolUse (Write\|Edit) | `validate-registry.sh` | Avertit si une écriture casse les registres append-only (`design/registry/entities.yaml`, `docs/architecture/tr-registry.yaml`) | awk, scripts hook-input + registry | non | temp `mktemp` | non | Désactiver |
| 7 | PreToolUse (Write\|Edit) | `validate-write.sh` | Avertit : fichiers jamais écrasés, garde de config, frontière `prototypes/`, gel de localisation, **sous-agent qui écrit hors `production/`, `docs/`, `tests/`** | awk, scripts hook-input + write-guard | non | temp `mktemp` | non | Désactiver (avertirait à chaque écriture d'un sous-agent dans `livrables/`) |
| 8 | PreToolUse (Read) | `validate-read.sh` | **Refuse** (exit 2) la lecture entière d'un doc > 40 Ko sous `design/`, `docs/architecture/`, `production/session-state/` et renvoie ses titres | awk, scripts hook-input + read-guard | non | rien | **oui** (lecture) | Désactiver (ne couvre pas `reference/arpendo/` ; la consigne « par sections » va dans CLAUDE.md) |
| 9 | PostToolUse (Write\|Edit) | `validate-assets.sh` | Après écriture sous `assets/`, `Assets/`, `Content/` : nommage, **exit 2** si JSON invalide dans `…/data/` | Python 3 | non | rien | oui, sur ce JSON | Désactiver |
| 10 | PostToolUse (Write\|Edit) | `validate-skill-change.sh` | Conseille `/skill-test` après modification de `.claude/skills/` | grep/sed | non | rien | non | Désactiver |
| 11 | Notification (permission\|idle) | `notify.sh` | Bulle Windows via `powershell.exe` (NotifyIcon, 5 s). Le texte de la notification est inséré dans la commande PowerShell ; seule l'apostrophe droite est doublée (les apostrophes typographiques ne le sont pas : risque faible, limité au texte de notification) | powershell.exe, jq facultatif | non | rien | non | Désactiver (ou garder : seul hook de confort) |
| 12 | PreCompact | `pre-compact.sh` | Ajoute une ligne à `production/session-logs/compaction-log.txt` | bash | non | dans le dossier | non | Désactiver |
| 13 | Stop (async) | `session-stop.sh` | À chaque réponse : archive `active.md` et le résumé git (commits 8 h, fichiers modifiés) dans `production/session-logs/session-log.md` ; tally des sous-agents dans `session-cost.md` | git, jq facultatif | non | dans le dossier (ignoré par git) | non | Désactiver (ou garder avec 14-15 : journal de coût) |
| 14 | SubagentStart | `log-agent.sh` | Ajoute « Agent invoked » à `production/session-logs/agent-audit.log` | jq facultatif | non | dans le dossier | non | Désactiver (ou garder avec 13, 15) |
| 15 | SubagentStop | `log-agent-stop.sh` | Ajoute « Agent completed » au même journal | jq facultatif | non | dans le dossier | non | Désactiver (ou garder avec 13, 14) |
| 16 | SubagentStop | `validate-agent-artifact.sh` | Avertit quand un sous-agent s'arrête sans avoir écrit le fichier que son prompt nommait (« Write your full output to `…` »). Lit le transcript du sous-agent | jq facultatif, write-guard | non | rien | non (avertit) | Désactiver par défaut ; **seul hook utile à des études multi-agents** |
| — | non câblé | `log-instructions.sh` | Journaliserait les fichiers d'instructions chargés (payload brut compris) dans `production/session-logs/instructions-loaded.log`. **Aucun événement InstructionsLoaded dans settings.json** : inactif, malgré son commentaire « wired up on purpose » | — | non | dossier | non | Rien à faire |
| — | bibliothèque | `yaml-helper.sh` (103 Ko) | Lecteur de `project.yaml` (Python 3 inline). Seule écriture : `log_decision` (`production/session-logs/decision-log.md`) | Python 3 | non | dossier | non | **NE PAS supprimer** : 17 skills l'appellent dans leur amorçage `` !`bash …yaml-helper.sh resolve_config` ``, indépendamment des hooks |

(Les lignes 1 à 16 comptent 15 hooks câblés : la ligne 3 est un assistant sourcé, pas un hook.)

**Ce qui n'a pas été trouvé** : aucun `curl`/`wget`/`Invoke-WebRequest` hors `update-check.sh` dans les hooks, aucun envoi de données,
aucune lecture de `~/.ssh`, `.aws`, `.npmrc`, `.gitconfig`, aucun `eval` d'entrée externe (le seul `eval` compare des numéros de
version), aucune écriture dans `~` hors du cache de #3.

**Désactiver sans casser** : retirer les blocs `hooks` et `statusLine` de `settings.json`, sans effacer aucun fichier de
`.claude/hooks/` ni `.claude/scripts/`. `disableAllHooks: true` est déconseillé ici : d'après la doc il coupe TOUS les hooks,
dont vos hooks personnels (RTK) et ceux des plugins ; et la doc lue ne dit pas qu'il coupe le statusLine.

## 3. Scripts appelés par les skills d'étude

Les 17 skills qui ont un amorçage `` !` `` appellent `yaml-helper.sh resolve_config` (lecture, Python 3). `scope-check`, `estimate`
et `start` n'en ont pas. Grille : réseau / installe-télécharge / écrit hors dossier.

| Skill | Scripts et outils (frontmatter `allowed-tools`) | Réseau | Installe/télécharge | Écrit | Verdict |
|---|---|---|---|---|---|
| `start` | `project-state.sh` (lecture), `set-stage.sh` (écrit `project.yaml` + `production/stage.txt`, via temp dans le dossier), `config-set.sh` (écrit `project.yaml`/`project.local.yaml`, temp `./.ccgs-set-XXXXXX`). Suggère `git remote rename origin template` | non | non | dans le dossier | **Ne pas lancer** (le brief l'écarte) |
| `adopt` | `migrate-v1-config.sh --dry-run` seul autorisé (`--apply` supprimerait `production/stage.txt`…), `gdd-structure-check.sh` | non | non | dossier (Write) | OK en lecture |
| `project-stage-detect` | `artifact-check.sh` (lecture) | non | non | Write | OK |
| `setup-engine` | `project-coherence.sh`, `md-section.sh` (list/extract/status), `web-scaffold.sh` (copie le gabarit web), `web-detect.sh`, `test-run.sh` (lance les tests du projet : npm, vitest, playwright, godot), `page-shot.sh` (Chrome/Edge headless local, profil temp ; lit `~/.cache/ms-playwright` et `%LOCALAPPDATA%`), `godot --headless`, **`WebSearch`, `WebFetch`**, `npm ci`, `npm run build`, `pnpm/yarn/bun install --frozen-lockfile` ; la doc cite `npx playwright install` (téléchargement, demandé avant) | **oui** (WebSearch/WebFetch) | **oui** (npm, playwright) | dossier + `%TEMP%` | **Ne pas utiliser** : seul skill de la liste qui installe et télécharge |
| `design-review` | `review-receipts.sh check|hash`, `gdd-structure-check.sh` | non | non | Write/Edit | OK |
| `review-all-gdds` | `review-scope.sh` | non | non | Write/Edit | OK |
| `consistency-check` | `registry.sh validate`, `git log` | non | non | Write/Edit | OK |
| `balance-check`, `quick-design`, `art-bible`, `asset-spec`, `ux-design`, `ux-review`, `release-checklist` | uniquement `resolve_config` (+ Write/Edit/Agent selon le skill ; `ux-review` : lecture seule) | non | non | Write/Edit | OK |
| `architecture-decision`, `create-architecture` | `registry.sh *` (large : toute sous-commande), `wc -c` | non | non | Write/Edit | OK |
| `architecture-review` | `review-receipts.sh`, `adr-dep-graph.sh`, `registry.sh validate` | non | non | Write/Edit | OK |
| `scope-check` | `git log *` | non | non | non | OK |
| `estimate` | lecture seule, aucun script | non | non | non | OK |
| `cut` | `cut-read.sh`, `cut-apply.sh`, `config-set.sh project.goal`, `one-shot-check.sh`, `one-shot-run.sh` (jouent un prototype dans un navigateur headless), `timeout 900 npm run smoke`, `timeout 900 godot --headless`, **`git add design/*` + `git commit -m *`** | non | non | dossier + `%TEMP%` ; **fait un commit local** | À éviter : ne marche que sur `design/game-brief.md` et commite ; pour couper le périmètre, `scope-check` suffit |

Grille générale sur les 24 scripts relus par `grep` (config-set, set-stage, project-state, migrate-v1-config, gdd-structure-check,
artifact-check, test-run, page-shot, web-scaffold, web-detect, project-coherence, md-section, review-receipts, review-scope, registry,
adr-dep-graph, cut-read, cut-apply, one-shot-run, one-shot-check, hook-input, read-guard, write-guard, bug-stats) : **aucun accès
réseau**, aucun `git add/commit/push/pull/fetch/clone/config`, aucune écriture hors du dossier sauf fichiers temporaires `mktemp`
supprimés par `trap`. Hors liste : `vendor-three.sh` fait `npm install` + `curl https://cdn.jsdelivr.net` (utilisé par `/prototype`).

## 4. Ce qui sort du dossier ou du poste

| Quoi | Où | Déclencheur |
|---|---|---|
| Requête HTTPS GET | `api.github.com` (releases du kit) | `update-check.sh`, 1×/jour, au démarrage de session si hooks actifs |
| Écriture persistante | `~/.cache/claude-code-game-studios/latest-release` | idem |
| Fichiers temporaires | `%TEMP%` (supprimés) | validate-write, validate-registry, validate-commit, page-shot, cut-apply, one-shot-* |
| Processus `powershell.exe` | bulle de notification | `notify.sh` |
| `WebSearch` / `WebFetch` | **9 agents** (analytics-engineer, art-director, audio-director, creative-director, game-designer, narrative-director, producer, technical-director, ux-designer) + skill `setup-engine` | à la discrétion de l'agent, sous invite de permission : les mots recherchés peuvent contenir du contenu Arpendo |
| `npm`/`pnpm`/`yarn`/`bun install`, `npx playwright install` | registres de paquets | `setup-engine` seulement, après demande |
| Remote git | `origin` = `https://github.com/Donchitos/Claude-Code-Game-Studios` (fetch + push) | aucun hook ni script de la liste ne pousse ; un `git push` simple n'est pas dans deny |
| Maquette copiée | `fonts.googleapis.com`, `unpkg.com` (React, Babel) | seulement si `ecran-jeu.html` est ouvert dans un navigateur |

## 5. Décisions du mainteneur (3 décembre 2026) — appliquées

1. **Hooks et statusLine** : blocs `hooks` et `statusLine` retirés de `.claude/settings.json` (148 lignes supprimées, aucune
   ajoutée ; allow 31 et deny 130 conservés ; aucun fichier effacé). `disableAllHooks` écarté : il couperait aussi les hooks
   personnels (RTK) et ceux des plugins.
2. **Remote git** : `origin` renommé `kit-upstream`, push à `DISABLED`. Le fetch ne suit que `refs/tags/v1.3.0` (clone superficiel).
3. **Agents** : les 10 agents Unity/Unreal sont **gardés** (49 agents). Raisons : leurs descriptions ne pèsent qu'environ 400 tokens
   par session, et Unity est un candidat crédible si l'étude moteur envisage de quitter Flutter (Pokémon GO est fait avec Unity).
   On retirera ceux que l'étude moteur écarte.
4. **`project.yaml`** : `project.name: "Arpendo"`, `modes.rigor: minimal`, **aucun bloc `engine`** jusqu'au verdict de l'étude moteur.
   Le mainteneur pensait d'abord que « aucun moteur » excluait Godot ; c'est seulement le champ qui déclare un moteur déjà choisi.
5. **Bloc « Studio Arpendo »** ajouté à la fin de `CLAUDE.md`, avec deux ajouts au brief : client actuel Flutter (cadrage §13.1),
   Godot à l'étude, ne pas lancer `/start` ni `/setup-engine` ; règle e-mail limitée aux fichiers que le studio écrit.

**Fait clé pour l'étude moteur** : les documents de référence d'Arpendo ne citent ni Godot, ni Unity, ni Unreal. Le cadrage §13.1
a retenu **Flutter (Dart), Android d'abord**, devant React Native et Kotlin natif, et §13 se dit « tous tranchés ».
