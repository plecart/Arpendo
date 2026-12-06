# 08 — Le client Unity : ADR proposés

6 décembre 2026, chantier 8. L'étude 04 laissait ouverts l'organisation du dépôt, les tests, le
travail des agents sans l'éditeur et la reprise du code Flutter. Huit brouillons d'ADR, proposés ce
jour-là et acceptés sous réserve du contrat Mapbox le 7 décembre 2026, sont dans
`documents/adr/client-01` à `client-08`. Les capacités d'Unity 6.3, de son outillage,
de la CI et du SDK Mapbox ont été vérifiées à la source le 6 décembre 2026, ou lues dans le code du
SDK 3.2.0 et des essais. Les fiches de sources sont dans les notes de la session, hors du dépôt.

**Réponse au point 2.** Un agent fait presque tout sans ouvrir l'éditeur. Toute la logique vit dans
une assembly C# sans moteur, testée par `dotnet test` en quelques secondes, en local et en CI. Le
reste passe par le **Unity CLI officiel**, gratuit, en 1.1.0 :
- **éditeur en batch** : import, compilation, tests, scripts d'éditeur et build, à condition que
  le projet ne soit pas ouvert ailleurs ;
- **éditeur piloté** : le paquet Pipeline, local et authentifié, recompile, teste et modifie scènes
  et prefabs sans redémarrage.

Chaque agent travaille dans son worktree, avec son propre éditeur. Restent humains : regarder
l'écran, tenir le téléphone, signer.

## Les décisions

| ADR | Décision | Voie |
|---|---|---|
| 01 | Le projet dans `client/`. Le SDK Mapbox par URL git vers le dépôt public de Mapbox, `#v3.2.0`, fixé par le lock et par un `versionDefines` ; repli en paquet embarqué ignoré. Le fichier de jeton du SDK est ignoré, et la build le refuse. Pas de LFS, une garde à 2 Mio. SDK à remplacer avant le 20/10/2027 | T |
| 02 | Unity CLI et paquet Pipeline ; pas de pont MCP tiers. Logique dans `Arpendo.Domaine`, MonoBehaviours minces, une scène épinglée par test. Réglages et build par scripts d'éditeur. Jamais de YAML d'Unity édité à la main. Chaque fichier avec son `.meta`. Dans l'éditeur du mainteneur : lecture et tests seulement | T ; V tranchée |
| 03 | Quatre assemblies. Le domaine compilé deux fois, par Unity et par `dotnet test` (`netstandard2.1`, C# 9, NUnit 3.x restreint à 3.5). Le SDK derrière `ICarte`. Tables de cas partagées dans `contrats/` | T |
| 04 | Un job CI `client` sans Unity : `dotnet test`, tests JVM, paires de `.meta`, taille. Pas de GameCI : la licence Personal ne s'active que par le Hub, et les conditions interdisent « Build Server » sous Personal | T |
| 05 | Les prototypes SSE et saisie passent avant tout écran qui en dépend, avec leurs seuils et leurs replis | T |
| 06 | Deux `.androidlib` (`Capture`, `Pont`) sous `Assets/`, testés sur la JVM par un harnais Gradle hors d'`Assets/`. Outils épinglés sur ceux d'Unity 6000.3.30f1 (Gradle 9.3.1, AGP 9.1.1, JDK 17). Contrat C# et Kotlin dans `contrats/pont.json` | T |
| 07 | Reprendre les cas et les valeurs, pas le code : 9 textes, filtrage Sentry (47 cas), erreurs d'API, démarrage, bandeau. Jetons relus dans la spec UX §1, en variables USS | T |
| 08 | Profil de stack, commandes `just`, porte `just test-unity` avant `gh pr ready`. Sortent : `flutter-*`, `mapbox-flutter-patterns`, et quatre autres skills Mapbox (avec le MCP DevKit). Une règle conditionnelle `client-unity.md`. Entrent : trois agents du kit en consultants, et le plugin Unity au niveau utilisateur | T ; V tranchées |

## Mesures dues sur un vrai téléphone ARM64, et prototypes

| Mesure | Seuil | Origine |
|---|---|---|
| Prototype SSE (`UnityWebRequest`, puis OkHttp), sur le Nothing Phone | événement en moins de 1 s au p95 ; 60 min sans coupure ; 50 coupures sans perte ni double ; reprise en moins de 3 s ; mémoire à ±5 % | ADR 05 |
| Prototype saisie (UI Toolkit, puis UGUI, puis dialogue natif), sur le Nothing Phone, puis Xiaomi et Samsung | 20 saisies sur 20 par téléphone ; champ jamais caché ; TalkBack annonce et édite ; police à 200 % | ADR 05 |
| Capture app fermée, Xiaomi et Samsung | 72 h ; captures au journal les jours sans ouverture, redémarrage compris | étude 04 §5 |
| Retour de capture | moins de 1 s après la position | étude 04 §1 |
| Temps de trame, 3 000 hexagones, MSAA 4x | 33 ms au p95, le plafond de 30 images/s | étude 03 §1 ; seuil déduit du plafond |
| Batterie, écran Jeu, avec et sans respiration | **aucun seuil fixé** par l'étude 03 : à fixer avant la mesure | étude 03 |
| TalkBack : texte prononcé, double tap, focus en modale | chaque nœud lu et activable | étude 03 §3 |
| En-tête à 200 % ; lisibilité au soleil | sans troncature ; jugé par le mainteneur | étude 03 |
| Notification détachée ; déchiffrement juste après `BOOT_COMPLETED`, verrouillé | reste affichée ; session reprise | ADR backend-11 |
| Plantages de `:capture` dans Sentry | un plantage provoqué remonte, sans coordonnée | étude 04, question 5 ; ADR 07 |
| h3-java en ARM64 ; build IL2CPP ARM64 avec le SDK par URL git | cellule juste ; build sans retouche du SDK | ADR 06, ADR 01 |
| **Sur le poste** : premier import d'un worktree ; `test-unity` à chaud ; palier 2 ; `dotnet test` | 10 min ; 3 min ; 30 s ; 15 s | ADR 02, 03 |
| **Sur le poste** : un batch dans un worktree pendant que l'éditeur du mainteneur est ouvert sur le clone principal | aucun refus de verrou | ADR 02 |

## Décisions

1. **Dépôt** : `client/`, SDK par URL git, trois verrous de version, fichier de jeton ignoré et
   refusé à la build, sans LFS (ADR 01).
2. **Agents** : trois paliers, Unity CLI et Pipeline, la logique en C# pur, l'éditeur ne porte que
   des assemblages (ADR 02).
3. **Tests** : le domaine compilé deux fois ; Unity en local seulement ; tables de cas partagées
   (ADR 03).
4. **CI** : un job `client` sans Unity ni licence ni SDK. Il précise la décision 7 de l'étude 04
   sans la contredire (ADR 04).
5. **Prototypes** : avant les écrans, seuils fixés, replis ordonnés (ADR 05).
6. **Kotlin** : deux bibliothèques, un harnais de test, des outils alignés sur Unity (ADR 06).
7. **Reprise de Flutter** : les cas et les valeurs, avant le retrait d'`app/` (ADR 07).
8. **Pipeline** : profil, commandes, portes, skills, règle conditionnelle ; trois agents du kit en
   consultants et le plugin Unity, tranchés par le mainteneur (ADR 08).

## Contradictions avec les documents de référence (fichier et §)

- **`01-cadrage.md` §1, ligne « Cible Android » (rang 1).**
  - Avant : « `minSdk = 26` dans `app/android/app/build.gradle.kts` ».
  - Après : `minSdk` 26 posé par le script de réglages d'Unity et par les `build.gradle` des
    bibliothèques Android de `client/` (ADR 01, 02, 06). L'API 26 reste.
  - Cascade : `pipeline.config.md`, « Stack ».
  - Amendement par le chantier 9.
- **Aucune autre.** Les contradictions que ces ADR touchent sont déjà relevées par les études 01 et
  04 : Flutter (§13.1), Tracelet (§13.2), la publication par la CI (§13.0, §14.1), la mise à jour
  recommandée (spec UX §11.2).

## Questions restées ouvertes

**Posées en une fois et tranchées par le mainteneur le 6 décembre 2026 :**
1. **[V] L'éditeur ouvert du mainteneur** : un agent y lit la console et lance les tests, sans rien
   modifier (ADR 02).
2. **[V] Le plugin officiel Unity pour Claude Code** : installé au niveau de l'utilisateur. Son
   arbitrage entre dans `CLAUDE.md` (ADR 08).
3. **[V] Les agents du kit** : `unity-ui-specialist`, `unity-shader-specialist` et
   `unity-specialist` entrent en consultants, en lecture seule, débarrassés de ce que les études
   contredisent (ADR 08).
4. **Les téléphones** : un seul, un Nothing Phone. Les deux prototypes s'y font (ADR 05).

**Reste ouvert : un Xiaomi et un Samsung ARM64**, à acheter ou à emprunter. Ils sont exigés par
l'essai de 72 h et par le critère 2 du MVP (étude 04), et la saisie y repasse.

**À vérifier, sans décision :**
- auprès de Mapbox, en plus de l'étude 04 (question 1) : référencer le SDK par son URL publique dans
  un dépôt public ;
- TLS 1.2 gardé dans le Caddyfile de production, tant qu'Unity 6000.3 n'a pas TLS 1.3 (source
  secondaire) ;
- les règles de nettoyage côté serveur de Sentry, seules à couvrir les plantages natifs ;
- la page de doc Unity sur les `.androidlib`, lue en extraits seulement ;
- le seuil de batterie, que personne n'a fixé.
