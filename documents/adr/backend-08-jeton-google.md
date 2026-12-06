# ADR backend-08 — Vérifier le jeton d'identité Google

**Statut : Accepté** le 7 décembre 2026 · proposé le 5 décembre 2026 · voie T · authentification, point 1. Aucune question de vision.

## Contexte

- **Google seul**, ni mot de passe ni mode invité (cadrage §12.1, étude 04). La connexion se fait
  dans le processus Unity par Credential Manager. Le jeton d'identité est un JWT signé par Google :
  le serveur doit l'authentifier avant de créer ou de retrouver un compte.
- **Le guide `documents/setup/google-oauth.md`** prévoit deux clients OAuth. Le serveur valide le
  client **Web** (`aud`), sur quatre contrôles : signature, `aud`, `iss` et `exp`.
- **Google** liste ces mêmes contrôles. Il admet « a general-purpose JWT library », tout en
  recommandant sa propre bibliothèque. Il réserve `tokeninfo` au développement et au débogage.
  Il précise : « Only use Google ID token sub field as identifier for the user ».
- **Credential Manager** propose un nonce « To prevent replay attacks ». Le serveur doit vérifier
  que le nonce de la requête et celui de la réponse sont identiques.
- **Les clés publiques** sont publiées à `https://www.googleapis.com/oauth2/v3/certs`, avec
  l'avertissement « These keys are regularly rotated; examine the Cache-Control header ». Relevé
  le 5 décembre 2026 à 12 h 04 UTC : deux clés RS256 et `Cache-Control: max-age=18482`, soit
  5 h 08.
- **L'`api` est un processus asynchrone unique** (ADR 01). Un appel réseau bloquant dans la boucle
  y suspendrait tous les flux SSE.
- **`api/pyproject.toml`** ne déclare ni bibliothèque JWT ni client HTTP d'exécution (lu le
  5 décembre 2026).

## Options

1. **`google-auth`**, la bibliothèque de Google. Elle ajoute une pile HTTP synchrone de plus et ne
   sert à rien d'autre dans l'api.
2. **PyJWT[crypto] 2.15**.
   - `PyJWKClient` garde le jeu de clés en cache pendant `lifespan` secondes. Si le `kid` est
     inconnu, il relit les clés, au plus une fois toutes les 30 s (`cooldown_duration`). Il passe
     par `urllib`, de la bibliothèque standard.
   - `jwt.decode` vérifie `aud`, `iss`, `exp` et les revendications requises.
   - La même bibliothèque signe les jetons d'accès de l'ADR 09.
3. **`tokeninfo`** : exclu, puisque Google le réserve au débogage.

Le nonce se vérifie à la main avec l'une ou l'autre bibliothèque.

## Décision

1. **[T] PyJWT[crypto], option 2.** Une seule dépendance couvre deux usages.
2. **[T] Les clés.**
   - Une instance de `PyJWKClient("https://www.googleapis.com/oauth2/v3/certs", lifespan=3600,
     timeout=5)` sert pendant toute la vie du processus.
   - Une heure de cache reste sous le `max-age` relevé. Un `kid` inconnu déclenche une relecture :
     une rotation de clés est suivie sans attendre la fin du cache.
   - La lecture est bloquante. La vérification tourne donc dans le pool de fils
     (`run_in_threadpool`), jamais dans la boucle.
3. **[T] Sept contrôles, tous bloquants.** `jwt.decode` impose
   `options={"require": ["exp", "iat", "iss", "aud", "sub", "nonce"], "strict_aud": True}`.

   | # | Contrôle | Règle |
   |---|---|---|
   | 1 | Signature | Clé du `kid` ; `algorithms=["RS256"]`, donc `none` et `HS256` sont refusés |
   | 2 | `aud` | Égal à `GOOGLE_WEB_CLIENT_ID`, chaîne exacte |
   | 3 | `iss` | `https://accounts.google.com` ou `accounts.google.com` |
   | 4 | `exp` | Non dépassé, avec 30 s de tolérance d'horloge |
   | 5 | `iat` | Présent |
   | 6 | `sub` | De 1 à 255 caractères ASCII (Google : « Maximum length of 255 case-sensitive ASCII ») |
   | 7 | `nonce` | Émis par ce processus il y a moins de 10 min, jamais consommé. Il est consommé ici |

   - **Une seule erreur pour le client** : `401 id_token_invalide`. La raison va au journal du
     serveur, jamais le jeton.
   - **Non lus** : `azp`, `email_verified` et `hd`. Google ne les exige pas pour cet usage, et
     l'adresse n'est pas utilisée.
4. **[T] Le serveur émet le nonce.**
   - `POST /v1/auth/nonce` rend 32 octets aléatoires (`secrets.token_urlsafe(32)`).
   - La valeur est gardée en mémoire 10 min, sert une seule fois, et 10 000 valeurs au plus
     attendent en même temps.
   - Hypothèse de processus unique, la même que pour les compteurs de débit (ADR 01).
   - Un redémarrage de l'api entre le nonce et la connexion fait échouer cette connexion ; le
     client la relance.
5. **[T] De l'identité Google, on garde `sub`, et rien d'autre.** Ni adresse, ni nom, ni photo.
   Il est rangé dans `auth_identity` (ADR 10).
6. **[T] Un seul vérificateur, deux entrées.** La page web de suppression (ADR 10) présente un
   jeton émis par Google Identity Services pour le même client Web. Elle obtient son nonce par la
   même route.

## Conséquences

- **`pyjwt[crypto]` devient une dépendance d'exécution**, et tire `cryptography`.
- **`GOOGLE_WEB_CLIENT_ID` entre dans `Settings` et `.env.example`.** Ce n'est pas un secret, il
  est lisible dans l'APK. Il ne s'écrit pas dans le dépôt pour autant.
- **Une panne de Google empêche une nouvelle connexion**, puisqu'il faut alors Google et ses clés.
  Elle n'empêche jamais un rafraîchissement, qui ne passe pas par Google (ADR 09).
- **Les tests se passent de Google.** Le vérificateur reçoit sa source de clés en paramètre, et les
  tests lui donnent une clé RSA locale (ADR 12).

## Sources (lues le 5 décembre 2026, sans date de mise à jour affichée)

- Google, « Verify the Google ID token on your server side » :
  https://developers.google.com/identity/gsi/web/guides/verify-google-id-token.
- Google, OpenID Connect (définition de `sub`) :
  https://developers.google.com/identity/openid-connect/openid-connect.
- Android, mise en œuvre de Sign in with Google avec Credential Manager (`setNonce`,
  `setServerClientId(WEB_CLIENT_ID)`, validation du nonce par le serveur) :
  https://developer.android.com/identity/sign-in/credential-manager-siwg-implementation.
- Clés publiques : `curl -sD - https://www.googleapis.com/oauth2/v3/certs`, mesuré le 5 décembre
  2026 à 12 h 04 UTC.
- PyJWT 2.15.1 (PyPI, publiée le 28 septembre 2026). Lus par context7 : `jwt/jwks_client.py`
  (`lifespan` à 300 s par défaut, `cooldown_duration` à 30 s, `timeout` à 30 s, `urllib`),
  `jwt/api_jwt.py` (`strict_aud`, `issuer` en liste) et `docs/usage.rst` (`require`, longueur
  minimale des clés).
- `documents/setup/google-oauth.md` §5 ; cadrage §12.1 et §13.8 (« Clés publiques Google (JWKS) |
  TTL obligatoire »).
