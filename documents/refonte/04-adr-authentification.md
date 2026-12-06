# 04 ter — Authentification et sessions : ADR proposés

5 décembre 2026. L'étude 04 (statuée) renvoie « les détails à l'ADR ». Aucun des sept ADR de
l'hébergement ne traite l'authentification. Ce dossier comble ce manque, en cinq brouillons proposés
ce jour-là : `documents/adr/backend-08` à `backend-12`, acceptés le 7 décembre 2026, `backend-11` sous
réserve du contrat Mapbox.

Ce qui a été vérifié à la source officielle le 5 décembre 2026 :
- **Google** : vérification du jeton, définition de `sub`, nonce de Credential Manager, Google
  Identity Services ;
- **Android** : Keystore, Auto Backup, services liés ;
- **Google Play** : exigences de suppression de compte ;
- **PyJWT**, lu par context7 ;
- **les clés publiques de Google**, mesurées par `curl`.

Rien n'est commité. Aucun identifiant OAuth ni aucun secret n'a été créé.

| # | Point | Décision | Voie | ADR |
|---|---|---|---|---|
| 1 | Jeton Google | PyJWT ; clés en cache 1 h, relues sur `kid` inconnu ; sept contrôles ; nonce émis par le serveur ; on ne garde que `sub` | T | 08 |
| 2 | Session | Accès : JWT HS256 de 15 min, plus une lecture de la session. Rafraîchissement : opaque, empreinte SHA-256, 90 jours glissants, sans rotation, révocable. Une session vivante par compte | T ; V tranchée | 09 |
| 3 | Tables | `account`, `pseudo_claim`, `auth_identity`, `auth_session` ; pseudo immuable par déclencheur, jamais libéré par empreinte | T ; C tranchée | 10 |
| 4 | Routes | Neuf routes, codes d'erreur, débits de l'étude 04 | T | 09 |
| 5 | Deux processus | `:capture` obtient et garde le rafraîchissement ; le C# n'a que l'accès ; relais `Messenger` ; relance sans perte | T | 11 |
| 6 | Session perdue | Six causes subies ; bandeau, et notification gardée app fermée ; côté serveur, une ligne de journal, Sentry et le compte des sessions | T ; V tranchée | 09, 11 |
| 7 | Suppression | Un service en une transaction ; dans l'app, et sur une page web connectée à Google | T | 10 |
| 8 | Menaces | 14 menaces : 7 retenues, 2 réduites, 5 acceptées | T | 12 |
| 9 | Tests | Clé RSA locale, onze formes refusées, aucune porte dérobée ; Credential Manager et surcouches sur appareil | T | 12 |
| 10 | Effets | Stories 26 et 33 réécrites, 7 précisées, 3 inchangées ; 6 issues retouchées, 3 inchangées | T | 12 |

## Décisions

1. **[T] Le serveur vérifie lui-même le jeton Google.**
   - Bibliothèque : PyJWT. Une instance de `PyJWKClient` garde les clés 1 h ; le `max-age` mesuré
     était de 5 h 08.
   - Contrôles : signature RS256, `aud` égal au client Web, `iss`, `exp`, `iat`, `sub`, et un nonce
     à usage unique émis par l'api.
   - La vérification tourne hors de la boucle asynchrone. On ne garde que `sub`.
2. **[T] Le jeton d'accès est un JWT, vérifié puis confirmé par la lecture de sa session.**
   - Révocation, bannissement et suppression prennent effet dès la requête suivante.
   - Pour tourner la clé, on la change et on redémarre.
3. **[T] Le jeton de rafraîchissement est opaque, et le serveur n'en garde que l'empreinte.**
   - Il expire 90 jours après son dernier usage : sans rotation, une échéance fixe ferait
     reconnecter un joueur actif en pleine partie.
   - Six garde-fous compensent l'absence de rotation (ADR 09, décision 3). Le cas qu'elle seule
     aurait vu, un voleur qui se sert du jeton en même temps que le joueur, est un risque accepté.
4. **[V, tranché par le mainteneur le 5 décembre 2026] Une session vivante par compte** : une
   nouvelle connexion ferme la précédente.
5. **[T] `:capture` obtient le premier jeton et appelle seul les routes `/v1/auth/*`.**
   - Le jeton Google ne traverse qu'un IPC, en Kotlin.
   - Le C# ne détient que le jeton d'accès, en mémoire.
6. **[T ; V tranché le 5 décembre 2026 pour la notification] La session perdue est signalée des
   deux côtés.**
   - **Côté téléphone** : seul un 401 ou un 403 du rafraîchissement met fin à une session, jamais
     un 429, un 5xx ou une coupure réseau. Le joueur voit un bandeau, et, app fermée, la
     notification permanente reste affichée, avec un nouvel état. Cela précise la décision 3 de
     l'étude 04 : c'est la même notification, qui survit au service.
   - **Côté serveur** : une ligne de journal à chaque refus, et un événement Sentry quand la session
     tombe pendant une partie. Le critère « personne ne s'est reconnecté » se compte en sessions.
7. **[T] La suppression efface tout de suite le compte, le `sub`, les sessions et les positions.**
   - Les captures restent, anonymes ; l'empreinte du pseudo reste.
   - **La page web se connecte à Google.** Une demande par e-mail ne prouverait pas qu'on possède
     le compte, puisque le serveur ne garde aucune adresse. Cela corrige l'ADR backend-06
     (décision 4) : Google Play exige qu'on puisse **demander** la suppression depuis la page, pas
     seulement en lire le chemin.

## Contradictions avec les documents de référence (fichier et §)

1. **`01-cadrage.md` §12.1, rang 1 : la rotation.** Déjà relevée par l'étude 04 ; la décision du
   mainteneur l'emporte.
   - Avant : « jeton de rafraîchissement long (90 jours) avec **rotation et détection de
     réutilisation** ».
   - Après : sans rotation, expiration glissante, révocable en base (étude 04, décision 2 ;
     ADR 09).
   - Cascade : PRD #4, story 26, « Décisions d'implémentation » et « Décisions de test ».
2. **`01-cadrage.md` §12.2 et §12.3, rang 1 : la suppression différée.** L'étude 04 ne l'avait pas
   relevée. La décision du mainteneur l'emporte (étude 04, décision 5).
   - Avant : « Soft-delete + purge différée : […] 4. Compte désactivé immédiatement 5. Purge
     complète à 30 jours ».
   - Après : « pseudo, `sub` Google et jetons de session effacés aussitôt » ; le compte est
     supprimé dans la même transaction (ADR 10).
   - Cascade : `02-specification-ux.md` §8.3, rang 2 (« toutes tes données sont effacées sous
     30 jours ») ; PRD #4, story 33.
3. **`01-cadrage.md` §12.1, rang 1 : les noms.** Le mainteneur a choisi la sortie 2 le 5 décembre
   2026 : le chantier 9 amende le §12.1.
   - Avant : « table `auth_identity` (`provider`, `provider_user_id`, `user_id`), et non un
     `google_id` collé sur la table `user` ».
   - Après : la table `account` et la clé `account_id`, comme dans l'ADR backend-03. `user` est un
     mot réservé de PostgreSQL.
   - Sorties : (1a) garder `user_id` comme nom de la clé qui pointe vers `account` : deux noms
     pour une même chose. (1b) Sans objet : l'effet est le nom lui-même. (2) Amender le §12.1 :
     recommandé.
4. **`02-specification-ux.md` §8, rang 2 : la session morte sous un service actif.**
   - Avant : « laisse un service actif avec une session morte — un état qu'il faut soit gérer par
     du code défensif, soit rendre impossible. **On le rend impossible.** »
   - Après : une session meurt aussi de l'extérieur (suppression sur le web, autre téléphone,
     bannissement, expiration, restauration). `:capture` la gère donc (ADR 11).
   - Sortie (1b) : les boutons restent retirés en partie, seule la justification est amendée.

## Questions restées ouvertes

**Aucune question de vision ne reste ouverte.** Trois questions ont été posées au mainteneur en une
fois, le 5 décembre 2026, et tranchées comme les hypothèses retenues :
- **V 1** : un compte n'est connecté que sur un téléphone à la fois. Oui.
- **V 2** : app fermée, la notification de capture reste affichée après une session perdue. Oui.
- **C 3** : le cadrage §12.1 est amendé pour `account_id`. Oui.

**À vérifier, sans décision** :
- **La notification détachée** survit à la destruction du service. Ce point n'a été lu que dans un
  résumé de la page de référence de `Service`.
- **Le déchiffrement juste après `BOOT_COMPLETED`**, téléphone verrouillé.
- **L'absence de l'en-tête `Authorization`** dans les fils d'événements du SDK Sentry pour Unity.
- **L'empreinte de Play App Signing** : le guide parle de « seconde empreinte au client Android ».
  Qu'un client Android en accepte deux n'est pas vérifié ; il en faudra peut-être un second.
- **Pour la page web** : l'origine `https://arpendo.fr` sur le client Web, la liste de la politique
  de sécurité du contenu de Google Identity Services, et la vérification de marque.
