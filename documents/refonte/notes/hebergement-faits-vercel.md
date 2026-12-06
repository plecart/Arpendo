# Fiche de faits : Vercel (fonctions, planification, tarifs, RGPD)

Relevé du 04/12/2026 (sortie de `date` : Fri Dec 4 2026), sources officielles vercel.com uniquement (docs, legal). Notation : `(URL, consulté le 04/12/2026)`. Aucune recommandation. « Non trouvé » = absent de la doc officielle lue.

Abréviations d'URL : D = https://vercel.com/docs

## 1. Python

- Versions Python prises en charge : 3.12 (défaut), 3.13, 3.14. (D/functions/runtimes/python, 04/12/2026)
- Le runtime exécute des applications ASGI et WSGI. FastAPI est détecté automatiquement quand la dépendance figure dans `requirements.txt`, `pyproject.toml` ou `Pipfile` ; il faut une instance nommée `app` à un point d'entrée reconnu (`app.py`, `index.py`, `server.py`, `main.py`, `asgi.py`, ou le même nom dans `src/` ou `app/`, ou `tool.vercel.entrypoint` dans `pyproject.toml`). Pas de `vercel.json` requis. (D/frameworks/backend/fastapi ; D/functions/runtimes/python, 04/12/2026)
- Toute l'application FastAPI devient une seule Vercel Function. (D/frameworks/backend/fastapi, 04/12/2026)
- Taille max du paquet : 500 Mo non compressé pour Python (250 Mo pour les autres runtimes). « Large Functions » (bêta publique) : jusqu'à 5 Go, Python compris, sous Fluid compute. Pas d'élagage automatique en Python. (D/functions/limitations ; D/functions/runtimes/python, 04/12/2026)
- Streaming en Python : documenté. « Vercel Functions support streaming responses when using the Python runtime. » FastAPI `StreamingResponse` est cité comme moyen d'envoyer des chunks. (D/functions/runtimes/python ; D/frameworks/backend/fastapi ; D/functions/streaming-functions, 04/12/2026)
- SSE spécifiquement (en-tête `text/event-stream`, `Last-Event-ID`, battements) en Python : non trouvé dans la doc officielle lue (seul un exemple Next.js/AI SDK utilise `text/event-stream`). Pour HTTP/2, la plateforme envoie des trames PING de niveau connexion pendant qu'une réponse est inactive (cité dans le cadre de la durée étendue) ; HTTP/1.1 n'a pas d'équivalent, la doc conseille d'émettre un battement. (D/functions/configuring-functions/duration, 04/12/2026)
- Les événements de cycle de vie FastAPI (`lifespan`) fonctionnent ; le nettoyage à l'arrêt est limité à 500 ms après SIGTERM. (D/frameworks/backend/fastapi, 04/12/2026)
- Un `vercel.json` `functions` clé sur le fichier d'entrée permet de régler `maxDuration` d'une appli FastAPI. (D/frameworks/backend/fastapi, 04/12/2026)

## 2. Durée maximale

Avec Fluid compute (activé par défaut pour les nouveaux projets depuis le 23/04/2025) :

| Palier | Défaut | Maximum | Maximum étendu |
|---|---|---|---|
| Hobby | 300 s | 300 s | aucun |
| Pro | 300 s | 800 s (GA) | 1800 s (30 min), bêta |
| Enterprise | 300 s | 800 s (GA) | 1800 s, bêta |

(D/functions/limitations ; D/functions/configuring-functions/duration ; D/fluid-compute, 04/12/2026)

- Durée étendue (bêta) : Node.js 22/24/26, Bun, et `python3.12/3.13/3.14` ; au-delà de 800 s, réglage par fonction (code ou `vercel.json`), pas de défaut projet. (D/functions/configuring-functions/duration, 04/12/2026)
- Durée maximale = temps de traitement plus envoi de la réponse, « including streamed responses ». Une fonction qui dépasse sa durée est terminée par Vercel ; une 504 `FUNCTION_INVOCATION_TIMEOUT` est renvoyée. Les connexions WebSocket se ferment à la durée maximale. (D/functions/limitations ; D/functions/configuring-functions/duration ; D/functions/websockets, 04/12/2026)
- Ce qui arrive précisément à un flux déjà commencé (coupure nette, code côté client) : non trouvé en détail ; la doc dit seulement « Vercel terminates it » et que les promesses `waitUntil` non terminées sont annulées. (D/functions/configuring-functions/duration, 04/12/2026)
- Runtime Edge : réponse à commencer en 25 s, streaming jusqu'à 300 s. (D/functions/limitations, 04/12/2026)
- Pour une exécution « sans limite de durée », la doc renvoie vers Workflows. (D/functions/limitations, 04/12/2026)

## 3. Fluid compute

- Concurrence : plusieurs invocations partagent une instance (« optimized concurrency »), disponible pour Node.js et Python. (D/fluid-compute, 04/12/2026)
- Isolation : au lieu d'une microVM par invocation, plusieurs invocations peuvent partager la même instance physique (« a global state/process »). Une erreur non gérée ne plante pas les autres requêtes (décrit pour Node.js). (D/fluid-compute, 04/12/2026)
- État en mémoire d'une requête à l'autre : la doc dit que des invocations partagent un état global dans l'instance, mais ne publie aucune garantie de persistance ni d'unicité d'instance. Au contraire, pour les WebSockets : de nouvelles connexions ne sont pas garanties d'atteindre la même instance ; l'état durable, présence, compteurs, salons, pub/sub doit aller dans un magasin externe (ex. Redis). (D/functions/websockets, 04/12/2026)
- Une instance inactive est mise en pause après la fin de toutes les requêtes (ni CPU ni mémoire facturés). (D/functions/usage-and-pricing, 04/12/2026)
- Démarrage à froid : « bytecode caching » (Node.js 20+ seulement, production seulement) ; compilation automatique des `.pyc` Python au build « when space allows » ; pré-chauffage (« pre-warming ») des fonctions sur les déploiements de production. (D/fluid-compute ; D/functions/runtimes/python, 04/12/2026)
- Chiffres publiés de démarrage à froid (ms, percentiles), pour Python ou autre : non trouvé dans la doc officielle lue. Détail du pré-chauffage (fréquence, nombre d'instances) : non trouvé.
- Basculement : redondance multi-zones par défaut ; basculement multi-région : Enterprise seulement. (D/fluid-compute, 04/12/2026)

## 4. Processus durables et persistants (statut en 2026)

- Daemons : bêta publique, tous paliers. Processus longue durée à partir d'une image conteneur (Dockerfile), nombre d'instances fixé manuellement, redémarrage automatique en cas de crash. Fonctionne sur Fluid compute. Limites bêta : production seulement (pas de préproduction), pas de trafic HTTP/TCP entrant, pas d'autoscaling, pas de stockage local persistant, 50 instances max par environnement de projet, 100 daemons par projet. Instances : 1/2/4/8 Gio (1, 1, 2, 4 vCPU). Quotas Hobby : 5 h de CPU actif et 420 Go-h de mémoire provisionnée par mois (une instance de 2 Gio en continu atteint 420 Go-h en environ 9 jours ; à l'atteinte, daemons arrêtés jusqu'au 1er du mois suivant UTC). Pro : 16 vCPU et 32 Gio simultanés, facturé en CPU actif + mémoire provisionnée. Python : via image Docker (exemple Python dans la doc). Région : configurée par région dans `instances`. (D/daemons ; D/daemons/limits, 04/12/2026)
- Services : bêta, tous paliers. Plusieurs backends/frontends dans un même projet (ex. Next.js + FastAPI), routage par réécritures. Ce sont des charges « répondant à des requêtes » ; pour les travailleurs continus la doc renvoie aux Daemons. Facturés comme des Functions (CPU actif, mémoire, invocations) plus « Service Requests » (1 M inclus en Hobby ; 0,60 $ / M à cdg1, 0,65 $ / M à fra1). (D/services ; D/services/pricing ; D/pricing/regional-pricing/cdg1 et /fra1, 04/12/2026)
- Sandbox : microVM Linux isolées (Firecracker) pour code non fiable/agents ; SDK Python existe. Durée max de session : Hobby 45 min, Pro et Enterprise 24 h ; défaut de timeout 5 min ; sandboxes « persistantes » (reprise d'état). Hobby : 10 sandbox concurrentes, 5 h CPU actif, 420 Go-h ; Pro : 0,128 $/h CPU actif, 0,0212 $/Go-h (iad1). Le statut GA/bêta n'est pas annoncé sur la page lue. (D/sandbox ; D/sandbox/pricing, 04/12/2026)
- Queues : bêta, tous paliers. Journal durable, livraison « at-least-once », reprises automatiques. TTL 60 s à 7 jours (défaut 24 h) ; délai avant visibilité jusqu'à 7 jours (plafonné au TTL) ; clé d'idempotence (compte double) ; message max 100 Mo. Hobby : 1 M d'opérations incluses ; fra1 0,78 $ / M opérations, cdg1 0,72 $ / M. SDK Python (`vercel-queue`) existe. (D/queues ; D/queues/pricing ; D/pricing/regional-pricing/fra1 et /cdg1, 04/12/2026)
- Workflows : produit géré, sommeil durable (`sleep('7 days')`), crochets d'attente d'événements. Pas de limite de durée d'un run ni de `sleep()`. Aucun calcul consommé pendant le sommeil. « Sleep until a specific date » : la doc Vercel renvoie à la référence de `sleep()` du Workflow SDK (workflow-sdk.dev) ; non lu en détail, donc non vérifié ici. Python : en bêta (paquet `vercel-workflow`) ; JS/TS : pas de mention « bêta » sur la page produit. Tarifs : 50 000 événements/mois et 1 Go écrit inclus en Hobby ; au-delà 0,02 $ / 1 000 événements, 0,50 $ / Go écrit, 0,50 $ / Go-mois conservé (non disponible en Hobby). Limites : 25 000 événements et 10 000 étapes par run (runtime Node.js par défaut), charge 50 Mo, rejeu 240 s max. Chaque étape reste soumise à la durée max des Functions. Les runs restent épinglés à la région de départ (multi-région à partir de `workflow` 5.0.0-beta.33). (D/workflows ; D/workflows/concepts ; D/workflows/pricing, 04/12/2026)
- Schedules : voir §5.
- WebSockets : voir §9.

## 5. Tâches planifiées

### 5.1 Cron Jobs (hérité, « legacy »)
Vercel indique que les Cron Jobs seront migrés vers Schedules. (D/schedules/cron-jobs, 04/12/2026)

| | Nombre par projet | Intervalle min | Précision |
|---|---|---|---|
| Hobby | 100 | 1 fois par jour | par heure (±59 min) |
| Pro | 100 | 1 fois par minute | à la minute |
| Enterprise | 100 | 1 fois par minute | à la minute |

(D/schedules/cron-jobs/usage-and-pricing, 04/12/2026)

- Hobby : une expression plus fréquente fait échouer le déploiement ; « 0 1 * * * » peut se déclencher entre 1:00 et 1:59. Pro : dans la minute indiquée. (D/schedules/cron-jobs/usage-and-pricing ; D/schedules/cron-jobs/manage-cron-jobs, 04/12/2026)
- Fuseau toujours UTC ; requête HTTP GET vers l'URL de production ; pas de rejeu si la fonction échoue. (D/schedules/cron-jobs ; D/schedules/cron-jobs/manage-cron-jobs, 04/12/2026)
- Livraison « best effort » : des erreurs réseau transitoires peuvent empêcher une exécution (sans log) ; des doublons occasionnels sont possibles ; la doc demande des traitements idempotents et basés sur le rattrapage, avec verrou contre le chevauchement. Pendant une promotion ou un retour arrière, une exécution peut être sautée ou répétée. (D/schedules/cron-jobs/manage-cron-jobs, 04/12/2026)
- Durée max : identique à celle des Functions. Ne tourne que sur le déploiement de production. Ne suit pas les redirections. `CRON_SECRET` envoyé en en-tête Authorization. (D/schedules/cron-jobs/manage-cron-jobs, 04/12/2026)

### 5.2 Schedules (bêta, tous paliers, remplace les Cron Jobs)
(D/schedules, 04/12/2026)
- Cibles : fonction privée, chemin HTTP (GET ou POST), ou sujet de Queue. Fuseaux IANA par planification (défaut UTC). Planifications ponctuelles (« once at a specific time ») : seulement en dynamique (SDK JS/Python ou CLI), cible = sujet de Queue. Production, branches de prévisualisation et environnements personnalisés (statiques inactives par défaut hors production).
- Limites par palier : planifications par équipe Hobby 1 000 / Pro 10 000 / Enterprise 100 000 ; fenêtre de gigue (jitter) Hobby toujours 15 min, Pro et Enterprise 1 à 15 min (défaut 1 min) ; fréquence la plus fine Hobby toutes les 15 min, Pro/Enterprise chaque minute ; charge utile 16 Ko. Hobby : 100 planifications statiques par déploiement, 500 créations dynamiques et 5 000 exécutions par période de facturation, puis exécutions sautées jusqu'à la période suivante. (D/schedules/limits, 04/12/2026)
- Précision : le démarrage est choisi dans la fenêtre de gigue ; l'heure planifiée exclut la gigue. (D/schedules/concepts, 04/12/2026)
- Garanties : un identifiant d'exécution reste le même pour toutes les livraisons d'une occurrence ; « Vercel delivers each run once in normal operation, but it can't rule out a duplicate delivery ». Reprises : aucune pour cibles fonction et chemin ; oui pour cible Queue (jusqu'au succès ou expiration du message). Rattrapage : une occurrence en retard est livrée tardivement ; elle expire après la fenêtre de gigue + le plus court intervalle de la planification (compté au moins 10 min), puis est sautée ; les exécutions ponctuelles, manuelles, mensuelles/annuelles n'expirent jamais. Deux exécutions de la même planification peuvent se chevaucher. (D/schedules/concepts, 04/12/2026)
- Durée max : celle de la cible (Function ou consommateur de Queue). Précision d'une planification ponctuelle à la minute : non trouvée au-delà de « gigue ». Garantie « exactement une fois » : non offerte (doublons possibles).

## 6. Régions

- Régions de calcul en UE : arn1 Stockholm (Suède), cdg1 Paris (France), dub1 Dublin (Irlande), fra1 Francfort (Allemagne). Hors UE en Europe : lhr1 Londres. (D/regions, 04/12/2026)
- 19 régions de calcul au total. Région par défaut des fonctions pour les nouveaux projets : iad1 (Washington D.C.). Modifiable via le tableau de bord, `vercel.json` (`regions`), ou `vercel --regions`. (D/regions ; D/functions/configuring-functions/region, 04/12/2026)
- Hobby : région de fonction unique (« Single region ») ; la doc ne dit pas que le choix de cette région unique est interdit. Pro : 5 régions (page région) ; la page Fluid compute indique « Up to 3 » pour Pro : incohérence entre deux pages officielles. Enterprise : toutes. (D/functions/configuring-functions/region ; D/fluid-compute, 04/12/2026)
- Basculement multi-région des fonctions : Enterprise seulement ; ordre de repli publié pour iad1 (P5 dub1, P6 lhr1, P7 cdg1, P8 fra1, P9 arn1). (D/regions ; D/functions/configuring-functions/region, 04/12/2026)
- Routing Middleware est déployé dans toutes les régions quel que soit le réglage (moins de régions en Hobby). (D/functions/configuring-functions/region, 04/12/2026)

## 7. Tarifs

### 7.1 Hobby (gratuit, par mois)
Active CPU 4 h ; Provisioned Memory 360 Go-h ; invocations 1 M ; Fast Data Transfer 100 Go ; Fast Origin Transfer 10 Go ; requêtes CDN 1 M ; Workflow 50 000 événements et 1 Go ; Queues 1 M d'opérations ; Service Requests 1 M. Mémoire max 2 Go / 1 vCPU. 100 déploiements par jour ; logs d'exécution 1 h. (D/plans/hobby ; D/functions/usage-and-pricing ; D/queues/pricing, 04/12/2026)
- Dépassement : Hobby ne peut pas acheter d'usage supplémentaire ; l'équipe peut être mise en pause ; en général il faut attendre 30 jours avant de pouvoir réutiliser la fonctionnalité ; la mise en pause ne se lève pas d'elle-même, il faut contacter le support ou passer à Pro ; en production, le déploiement en pause renvoie 503 `DEPLOYMENT_PAUSED`. (D/functions/usage-and-pricing ; D/plans/hobby ; D/limits/fair-use-guidelines, 04/12/2026)

### 7.2 Pro
- Frais de plateforme 20 $/mois : 1 siège déployeur inclus et 20 $ de crédit d'usage mensuel (expire en fin de mois). Sièges déployeurs supplémentaires 20 $/mois chacun ; sièges lecture seule gratuits. Au-delà du crédit : facturation à la demande. Flat Rate CDN inclus : 1 M de requêtes CDN et 1 To de transfert. Prix hors taxes (TVA ajoutée selon l'adresse). (D/plans/pro-plan, 04/12/2026)
- Spend Management (Pro et Enterprise) : budgets d'équipe/projet ; option « Pause production deployments » (mise en pause des déploiements de production à l'atteinte du budget) ; la vérification a lieu toutes les quelques minutes donc la pause n'est pas instantanée ; notifications à 50/75/100 % ; par défaut une notification à 200 $ par cycle pour les nouveaux clients. Fixer un budget n'arrête pas l'usage à lui seul. (D/spend-management ; D/plans/pro-plan, 04/12/2026)

### 7.3 Prix unitaires Pro en UE (par heure de CPU actif / par Go-h de mémoire) (D/functions/usage-and-pricing, 04/12/2026)
| Région | CPU actif | Mémoire provisionnée |
|---|---|---|
| iad1 (référence) | 0,128 $ | 0,0106 $ |
| fra1 Francfort | 0,184 $ | 0,0152 $ |
| cdg1 Paris | 0,177 $ | 0,0146 $ |
| dub1 Dublin | 0,168 $ | 0,0139 $ |
| arn1 Stockholm | 0,160 $ | 0,0133 $ |

- Invocations : 0,60 $ par million (Pro, à la demande) (D/limits/fair-use-guidelines, 04/12/2026).
- fra1 : Fast Data Transfer 0,15 $/Go ; Fast Origin Transfer 0,06 $/Go ; requêtes CDN 2,60 $/M. cdg1 : 0,15 $/Go ; 0,06 $/Go ; 2,40 $/M. (D/pricing/regional-pricing/fra1 et /cdg1, 04/12/2026)
- Les pages tarifaires régionales indiquent « available only to Pro plan users ». Tarif Hobby par région : non applicable (quotas fixes).

### 7.4 Mémoire provisionnée et flux ouvert
- Mémoire facturée « for the entire instance lifetime », y compris pendant les attentes d'E/S ; facturation continue tant qu'au moins une requête est en cours ; CPU actif facturé seulement pendant l'exécution de code (pause pendant l'attente d'E/S). Une requête de streaming ouverte sans travail CPU garde donc l'instance « en cours de traitement » : mémoire facturée, CPU pas. Exemple de la doc : 4 Go, 4 s de CPU actif, instance vivante 10 s. Plusieurs requêtes concurrentes partagent la mémoire de l'instance (une instance de 1 Go pendant 1 h = 1 Go-h quel que soit le nombre de requêtes). (D/functions/usage-and-pricing, 04/12/2026)
- Mémoire par défaut 2 Go / 1 vCPU ; Pro jusqu'à 4 Go / 2 vCPU. (D/functions/limitations, 04/12/2026)
- Une règle précise « instance restée vivante X secondes avec une requête SSE ouverte » (délai de mise en pause) : non trouvée.

## 8. Restrictions Hobby (usage non commercial)

- Conditions d'utilisation, section 4, texte exact : « You shall only use the Services under a Hobby plan for your personal or non-commercial use. » Vercel peut modifier ou supprimer le palier Hobby, et désactiver ou retirer des projets Hobby, avec ou sans préavis. (https://vercel.com/legal/terms, 04/12/2026)
- Les conditions lues ne définissent pas « commercial » ni « non-commercial » ; elles ne traitent ni la monétisation, ni la publicité, ni les dons. (https://vercel.com/legal/terms, 04/12/2026)
- Page « Fair Use Guidelines » : elle annonce des listes « Examples of fair use » et « Never fair use », mais leur contenu n'a pas été restitué par l'outil de lecture (listes vides dans le texte extrait). La définition officielle de l'usage commercial n'a donc pas pu être citée mot pour mot. La page renvoie aux Terms of Service (ancre #fair-use) pour l'usage acceptable. (D/limits/fair-use-guidelines, 04/12/2026)
- Page tarifs : ne décrit pas Hobby comme limité aux projets personnels et ne définit pas l'usage commercial ; elle renvoie à la page de politique d'usage équitable. (https://vercel.com/pricing, 04/12/2026)
- Éléments hors source officielle (forum communautaire Vercel, non contraignant, résumé via recherche web, non vérifié page par page) : le critère évoqué est le gain financier ; les dons ne seraient pas de l'usage commercial ; un paiement demandé aux visiteurs ou un contributeur rémunéré tendrait vers le commercial. Ceci n'est pas une source officielle.
- Application à un jeu gratuit, sans revenu, publié sur Google Play : la doc officielle lue ne tranche pas ce cas précis (pas de définition textuelle récupérée). Non trouvé.

## 9. WebSocket

- Statut : « WebSockets are available on all plans » ; pas de mention bêta dans la page. Date d'introduction : non trouvée (page mise à jour le 10/08/2026). (D/functions/websockets, 04/12/2026)
- Exigent Fluid compute (par défaut pour les projets créés à partir du 23/04/2025). Une connexion est attachée à une instance ; une instance peut en gérer plusieurs. Les connexions se ferment à la durée maximale de la fonction ; le client doit gérer la reconnexion. Python : FastAPI/ASGI (`websockets`, `wsproto` ou `uvicorn[standard]`), Django Channels, flask-sock, python-socketio. Facturation : comme les autres invocations, plus Fast Data Transfer et Fast Origin Transfer sur les données. (D/functions/websockets ; D/frameworks/backend/fastapi, 04/12/2026)

## 10. Environnements et livraison

- Trois environnements par défaut : Local, Preview, Production. Un déploiement de prévisualisation est créé par push sur une branche autre que la production, par PR, ou `vercel` sans `--prod` ; URL de branche stable et URL par commit. La production est déployée au push sur la branche de production (souvent `main`) ; le premier déploiement d'un nouveau projet est toujours de production. (D/deployments/environments, 04/12/2026)
- Environnements personnalisés (`staging`, `QA`…) : Pro et Enterprise (1 inclus par projet en Pro, 12 en Enterprise ; packs de 5 à 50 $/mois, max 16 en Pro). Hobby : alternative « branche de prévisualisation pour staging » (domaine assigné à une branche) et « déploiement de production mis en attente ». (D/deployments/environments, 04/12/2026)
- Variables d'environnement : chaque environnement (y compris personnalisé) peut avoir ses propres variables ; des valeurs spécifiques à une branche surchargent celles de Preview ; les variables de Preview ne sont pas utilisées en production. (D/deployments/environments, 04/12/2026)
- Promotion : « Promote to Production » d'une prévisualisation reconstruit avec les variables de production. Mise en attente (désactiver « Auto-assign Custom Production Domains ») puis `vercel promote` : promotion sans reconstruction. (D/deployments/promoting-a-deployment ; D/instant-rollback, 04/12/2026)
- Retour arrière instantané (Instant Rollback) : réaffecte les domaines à un déploiement ayant déjà servi la production, sans reconstruction ; les variables d'environnement ne sont pas relues. Hobby : retour seulement au déploiement immédiatement précédent ; Pro et Enterprise : tout déploiement éligible (selon la rétention). Après un retour arrière, l'affectation automatique des domaines de production est désactivée jusqu'à une nouvelle promotion. Une seule opération promotion/retour arrière à la fois par projet. (D/instant-rollback, 04/12/2026)
- Promotion déclenchée par un tag git : Vercel n'utilise pas les tags git directement ; la doc officielle (guide KB) montre un workflow GitHub Actions déclenché sur un tag `v*` (ou une release publiée) qui lance `vercel pull`, `vercel build --prod`, `vercel deploy --prebuilt --prod`, avec désactivation des déploiements Git automatiques (`git.deploymentEnabled: false`). Ce guide ne décrit pas de commande `promote` ; la combinaison déploiement mis en attente (`--skip-domain`) puis `vercel promote` est décrite séparément dans la doc CLI (via recherche, page CLI non lue en entier). (https://vercel.com/kb/guide/can-you-deploy-based-on-tags-releases-on-vercel ; D/deployments/promoting-a-deployment, 04/12/2026)
- Cron / Schedules et déploiements : les Cron Jobs ne tournent que sur la production ; les Schedules statiques sur Preview/environnements personnalisés sont inactifs par défaut. Un retour arrière restaure les planifications du déploiement ciblé. (D/schedules/concepts ; D/schedules/cron-jobs/manage-cron-jobs, 04/12/2026)

## 11. RGPD

- DPA : https://vercel.com/legal/dpa s'applique aux paliers Enterprise et Pro ; il ne mentionne pas Hobby, donc sa couverture de Hobby n'est pas claire. Il couvre : clauses contractuelles types (CCT 2021, décision 2021/914) modules 1, 2 et 3, droit irlandais, autorité de contrôle irlandaise (DPC), addendum britannique. Il ne mentionne pas le Data Privacy Framework (le DPA s'appuie sur les CCT). (https://vercel.com/legal/dpa, 04/12/2026)
- Sous-traitants : liste publiée sur security.vercel.com (abonnement aux nouveaux sous-traitants par l’équipe vie privée de Vercel (adresse retirée)) ; la page security.vercel.com n'a pas été lue (non trouvé dans le périmètre lu). Le DPA précise que les installations principales de traitement sont aux États-Unis, que Vercel peut traiter les données partout où elle ou ses sous-traitants opèrent, et que les services s'appuient sur AWS, Microsoft Azure et Google Cloud Platform. (https://vercel.com/legal/dpa, 04/12/2026)
- Data Privacy Framework : « Vercel is certified under the EU-U.S. Data Privacy Framework » (aussi extension UK et Swiss-U.S. selon la politique de confidentialité). (D/security/compliance ; https://vercel.com/legal/privacy-policy, 04/12/2026)
- Autres : SOC 2 Type 2, ISO 27001:2022, ISO 42001:2023, PCI DSS, TISAX AL2 ; chiffrement AES-256 au repos, TLS 1.3 en transit ; sauvegardes toutes les 2 h conservées 30 jours (non accessibles aux clients). (D/security/compliance, 04/12/2026)
- Localisation : « The default location for Vercel functions is the U.S. », le client peut choisir sa région de déploiement du code ; Vercel « may transfer data to and in the United States and anywhere else ». Vercel reste décrit comme transférant des données hors de l'UE ; le DPA s'y appuie sur CCT et addendum UK. (D/security/compliance, 04/12/2026)
- Effet d'une région UE sur la localisation des journaux, données de build, métadonnées, base de contrôle (« core database ... globally replicated »), sauvegardes : non trouvé comme garantie de résidence dans la doc lue. La doc de conformité parle d'une base de données centrale « globally replicated ». Pour Workflows, les données du run restent dans la région du run (page de rétention non lue). (D/security/compliance ; D/workflows, 04/12/2026)

## 12. Taille du corps de requête

- Défaut : 4,5 Mo par requête. Bêta publique : jusqu'à 20 MiB pour Node.js, Python et Bun, avec Fluid compute, mémoire « Performance (4 Go) » (Pro/Enterprise) et `VERCEL_SUPPORT_LARGE_REQUEST_BODY=1`. Dépassement : 413 `FUNCTION_PAYLOAD_TOO_LARGE`. Corps de réponse : 4,5 Mo, sauf réponses en streaming. Descripteurs de fichiers : 1 024 partagés entre exécutions concurrentes. (D/functions/limitations, 04/12/2026)

## Synthèse des points non trouvés
- Chiffres de démarrage à froid (Python ou autre), détail du pré-chauffage.
- Garantie de persistance de l'état mémoire d'une instance Fluid (la doc dit seulement « global state » partagé et déconseille de s'y fier pour les WebSockets).
- Comportement précis d'un flux SSE à la coupure de durée maximale ; SSE/`Last-Event-ID` en Python.
- Définition textuelle officielle de l'« usage commercial » (listes d'exemples de la page Fair Use vides à l'extraction) ; verdict pour un jeu gratuit sur Google Play.
- Liste complète des sous-traitants (security.vercel.com non lue) ; garantie de résidence UE des journaux et données de build.
- Date d'introduction des WebSockets ; statut GA/bêta explicite de Workflows JS/TS et de Sandbox.
- Incohérence entre pages : Pro « jusqu'à 3 régions » (Fluid compute) vs « 5 régions » (page région).
