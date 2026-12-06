# Observation candidate — `init-projet` sans mode migration

Non consignée au journal `task-observer` : le mainteneur a choisi le 01/12/2026 la doctrine du
Boilerplate, qui plafonne le journal à 10 entrées OPEN, et le journal en compte 13. À écrire après
la prochaine revue, si elle libère de la place.

**Skill :** `init-projet` (« Deux modes », étape 7 `copie`, étape 9 `npx skills add`)
**Type :** open-source
**Contexte :** rééquipement d'un projet équipé d'une version ancienne de la même pipeline (PR #140).

**Issue :** le skill ne connaît que l'amorçage et la reconfiguration ; la reconfiguration exclut
`copie`, et `copie` refuse dès qu'une cible diffère. Migrer a coûté huit gestes manuels, aucun
décrit par le skill :
1. retirer `.claude/commands/` (13 fichiers homonymes) ;
2. retirer les anciens dossiers de skills **en entier** avant `copie`, qui ne supprime rien —
   un fichier qu'une version récente n'a plus resterait orphelin ;
3. mettre de côté `CLAUDE.md`, `settings.json`, `CONTRIBUTING.md`, règles et agents ;
4. fusionner `CLAUDE.md` en reprenant les sections propres au projet depuis git, par script — le
   fichier source contenait déjà des chemins Windows corrompus (`\n` interprétés) ;
5. fusionner `settings.json` (hooks, anciennes autorisations à trier) ;
6. réaligner `pipeline.config.md` sur le gabarit sans perdre de valeur (champs nouveaux, cadence
   d'une zone sensible que la nouvelle règle aurait changée en silence) ;
7. fusionner `ci.yml` à la main : le modèle à trous ne sait pas se greffer sur un workflow existant
   qui porte des jobs propres au projet ;
8. réparer `skills-lock.json` : la CLI `skills` 1.9.1, à l'ajout d'un skill, réécrit le lock au
   format v2 et vide l'empreinte de chaque entrée existante ; et les entrées des skills embarqués
   (`ponytail*`, `task-observer`), posées par une ancienne installation, désignaient l'amont au
   lieu du Boilerplate.

**Suggested improvement :** un troisième mode, « Migration » — `.claude/pipeline.config.md`
présent **et** des fichiers de pipeline qui diffèrent du Boilerplate : inventaire des écarts
(`diff --strip-trailing-cr`), liste de retraits (commandes homonymes, dossiers de skills du socle),
mise de côté des fichiers à fusionner, `copie`, puis fusion guidée de `CLAUDE.md` (sections du
modèle + sections propres au projet), `settings.json` et `ci.yml`, et nettoyage du lock des
skills embarqués. À l'étape 9, relire `skills-lock.json` après chaque `npx skills add` et refuser
un diff qui touche une autre entrée que celle ajoutée.

**Principle :** un outil de mise en place qui ne connaît que « vide » et « déjà à jour » laisse
le cas réel — un projet équipé d'une version ancienne — à la mémoire de la session. Une migration
est un mode à part entière, pas une reconfiguration.
