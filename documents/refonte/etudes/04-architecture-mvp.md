# 04 — Architecture et périmètre du MVP

Étude du 4 décembre 2026, aucune projection de temps. Avis : `technical-director`, `security-engineer`,
`network-programmer`, `unity-specialist`, `producer`. Grilles : `/create-architecture`,
`/architecture-review`, `/scope-check`, `/release-checklist`, `/estimate` (complexité et risque
seulement), `app-release-testing` et `post-deploy-verification` (plugin communautaire n360), sur
les études 01 à 03, le cadrage (**C**), le chiffrage et les décisions archivées. Ce qui est dit du SDK
Mapbox a été vérifié dans son code 3.2.0.

**Réponse.** L'architecture minimale garde le backend du cadrage, avec la SSE au premier plan, et en
retire deux pièces :
- Valkey ;
- FCM et toute notification système, hors celle, imposée, du service de capture.

Elle donne au plugin Kotlin deux rôles : il est le **seul émetteur des positions** et le **seul
détenteur de la session**. Le MVP contient ce qu'il faut pour jouer une partie du début au timer, rien
de plus. Il est fini quand deux parties se terminent au timer et satisfont la définition de l'étude 02,
sur des téléphones installés depuis la piste de test interne, dont un Xiaomi et un Samsung.

## 1. Architecture minimale

**Client : un APK.**
- **Unity 6.3, URP, SDK Mapbox v3.2**, module vecteur seul, cache en mémoire seule. Le cache disque
  n'économise rien au MAU et se purge au nombre de tuiles (3 000), pas à l'âge (conditions Mapbox §2.8.1).
- **La carte s'initialise après la réception du `tk.`.** Le SDK n'envoie son événement MAU
  (turnstile) qu'avec un jeton valide au démarrage (`MapboxContext.cs`). La licence du SDK interdit de
  modifier son code de facturation et de collecte : on n'y touche pas. La télémétrie de position est
  coupée par l'option prévue, `TelemetryEnabled`.
- **C#** : REST et flux SSE par `UnityWebRequest`, le flux étant lu par un `DownloadHandlerScript` ;
  interface en UI Toolkit ; **SDK Sentry pour Unity**, qui remonte sous IL2CPP les plantages C# et,
  par le SDK Android, ceux de Java, Kotlin et du code natif (documentation Sentry, lue le 4 décembre).
- **Plugin Kotlin, processus `:capture`** : service de premier plan et file unique de lots, au premier
  plan comme en arrière-plan ; refresh token chiffré par une clé AES du Keystore. Sa notification
  permanente, « Capture du territoire active », est la **seule notification système du MVP**.
- **Plugin Kotlin, processus Unity** : connexion Google par Credential Manager ; relais IPC vers
  `:capture` (jeton d'accès de 15 min, réponses de lots : tuiles prises, « trop vite ») ; lecture de
  `uiMode`, `ANIMATOR_DURATION_SCALE` et des autorisations.
- **Retour de capture : moins d'une seconde après la position GPS, sans aller-retour serveur.**
  1. `:capture` calcule la cellule H3 (h3-java) de chaque position.
  2. Il la passe au processus Unity par un `Messenger` lié ; le relais Kotlin la transmet au C# par
     `AndroidJavaProxy`.
  3. Le C# applique la règle en local (C §4.2) sur l'état connu des tuiles et des verrous : la tuile
     prend sa couleur, pulse et vibre aussitôt.
  4. La réponse au lot, envoyé toutes les 3 s environ au premier plan, confirme ou annule (vitesse,
     précision, `isMock`, verrou) ; le flux SSE corrige un message perdu.
  5. Délai **à mesurer** sur téléphone, seuil 1 s.

**Serveur** : `caddy` seul exposé ; `api` FastAPI ; `worker` (fin de partie, neutralisation, purge) ;
PostgreSQL managé sur réseau privé, avec PITR. **Hypothèse liée à l'hébergement, pas décision** : les
compteurs de débit et le `tk.` partagé vivent dans la mémoire d'une `api` à processus unique et
durable. Un hébergement en fonctions (piste Vercel et Neon, laissée à l'ADR backend) les mettrait en
base. **Le journal fait foi** :
- `capture_event` en ajout seul, numéroté par séquence ; chaque lot s'applique sous un verrou par
  partie ;
- `game_event` porte le curseur du flux SSE (décision 1). Caddy ne met pas la route du flux en
  tampon ;
- verrou de vol : une ligne par couple voleur-victime ; `position_batch` : une ligne par lot.

**Ce qui reste** : la route du jeton Mapbox (`tk.` d'une heure, `sk.` serveur, coupure en un geste),
Google seul, le Keystore, le serveur autoritaire, l'accès de 15 min et le refresh de 90 jours.
**Ce qui change** : le client SSE s'écrit en C#, Firebase sort, et la rotation du refresh aussi. Deux
processus qui rafraîchissent déclencheraient la détection de réutilisation, et la capture mourrait en
silence ; le refresh reste révocable en base.

## 2. Garde-fous laissés par l'étude 02

| Point | Valeur |
|---|---|
| Débit, par compte | Lots 30/min ; flux SSE : 2 connexions simultanées et 20 ouvertures par 10 min ; interrogation de repli 30/min ; jeton Mapbox 10/h ; refresh 20/h ; code 10/h. Réponse 429 avec `Retry-After` : le client garde ses points et ne compte pas un 429 comme une coupure |
| Débit, par IP | 300/min (joueurs réunis derrière un même NAT) ; connexion 20/min |
| Lot | 300 points au plus (5 min à 1 Hz : la file hors ligne tient en un lot), 64 Kio, identifiant idempotent |
| Horodatage | Décalage d = arrivée − `sent_at` ; chaque point est daté t + d. Accepté si arrivée − 5 min 15 s ≤ t + d ≤ arrivée + 2 s, si t + d ≥ début de partie et si arrivée < `ends_at`. Tri par t + d dans le lot ; un point antérieur au dernier accepté du joueur est ignoré. Changer l'heure du téléphone ne rapporte rien |
| Plafond par partie | 500 000 `capture_event` (cas réel : environ 103 000 pour dix joueurs très actifs sur un mois), alerte à 150 000 ; au plafond, captures refusées et journalisées |
| Purges | 72 h des positions : automatique, chaque heure, par le worker. Compte supprimé : pseudo, identité Google (`sub`) et jetons de session effacés aussitôt ; captures gardées au journal, rendues anonymes, pour que les scores des autres restent justes ; purge à 30 jours, par script documenté, du reste seulement (journaux du serveur et autres). Rien à 12 mois au MVP. Cache Mapbox de 30 jours : sans objet en mémoire seule |
| Classement à `ends_at` | Le worker passe la partie à « terminée » (les lots suivants sont refusés), rejoue `capture_event` dans l'ordre de séquence, compare au décompte des propriétaires et fige l'instantané. Une divergence part dans Sentry ; la tâche se relance sans effet double |

## 3. Coûts de fonctionnement, dix joueurs

- **Hébergement : 27,05 € HT, soit 32,46 € TTC par mois.** C'est le tableau du cadrage, que le retrait
  de Valkey ne change pas. Les tarifs Scaleway ont été revérifiés le 4 décembre 2026 : DEV1-S à
  0,00898 €/h, DB-DEV-S à 0,0156 €/h. Rien n'est provisionné.
- **Mapbox pour Unity : prix sur devis.** Aucun prix et aucun palier gratuit ne sont publiés. Le guide
  des comptes nomme le MAU comme unité, dans sa section sur les anciennes versions des SDK. Il renvoie
  à une section Unity que la page des tarifs n'a pas. Rien n'indique une facturation « à la tuile ».
- **Ordre de grandeur, si Unity suit les SDK mobiles** (25 000 MAU gratuits) : dix joueurs font
  quelques dizaines de MAU, soit 0 €. **L'inconnue est le contrat**, avec un éventuel minimum, pas le
  volume.
- **Gratuits :** Unity Personal, Sentry Developer, TLS, DNS. Le compte Google Play est déjà ouvert.

## 4. Périmètre

**Dans le MVP** : connexion Google et pseudo ; créer ou rejoindre par code ; reprise automatique,
départ définitif, fin au timer et instantané ; capture app fermée aux règles de l'étude 02 ; écran Jeu,
feuille Partie, tableau des scores qui s'ouvre seul (C §14.2) ; jeton Mapbox émis par le serveur ;
force update à un niveau (réponse 426, écran bloquant) ; suppression de compte réduite (bouton, page web
statique, purge par script) ; mode sombre ; une table de chaînes `fr` ; Sentry serveur et app,
moniteur d'uptime. **Les messages dans le jeu restent** (bulles du type « vous avez volé », pop-ups,
flux d'activité) : ils relèvent de l'interface (spec UX, étude 03), pas des notifications.

**Sort du MVP (`/scope-check` sur 12 postes) :**
- Valkey ; **toute notification système** : push FCM, notifications locales à `ends_at`, préférences
  par catégorie. Le joueur voit le classement en ouvrant l'app. Seule reste celle du service de capture ;
- **le flux d'activité, réduit aux événements de structure** (arrivée, départ, fin imminente, fin).
  Bilans, paliers, changement de tête, vols agrégés, rythme, centre de gravité et bande de distance
  attendent le chantier 6 bis ;
- l'écran d'historique (l'instantané reste écrit), le force update recommandé, la préproduction, Strix ;
- ETag, pagination, agrégation par cellules parentes et requête par viewport : la partie part entière
  en gzip, puis en deltas ;
- la matrice d'accès, remplacée par un test « non-participant → 403 » par route ; les Addressables ; la construction de l'AAB en CI (construit en local, la CI garde le backend).

**MVP fini, en critères observables :**
1. Le critère 7 de l'étude 02, inchangé.
2. Tous les joueurs ont installé l'app depuis la piste de test interne. Parmi eux, au moins un Xiaomi
   et un Samsung ARM64.
3. Dans la partie d'un mois, ces deux téléphones ont des captures au journal des jours sans ouverture
   de l'app, y compris après un redémarrage.
4. Personne ne s'est reconnecté.
5. L'instantané égale le rejeu du journal.
6. L'APK ne contient aucun jeton Mapbox, et la facture Mapbox du mois est connue par écrit.
7. La suppression de compte fonctionne de bout en bout.

**Vérifications avant publication**, préalables au critère 2 (grille n360, P0 et P1 seulement) :
- **Serveur** : santé et base répondent ; un 403, un 426 ou un 429 (`Retry-After`) s'affiche en clair.
- **Session** : `:capture` démarre après Google ; refresh valide renouvelé, expiré ou révoqué → bandeau.
- **Autorisations** : avertissement puis demande, `POST_NOTIFICATIONS` compris ; refus → « Ouvrir les réglages ».
- **Capture** : app tuée, mode avion, réseau instable → file rejouée sans double ; 500 → reprise espacée.
- **Flux** : coupure SSE → `Last-Event-ID`, puis interrogation. n360 5.3 (alertes en push) : sans objet.
- **Sécurité** : aucun secret dans l'APK ni le dépôt ; 403 par route ; débits du §2 ; ni jeton ni GPS aux journaux.
- **Suppression** : confirmée, capture arrêtée ; pseudo, `sub` et jetons effacés aussitôt, captures anonymes.
- **Build** : tests unitaires et API verts ; AAB signé ; `versionCode` croissant et affiché ; migrations d'abord.
- **Après chaque déploiement** : santé, une capture de bout en bout, Sentry serveur et app suivi 15 min.
- **Parcours** (P1) : piste → Google → autorisations → code → 1re tuile ; écrans hors ligne et vides lisibles.
- **Google Play** : déclarations de localisation en arrière-plan (vidéo de 30 s) et du service de premier
  plan `location` ; URL publique de politique de confidentialité ; Data safety rempli dès maintenant, les
  deux avec les diagnostics Sentry ; avant la production, hors MVP : 12 testeurs, 14 jours, test fermé.
- **Écartés**, absents du MVP : iOS, App Store, paiements, e-mails, mots de passe, compagnon, urgence ; P2, P3.

## 5. Risques restants

| Risque | Complexité / probabilité | Levée |
|---|---|---|
| Capture tuée par Doze, Xiaomi ou Samsung | Haute / haute | Essai de 72 h sur un Xiaomi et un Samsung ARM64 avant le reste ; heure du dernier lot par joueur côté serveur ; guide des réglages de batterie. **À mesurer :** des lots retardés au-delà de 5 min sont perdus |
| Contrat Mapbox (§2.9.1, §2.9.2) | Faible / moyenne, mais bloquant | Questions écrites à Mapbox Sales avant le premier testeur : prix, minimum, turnstile avec un `tk.`, notre lecture des §2.9.1 et §2.9.2 |
| SDK v3 sous Unity 6.3, qu'il annonce en « best-effort » ; montée de version tous les 12 mois | Moyenne / moyenne | SDK en paquet local versionné ; source de tuiles réécrite sur `IFileSource` ; essai 1 rejoué à chaque version |
| Licence propriétaire du SDK (Mapbox TOS) et dépôt Arpendo public | Faible / haute | Rien n'autorise à le publier. Il reste hors du dépôt : paquet local, build locale. À confirmer avec Mapbox |
| Variante B | Faible | `BuildingComponentSettings.Material` est public et `ExtrusionType.MaxHeight` existe, vérifié dans le code 3.2.0. À voir sur la box : la position monde et le calage de la texture de propriété à chaque `ChangeView` |
| Session perdue sans bruit | Moyenne / moyenne | Un seul détenteur du jeton ; test avec des jetons de 1 min ; bandeau « capture interrompue » |
| Revue Google Play | Faible / moyenne | « Vérifications avant publication » (§4), suppression de compte ; envoi à blanc sur la piste interne |

## Décisions

Statuées par le mainteneur le 4 décembre 2026 : **1, 2, 4, 5, 6 et 7 acceptées**, **3 acceptée
sous condition**. La 1 a été rouverte, puis tranchée en faveur de la SSE. Les 3, 5 et 6 ont été
amendées le même jour, pour lever trois vérifications n360 (§4).

1. **Flux poussé en SSE**, à la place de l'interrogation toutes les 5 s.
   - **Canal.** Le serveur pousse vers l'app ouverte. Sa propre capture reste rendue en local par le
     relais IPC (§1).
   - **Reprise.** Chaque événement porte un identifiant : le curseur du journal (`game_event`). À la
     reconnexion, l'app renvoie `Last-Event-ID`, et le serveur rejoue la suite depuis le journal. Le
     journal fait foi, pas le flux.
   - **Ouverture de l'app.** L'app lit l'état courant avec son curseur, puis ouvre le flux à partir de
     lui. Si le curseur est trop ancien, le serveur renvoie l'état complet. Un événement rejoué deux
     fois ne change rien.
   - **Connexion morte.** Un battement de cœur, sous forme de commentaire toutes les 15 à 30 s, la
     révèle.
   - **Repli.** L'interrogation au même curseur prend le relais si le flux ne se rétablit pas.
   - **Valkey reste dehors.** L'`api`, processus unique, diffuse depuis sa mémoire les captures qu'elle
     applique. Elle apprend les événements du worker (fin, neutralisation) par `LISTEN/NOTIFY` de
     PostgreSQL.
   - **Pourquoi pas WebSocket.** Les positions montent en lots HTTP par `:capture`, même app fermée, et
     le serveur décide la capture : rien de fréquent ne part de l'écran. Le WebSocket ne servirait
     qu'avec du temps réel déclenché à l'écran (duel, chat), et le passage resterait localisé, puisque
     le curseur est le même.
   - **Hébergement.** Les fonctions Vercel acceptent SSE et WebSocket : WebSocket en bêta publique
     depuis le 22 juin 2026, Python compris. Dans les deux cas, la connexion est coupée à la durée
     maximale de la fonction (300 s en Hobby, 800 s en Pro), et un état partagé externe est
     recommandé (guide « Do Vercel Functions support WebSocket connections? », mis à jour le
     1er octobre 2026). Le flux poussé ramène donc, en fonctions, un bus externe et des reconnexions
     périodiques ; sur un serveur unique, il n'en faut pas.
2. **Le plugin Kotlin `:capture`** est le seul émetteur des lots et le seul détenteur du refresh token.
   Pas de rotation au MVP.
3. **Aucune notification système au MVP, à condition que le push reste ajoutable**, par exemple pour
   relancer le joueur. Rien ne s'affiche dans le volet Android : ni push, ni notification locale à
   `ends_at`. Le joueur voit le classement en ouvrant l'app.
   - **Dans le jeu, tout reste** : bulles du type « vous avez volé », pop-ups, flux d'activité. Ce sont
     des messages de l'interface (spec UX, étude 03), pas des notifications.
   - **Seule exception** : la notification permanente du service de premier plan de `:capture`,
     imposée par Android, et avec elle la demande `POST_NOTIFICATIONS` sur Android 13 et plus.
   - FCM, Firebase et les préférences par catégorie sortent. La porte reste ouverte sans rien ajouter
     au MVP : le plugin Kotlin gère déjà un canal de notification ; côté serveur, le push lira les
     événements déjà écrits dans `game_event` ; le jeton d'appareil se rangera dans une table liée au
     compte, comme `auth_identity`, avec les préférences par catégorie (C §12.6).
4. **Route `tk.` gardée.** La carte s'initialise après le jeton, la télémétrie de position est coupée,
   le cache est en mémoire seule.
5. **Les valeurs du §2.** Pas de délai de grâce après `ends_at`. **Suppression de compte** : pseudo,
   `sub` Google et jetons de session effacés aussitôt ; captures gardées au journal, anonymes, pour
   que les scores des autres restent justes ; la purge à 30 jours ne traite plus que le reste.
6. **Les retraits du §4** et la définition de « MVP fini » en sept critères. **Sentry revient dans
   l'app** : SDK pour Unity, plan Developer gratuit, déjà utilisé côté serveur. Conditions :
   - diagnostics déclarés dans le formulaire Data safety et dans la politique de confidentialité ;
   - données personnelles retirées avant envoi : aucune coordonnée GPS, ni dans les erreurs ni dans les
     fils d'événements (C §15), et pas de capture d'écran jointe, puisque la carte montre la position ;
   - plantages du processus `:capture` vérifiés à l'intégration (question 5).
7. **AAB construit en local, SDK Mapbox hors du dépôt public.** La CI ne construit que le backend.

## Contradictions avec les documents de référence (fichier et §)

- **Facturation Mapbox, en tête.** Pour le SDK Unity, le prix est sur devis ; aucun prix ni palier
  gratuit n'est publié. Sources consultées le 4 décembre 2026 :
  - https://docs.mapbox.com/unity/maps/guides/pricing/ : « contact Mapbox Sales » ;
  - https://docs.mapbox.com/accounts/guides/pricing/ : « Maps SDK for Unity MAUs », dans la section
    sur les anciennes versions des SDK ;
  - https://www.mapbox.com/pricing : aucune section Unity.

  Ce constat contredit `04-chiffrage.md` §4, `01-cadrage.md` §16 et l'étude 01, paragraphe « Prix ».
  Celle-ci supposait une facturation à la tuile, avec 200 000 tuiles gratuites, ce qu'aucune page lue
  ne mentionne pour Unity.
- **`01-cadrage.md`** : §13.0 et §13.8 (Valkey, ETag « dès le jour 1 ») ; §12.1
  (rotation du refresh) ; §14.2 (FCM) ; §12.6 (préférences par catégorie) ; §14.1 (force update à
  deux niveaux, publication par la CI à chaque tag) ; §13.11 (préproduction) ; §13.10 (Strix, matrice
  d'accès, port 22 ouvert aux IP de la CI alors que les runners GitHub n'ont pas d'IP fixe) ; §7.1,
  §13.6 et §12.4 (agrégation par parents, pagination) ; §11.3 et §11.5 (entrées du flux) ; §15
  (historique) ; §3 (« i18n complète »).
- **`02-specification-ux.md`** : §11.1 (push FCM ; le rang n'est donné qu'avec du réseau) ; §11.2
  (bandeau de version recommandée) ; §8.2 (historique) ; §13.4 (pagination).

## Questions restées ouvertes

1. **Mapbox** : l'unité et le prix, un éventuel minimum, le comptage avec un `tk.`, notre lecture des
   §2.9.1 et §2.9.2, et le droit de mettre le SDK dans un dépôt public. Si le contrat le permet, un
   `pk.` servi par l'api remplacerait la source de tuiles maison (avis `technical-director`).
2. **Hébergement** : l'option Vercel et Neon est à instruire dans l'ADR backend, en tenant compte du
   flux SSE (décision 1). Elle rouvre l'hypothèse de l'état en mémoire (§1).
3. **Le client SSE en C#** : le comportement de `DownloadHandlerScript` sous Android et IL2CPP
   (morceaux coupés, coupure au passage en arrière-plan) n'a pas été vérifié. À prototyper.
4. **Les entrées du flux d'activité** : chantier 6 bis.
5. **Plantages de `:capture`** : le SDK Sentry, initialisé dans le processus Unity, remonte-t-il ceux
   du plugin Kotlin, qui tourne dans un processus séparé ? À vérifier à l'intégration (décision 6).

*Sources publiques consultées le 4 décembre 2026 : docs Mapbox (tarifs Unity et comptes), tarifs
Scaleway, aide Google Play (Data safety, suppression de compte, localisation en arrière-plan, service
de premier plan, 12 testeurs), documentation Sentry pour Unity (prise en charge native). La question
Data safety sur la piste interne est close : formulaire rempli dès maintenant (§4).*
