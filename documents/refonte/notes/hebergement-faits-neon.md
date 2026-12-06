# Faits Neon (sources officielles) — consultés le 04/12/2026

Convention : `(URL, consulté le 04/12/2026)`. « Non trouvé » = absent de la doc officielle consultée. Aucune recommandation. Note : les pages sont lues via un outil de résumé ; les chiffres sont à recouper à la source avant décision.

## 1. Paliers

Trois paliers : Free, Launch, Scale. Pas de palier « Business » (c'est un niveau de support sur Scale). (https://neon.com/pricing, 04/12/2026)

| | Free | Launch | Scale |
|---|---|---|---|
| Minimum mensuel | 0 $ | aucun (usage) | aucun (usage) |
| Calcul | 100 CU-h/projet incluses | 0,106 $/CU-h | 0,222 $/CU-h |
| Autoscaling max | 2 CU (8 Go) | 16 CU (64 Go) | 16 CU, ou fixe jusqu'à 56 CU |
| Stockage | 1 Go/projet, 20 Go au total | 0,35 $/Go-mois | 0,35 $/Go-mois |
| Historique (restauration instantanée) | 6 h, plafonné à 1 Go | 0,20 $/Go-mois | 0,20 $/Go-mois |
| Instantanés planifiés | non | 0,09 $/Go-mois | 0,09 $/Go-mois |
| Projets | 100 | 100 | 1 000 (relevable sur demande) |
| Branches/projet | 10 | 10 (+1,50 $/branche-mois) | 25 (+1,50 $/branche-mois) |
| Sortant public | 5 Go/projet | 500 Go/projet puis 0,09 $/Go | idem |
| Réseau privé | non | non | 0,01 $/Go |
(https://neon.com/pricing ; https://neon.com/docs/introduction/plans, 04/12/2026)

- Les paliers payants facturent à l'heure, en fin de mois ; factures sous 0,50 $ non encaissées. (https://neon.com/pricing, 04/12/2026)
- Free, dépassement : le calcul est suspendu jusqu'à la période suivante (ou mise à niveau) si les 100 CU-h ou 5 Go de sortant sont atteints ; au-delà de 1 Go/projet ou 20 Go au total les écritures échouent (lectures OK) ; à 10 branches la création échoue. Aucune donnée n'est supprimée. Pas d'instantané planifié, pas de restauration instantanée payante, pas de branches protégées. (https://neon.com/docs/introduction/plans, 04/12/2026)
- Launch : pas d'export métriques/logs, pas d'IP Allow, pas de réseau privé, pas de SLA ; support de facturation seulement. Scale : IP Allow, réseau privé, export, SLA. (https://neon.com/pricing, 04/12/2026)
- Usage commercial au gratuit : non trouvé dans la doc officielle consultée (les CGU n'ont pas été lues). La doc décrit Free comme destiné aux prototypes et petits projets ; la liste de contrôle de production le déconseille pour les charges de production exigeant une disponibilité ininterrompue. (https://neon.com/docs/introduction/plans ; https://neon.com/docs/get-started/production-checklist, 04/12/2026 — le second via résultat de recherche, non lu en entier)
- Neon a baissé ses prix depuis l'annonce Databricks (Launch 0,14 → 0,106 $/CU-h ; Scale 0,26 → 0,222). (https://neon.com/faqs/neon-pricing-since-databricks-acquisition, 04/12/2026)

## 2. Régions

Régions actives, toutes AWS : us-east-1 (Virginie), us-east-2 (Ohio), us-west-2 (Oregon), **eu-central-1 (Francfort)**, **eu-west-2 (Londres)**, ap-southeast-1 (Singapour), ap-southeast-2 (Sydney), sa-east-1 (São Paulo). Azure déprécié (plus de création). Pas de Paris. (https://neon.com/docs/introduction/regions, 04/12/2026)
- Choix de région au palier gratuit : non trouvé (la page dit pouvoir créer un projet dans n'importe quelle région listée, sans mention de restriction par palier). (même URL, 04/12/2026)
- Un projet vit dans une seule région choisie à la création, fixe ensuite ; changer = nouveau projet et migration (d'après un résumé de recherche de https://neon.com/docs/introduction/regions, 04/12/2026).

## 3. Mise en veille (scale to zero)

- Défaut : 5 min d'inactivité (300 s). Free : non désactivable. Launch : désactivable. Scale : réglable de 1 min à 7 jours, ou toujours actif. Ne s'applique qu'aux calculs ≤ 16 CU. (https://neon.com/docs/introduction/scale-to-zero ; https://neon.com/docs/connect/connection-latency ; https://neon.com/pricing, 04/12/2026)
- Latence de réveil : « quelques centaines de millisecondes » typiquement, hors distance réseau. (https://neon.com/docs/connect/connection-latency, 04/12/2026)
- La doc recommande d'allonger les délais de connexion client et de prévoir des reprises avec recul exponentiel. (même URL, 04/12/2026)
- `LISTEN` : une connexion `LISTEN` ouverte mais inactive ne compte pas comme activité ; la suspension coupe alors la connexion « silencieusement ». La doc dit que LISTEN/NOTIFY ne doit tourner que sur un calcul toujours actif (scale to zero désactivé, « réglage de palier payant ») et sur l'URL non poolée. (https://neon.com/docs/compute/functions/websockets, 04/12/2026 — page sur les Neon Functions, mais énonce la règle générale)
- Seule exception documentée à la suspension : un abonné de réplication logique connecté maintient le calcul actif. (https://neon.com/docs/introduction/scale-to-zero, 04/12/2026)
- `pg_cron` ne tourne que calcul actif. (https://neon.com/docs/extensions/pg-extensions, 04/12/2026)

## 4. Pooling

- PgBouncer, mode **transaction**. max_client_conn 10 000 ; default_pool_size = 90 % de max_connections (par utilisateur et par base) ; max_prepared_statements 1 000 ; query_wait_timeout 120 s ; non modifiables sauf demande au support. (https://neon.com/docs/connect/connection-pooling, 04/12/2026)
- max_connections selon le calcul : 0,25 CU = 112 ; 0,5 = 225 ; 1 = 450 ; 2 = 901 ; 3 = 1351 ; 4 = 1802 ; 5 = 2253 ; 6 = 2703 ; 7 = 3154 ; 8 = 3604 ; 9–56 CU = 4000 (plafond). 7 connexions réservées au superutilisateur Neon. Connexion directe limitée à max_connections (erreur « remaining connection slots are reserved »). (même URL, 04/12/2026)
- **LISTEN/NOTIFY à travers le pooler : non pris en charge** ; connexion directe requise. (même URL, 04/12/2026)
- Verrous consultatifs **de session** : non pris en charge via le pooler. Verrous **de transaction** (`pg_advisory_xact_lock`) : non mentionnés, ni pris en charge ni exclus, dans la doc consultée (non trouvé). (même URL, 04/12/2026)
- Instructions préparées : protocole (niveau pilote) pris en charge (PgBouncer ≥ 1.22.0) ; `PREPARE`/`EXECUTE`/`DEALLOCATE` SQL non pris en charge. Aussi non pris en charge en mode transaction : `SET`/`RESET`, `WITH HOLD CURSOR`, tables temporaires `PRESERVE`/`DELETE ROWS`, `LOAD`. (même URL, 04/12/2026)
- Connexion poolée = nom d'hôte avec `-pooler` ; directe = bascule désactivée, port 5432. (https://neon.com/docs/connect/connect-from-any-app, 04/12/2026)

## 5. Pilote serverless

- `@neondatabase/serverless` : pilote JS/TS qui interroge Neon par HTTP (`neon()`, requêtes isolées ou transactions non interactives) ou WebSocket (`Pool`/`Client`, sessions, transactions interactives, compatibilité `pg`), pour environnements serverless/edge sans TCP. Node ≥ 19. En edge, une connexion WebSocket ne survit pas à une requête. (https://neon.com/docs/serverless/serverless-driver, 04/12/2026)
- Client Python (asyncpg, psycopg v3) : **non trouvé** dans la doc officielle (la page de connexion n'illustre que psycopg2 et dit que « tout client Postgres fonctionne » ; elle décrit le pilote serverless pour les environnements sans TCP). Aucune recommandation spécifique pour serveur durable. (https://neon.com/docs/connect/connect-from-any-app, 04/12/2026)

## 6. Restauration à un instant donné

- Fenêtre d'historique : Free 6 h (max, plafond 1 Go d'historique) ; Launch défaut 1 j, max 7 j ; Scale défaut 1 j, max 30 j. Réglage par projet (API `history_retention_seconds`), valable pour toutes les branches ; 0 désactive la restauration instantanée. Coût paliers payants 0,20 $/Go-mois. (https://neon.com/docs/postgres/backup-restore/history-window, 04/12/2026)
- Restauration instantanée : vers un horodatage ou un LSN, « à la milliseconde » ; sur branche racine ou enfant ; écrase toute la chronologie (toutes les bases de la branche) ; une branche de secours `{branche}_old_{horodatage}` est créée (compte dans le total de branches, stockage facturé) ; connexions interrompues quelques secondes. Time Travel Assist pour requêtes en lecture seule dans le passé. Non prise en charge sur une branche créée par restauration d'instantané. (https://neon.com/docs/introduction/branch-restore, 04/12/2026)
- Instantanés : manuels 1 (Free) / 100 (payants) ; planifiés payants seulement (0,09 $/Go-mois). Fréquence et rétention des planifiés : non trouvé dans les pages lues. (https://neon.com/pricing ; https://neon.com/docs/introduction/plans, 04/12/2026)
- Sauvegardes hors Neon (pg_dump) : mentionné comme sujet séparé, non lu.

## 7. Versions et extensions

- PostgreSQL 14, 15, 16, 17, 18, 19 ; nouvelles bases créées via Vercel : Postgres 18. (https://neon.com/docs/extensions/pg-extensions ; https://neon.com/docs/guides/vercel-managed-integration, 04/12/2026)
- PostGIS : 3.3.10 (PG14–16), 3.5.7 (PG17), 3.6.4 (PG18), 3.7.0 (PG19).
- h3 et h3_postgis : 4.1.3 (PG14–17), 4.2.3 (PG18), **non pris en charge PG19** ; installer `postgis` puis `CREATE EXTENSION h3_postgis CASCADE;` (h3_postgis requiert postgis et postgis_raster). (https://neon.com/docs/extensions/pg-extensions, 04/12/2026)

## 8. Intégration Vercel

- Intégration « gérée par Vercel » : facturation entièrement sur la facture Vercel ; plan choisi à l'installation (« Installation Plan »), commun à toutes les bases de l'installation. Variante « gérée par Neon » : facturation Neon, pour qui a déjà un compte. Les deux ne cohabitent pas dans un même projet Vercel. (https://neon.com/docs/guides/vercel-managed-integration ; https://neon.com/docs/guides/vercel-postgres-transition-guide, 04/12/2026)
- Branche par déploiement de prévisualisation : option « Preview » ; une branche Neon copy-on-write `preview/<branche-git>` réutilisée aux déploiements suivants, avec son propre calcul ; suppression avec le déploiement (6 mois par défaut). (https://neon.com/docs/guides/vercel-managed-integration, 04/12/2026)
- Variables injectées : `DATABASE_URL` (poolée), `DATABASE_URL_UNPOOLED` (directe), `PG*`, `POSTGRES_*` (compatibilité). (même URL, 04/12/2026)
- Limites de la version gérée par Vercel : pas de `neon login` (clé API), pas de transfert de projet, pas de choix de version, rôles Admin/Membre hérités ; passer à la facturation Neon = copie des données. (même URL, 04/12/2026)
- Vercel Postgres : déprécié ; on ne peut pas installer l'intégration si on l'utilise (contacter Vercel). La page nomme l'offre « Lakebase Postgres » (« Neon Postgres Native Integration »). Migration sans interruption annoncée par Vercel, facture Vercel Marketplace distincte (résumé de recherche, non confirmé à la source : https://vercel.com/changelog/neon-now-available-on-vercel-marketplace, 04/12/2026).

## 9. RGPD

- Rachat : Neon a rejoint Databricks en 2025 ; l'architecture est la base de « Lakebase Postgres », exécutée chez Neon et chez Databricks. La page ne dit pas si Neon reste un produit autonome ni ne donne de calendrier ; aucun terme contractuel. (https://neon.com/docs/introduction/neon-and-lakebase, 04/12/2026) Neon dit tourner sur l'infrastructure mondiale de Databricks et garder sa propre page de prix. (https://neon.com/faqs/neon-pricing-since-databricks-acquisition, 04/12/2026)
- DPA : annexe spécifique (https://neon.com/dpa) qui renvoie à un DPA distinct ; elle nomme Grafana Labs (États-Unis, « services d'infrastructure ») et renvoie à la liste de sous-traitants Databricks. Mécanisme de transfert (CCT, DPF), rôles responsable/sous-traitant, lieu des sauvegardes et journaux : non indiqués dans cette page (04/12/2026). Le PDF https://neon.com/pdf/DPA.pdf, d'après un résumé de recherche, prévoit des transferts possibles vers les États-Unis (Neon, Inc.) et des clauses contractuelles types ; le blog RGPD cite le Data Privacy Framework (non lus en entier).
- Sous-traitants : https://neon.com/subprocessors redirige vers la liste Databricks, qui ne nomme pas Neon et liste AWS, Google, Microsoft, Oracle (lieu « choisi par le client »). Elle dit que le lieu de traitement « peut être » la région choisie, sans s'y limiter ; les « Designated Services » sont traités par zone géographique cohérente avec la région choisie. (https://www.databricks.com/legal/databricks-subprocessors, 04/12/2026)
- Lieu des données selon la région : région fixe par projet (voir 2). Sauvegardes et journaux hors région : **non trouvé**.

## 10. Limites utiles

- Free : 1 Go/projet, 20 Go au total ; 10 branches ; 100 CU-h ; 5 Go de sortant ; dépassement = suspension du calcul (CU-h, sortant) ou échec des écritures (stockage). Aucun dépassement facturé, aucune donnée supprimée. (https://neon.com/docs/introduction/plans, 04/12/2026)
- Connexions max : fonction de la taille du calcul (section 4) ; limite spécifique au palier gratuit : non trouvée. Un calcul Free va jusqu'à 2 CU (donc jusqu'à 901 selon la table, rapprochement à vérifier).
- Surveillance : rétention 1 j (Free), 3 j (Launch), 14 j (Scale). Lecture : 3 réplicas (Free), 6/branche (payants). (https://neon.com/docs/introduction/plans, 04/12/2026)
