# Refonte d'Arpendo — registre

Ouverte le 1er décembre 2026. Ce fichier est tenu par la session lead : il dit où en est chaque
chantier et ce qui a été décidé. Les documents de `documents/reference/` restent la source de
vérité, mais ils sont **en révision** : le chantier 9 les amendera à partir des livrables.

## Objectif

Un MVP, avec le moins de choses possible. Tout est remis à plat : pipeline de dev, moteur,
équilibrage, direction artistique, décisions d'architecture, PRD, issues, comptes tiers, livraison.

## Décisions du mainteneur

| Date | Décision |
|---|---|
| 01/12/2026 | Le kit Game Studios s'installe dans un **studio à part**, `E:\Projets\Arpendo-studio`. Il n'entre pas dans le `.claude/` d'Arpendo, qui ne porte que la pipeline du Boilerplate. |
| 01/12/2026 | Les études se lancent **en parallèle** dès qu'elles ne dépendent pas l'une de l'autre. |
| 01/12/2026 | Ce qui est attendu d'un moteur : du game feel et de la 3D, mais « le minimum du minimum » ; l'envie de pratiquer Godot ; un doute de fond sur l'absence de moteur. |
| 01/12/2026 | Le compte développeur Google est débloqué (Play Console et Google Cloud accessibles). |
| 03/12/2026 | Le jeu se joue sur une **vraie carte navigable** ; le monde stylisé est écarté. L'étude du moteur ne projette aucun délai et prend le game feel pour critère premier. |
| 04/12/2026 | **Le client est en Unity 6.3 LTS (6000.3.30f1) avec le SDK Mapbox pour Unity v3.2.0.** Décision donnée dans la session de l'étude du moteur et rapportée au lead ; consignée dans `E:\Projets\Arpendo-studio\livrables\01-moteur.md`, décision 5. Elle contredit le cadrage §13.1. |

## Faits établis par l'inventaire du 01/12/2026

- Le code est du socle : démarrage de l'app, `/health`, `/version`, journal, bus, compose durci.
  Aucun gameplay, aucune carte, aucune authentification.
- Il n'existe aucun fichier ADR : les décisions vivent dans le cadrage §13 et §18 et dans
  `documents/archive/decision-*.md`.
- `init-projet` du Boilerplate connaît l'amorçage et la reconfiguration, pas la migration d'un
  projet équipé d'une ancienne version.
- Game Studios (v1.3.0) est un dépôt-gabarit à cloner, en anglais. Il ne contient rien sur le GPS,
  les cartes, l'export Android ni un backend serveur.
- Spell Army n'a ni Godot ni skill 3D : sa 3D est faite de scripts Blender.
- Le dépôt GitHub est public, sans description ni tag, et `main` n'est pas protégée.
- 10 issues ouvertes (9 du socle, le PRD #4), 9 PR ouvertes (8 Dependabot, la #115).

## Chantiers

| # | Chantier | Où | Attend | Livrable |
|---|---|---|---|---|
| 1 | Rééquiper la pipeline depuis le Boilerplate, protéger `main` | Arpendo | — | PR `chore(pipeline)` |
| 2 | Monter le studio d'étude | studio | — | `livrables/00-studio.md` |
| 3 | Comptes et KeePass, passe 1 — **rendu le 06/12** | Arpendo | — | `03-comptes-et-secrets.md` |
| 4 | Architecture et périmètre du MVP — **statué par le mainteneur le 04/12** (étude 04 du studio) | studio | 5, 6, 7 | `livrables/04-architecture-mvp.md` |
| 4 bis | Hébergement — **tranché par le mainteneur le 04/12 : VM Hetzner, PostgreSQL sur la VM** | Arpendo | 4 | `04-adr-backend.md`, `adr/backend-01` à `07` |
| 5 | Étude du moteur — **rendue le 03/12** | studio | 2 | `livrables/01-moteur.md` |
| 6 | Game design et équilibrage — **arrêté par le mainteneur le 04/12** | studio | 2 | `livrables/02-game-design.md` |
| 6 bis | Entrées du flux d'activité et seuil du « rythme exceptionnel » (cadrage §11.3) | studio | 6 | à ouvrir |
| 7 | Direction artistique et UX — **arrêté par le mainteneur le 04/12** | studio | 5 | `livrables/03-da-ux.md` |
| 8 | ADR du client Unity : dépôt, tests, agents — **rendu le 06/12** | Arpendo | 5, 7 | `08-adr-client.md`, `adr/client-01` à `08` |
| 9a | Verser la refonte dans le dépôt — **PR #145 ouverte le 06/12** | Arpendo | — | PR de documentation |
| 9 | Amender le cadrage, réécrire le PRD, trier les issues | Arpendo | 1, 4, 6, 7, 8 | documents de référence, PRD, issues |
| 10 | Secrets, passe 2 : régénération | Arpendo | 4, 8 | KeePass à jour |
| 11 | Chaîne de release, README, CONTRIBUTING, description et tags GitHub | Arpendo | 8, 9 | workflows et docs |
| 12 | Reconfigurer `init-projet`, nettoyer `CLAUDE.md` et la mémoire | Arpendo | 8 | reprise du développement |

Les livrables des sessions lancées dans Arpendo vont dans `documents/refonte/` ; ceux des études
menées dans le studio vont dans `E:\Projets\Arpendo-studio\livrables\`. Un dossier de faits sur
Godot, sans recommandation, alimente le chantier 5 : `dossier-moteur-faits.md`.

## Ce que la décision Unity impose aux chantiers restants

- **4 — ADR backend** : reprend tel quel. La route du jeton Mapbox est maintenue ; Mapbox se
  compte à la tuile et non plus au MAU ; le client du flux temps réel est en C#.
- **6 — game design et équilibrage** : en plus des règles, la caméra et les gestes de jeu, qui
  remplacent la machine à trois états du cadrage §7.3 ; et le §12.5, puisque `isMock` ne voit
  pas une position falsifiée en amont.
- **7 — direction artistique** : toute la mise en scène de la carte est à concevoir dans Unity
  (sol, routes, eau, bâtiments, marqueur), le style Mapbox Standard ayant disparu ; la palette
  garde ΔE ≥ 15 face aux couleurs joueur ; l'identité « Relevé » et l'interface hors carte sont
  à retraduire.
- **8 — ADR du client** : Unity 6.3 et URP ; le SDK Mapbox 3.2.0, ses trois contournements et la
  politique de montée de version (SDK de moins de douze mois exigé par Mapbox) ; le plugin
  Kotlin de capture ; la connexion Google, FCM et le Keystore ; le client SSE ; le système
  d'interface et son accessibilité ; les tests et la build Android en CI ; la stratégie de
  jeton, la télémétrie du SDK gardant l'ancien.
- **9 — amendements** : cadrage §7.2, §7.3, §12.5, §13.1, §13.2, §16 ; spec UX §3.2 et §15 ;
  chiffrage ; PRD, stories 81 à 99 ; issues #37, #39, #80. Le code Flutter de `app/` est retiré.
- **11 — livraison** : la chaîne part d'une build Unity vers un AAB, puis Google Play.
- **12 — pipeline** : profil de stack, commandes et CI à refaire pour Unity et C# ; les skills
  tiers `flutter-*` et `mapbox-flutter-patterns` sortent, des agents Unity du kit entrent à la
  carte.
- **Dû sur un vrai téléphone ARM64**, aucun essai ne l'ayant couvert : le cache disque de la
  carte, la batterie sur l'écran de jeu, la tenue de la capture sur 24 h, le double tap TalkBack.

## Protocole

- **Une étude, une session.** Une session ne lit jamais le contexte d'une autre : elle lit les
  livrables.
- **Un livrable tient en deux pages** et se termine par trois rubriques : « Décisions »,
  « Contradictions avec les documents de référence » (fichier et §) et « Questions restées
  ouvertes ».
- **Aucune étude ne modifie** les documents de référence, le code ni les issues : c'est le
  chantier 9 qui amende, par `/contradiction`.
- **Rien n'est commité sans go.** Les fichiers de `documents/refonte/` restent hors index tant que
  le mainteneur ne l'a pas demandé.
- **Aucun secret, aucune adresse e-mail** dans ce dossier : le dépôt est public.

## Journal

- **01/12/2026 — chantier 1.** PR [#140](https://github.com/plecart/Arpendo/pull/140) ouverte,
  prête à relire, non mergée. Ruleset « Protection de main » actif (suppression et force-push
  bloqués). Tranché par le mainteneur dans la session : `task-observer` s'invoque sur demande ;
  `no-ai-slop` retenu, `prototype`, `writing-documentation-with-diataxis` et
  `improve-codebase-architecture` écartés. Le job `image` est rouge sur la porte Trivy, comme sur
  les PR Dependabot : trois vulnérabilités critiques publiées depuis septembre, dans la stack
  gelée. Relecture indépendante lancée par le lead.
- **01/12/2026 — chantier 5.** Dossier de faits sur Godot écrit (`dossier-moteur-faits.md`) :
  aucun plugin de localisation en arrière-plan, aucun SDK Mapbox, TalkBack attendu en 4.8.
- **01/12/2026 — chantier 3.** Un coffre KeePassXC existe déjà sur le poste ; la session attend
  que le mainteneur l'ouvre.

- **01/12/2026 — chantier 1, relecture.** La relecture indépendante de la PR #140 confirme que
  les fichiers copiés sont identiques à leur source, mais relève neuf points, transmis à la
  session : des entrées `allow` trop larges (`git push`, `gh pr *`, `gh run *`, `gh workflow *`)
  et huit fichiers qui citent `.claude/tests/`, absent. Deux de ces défauts viennent du
  Boilerplate lui-même. Le mainteneur a choisi de corriger les vulnérabilités de l'image avant le
  merge : PR [#141](https://github.com/plecart/Arpendo/pull/141).

- **02/12/2026 — chantier 1, reprise.** PR #141 mergée (porte Trivy verte). PR #140 reprise à
  `0d86db2`, contrôlée par le lead : `git push`, `git remote` et `git show` ne sont plus
  autorisés d'office ; `gh pr`, `gh issue`, `gh label`, `gh run` et `gh workflow` le sont
  sous-commande par sous-commande, le merge demande toujours confirmation ;
  `test_agent_permissions.py` est livré et lancé par la CI. Reste hérité du Boilerplate, à
  corriger là-bas : des fichiers copiés citent `test_agent_skills.py`, `test_ecriture_relue.py`,
  `test_merge_lot.py`, `test_porte_merge.py` et `test_supply_chain.py`, qui ne sont pas livrés.
  Le mainteneur a confirmé que l'orchestration du modèle remplace celle d'Arpendo.

- **03/12/2026 — chantier 1 clos.** PR #140 mergée (`bd98af8`) : la pipeline du Boilerplate est
  sur `main`, le ruleset de `main` est actif. Reste ouvert hors d'Arpendo : livrer dans le
  Boilerplate les tests que ses skills citent et y resserrer les autorisations du modèle.
- **03/12/2026 — chantier 2 clos.** Studio prêt dans `E:\Projets\Arpendo-studio` : kit v1.3.0,
  49 agents, 78 skills, **hooks et statusLine retirés** (contrôlé dans `settings.json`), 22
  fichiers de référence copiés, remote du kit neutralisé en écriture. `jq` absent, sans
  conséquence. À éviter dans le studio : `/start`, `/setup-engine`, `/cut`. Les chantiers 5 et 6
  sont débloqués.

- **03/12/2026 — chantier 5 en cours.** L'étude du moteur a été lancée par le mainteneur depuis
  la session du studio ; elle y porte le numéro 01 et rendra `livrables/01-moteur.md`. Le lead lui
  a transmis le dossier de faits et les attentes du mainteneur.

- **03/12/2026 — chantier 5 rendu, à valider par le mainteneur.** Verdict de l'étude : le MVP
  reste en **Flutter avec `mapbox_maps_flutter`** ; Godot coûterait 140 à 280 h de plus (5 à 9
  mois), dont les deux tiers en Kotlin Android, et son accessibilité Android n'arrive qu'en 4.8.
  Godot est renvoyé à l'après-MVP sous deux conditions ; Unity et l'hybride sont écartés. Une
  option reste ouverte et revient au chantier 6 : **Flutter sans fond de carte**, qui ferait
  sortir Mapbox et son jeton du projet à coût à peu près nul. Contradictions relevées pour le
  chantier 9 : cadrage §13.1 (couches « Three.js », version du SDK) et §13.2 (version de
  Tracelet). Le chantier 7 attend la réponse du chantier 6 sur le fond de carte.

- **03/12/2026 — chantier 5, verdict remplacé.** Le mainteneur a réécrit les règles de l'étude
  (aucune projection de temps, Godot 4.8 admis, game feel en critère premier) et tranché : **le
  jeu se joue sur une vraie carte navigable**, le monde stylisé est écarté. Nouveau verdict :
  **Unity 6 avec le SDK Mapbox pour Unity v3, sous réserve d'un essai sur Android** (rues,
  hexagones sous les routes, jeton renouvelé à chaud, TalkBack et `fontScale`) ; repli sur
  Flutter et Mapbox. Godot est exclu : pas de SDK Mapbox, et les conditions produit de Mapbox
  (§2.9.1, lecture du studio) imposent ses SDK mobiles. Ce verdict contredit le cadrage §13.1,
  rang 1. **Non validé côté lead** : réserves remises au mainteneur — périmètre le plus large de
  toutes les options, interface non-jeu à refaire dans Unity, capture app fermée et batterie
  absentes de l'essai, développement par agents moins efficace dans un éditeur.

- **04/12/2026 — essai Unity en cours.** Le mainteneur a fait lancer l'essai depuis l'étude du
  moteur : session « Essai Unity 6 + SDK Mapbox sur Android », dossier
  `E:\Projets\Arpendo-essai-unity`. Elle installe Unity 6.3 LTS et attend une autorisation
  administrateur Windows. Son brief porte les quatre points de l'étude ; les trois points
  proposés par le lead (capture GPS app fermée, batterie, un vrai écran d'interface) n'y sont pas.
- **04/12/2026 — chantiers 3 et 4 à l'arrêt.** Les sessions des comptes et des ADR backend n'ont
  pas avancé depuis leur première question du 1er décembre : aucun livrable écrit. Ni l'un ni
  l'autre ne dépend de l'essai, sauf, pour les ADR backend, le client du flux et la route du
  jeton Mapbox.

- **04/12/2026 — essai Unity, premiers résultats.** Essai 1 (rendu) : rues, hexagones sous les
  routes et accessibilité tenus d'après la session, captures non vues par le lead ; le
  changement de jeton à chaud reste à finir. Essai 2 (capture GPS app fermée), lu par le lead
  dans `E:\Projets\Arpendo-essai-unity\COMPTE-RENDU-CAPTURE.md` : **cinq points tenus sur
  l'émulateur Android 16** — un plugin Kotlin d'environ 320 lignes, dans un processus séparé,
  continue de capturer et d'envoyer une fois l'app balayée et Unity arrêté, reprend au
  redémarrage, gère les quatre autorisations et marque les positions simulées. Non prouvé, et
  l'essai le dit : la tenue sur 24 h, les surcouches Xiaomi et Samsung, le vrai GPS, une build
  ARM64, le GPS adaptatif du cadrage §9.1. Restent hors essai : la batterie et un vrai écran
  d'interface.

- **04/12/2026 — chantier 5 clos côté étude, décision en attente du mainteneur.** Les deux essais
  sont concluants sur l'émulateur (comptes rendus lus par le lead) : Unity 6.3 et le SDK Mapbox
  3.2.0 tiennent les quatre points, au prix de trois contournements — le Compatibility Mode
  d'URP désactivé par réflexion, une source de tuiles maison d'environ 100 lignes pour changer
  de jeton, un cache mémoire seul faute de `libsqlite3` en x86_64. **Rien n'a tourné sur un
  vrai téléphone ARM64** : ni le cache disque, ni la batterie, ni la tenue de la capture dans
  la durée. Avis du lead : Unity est viable ; confirmer après une journée sur un vrai appareil.
  Si Unity est confirmé : cadrage §13.1, §13.2, §7.2, §7.3, §12.5 et §16, spec UX §3.2 et §15 à
  amender ; `app/` Flutter retiré ; chantier 12 (profil de stack, CI, skills) à avancer.

- **04/12/2026 — décision Unity, trace due.** La ligne à porter au journal du PRD #4 (les deux
  citations de la contradiction avec le cadrage §13.1) est rédigée et attend le oui du mainteneur.
- **04/12/2026 — chantier 6 rendu, propositions à valider par le mainteneur.** L'étude chiffre
  deux stratégies dominantes que le cadrage niait : la capture motorisée (8 fois la marche sous
  50 km/h) et la traque, gagnante avec un verrou de 1 min. Elle propose de **retirer** le ×100
  du score, cinq des huit durées (restent 1 h, 24 h, 1 semaine), les verrous de 1 et 2 min, la
  boussole et tous les gestes sauf glisser et pincer ; et de **régler** un verrou unique de
  5 min, un plafond de 25 km/h sur 30 s, une précision de 30 m au plus pour capturer. Cas de
  référence proposé : des joueurs répartis, pour qui le vol n'arrive presque jamais. MVP « fini »
  : une partie d'une semaine à dix joueurs répartis et une d'une heure à cinq joueurs regroupés
  se terminent par le timer, classement recalculable depuis le journal. Restent au mainteneur :
  le cas de référence, la diffusion différée des captures, le verrou de 5 ou 3 min, le maintien
  de la partie d'une heure. Renvoyé au chantier 4 : limitation de débit, taille de lot, bornes
  d'horodatage, plafond de lignes, purge.

- **04/12/2026 — chantier 7 rendu, curseur à valider par le mainteneur.** « Relevé » est
  maintenu ; seul tombe ce qui passait par Mapbox. Curseur proposé : « une maquette d'architecte
  en papier » — fond sans éclairage en six couleurs par mode, bâti plafonné vers 4 m, une seule
  chose vivante (le marqueur), un seul moment de jeu (la capture). Retirés : particules,
  post-traitement, ombres, éclairage, l'opacité de 60 % hors ligne (elle rapproche deux couleurs
  joueur à ΔE 6,1), le podium, les squelettes, la transition `Hero` ; la pile d'activité tombe à
  une ligne. Corrigé : la route sombre de la maquette échouait à ΔE 11,4. Interface en UI
  Toolkit, Roboto embarqué. Ouvert : remplacer matériaux et hauteur du bâti sans modifier le SDK
  Mapbox ; la saisie de texte Android en UI Toolkit, à prototyper.
- **04/12/2026 — constat du lead, remis au mainteneur.** Les chantiers 6 et 7 convergent vers un
  écran sobre : nord fixe, inclinaison fixe, deux gestes, aucun effet hors le remplissage de
  300 ms. C'est à peu près ce que la spec décrivait pour Flutter et Mapbox ; ce qui a motivé
  Unity (game feel en critère premier) n'y est plus employé. La validation du curseur de la DA
  est donc aussi le moment de confirmer ou non le moteur, avant toute cascade sur les documents
  et sur `app/`.
- **Vérifications dues sur un vrai téléphone ARM64**, liste consolidée des trois études : cache
  disque de la carte ; temps de trame à 3 000 hexagones ; batterie avec et sans respiration du
  marqueur ; tenue de la capture sur 24 h ; précision GPS de 30 m en ville et plafond de 25 km/h
  à vélo ; TalkBack (texte prononcé, double tap, focus dans une modale) ; mise en page à 200 % ;
  saisie de texte ; lisibilité au soleil.

- **04/12/2026 — chantier 6 arrêté par le mainteneur ; les propositions de retrait ci-dessus
  sont annulées.** Version révisée du livrable (`a89aeaf`) : **rien n'est retiré** — les huit
  durées, le score à 100 points par tuile (affiché en tuiles et en points) et la fraîcheur à la
  minute restent. Arrêté : **verrou de vol par victime**, 3 min pour les parties de 4 h au plus
  et 5 min au-delà (il remplace le verrou par joueur du cadrage §4.2 ; une date par couple
  voleur-victime, 90 au plus par partie) ; **plafond de 25 km/h** sur 30 s ; capture si la marge
  d'erreur est sous un seuil réglable (30 m au départ) et la position non `isMock` ; un point
  tous les 50 m en arrière-plan ; **caméra à deux états, rotation manuelle à deux doigts**,
  inclinaison fixe, zoom de 6 à 18 ; classement au score seul, égalité au même rang ; pas de
  sécurité avancée contre la triche ; la carte en direct qui trace les trajets est acceptée.
  **MVP « fini »** : une partie d'une heure à cinq joueurs réunis où le vol a lieu, et une
  partie d'un mois à cinq joueurs éloignés, se terminent par le timer, classement recalculable
  depuis le journal, sans que personne ait dû ouvrir l'app pour capturer. Pour le chantier 4 :
  le modèle de données du verrou change. Le lead a corrigé les entrées qu'il avait transmises
  au chantier 7 (nord fixe, score en tuiles seules, trois durées).

- **04/12/2026 — chantier 7, discussion en cours avec le mainteneur.** Le livrable est aligné sur
  l'étude 02 révisée (la carte pivote sous un marqueur non orienté, curseur à huit crans). Une
  variante B est à l'examen, que le mainteneur juge plus intéressante : toits à la couleur du
  territoire, murs neutres, bâti plafonné vers 15 m, marqueur ombré en deux tons. Elle remonte
  le curseur vers plus de jeu à l'écran, ce qui répond au constat du lead. Question posée par le
  lead : le sort d'un bâtiment à cheval sur deux tuiles, et la dépendance accrue aux maillages
  du SDK Mapbox. Proposé : « Recentrer » remet aussi le nord. Curseur non encore validé.

- **04/12/2026 — chantier 7, variante B précisée.** Réponse de l'étude au lead : le toit est
  coupé à la frontière de la tuile, par une texture de propriété d'environ 2 m par texel que le
  CPU redessine à chaque capture et que le shader du bâti lit à la position au sol ; pas de
  grille H3 dans le shader. Les ΔE entre toits colorés et murs neutres passent (ligne « Mur » du
  livrable). Le marqueur en deux tons est peint dans la texture et tourne avec la caméra.
  **Condition de faisabilité, non vérifiée** : pouvoir poser un matériau à soi sur les bâtiments
  du SDK Mapbox et lui passer la position monde. Rien n'est inscrit tant que le mainteneur n'a
  pas tranché.

- **04/12/2026 — chantier 7 arrêté par le mainteneur** (livrable à `d737008`). Curseur « maquette
  d'architecte » validé. **Carte en variante B** : toit à la couleur du territoire, coupé à la
  frontière de la tuile par une texture de propriété lue par fragment ; murs neutres ; bâti
  plafonné vers 15 m. **Capture** : la tuile prend sa couleur en entier dès l'entrée — le
  remplissage radial est retiré, la pulsation et l'haptique restent. Marqueur ombré en deux
  tons peints, qui tourne avec la caméra. Interface : « Relevé » gardée, la piste « jetons de
  plateau » écartée. Ouvert : murs colorés ou non et plafond de 15 m, à voir sur de vrais
  bâtiments ; **faisabilité de B non vérifiée** (poser un matériau à soi sur les bâtiments du
  SDK et lui passer la position monde) ; « Recentrer » qui remet le nord, proposé.
- **04/12/2026 — point d'étape.** Moteur, règles et direction artistique sont arrêtés : les
  chantiers 4 et 8 (ADR) sont débloqués. La session du chantier 4 lancée le 1er décembre est
  périmée (elle supposait un client non décidé et n'a rien écrit) ; le lead propose de la
  remplacer par une session neuve, et d'ouvrir celle du chantier 8.

- **05/12/2026 — étude 04 (architecture et périmètre du MVP) lancée par le mainteneur dans le
  studio ; elle recoupe les chantiers 4 et 8.** Les deux cartes d'ADR du lead sont retirées ;
  elles seront reproposées, resserrées, après son livrable. D'après sa liste provisoire, elle
  **propose** : la SSE remplacée par une interrogation à curseur toutes les 5 s au premier plan ;
  Valkey retiré (compteurs et jeton en mémoire d'une seule api) ; le worker réduit à la fin de
  partie et aux purges ; FCM et Firebase remplacés par trois notifications locales ; la
  préproduction retirée ; le plugin Kotlin seul émetteur des lots et seul détenteur du jeton de
  rafraîchissement ; l'AAB construit en local. Elle **laisse** : l'hébergement (Vercel et Neon
  non évalués), le langage de l'API, le schéma détaillé, la chaîne de livraison de l'API, le
  coût à 50 et 500 joueurs ; côté client, la licence du SDK pour un dépôt public, l'organisation
  du dépôt, les tests, le travail des agents sans l'éditeur, la reprise du code Flutter.
- **05/12/2026 — alerte du lead : la facturation Mapbox.** L'étude 04 relève que le SDK Mapbox
  pour Unity est facturé **au MAU et sur devis, sans palier gratuit publié**, là où l'étude 01
  écrivait « vraisemblablement à la tuile, 200 000 gratuites ». La décision Unity s'appuyait
  sur « gratuit pour ce projet ». Vérification indépendante à la source lancée par le lead.
- **05/12/2026 — deux cohérences signalées à l'étude 04** : le délai du retour de capture, si
  le client n'apprend sa propre capture que par l'interrogation de 5 s alors que la DA en fait
  le seul moment de jeu ; et les compteurs en mémoire d'une seule api, qui préjugent de
  l'hébergement.

- **05/12/2026 — alerte confirmée à la source.** Vérification indépendante des pages officielles
  de Mapbox : la page de tarification du SDK pour Unity ne publie **ni unité de facturation, ni
  palier gratuit, ni prix** — seulement « contact Mapbox Sales ». Les « 200 000 tuiles
  gratuites » de l'étude 01 n'apparaissent nulle part ; le « au MAU » de l'étude 04 n'est pas
  publié non plus. Le palier gratuit publié (25 000 MAU) ne vaut que pour les SDK Android et
  iOS natifs, ceux qu'emploie `mapbox_maps_flutter`. La licence du dépôt `mapbox-unity-sdk` est
  propriétaire et n'autorise pas explicitement une copie dans un dépôt public. Non lus : le
  texte intégral des Product Terms (PDF) et de la licence. **La prémisse fausse est la
  facturation de Mapbox à la tuile avec un palier gratuit** ; la gratuité des licences Unity
  Personal et Godot, elle, n'est pas en cause. Aucune cascade sur les documents ni sur `app/`
  tant que le prix de Mapbox dans Unity n'est pas connu.
- **05/12/2026 — étude 04, trois points intégrés** (`e0f2686`). Retour de capture : le
  processus de capture calcule la cellule H3 et la passe à Unity, qui colore la tuile aussitôt ;
  la réponse au lot, toutes les 3 s environ, confirme ou annule ; l'interrogation de 5 s ne sert
  qu'aux autres joueurs. Délai visé : moins d'une seconde, à mesurer sur téléphone. L'état en
  mémoire d'une seule api est écrit comme une hypothèse liée à l'hébergement. La facturation
  Mapbox est en tête de ses contradictions (chiffrage §4, cadrage §16, étude 01).

- **05/12/2026 — facturation Mapbox, état final des lectures.** Le guide des comptes de Mapbox
  (`docs.mapbox.com/accounts/guides/pricing`, relu mot pour mot par l'étude 04) nomme l'unité :
  les applications faites avec le SDK pour Unity sont facturées **au MAU**. Le **prix** et un
  éventuel palier gratuit ne sont publiés nulle part : sur devis. Licence relue dans le fichier
  `LICENSE` du SDK 3.2.0 : propriétaire, réservée au titulaire d'un compte Mapbox actif, sans
  droit de redistribution ; interdiction de modifier le code de facturation et de collecte.
  Conséquences retenues par l'étude 04 : le SDK reste hors du dépôt public, la télémétrie de
  position se coupe par l'option prévue, le comptage n'est pas contourné. Les Product Terms
  n'ont été lus en entier par personne.

- **05/12/2026 — étude 04 rendue, sept décisions à arrêter par le mainteneur**
  (`E:\Projets\Arpendo-studio\livrables\04-architecture-mvp.md`, `c82b7c1`, lu par le lead).
  Elle garde le backend du cadrage et en retire la SSE (interrogation à curseur toutes les 5 s),
  Valkey et FCM (trois notifications locales). Le plugin Kotlin `:capture` est le seul émetteur
  des lots et le seul détenteur du jeton de rafraîchissement ; sa propre capture s'affiche en
  local sous 1 s. Valeurs chiffrées : débits par route, lot de 300 points, bornes d'horodatage,
  plafond de 500 000 événements par partie, purges. Sortent du MVP : le flux d'activité au-delà
  des événements de structure, l'historique, la préproduction, la build de l'AAB en CI, le SDK
  Mapbox dans le dépôt public. **MVP « fini » en sept critères**, dont : installé depuis la piste
  interne sur un Xiaomi et un Samsung ARM64, des captures les jours sans ouverture de l'app, et
  « la facture Mapbox du mois est connue par écrit ».
- **05/12/2026 — les deux verrous de la suite**, que l'étude 04 classe elle-même en tête de ses
  risques : **le contrat Mapbox** (questions écrites au service commercial, rédigées par le lead
  dans `questions-mapbox.md`, à envoyer par le mainteneur) et **l'essai de 72 h sur un Xiaomi et
  un Samsung ARM64**. Tant que l'un des deux peut encore renvoyer au repli Flutter, le chantier 9
  (amendements, PRD, issues) attend. L'hébergement, lui, ne dépend pas du client : sa session
  est proposée.

- **05/12/2026 — étude 04, décisions du mainteneur inscrites (`8f38a50`) ; la décision 1 est
  rouverte.** Le mainteneur veut un flux temps réel pour la carte ; reste à choisir entre SSE,
  que l'étude recommande, et WebSocket. Avis du lead transmis à l'étude : le jeu n'a besoin que
  d'un sens, donc la SSE suffit ; et une connexion longue ramène un processus durable, ce qui
  pèse sur l'hébergement. La carte de la session d'hébergement, dont le brief supposait la SSE
  sortie, est retirée ; elle sera reproposée une fois ce choix arrêté. Le détail des autres
  décisions inscrites n'a pas encore été relu par le lead.
- **05/12/2026 — chantier 11.** Le studio a déposé une fiche sur la publication Google Play
  (`google-play-piste-interne.md`, dans ses notes partagées) : aucun outil ne publie de bout en
  bout, les déclarations de localisation se font à la main dans la Play Console.

- **05/12/2026 — rectification : SSE ou WebSocket ne tranche pas l'hébergement.** L'étude 04 a
  vérifié la prémisse du lead, qui était périmée : d'après le guide de Vercel mis à jour le
  1er octobre 2026, ses fonctions acceptent les WebSocket (bêta publique depuis juin 2026,
  Python depuis juillet, Fluid Compute requis), avec le même plafond que la SSE — la durée
  maximale de la fonction, 300 s en Hobby et 800 s en Pro, puis reconnexion. C'est le flux
  poussé lui-même qui pèse : en fonctions, il ramène un bus externe et des reconnexions ; sur un
  serveur unique, non. L'avis « un seul sens suffit, donc SSE » tient. Non lues : les pages de
  documentation officielle des fonctions.

- **05/12/2026 — étude 04 statuée par le mainteneur** (livrable à `60a8a87`, relu par le lead) :
  décisions 1, 2, 4, 5, 6 et 7 acceptées, la 3 sous condition. **1 — flux poussé en SSE**, repris
  par `Last-Event-ID` depuis le journal, avec l'interrogation au même curseur en repli ; Valkey
  reste dehors, l'`api` à processus unique diffuse depuis sa mémoire et apprend les événements
  du worker par `LISTEN/NOTIFY` de PostgreSQL. **2** — le plugin Kotlin `:capture` seul émetteur
  et seul détenteur du jeton de rafraîchissement, sans rotation. **3** — notifications locales,
  **à condition que le push reste ajoutable** (une seule interface d'envoi côté client). **4** —
  route du jeton Mapbox gardée, télémétrie de position coupée, cache en mémoire. **5** — les
  valeurs chiffrées. **6** — les retraits et « MVP fini » en sept critères. **7** — AAB construit
  en local, SDK Mapbox hors du dépôt public. Ouvert : l'hébergement (chantier 4 bis), le client
  SSE en C# à prototyper, les exigences de Google Play sur la piste interne.

- **05/12/2026 — étude 04 amendée trois fois par le mainteneur** (`187ba06`, relu par le lead),
  après l'ajout d'une grille de 38 vérifications avant publication (dite « n360 », `8a45eb9`).
  **Décision 3** : aucune notification système au MVP — ni push, ni notification locale à la fin
  de la partie ; les messages dans le jeu restent (bulles, pop-ups, flux d'activité) ; seule
  exception, la notification permanente du service de capture, imposée par Android. **Décision
  5** : à la suppression d'un compte, le pseudo, l'identifiant Google et les jetons sont effacés
  aussitôt ; les captures restent au journal, anonymes, pour que les scores des autres tiennent.
  **Décision 6** : Sentry revient dans l'app (SDK pour Unity), sans coordonnée GPS ni capture
  d'écran, et déclaré dans le formulaire Data safety ; à vérifier, la remontée des plantages du
  processus de capture.

- **05/12/2026 — le studio est clos.** Ses quatre études sont livrées et statuées, leurs sessions
  archivées ; rien n'y est en attente.
- **05/12/2026 — chantier 4 bis rendu, deux questions au mainteneur** (`04-adr-backend.md` et
  `adr/backend-01` à `07`, lus par le lead ; rien n'est commité ni provisionné). Recommandation :
  garder l'architecture de l'étude 04 et l'héberger sur les **Serverless Containers de Scaleway
  à Paris, avec PostgreSQL managé : 32,9 € TTC par mois de 10 à 50 joueurs, environ 92 € à
  500**, sans serveur à administrer. Condition : un essai de deux heures montrant qu'un flux SSE
  de 60 min traverse la passerelle sans tampon ; repli sur la VM, avec la même image. **Vercel et
  Neon écartés** : en fonctions, le flux serait coupé toutes les 5 à 13 min et demanderait trois
  mécanismes de plus ; le palier gratuit est inutilisable (l'accord de traitement des données de
  Vercel ne couvre que les paliers payants) ; 141 à 345 € à 500 joueurs. FastAPI gardé, 88 % de
  la source survit. **Contradiction relevée : PostgreSQL managé chez Scaleway n'a pas de
  restauration à un instant donné**, contre le cadrage §13.11 et l'issue #48. Questions au
  mainteneur : fournisseur européen ou américain ; sauvegarde horaire ou base chez Neon. Issues :
  #47 et #48 à réécrire, #37 et #49 à retoucher, #80 et #92 inchangées. Question du lead à la
  session : le `worker`, sans requête entrante, garde-t-il son processeur pour se réveiller à
  l'heure ?

- **05/12/2026 — chantier 4 bis tranché par le mainteneur ; l'entrée précédente, qui
  recommandait les Serverless Containers de Scaleway, est remplacée** (`04-adr-backend.md` relu
  par le lead). Arrêté les 4 et 5 décembre : **une VM Hetzner CX23 à Nuremberg**, où le
  mainteneur a déjà un compte, sous `docker compose` — `caddy` seul exposé, `api` à processus
  unique, `worker` en boucle, **PostgreSQL 17 sur la VM**, sans port publié, archivé par WAL-G
  sur une Storage Box de Hetzner. **12,9 € TTC par mois**, dans un cadre de 10 joueurs
  simultanés au plus et des offres les moins chères ; environ 25 € à 500 joueurs. Restauration à
  la minute près sur 7 jours, **à construire**, avec un exercice de restauration avant le
  premier testeur. Les Serverless Containers sont écartés (le `worker` ne peut pas y être une
  boucle), Vercel et Neon aussi. FastAPI gardé. Contredit le cadrage §13.6 et §13.7 (base
  managée, Scaleway) : la décision l'emporte, l'amendement revient au chantier 9. Issues : #47 et
  #48 retouchées, #37 et #49 ajustées, #80 et #92 inchangées. Rien n'est commité ni provisionné.
- **05/12/2026 — archivage du studio demandé par le mainteneur.** Le dépôt du studio est propre à
  `187ba06`, ses cinq livrables y sont. Le lead a demandé à la session de copier d'abord dans
  `notes/` les fiches de son dossier de notes partagé (audit du kit, publication Google Play),
  introuvables sur le disque.

- **05/12/2026 — notes des sessions mises à l'abri.** Le « dossier de notes partagé » des
  sous-sessions est hors des dépôts, sous `AppData\Local\Claude-Data\…\side-session-notes\`,
  rattaché à la session lead. Ses neuf fiches sont copiées et commitées dans
  `E:\Projets\Arpendo-studio\notes\` (`e172eaf`, sans push) : l'audit du kit, la publication
  Google Play, le plan de migration du chantier 1, et les cinq relevés de sources de
  l'hébergement (Hetzner, Neon, Scaleway, Vercel, autres PaaS). Sessions archivées : le
  chantier 1, le chantier 4 bis, les études 01 à 04 et le montage du studio.

- **05/12/2026 — chantier 4 ter lancé, ancienne session du chantier 4 archivée.** Des douze
  décisions de backend visées le 1er décembre, onze sont tranchées par l'étude 04 et le
  chantier 4 bis ; reste l'authentification, que l'étude 04 renvoie « à l'ADR » et qu'aucun des
  sept ADR ne traite. Session « Refonte 4 ter — ADR authentification et sessions » lancée par le
  mainteneur ; livrables attendus : `adr/backend-08…` et `04-adr-authentification.md`. La
  session du 1er décembre, restée sans livrable, est archivée.

- **05/12/2026 — chantier 4 ter rendu** (`04-adr-authentification.md` et `adr/backend-08` à `12`,
  lus par le lead ; rien n'est commité, aucun identifiant ni secret créé). Le serveur vérifie
  lui-même le jeton Google (clés en cache, `aud` du client Web, nonce émis par l'api) et n'en
  garde que `sub`. Jeton d'accès : JWT de 15 min, confirmé par la lecture de sa session, donc
  révocable à la requête suivante. Jeton de rafraîchissement : opaque, seule son empreinte est
  stockée, 90 jours glissants, sans rotation, six garde-fous en compensation. Tables `account`,
  `pseudo_claim`, `auth_identity`, `auth_session`. Le processus `:capture` obtient le premier
  jeton et appelle seul les routes d'authentification ; le C# ne détient que le jeton d'accès.
  Quatorze menaces passées en revue : sept retenues, deux réduites, cinq acceptées. **Tranché
  par le mainteneur le 5 décembre** : une seule session vivante par compte ; app fermée, la
  notification de capture reste affichée après une session perdue ; le cadrage §12.1 sera amendé
  pour `account_id`. Contradictions relevées pour le chantier 9 : cadrage §12.1 (rotation,
  noms), §12.2 et §12.3 (suppression différée), spec UX §8 et §8.3. **La page de suppression de
  compte se connecte à Google** : cela corrige l'ADR backend-06, correction demandée par le lead
  à la session. À vérifier sur appareil : la notification détachée, le déchiffrement juste après
  le démarrage, l'empreinte de Play App Signing.
- **05/12/2026 — les ADR du backend sont au complet, tous à l'état « Proposé »** : `backend-01` à
  `backend-12`. Aucun n'est accepté ni commité.

- **06/12/2026 — chantier 3 rendu, session archivée** (`03-comptes-et-secrets.md`, lu par le
  lead ; aucune valeur, adresse ni identifiant n'y figure). Coffre KeePass unique, groupes
  `Comptes` et `Arpendo`. Constaté par le mainteneur : accès et double authentification actifs
  pour Google (Play Console), GitHub et Scaleway ; les deux domaines verrouillés, renouvellement
  manuel voulu. **Rectification de la décision du 01/12 : seule la Play Console est accessible
  par le compte développeur ; Google Cloud le refuse, faute d'adresse e-mail, et aucun projet
  Arpendo n'y existe.** Le compte développeur est un compte personnel dont la configuration
  n'est pas finie : trois actions requises avant de publier, et un statut à déclarer avant le
  1er février 2027. Non vérifiés : Hetzner, Mapbox, Sentry, Unity. **Dettes** : le coffre et
  les codes de secours sont en un seul exemplaire, sans sauvegarde constatée ; aucun code de
  secours pour Scaleway ; le jeton Mapbox `sk.` du DevKit n'est toujours pas révoqué. La liste
  des secrets de la passe 2 est écrite, par nom ; Valkey en sort, Hetzner y entre. Proposition
  pour le tri : #36 réduite à ses restes, #49 réécrite sur cette liste.

- **06/12/2026 — chantier 9a : PR [#145](https://github.com/plecart/Arpendo/pull/145) ouverte,
  prête à relire, non mergée.** 34 fichiers, aucun contenu modifié : le registre, le dossier de
  faits, les questions à Mapbox, les deux synthèses et les douze ADR du backend, les cinq
  livrables du studio (`etudes/`), ses neuf fiches (`notes/`), les deux comptes rendus d'essai
  (`essais/`). `03-comptes-et-secrets.md` est gardé hors du dépôt public. Balayage indépendant
  du diff par le lead : aucune adresse e-mail, aucun jeton, aucun chemin personnel. CI : `image`
  et `auteurs` verts, `ci` en cours au contrôle. Les neuf fichiers du chantier 8, écrits en
  parallèle, n'y sont pas : le lead a demandé à la session de les y ajouter.
- **06/12/2026 — chantier 8 rendu, questions tranchées par le mainteneur** (`08-adr-client.md` et
  `adr/client-01` à `08`, lus par le lead). **Un agent fait presque tout sans ouvrir l'éditeur** :
  la logique vit dans une assembly C# sans moteur, testée par `dotnet test` en quelques
  secondes ; le reste passe par le Unity CLI officiel en mode batch et par son paquet Pipeline.
  Projet dans `client/` ; SDK Mapbox référencé par URL git vers le dépôt public de Mapbox, donc
  jamais commité ; pas de LFS. Le SDK se cache derrière une interface `ICarte`. **CI : un job
  `client` sans Unity** (`dotnet test`, tests JVM) — pas de build Unity en CI, la licence Personal
  ne le permettant pas. Deux prototypes passent avant tout écran : le client SSE et la saisie de
  texte, avec seuils et replis. Du socle Flutter, on reprend les cas et les valeurs, pas le
  code. Pipeline : sortent les skills `flutter-*` et Mapbox (avec le MCP DevKit) ; entrent trois
  agents Unity du kit en consultants et le plugin Unity au niveau utilisateur. **Le mainteneur
  n'a qu'un téléphone, un Nothing Phone : un Xiaomi et un Samsung ARM64 restent à acheter ou à
  emprunter** pour l'essai de 72 h et le critère 2 du MVP. Sans seuil : la batterie. À demander à
  Mapbox en plus : le droit de référencer le SDK par son URL publique.

## En attente jusqu'aux ADR

Les 8 PR Dependabot, la PR #115, la branche `docs/cadrage-verification-comptes-tiers` (un commit
vide) et les 9 issues du socle : toutes dépendent de la stack, donc aucune ne bouge avant les
chantiers 4 et 8.
