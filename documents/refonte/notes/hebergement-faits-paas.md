# Faits d'hébergement : Render, Railway, Fly.io

Relevé à la source officielle (docs, tarifs, pages légales), sans connexion à un compte ni création de ressource.
Date de consultation de tous les faits : sortie de `date` = vendredi 04/12/2026 (noté 04/12/2026 ci-dessous).
Prix en dollars US tels que publiés ; aucun des trois sites ne précise HT ou TTC dans les pages lues (donc : non précisé, à traiter comme HT). Aucune recommandation dans ce document.

Sources de lecture : pour Render et Railway, pages HTML des docs ; pour Fly.io, les versions `.md` de docs.fly.io (même contenu que fly.io/docs).

## Tableau comparatif

| Point | Render | Railway | Fly.io |
|---|---|---|---|
| Région UE (calcul) | Frankfurt (seule région UE) | EU West Metal, Amsterdam | Amsterdam (ams), Frankfurt (fra), Paris (cdg), autres |
| Région UE (base) | Pas de liste séparée ; la doc parle de « service ou datastore » (Frankfurt déduit) | Non précisé pour les volumes/BD ; région choisie par service (Amsterdam disponible) | Managed Postgres : ams et fra (pas cdg) |
| Plus petit service toujours allumé | 7 $/mois, < 1 CPU, 512 Mo (plan 0.5c-512mb) | Pas de prix d'instance : facturé à l'usage (RAM 10 $/Go/mois, CPU 20 $/vCPU/mois) ; abonnement Hobby 5 $/mois min. d'usage | shared-cpu-1x 256 Mo : 2,19 $/mois (tarif iad/ewr) ; 1 Go à Frankfurt : 7,73 $ |
| Palier gratuit | Oui, mise en veille après 15 min sans trafic ; ne doit pas servir à la production | Plan Free : 5 $ d'usage/mois, mise en veille après 5 à 10 min sans trafic sortant | Plan Free : 5 $ d'usage/mois avec carte ; pas de veille imposée, 3 machines max |
| Abonnement | Hobby 0 $ (1 siège) ; Pro 25 $/mois (sièges illimités) ; Scale 499 $ | Free 0 $ ; Hobby 5 $ ; Pro 20 $ (sièges illimités) | Aucun abonnement de plateforme ; support optionnel dès 29 $/mois |
| Requête / connexion longue | Réponse HTTP jusqu'à 100 min (article Render) ; WebSocket sans durée max ; SSE non documenté | HTTP : 15 min max si des données circulent, coupée après 5 min sans donnée ; WebSocket illimité | Durée max d'une requête non trouvée ; WebSocket jamais coupé par inactivité ; `idle_timeout` configurable |
| Cron intégré | Oui, fréquence min non indiquée (exemple toutes les 10 min), min. 1 $/mois par cron | Oui, au moins 5 min d'écart, UTC | Machine planifiée : horaire, quotidien, hebdo, mensuel seulement (`--schedule`) |
| Plus petit Postgres | 6 $/mois (256 Mo) | Pas d'offre à prix fixe : service sur volume, usage facturé | Developer 4 $/mois (256 Mo, 5 Go) ; Basic 38 $/mois + 0,28 $/Go |
| PITR | Oui sur BD payantes : 3 jours (workspace Hobby), 7 jours (Pro+) | Oui, 4 semaines environ, via bucket pgBackRest à activer | Oui à partir de Basic, 10 jours ; pas sur Developer |
| Déploiement git | Oui (auto-deploy de branche) | Oui (GitHub autodeploy) | Via GitHub Actions + `flyctl deploy` (pas de push-to-deploy natif documenté) |
| Previews | Oui (PR previews, facturés comme le service) | Oui (PR environments) | Via GitHub Actions (guide « review apps ») |
| Retour arrière | Oui, bouton Rollback | Oui, Rollback d'un déploiement | Redéployer une image précédente (pas de commande dédiée) |
| Commande pré-déploiement | Oui (payants), 30 min | Oui | `release_command`, 5 min par défaut |
| Entité / pays | Render Services, Inc., San Francisco (USA) | Railway Corporation, San Francisco (USA) | Fly.io, Inc., San Francisco (USA) |
| DPA | Oui, publiée (SCC + DPF) | Oui, publiée (SCC) | Sur demande à l’équipe conformité de Fly.io (adresse retirée) ; DPF déclaré |

## Render

**1. Région UE.** Cinq régions : Oregon, Ohio, Virginia, Frankfurt (Allemagne), Singapore. Frankfurt est la seule en UE. La page parle de choisir la région d'un « service ou datastore » et dit qu'on ne peut pas changer la région d'un service ou d'une base existant ; une région Postgres distincte n'est pas listée. (https://render.com/docs/regions, consulté le 04/12/2026)

**2. Service web durable.**
- Plus petite offre payante : « less than 1 CPU », 512 Mo, 7 $/mois ; suivantes : 1 CPU 2 Go 25 $, 2 CPU 4 Go 85 $. (https://render.com/pricing, consulté le 04/12/2026)
- Abonnement de workspace : Hobby 0 $ (1 siège), Pro 25 $/mois (sièges illimités), Scale 499 $. Pro et Scale sont annulés les mois sans service ni activité. (https://render.com/pricing, consulté le 04/12/2026)
- Palier gratuit (web service 512 Mo) : mise en veille après 15 min sans trafic entrant ; redémarrage d'environ une minute ; 750 h gratuites par mois et par workspace ; filesystem perdu à la veille. La page dit que les instances gratuites ne doivent pas servir à des applications de production et ne traite pas l'usage commercial explicitement. (https://render.com/docs/free, consulté le 04/12/2026)
- Postgres gratuit : une seule base, 1 Go, expire 30 jours après création (14 jours de grâce puis suppression), sans sauvegarde. (https://render.com/docs/free, consulté le 04/12/2026)

**3. Connexions longues.** Un article officiel de Render indique que les services web autorisent des réponses HTTP « jusqu'à 100 minutes » (il renvoie vers la page de comparaison Heroku). (https://render.com/articles/why-does-my-render-app-time-out-after-30-seconds, consulté le 04/12/2026) Pour WebSocket : aucune durée maximale appliquée ; les connexions s'arrêtent surtout à l'arrêt ou au remplacement de l'instance (déploiement) ; ping conseillé toutes les 30 s. (https://render.com/docs/websocket, consulté le 04/12/2026) SSE et délai d'inactivité HTTP : non trouvé dans la doc officielle. À l'arrêt d'une instance, SIGTERM puis 30 s par défaut avant SIGKILL, extensible à 300 s. (https://render.com/docs/deploys, consulté le 04/12/2026)

**4. Tâches planifiées.** Cron intégré, horaires en UTC, fréquence minimale non indiquée (exemples : toutes les 10 min, quotidien). Facturation à la seconde, minimum 1 $/mois par cron ; durée max d'une exécution 12 h ; une seule exécution active à la fois. Tarif de calcul : 0,00016 $/min pour « less than 1 CPU » 512 Mo. (https://render.com/docs/cronjobs et https://render.com/pricing, consultés le 04/12/2026)

**5. PostgreSQL managé.**
- Plus petite offre payante : 6 $/mois, 256 Mo de RAM, 100 connexions ; ensuite 19 $ (1 Go), 40 $ (2 Go). Stockage extensible à 0,30 $/Go ; stockage inclus dans le plan non trouvé dans les pages lues. (https://render.com/pricing, consulté le 04/12/2026)
- PITR : fenêtre de 3 jours en workspace Hobby, 7 jours en Pro, Scale et Enterprise ; absent des bases au plan Free. Restauration vers une nouvelle instance, heure choisie à plus de 10 minutes du présent. Exports logiques conservés 7 jours. (https://render.com/docs/postgresql-backups, consulté le 04/12/2026)
- Région UE : Frankfurt, par déduction de la page régions (voir 1).

**6. Déploiement.**
- Auto-deploy au push sur la branche liée (par défaut), option « après CI » ou désactivée. (https://render.com/docs/deploys, consulté le 04/12/2026)
- Pre-deploy command, recommandée pour les migrations : après le build, avant le déploiement ; web services payants, workers ; délai 30 min ; en cas d'échec le déploiement échoue et l'ancienne version continue. (https://render.com/docs/deploys, consulté le 04/12/2026)
- Zero downtime pour web services : l'ancienne instance reçoit le trafic jusqu'à ce que la nouvelle soit prête ; désactivé si un disque persistant est attaché. (https://render.com/docs/deploys, consulté le 04/12/2026)
- Rollback : bouton sur la page Déploiements, réutilise l'artefact de build (nombre d'artefacts conservés selon le plan) ; le rollback depuis le tableau de bord désactive l'auto-deploy. (https://render.com/docs/rollbacks, consulté le 04/12/2026)
- PR previews : manuel (label `render-preview`) ou automatique, facturés au tarif du service de base, à la seconde. Disponibilité par plan : non trouvé. (https://render.com/docs/service-previews, consulté le 04/12/2026)

**7. RGPD.** DPA publiée (Render agit comme sous-traitant ; clauses contractuelles types UE et cadre Data Privacy Framework ; importateur : Render Services, Inc., 525 Brannan St, San Francisco, CA 94131, USA). (https://render.com/dpa, consulté le 04/12/2026) Conditions : droit de l'État de Californie. (https://render.com/terms, consulté le 04/12/2026) Lieu des données : région choisie (Frankfurt pour l'UE) ; engagement contractuel de localisation non trouvé hors page régions. Pays de l'entreprise : États-Unis.

## Railway

**1. Région UE.** Quatre régions : US West (Californie), US East (Virginie), EU West Metal (Amsterdam, Pays-Bas, `europe-west4-drams3a`), Southeast Asia (Singapour). La région se choisit par service. Région propre aux bases/volumes : non précisée dans la page régions. (https://docs.railway.com/reference/regions, consulté le 04/12/2026)

**2. Service web durable.**
- Pas de prix par instance : facturation à l'usage, RAM 10 $/Go/mois, CPU 20 $/vCPU/mois, sortie réseau 0,05 $/Go, volume 0,15 $/Go/mois. (https://docs.railway.com/reference/pricing/plans, consulté le 04/12/2026) Exemple de la doc Free : 5 $ couvrent environ 500 Mo de RAM 24 h/24 ou 0,25 vCPU 24 h/24. (https://docs.railway.com/reference/pricing/free-trial, consulté le 04/12/2026)
- Abonnements : Free 0 $, Hobby 5 $/mois, Pro 20 $/mois (sièges illimités). L'abonnement est un minimum d'usage qui s'impute sur la consommation (Hobby : 5 $ d'usage inclus, facturation du delta au-delà). Hobby : un seul développeur, 99,9 % de disponibilité visée ; Pro : 99,99 %. (https://docs.railway.com/reference/pricing/plans et https://railway.com/pricing, consultés le 04/12/2026)
- Free : 1 projet, 3 services max (1 vCPU, 0,5 Go chacun) ; les services passent en veille après 5 à 10 min sans trafic sortant ; un service qui garde une connexion WebSocket sortante reste éveillé. L'usage commercial n'est pas traité sur la page. (https://docs.railway.com/reference/pricing/free-trial, consulté le 04/12/2026)
- À noter : Railway peut déplacer proactivement un service sur un autre hôte aux paliers Trial ou Hobby (redéploiement initié par Railway). (https://docs.railway.com/reference/deployments, consulté le 04/12/2026)

**3. Connexions longues.** Une requête HTTP peut durer jusqu'à 15 min si des données circulent (battements inclus) ; sinon fermée après 5 min sans donnée. Connexions HTTP/1.1 inactives fermées après 60 s entre requêtes (ne s'applique pas à HTTP/2 ni WebSocket). WebSocket : exemptés des limites de durée, ouverts indéfiniment. Un SSE avec battement de 15 à 30 s est donc tenu jusqu'à 15 min, d'après la règle publiée (déduction, SSE non nommé). (https://docs.railway.com/networking/public-networking/specs-and-limits, consulté le 04/12/2026) Arrêt d'un déploiement : SIGTERM puis 0 s par défaut avant SIGKILL, réglable par `RAILWAY_DEPLOYMENT_DRAINING_SECONDS`. (https://docs.railway.com/reference/deployments, consulté le 04/12/2026)

**4. Tâches planifiées.** Cron intégré, UTC, exécutions espacées d'au moins 5 min ; destiné à des tâches courtes qui se terminent ; pas pour un processus durable. Quota : 50 crons par projet en Hobby, 100 en Pro. Prix : celui des ressources consommées (pas de ligne dédiée trouvée). (https://docs.railway.com/reference/cron-jobs et https://railway.com/pricing, consultés le 04/12/2026)

**5. PostgreSQL managé.**
- Postgres déployé comme service sur volume (« nœud unique que Railway maintient ») ; pas de tarif fixe : facturé en ressources + volume (0,15 $/Go/mois). Volume max : 0,5 Go en Free, 5 Go en Hobby, 1 To en Pro. (https://docs.railway.com/guides/postgresql et https://docs.railway.com/reference/pricing/plans, consultés le 04/12/2026)
- PITR : disponible pour Postgres (autonome et HA) ; archivage continu des WAL par pgBackRest vers un bucket Railway, sauvegarde complète hebdomadaire, différentielle quotidienne, 4 sauvegardes complètes conservées, soit une fenêtre d'environ 4 semaines ; restauration vers un nouveau service Postgres. À activer dans l'onglet Backups. Restriction par plan : non trouvée. Coût du bucket de stockage du PITR : non trouvé (opérations et sortie bucket gratuites, stockage max 10 Go en Free, 1 To en Hobby d'après la grille). (https://docs.railway.com/volumes/point-in-time-recovery et https://railway.com/pricing, consultés le 04/12/2026)
- Sauvegardes de volume classiques : quotidiennes (conservées 6 jours), hebdomadaires, mensuelles, facturées au tarif volume. (https://docs.railway.com/reference/backups, consulté le 04/12/2026)
- Région UE de la base : non précisée (voir 1).

**6. Déploiement.**
- GitHub autodeploy sur la branche de déclenchement choisie. (https://docs.railway.com/deployments/github-autodeploys, consulté le 04/12/2026)
- Pre-deploy command, entre build et déploiement, pour migrations ; en cas d'échec pas de nouvel essai et pas de déploiement. (https://docs.railway.com/deployments/pre-deploy-command, consulté le 04/12/2026)
- Healthcheck : le nouveau déploiement ne devient actif qu'après une réponse 2xx ; Railway ne surveille plus l'endpoint ensuite ; chevauchement réglable par `RAILWAY_DEPLOYMENT_OVERLAP_SECONDS`. (https://docs.railway.com/reference/healthchecks et https://docs.railway.com/reference/deployments, consultés le 04/12/2026)
- Rollback : redéploie le déploiement choisi, limité par la rétention du plan. (https://docs.railway.com/reference/deployments, consulté le 04/12/2026)
- PR environments : environnements temporaires créés à l'ouverture d'une PR et supprimés à la fusion ou fermeture. Prix : non trouvé (consommation ordinaire présumée, non vérifiée). (https://docs.railway.com/environments, consulté le 04/12/2026)

**7. RGPD.** DPA publiée, entre Railway Corporation et le client, avec clauses contractuelles types ; importateur : Railway Corporation, 548 Market St PMB 68956, San Francisco, CA 94104, USA. (https://railway.com/legal/dpa, consulté le 04/12/2026) Conditions : droit de l'État du Delaware, arbitrage. (https://railway.com/legal/terms, consulté le 04/12/2026) Lieu des données : région choisie par service ; engagement de résidence : non trouvé. Pays de l'entreprise : États-Unis.

## Fly.io

**1. Région UE.** Calcul : Amsterdam (ams), Frankfurt (fra), Paris (cdg), Londres (hors UE), Stockholm, etc. Managed Postgres : ams et fra seulement parmi l'UE ; cdg (Paris) n'héberge pas de cluster Managed Postgres. (https://docs.fly.io/reference/regions.md, consulté le 04/12/2026)

**2. Service web durable.**
- Pas d'abonnement de plateforme ; facturation à la seconde. Plus petite Machine : shared-cpu-1x 256 Mo, 2,19 $/mois (tarif Ashburn/Secaucus, les moins chers ; les prix varient selon la région) ; 512 Mo 3,69 $ ; 1 Go 6,70 $. Exemple publié : une Machine 1 Go à Frankfurt coûte 7,73 $/mois. Prix 256 Mo à cdg, fra, ams : non trouvé (tableau régional dynamique non lisible). (https://docs.fly.io/about/pricing.md et https://fly.io/pricing, consultés le 04/12/2026)
- Free : organisation personnelle seulement ; 5 $ d'usage/mois avec carte (ou 1 $ unique valable 7 jours sans carte) ; 3 Machines max, pas de Machines performance ; au-delà de 5 $, passage automatique en Pay As You Go et facturation de tout le mois. Pas de veille imposée (l'autostop est un réglage de l'app). Usage commercial : non traité. (https://docs.fly.io/about/free-plan.md, consulté le 04/12/2026)
- Support payant optionnel : 29 $/mois Standard, 199 $ Premium. (https://docs.fly.io/about/pricing.md, consulté le 04/12/2026)
- Autostop : avec l'option `auto_stop_machines`, le proxy peut arrêter une Machine ; `min_machines_running = 1` ou `auto_stop_machines = "off"` pour la garder. (https://docs.fly.io/networking/websockets.md, consulté le 04/12/2026)

**3. Connexions longues.** Le proxy ne ferme pas les WebSocket inactifs. Elles peuvent être fermées à un redéploiement de l'app, à un redéploiement du proxy (code 1012) ou par l'autostop ; heartbeat conseillé toutes les 30 s. (https://docs.fly.io/networking/websockets.md, consulté le 04/12/2026) `http_service.http_options.idle_timeout` est configurable (exemple 600) ; valeur par défaut non trouvée. Durée maximale d'une requête HTTP et traitement du SSE : non trouvé dans la doc officielle. (https://docs.fly.io/reference/configuration.md, consulté le 04/12/2026) Arrêt : signal `kill_signal` puis `kill_timeout` 5 s par défaut, 300 s max ; la doc qualifie ce délai de « best-effort ». (https://docs.fly.io/reference/configuration.md, consulté le 04/12/2026)

**4. Tâches planifiées.** `fly machine run --schedule` accepte hourly, daily, weekly, monthly (pas de fréquence plus fine) ; la Machine est facturée à la seconde pendant son exécution. (https://docs.fly.io/flyctl/cmd/fly_machine_run.md, consulté le 04/12/2026) Pour une fréquence fine, la doc propose supercronic dans un process de l'app (une seule instance). (https://docs.fly.io/blueprints/supercronic.md, consulté le 04/12/2026)

**5. PostgreSQL managé (Managed Postgres, MPG).**
- Plans : Developer 4 $/mois (shared-1x, 256 Mo, 5 Go max, stockage inclus, 20 connexions, 2 nœuds, sans pooling) ; Basic 38 $/mois (shared-2x, 1 Go) ; Starter 72 $ ; Launch 282 $ ; Scale 962 $ ; Performance 1 922 $. Stockage hors Developer : 0,28 $/Go/mois à l'usage ; disque initial Basic 10 Go. (https://docs.fly.io/postgres/index.md et https://docs.fly.io/postgres/developer-plan.md, consultés le 04/12/2026)
- Developer : une sauvegarde complète par jour, conservée 1 jour, pas de PITR ; pause automatique après 15 min sans aucune connexion client (reste éveillé tant qu'un client est connecté ; réveil en 15 à 25 s). (https://docs.fly.io/postgres/developer-plan.md, consulté le 04/12/2026)
- Basic et au-delà : sauvegardes conservées 10 jours, restauration depuis une sauvegarde ou à un instant donné. `fly mpg restore --pitr-time` crée un nouveau cluster, non disponible pour les clusters v1. (https://docs.fly.io/postgres/developer-plan.md, https://docs.fly.io/flyctl/cmd/fly_mpg_restore.md et https://fly.io/mpg/, consultés le 04/12/2026)
- Région UE : ams et fra.

**6. Déploiement.**
- Déploiement par `fly deploy` ; la CI continue passe par GitHub Actions (jeton de déploiement stocké en secret `FLY_API_TOKEN`). Un push-to-deploy natif sans Actions : non trouvé. (https://docs.fly.io/launch/continuous-deployment-with-github-actions.md, consulté le 04/12/2026)
- Stratégies : rolling (défaut), immediate, canary, bluegreen. (https://docs.fly.io/launch/deploy.md, consulté le 04/12/2026)
- `release_command` : Machine temporaire avant le déploiement, pour les migrations ; 5 min par défaut (réglable) ; code de sortie non nul = déploiement arrêté. (https://docs.fly.io/reference/configuration.md, consulté le 04/12/2026)
- Previews : guide d'« review apps » par PR via GitHub Actions (à écrire soi-même). (https://docs.fly.io/blueprints/review-apps-guide.md, consulté le 04/12/2026)
- Retour arrière : pas de commande `rollback` ; on redéploie une image précédente (`fly releases --image`) ; seule l'image revient, pas la base ni les migrations. (https://docs.fly.io/blueprints/rollback-guide.md, consulté le 04/12/2026)

**7. RGPD.** DPA : sur demande à l’équipe conformité de Fly.io (adresse retirée) (la politique de confidentialité renvoie à la page sécurité) ; SOC 2 Type 2 déclaré. (https://docs.fly.io/security/security-at-fly-io.md, consulté le 04/12/2026) La politique de confidentialité dit que les informations collectées sont stockées et traitées aux États-Unis (analytique marketing dans l'UE), et déclare l'adhésion au Data Privacy Framework UE-États-Unis. (https://fly.io/legal/privacy-policy/, consulté le 04/12/2026) Entité : Fly.io, Inc., San Francisco, CA, USA ; droit californien. (https://fly.io/legal/terms-of-service/, consulté le 04/12/2026) Données applicatives : dans la région choisie ; engagement de résidence dédié : non trouvé.

## Coût mensuel minimal (service durable + base avec PITR dans l'UE)

Calculs faits ici à partir des prix publiés ; non publiés comme tels par les plateformes.

- **Render** : 7 $ (web 512 Mo, Frankfurt) + 6 $ (Postgres 256 Mo, PITR 3 jours en workspace Hobby 0 $) = **13 $/mois**, plus stockage Postgres éventuel à 0,30 $/Go (stockage inclus : non trouvé). Cron : minimum 1 $/mois.
- **Railway** : abonnement Hobby 5 $ de minimum d'usage ; usage non publié par service. Ordre de grandeur calculé à partir des tarifs : 0,5 Go de RAM en continu = 5 $ ; deux services (app + Postgres) à 0,5 Go chacun = 10 $ de RAM, plus CPU, volume 0,15 $/Go et stockage PITR (non trouvé). Soit à partir d'environ 10 à 12 $/mois, estimation non publiée.
- **Fly.io** : Machine 256 Mo 2,19 $ (tarif iad ; prix à fra/ams/cdg non trouvé) + MPG Basic 38 $ + stockage 10 Go à 0,28 $/Go = 2,80 $ = **environ 43 $/mois**. Avec le Developer à 4 $ (sans PITR) : environ 6,19 $. L'exemple de la doc Fly donne environ 44 $/mois pour une app 512 Mo + volume 10 Go + Basic.
