# ADR backend-09 — Sessions, révocation et contrat des routes

**Statut : Accepté** le 7 décembre 2026 · proposé le 5 décembre 2026 · voie T, sauf la session unique par compte (V, tranchée
par le mainteneur le 5 décembre 2026) · authentification, points 2, 4 et 6 (côté serveur).

## Contexte

- **Étude 04, décision 2 (statuée).** `:capture` est le seul détenteur du jeton de rafraîchissement,
  chiffré par une clé AES du Keystore. Le C# ne reçoit qu'un jeton d'accès de 15 min. Le
  rafraîchissement vaut 90 jours, **sans rotation**, et reste révocable en base.
- **Étude 04 §2, débits.** Rafraîchissement : 20 par heure et par compte. Connexion : 20 par minute
  et par IP. Un refus se fait en 429 avec `Retry-After`, que le client ne compte pas comme une
  coupure.
- **Étude 04 §4.** Le critère 4 de « MVP fini » est « personne ne s'est reconnecté ». Le risque
  nommé est la « session perdue sans bruit ».
- **Cadrage.** Le `status` du compte (`active` ou `banned`) est vérifié à l'authentification
  (§12.6). La session est révoquée à la déconnexion et à la suppression (§12.1).
- **Étude 04 §2, une trajectoire par joueur.** Plafond de 25 km/h sur 30 s, et « un point antérieur
  au dernier accepté du joueur est ignoré ». Deux téléphones qui capturent pour un même compte
  produisent des positions qui se contredisent.
- **Conventions de l'api.** Les erreurs ont la forme de FastAPI, `{"detail": …}`
  (`core/rate_limit.py`). Les routes métier vivent sous `/v1` (`main.py`).

## Options pour le jeton d'accès

- **A — JWT HS256 signé par l'api**, vérifié puis complété par la lecture de sa session.
- **B — Jeton opaque**, dont l'empreinte est lue en base à chaque requête.
- **C — JWT seul, sans lecture.**

Ce que chacune coûte :
- **B** oblige à stocker un jeton toutes les 15 min par téléphone, puis à purger ces lignes. À
  chaque rafraîchissement fait par `:capture`, il invalide le jeton que tient le C#, sauf à garder
  l'ancien en plus.
- **C** laisse un compte banni ou supprimé agir encore jusqu'à 15 min.
- **A** n'a aucun de ces deux défauts. Le jeton n'est stocké nulle part, et la lecture de la session
  (par sa clé primaire) rend la révocation immédiate.

## Décision

1. **[T] Le jeton d'accès est un JWT HS256.**
   - **Revendications** : `sub` (le compte), `sid` (la session), `iat`, et `exp` = `iat` + 15 min.
   - **Vérification** : `algorithms=["HS256"]` et les quatre revendications requises. Une requête
     suit : la session n'est ni révoquée ni expirée, et le compte est `active`. Révocation,
     bannissement et suppression prennent donc effet dès la requête suivante.
   - **La clé** : 32 octets aléatoires, dans `AUTH_ACCESS_TOKEN_KEY` (un `Secret`), rangée dans le
     `.env` du serveur et dans KeePass. Avec l'option `enforce_minimum_key_length`, PyJWT refuse
     une clé de moins de 256 bits. Un jeton de contrôle est signé au démarrage : une clé trop
     courte arrête l'`api` sans que sa valeur s'imprime (règle de `Secret` dans `settings.py`).
   - **Renouveler la clé** : on la change, puis on redémarre. Tous les jetons d'accès tombent en
     401 ; le client en redemande un à `:capture`, qui rafraîchit. Aucune session n'est perdue, et
     il ne faut ni `kid` ni période à deux clés.
2. **[T] Le jeton de rafraîchissement est opaque.**
   - 32 octets aléatoires (`secrets.token_urlsafe(32)`). Le serveur n'en garde que l'empreinte
     SHA-256 : 256 bits aléatoires ne se retrouvent pas depuis leur empreinte, il ne faut donc ni
     sel ni poivre.
   - **Expiration glissante** : 90 jours après le dernier rafraîchissement. Avec une échéance fixe
     et sans rotation, un joueur actif devrait se reconnecter au 90e jour, en pleine partie. C'était
     la rotation du cadrage qui faisait glisser les 90 jours ; la colonne `last_refreshed_at` fait
     désormais ce travail.
   - **Une session vivante par compte** : une connexion révoque la précédente, avec la raison
     `replaced`. Le téléphone remplacé l'apprend à son rafraîchissement suivant, sous 15 min.
     **[V, tranché par le mainteneur le 5 décembre 2026 : un compte, un téléphone à la fois.]**
   - **Révocation** : par la raison `logout` ou `replaced`. Le bannissement passe par
     `account.status`, la suppression efface les lignes (ADR 10). Un script d'administration
     documenté révoque les sessions d'un compte (§12.6 : pas de back-office).
   - Les deux durées se règlent par `AUTH_ACCESS_TOKEN_TTL_SECONDS` (900) et
     `AUTH_REFRESH_IDLE_SECONDS` (7 776 000), pour l'essai à jetons d'une minute prévu par
     l'étude 04 §5. Le débit du rafraîchissement suit la première :
     5 × 3 600 / `AUTH_ACCESS_TOKEN_TTL_SECONDS` par heure et par compte, soit 20/h à 15 min et
     300/h pendant l'essai. C'est cinq fois le rythme d'un rafraîchissement par durée de vie.
3. **[T] Ce qui compense l'absence de rotation**, sans la rétablir :
   1. **Un seul détenteur**, `:capture`. Le jeton ne traverse aucun IPC et n'atteint jamais le C#,
      ni un journal, ni Sentry (ADR 11).
   2. **Chiffré par une clé AES-GCM du Keystore**, non exportable (« Key material never enters the
      application process »). Le fichier est dans `noBackupFilesDir`, toujours exclu des
      sauvegardes : il ne quitte pas le téléphone par une sauvegarde.
   3. **Seule l'empreinte est en base.** Une fuite de la base ou d'une archive WAL ne donne aucun
      jeton utilisable.
   4. **Une session vivante par compte.** Se reconnecter coupe un jeton volé.
   5. **Révocable** par le script d'administration. `banned` arrête tout dès la requête suivante.
   6. **Borné dans le temps** : un jeton dormant meurt à 90 jours, et le débit est de 20
      rafraîchissements par heure avec des jetons d'accès de 15 min (décision 2).

   **Ce que la rotation aurait apporté en plus** : voir un voleur qui se sert du jeton en même
   temps que le joueur. Ce cas n'est pas détecté, et le risque est accepté (ADR 12).
4. **[T] Le contrat des routes.**
   - **Corps** : du JSON, 4 Kio au plus sur les routes de cette table. Un lot de positions a sa
     propre borne, 64 Kio (ADR 03).
   - **Erreur** : `{"detail": {"code": "…"}}`. Chaque 429 porte `Retry-After`.
   - **Routes à jeton d'accès** (`Authorization: Bearer`) : elles ajoutent toutes
     `401 jeton_invalide` (signature, `exp`), les `401 session_*` du rafraîchissement et
     `403 compte_banni`.
   - **Routes de jeu** : elles ajoutent `403 pseudo_requis` tant que le pseudo n'est pas choisi.

   | Route | Entrée | Sortie | Erreurs propres | Débit |
   |---|---|---|---|---|
   | `POST /v1/auth/nonce` | — | 200 `{nonce, expires_in: 600}` | 429 | 20/min par IP |
   | `POST /v1/auth/google` | `{id_token}` | 200 `{access_token, expires_in, refresh_token, account: {id, pseudo}}` | 401 `id_token_invalide` · 403 `compte_banni` · 429 | 20/min par IP |
   | `POST /v1/auth/refresh` | `{refresh_token}` | 200 `{access_token, expires_in}` | 401 `session_inconnue` · `session_expiree` · `session_remplacee` · `session_fermee` · 403 `compte_banni` · 429 | 20/h par compte à 15 min (décision 2) |
   | `POST /v1/auth/logout` | `{refresh_token}` | 204, toujours, même pour un jeton inconnu | 429 | par IP |
   | `GET /v1/compte` | Bearer | 200 `{id, pseudo}` | communes | par IP |
   | `PUT /v1/compte/pseudo` | Bearer, `{pseudo}` | 200 `{pseudo}` | 409 `pseudo_deja_choisi` · `pseudo_indisponible` · 422 `pseudo_format` · `pseudo_refuse` | 20/h par compte |
   | `GET /v1/compte/pseudo/disponibilite?pseudo=` | Bearer | 200 `{disponible, motif}` | communes | 30/min par compte |
   | `DELETE /v1/compte` | Bearer | 204 | communes | par IP |
   | `POST /v1/compte/suppression-web` | `{id_token}` | 204 | 401 `id_token_invalide` · 404 `aucun_compte` · 429 | 20/min par IP |

   - **La première connexion crée le compte sans pseudo.** Le pseudo se pose ensuite par
     `PUT /v1/compte/pseudo`. Il ne faut ni jeton d'inscription ni second envoi du jeton Google, qui
     a déjà consommé son nonce.
   - **Où se comptent les débits.** Celui « par IP » reste dans le middleware existant. Ceux « par
     compte » sont posés par une dépendance de route, après l'authentification. Le rafraîchissement
     ne porte pas de jeton d'accès : il ne connaît son compte qu'après avoir lu la session.
5. **[T] Le flux SSE.**
   - Il s'authentifie à l'ouverture par l'en-tête `Authorization`, jamais par l'URL.
   - Il se ferme à l'`exp` du jeton qui l'a ouvert. Le client le rouvre avec un jeton neuf et
     `Last-Event-ID` : une reprise ordinaire.
   - Une session révoquée garde donc son flux 15 min au plus.
6. **[T] Ce que le serveur voit d'une session perdue.**
   - **Chaque refus de rafraîchissement écrit la ligne `auth.refresh_refuse`.** Elle porte la raison
     (`inconnue`, `expiree`, `revoquee:logout`, `revoquee:replaced`, `banni`), ainsi que la session
     et le compte quand ils sont connus. Jamais le jeton.
   - **Un événement Sentry** de niveau avertissement, « session perdue en partie », part quand le
     compte a une participation active et que la raison n'est pas une déconnexion.
   - **Le critère 4 se mesure** au nombre de sessions créées par compte depuis le début de la
     partie (`auth_session.created_at`). Une de trop, c'est une reconnexion. Les sessions révoquées
     ou expirées sont gardées 90 jours, puis purgées par la boucle horaire du `worker`.
   - **Ce que le serveur ne voit pas** : un jeton perdu sur le téléphone (fichier effacé, clé
     perdue) avant toute requête. Il le voit de biais, par une participation active sans lot
     (heure du dernier lot, ADR 03), puis par une seconde session à la reconnexion.

## Conséquences

- **Un secret de plus**, `AUTH_ACCESS_TOKEN_KEY`, à ajouter à la rotation documentée de #49.
- **Une écriture par rafraîchissement** (`last_refreshed_at`), soit environ quatre par heure et par
  téléphone actif.
- **Restaurer la base à un instant donné (ADR 03) perd les sessions créées après cet instant** :
  leurs joueurs devront se reconnecter. La procédure de restauration (#48) le dit.
- **Le nonce et les compteurs vivent en mémoire.** Un passage à plusieurs processus (ADR 01, «
  plafond du processus unique ») les mettrait en base.

## Sources

- `livrables/04-architecture-mvp.md` (statuée le 5 décembre 2026), §1, §2, §4, §5, décision 2.
- Android Keystore (« Key material never enters the application process ») :
  https://developer.android.com/privacy-and-security/keystore. Auto Backup (« no-backup
  directories » toujours exclus) : https://developer.android.com/identity/data/autobackup. Lus le
  5 décembre 2026.
- PyJWT 2.15.1, `docs/usage.rst` (validation de la longueur des clés HMAC selon la RFC 7518 §3.2),
  lu par context7 le 5 décembre 2026.
- Cadrage §12.1, §12.6 ; ADR backend-01 (processus unique), backend-03 (`player_game`,
  restauration).
