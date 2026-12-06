# Faits Hetzner (relevé du 04/12/2026)

Méthode : pages officielles lues par `curl` (HTML converti en texte) et WebFetch ; recherche web limitée aux domaines hetzner.com / docs.hetzner.com / docs.hetzner.cloud. Aucun compte utilisé. Les prix des pages hetzner.com sont affichés **HT** (« excl. VAT ») avec devise EUR et pays « All others » ; sauf mention contraire, tout prix ci-dessous est HT. Sans recommandation.

Réserve générale sur la disponibilité : les pages produits (Cost-Optimized, Regular Performance) portent, pour chaque offre, la mention « This product is currently unavailable. Please check back later. » et la page Cost-Optimized un libellé « Currently not available » ; la page de la doc des sites dit aussi « Cloud instances may occasionally be unavailable for ordering ». Je n'ai pas pu déterminer si c'est l'état réel du stock ou un rendu sans session connectée. (https://www.hetzner.com/cloud/cost-optimized/, https://www.hetzner.com/cloud/regular-performance/, https://docs.hetzner.com/cloud/general/locations, consulté le 04/12/2026)

## 1. Base de données managée

- Aucun PostgreSQL managé (ni bêta) n'apparaît dans les pages officielles lues : page d'aperçu Cloud, pages Cost-Optimized, Regular Performance, General Purpose (aucune mention de base managée ; les gammes cloud y sont décrites comme des serveurs, des « small databases » à installer soi-même, et les Networks comme moyen d'opérer « a database that is not publicly accessible »). (https://www.hetzner.com/cloud/, https://www.hetzner.com/cloud/cost-optimized/, consulté le 04/12/2026)
- Le journal officiel « What's New » de l'API Cloud, dernière entrée au 01/12/2026 (Hetzner Inference API), ne contient aucune annonce de base de données managée sur 2025-2026 ; les entrées 2026 sont : prix (28/05), CPX12 (07/07), plateforme expérimentale (10/08), CPX02 (06/10), Assistant (25/11), Inference API (01/12). (https://docs.hetzner.cloud/whats-new, consulté le 04/12/2026)
- La plateforme « experiments.hetzner.com » (annoncée le 10/08/2026) ne propose, d'après le journal, que « Inference » comme offre. (https://docs.hetzner.cloud/whats-new, consulté le 04/12/2026)
- Un tutoriel officiel de la communauté, daté 2026-05-04, décrit la migration d'une base (depuis RDS, Cloud SQL, Azure DB ou auto-hébergée) vers un serveur Cloud, donc une base exploitée par le client. (https://community.hetzner.com/tutorials/how-to-transfer-database-to-hetzner-cloud/, consulté le 04/12/2026)
- Les « managed servers » (hébergement web, konsoleH) incluent PostgreSQL ; vu seulement comme résultat de recherche sur docs.hetzner.com/managed/databases/general/backup-migration/, non lu en détail ; c'est une offre d'hébergement web distincte du Cloud. (https://www.hetzner.com/managed-server/, consulté le 04/12/2026)
- Conclusion : « non trouvé dans la doc officielle » pour une base PostgreSQL managée Cloud. Prix, régions, sauvegardes, PITR et réseau privé de ce produit : sans objet / non trouvés. La mention officielle la plus récente où l'on voit l'absence est le journal du 01/12/2026 ; absence ne signifie pas qu'un produit n'est pas prévu (aucune feuille de route publique : la FAQ dit « we cannot give you a detailed roadmap », https://www.hetzner.com/cloud/cost-optimized/, consulté le 04/12/2026).
- Sans base managée, la restauration à un instant donné ne peut pas venir de Hetzner ; les seules sauvegardes Hetzner sont celles de disque entier (section 4), quotidiennes, sans mention de PITR.

## 2. Serveurs Cloud

Gammes depuis le 16/10/2025 (UE et Singapour) : Regular Performance = CPX Gen2 x86 AMD ; Cost-Optimized = CX Gen3 x86 Intel/AMD et CAX Arm64 Ampere ; General Purpose = CCX dédié AMD. (https://docs.hetzner.cloud/whats-new, consulté le 04/12/2026)

Les prix sont ceux affichés sur les pages produits, qui indiquent « Price incl. IPv4 » (IPv4 incluse dans le prix affiché ; voir 3). L'horaire n'est affiché que pour la ligne de tête de chaque offre ; les pages disent que la facture ne dépasse jamais le plafond mensuel (voir fin de section). Les prix sont identiques sur tous les sites de la zone eu-central d'après la doc (https://docs.hetzner.com/cloud/general/locations), mais **les pages produits CPX affichent des prix différents selon le site** : FSN1/NBG1 plus chers que HEL1 (voir ci-dessous ; cohérent avec la baisse de 15 % à Helsinki du 10/11/2026, section 7).

Cost-Optimized (sites affichés : NBG1 et HEL1 ; FSN non listé sur la page ; 20 To de trafic inclus) (https://www.hetzner.com/cloud/cost-optimized/, consulté le 04/12/2026) :

| Offre | vCPU / RAM / disque | Mensuel | Horaire |
|---|---|---|---|
| CX23 (Intel/AMD) | 2 / 4 Go / 40 Go NVMe | 5,99 | 0,0096 |
| CAX11 (Arm) | 2 / 4 Go / 40 Go | 6,49 | 0,0104 |
| CX33 | 4 / 8 Go / 80 Go | 8,99 | 0,0144 |
| CAX21 | 4 / 8 Go / 80 Go | 10,99 | 0,0176 |
| CX43 | 8 / 16 Go / 160 Go | 16,49 | 0,0264 |
| CAX31 | 8 / 16 Go / 160 Go | 21,49 | 0,0344 |
| CX53 | 16 / 32 Go / 320 Go | 29,99 | 0,0481 |
| CAX41 | 16 / 32 Go / 320 Go | 41,49 | 0,0665 |

Regular Performance CPX (shared AMD) (https://www.hetzner.com/cloud/regular-performance/, consulté le 04/12/2026). Mensuel par site ; l'horaire affiché ne vaut, d'après les chiffres, que pour le prix le plus bas (HEL1) :

| Offre | vCPU / RAM / disque | FSN1 et NBG1 | HEL1 | Horaire affiché |
|---|---|---|---|---|
| CPX02 | 1 / 1 Go / 20 Go | 6,49 | 5,49 | 0,0088 |
| CPX12 | 1 / 2 Go / 40 Go | 11,99 | 9,99 | 0,0160 |
| CPX22 | 2 / 4 Go / 80 Go | 19,99 (NBG1 seul listé) | 16,99 | 0,0272 |
| CPX32 | 4 / 8 Go / 160 Go | 35,99 (NBG1 seul listé) | 30,49 | 0,0489 |
| CPX42 | 8 / 16 Go / 320 Go | 69,99 (NBG1 seul listé) | 59,49 | 0,0953 |
| CPX52 | 12 / 24 Go / 480 Go | 100,99 (NBG1) | 85,49 | non affiché |
| CPX62 | 16 / 32 Go / 640 Go | 130,49 (NBG1) | 110,99 | non affiché |

Remarque : pour CPX22 et au-dessus, la page ne liste que NBG1 et HEL1 en UE alors que la doc des sites coche le Cloud Shared AMD pour Falkenstein ; je n'ai pas tranché (https://docs.hetzner.com/cloud/general/locations, consulté le 04/12/2026). La page liste aussi des CPX11/21/31/41/51 réservés aux sites américains (non pertinent).

General Purpose CCX (dédié AMD), pour mémoire (https://www.hetzner.com/cloud/general-purpose/, consulté le 04/12/2026) : CCX13 2 vCPU / 8 Go : 43,49 (NBG1) ou 36,99 (HEL1), horaire 0,0593 ; CCX23 4 / 16 Go : 86,49 ou 73,49 ; CCX33 8 / 32 Go : 138,99 ou 117,99.

Facturation : un serveur a un prix horaire et un plafond mensuel ; on paie le minimum des deux ; toute heure commencée est facturée ; un serveur éteint est facturé jusqu'à sa suppression. (https://docs.hetzner.com/cloud/billing/faq, consulté le 04/12/2026 ; page datée du 07/07/2020, texte identique sur les pages produits)

## 3. IPv4, IPv6, trafic

- IPv4 principale : 0,50 €/mois HT (0,0008 €/h) ; IPv6 principale gratuite ; au plus une de chaque par serveur ; une IPv4 non attachée est facturée tant qu'elle existe. (https://docs.hetzner.com/cloud/servers/primary-ips/overview, consulté le 04/12/2026 ; page « last change » 28/06/2022, antérieure aux hausses de 2026 : la valeur actuelle n'est pas confirmée)
- Les pages produits mentionnent « Price incl. IPv4 » à côté des prix de serveurs, ce qui indique que le prix affiché inclut l'IPv4 ; le détail du calcul n'est pas donné. (https://www.hetzner.com/cloud/regular-performance/, consulté le 04/12/2026)
- Floating IP : la page affiche « 1,00 € par IPv6 par mois » (libellé ambigu) ; prix de la Floating IPv4 non trouvé. (https://www.hetzner.com/cloud/cost-optimized/, consulté le 04/12/2026)
- Trafic : 20 To inclus par serveur dans la zone UE pour les gammes CX/CAX/CPX/CCX13-23 (30 To CCX33, 40 To CCX43, etc.) ; au-delà, la page affiche « € 1.00 per hour, excl. VAT » par To supplémentaire (libellé tel qu'affiché, vraisemblablement 1,00 € par To ; la FAQ ne donne pas le tarif mais indique une facturation par blocs de 100 Mo). Seul le trafic sortant est facturé ; entrant et interne (réseau privé, autres serveurs Hetzner de la même zone) gratuits. Des alertes à 75 % et 100 % sont envoyées sans plafonner la consommation. (https://www.hetzner.com/cloud/cost-optimized/ ; https://docs.hetzner.com/cloud/billing/faq, consulté le 04/12/2026)

## 4. Sauvegardes, snapshots, volumes

- Backups (option) : 20 % du prix du serveur, par mois, forfait fixe ; sauvegarde quotidienne automatique ; 7 emplacements, le plus ancien est écrasé ; liées au serveur et supprimées avec lui ; n'incluent pas les volumes. Les pages affichent « à partir de 1,0980 € » (= 20 % de 5,49 €). (https://docs.hetzner.com/cloud/billing/faq ; https://docs.hetzner.com/cloud/servers/backups-snapshots/overview, doc modifiée le 03/09/2026 ; https://www.hetzner.com/cloud/regular-performance/, consulté le 04/12/2026). Aucune mention de restauration à un instant donné.
- Snapshots : 0,0143 €/Go/mois HT, facturés sur l'espace compressé ; manuels ; conservés jusqu'à suppression. (https://www.hetzner.com/cloud/cost-optimized/, consulté le 04/12/2026)
- Volumes : 10 Go à 10 To, par pas de 1 Go, jusqu'à 16 par serveur, triple réplication, pas de backup ni snapshot des volumes (jusqu'à 5 000 IOPS soutenus / 200 Mo/s). Le **prix actuel au Go n'est pas affiché** dans le HTML récupéré (https://www.hetzner.com/cloud/block-storage) ni dans la doc (renvoi vers cette page). Seul chiffre trouvé : 0,04 €/Go/mois HT dans l'annonce de lancement de 2018, probablement périmé (https://www.hetzner.com/news/12-18-volumes, via résultat de recherche, consulté le 04/12/2026). (https://docs.hetzner.com/cloud/volumes/overview, doc modifiée le 01/08/2023)

## 5. Réseau

- Cloud Firewall : gratuit (« We do not charge for our Cloud Firewalls »), avec état ; règles modifiables « at any time », sélecteurs par labels ; 5 firewalls par serveur, 500 règles par firewall ; suivi de connexions relevé à 120 000 par IPv4 et par IPv6 dans le journal. Les pages produits disent que les fonctions de gestion sont disponibles par API REST et CLI ; le détail de l'appel de modification des règles n'a pas été relu dans la référence API. (https://docs.hetzner.com/cloud/firewalls/overview ; https://docs.hetzner.cloud/whats-new, consulté le 04/12/2026)
- Private Networks : gratuits (« We do not charge for our Cloud Networks ») ; 3 réseaux par serveur, 100 ressources par réseau ; sous-réseaux limités à une même zone réseau ; le trafic privé est gratuit. (https://docs.hetzner.com/cloud/networks/overview, consulté le 04/12/2026)

## 6. Object Storage (compatible S3)

- Sites : Falkenstein (FSN1), Nuremberg (NBG1), Helsinki (HEL1). (https://www.hetzner.com/storage/object-storage, consulté le 04/12/2026)
- Prix de base : 6,49 €/mois HT (0,0104 €/h, plafonné), qui inclut 1 To de stockage et 1 To de sortie ; facturé dès qu'il existe au moins un bucket, même vide : c'est donc un minimum mensuel de 6,49 € dès le premier bucket. Au-delà : stockage « 0,0087 € par To-heure » (affichage tel quel) et sortie 1,00 € par To. Entrée, trafic interne eu-central et appels API S3 gratuits ; objet facturé 64 Ko minimum ; 100 buckets de 100 To maximum ; quota non reporté. (https://www.hetzner.com/storage/object-storage, consulté le 04/12/2026)

## 7. Hausses de prix 2025-2026

- 01/04/2026 : annonce du 23/02/2026 ; hausse « for both new orders and existing products », produits non détaillés dans le texte. (https://www.hetzner.com/pressroom/statement-price-adjustment/, consulté le 04/12/2026)
- 15/06/2026 08:00 CEST : annonce du 27/05/2026 ; hausse des mensualités des serveurs dédiés et de tous les plans Cloud, tous sites, pour **nouvelles commandes et redimensionnements** ; serveurs existants inchangés ; **IPs, stockage, Load Balancers, Volumes, Snapshots, Object Storage non concernés**. Cause invoquée : coûts d'achat du matériel. (https://www.hetzner.com/pressroom/standardization-and-price-adjustment-of-our-server-products/ ; https://docs.hetzner.cloud/whats-new, consulté le 04/12/2026)
- Les deux textes ne se recoupent pas explicitement sur le sort des serveurs existants ; je n'ai pas de tableau officiel avant/après.
- 10/11/2026 : baisse de 15 % des CPX et CCX à Helsinki (HEL1), nouvelles commandes et rescales ; nouveaux prix « valid until further notice ». (https://www.hetzner.com/pressroom/price-reduction-cloud-servers-in-helsinki-now-15-percent-cheaper/, consulté le 04/12/2026)
- 16/10/2025 : nouvelle structure de gammes (voir 2) ; 06/10/2026 CPX02 et 07/07/2026 CPX12 ajoutés en UE. (https://docs.hetzner.cloud/whats-new, consulté le 04/12/2026)

## 8. Sites

- Six sites : Falkenstein (fsn1, DE), Nuremberg (nbg1, DE), Helsinki (hel1, FI) en zone eu-central ; Ashburn (ash), Hillsboro (hil), Singapour (sin). **Aucun site en France.** Hetzner possède et exploite ses trois parcs de centres de données en Allemagne et Finlande ; aux USA et à Singapour, de la colocation. (https://docs.hetzner.com/cloud/general/locations, doc modifiée le 11/11/2026, consulté le 04/12/2026)

## 9. RGPD

- Société : Hetzner Online GmbH, Industriestraße 25, 91710 Gunzenhausen, Allemagne ; registre d'Ansbach HRB 6089 ; TVA DE812871812. (https://www.hetzner.com/AV/DPA_en.pdf, consulté le 04/12/2026)
- Contrat de sous-traitance (DPA, art. 28 RGPD) : modèle en allemand et anglais ; à conclure dans le compte client (`accounts.hetzner.com/account/dpa`, dans le compte client et non dans la Console Cloud d'après la doc), en cochant une case, sans signature ; Hetzner ne crée ni ne signe de contrat individuel ; jusqu'à six DPA simultanés ; le client précise catégories de données et personnes concernées (annexe 1). Version du modèle : 1.1 du 10/02/2025. (https://docs.hetzner.com/general/company-and-policy/data-protection-at-hetzner/, doc modifiée le 20/07/2026 ; https://www.hetzner.com/AV/DPA_en.pdf, consulté le 04/12/2026)
- Lieu : le DPA dit que le traitement a lieu exclusivement dans l'UE ou l'EEE, tout transfert vers un pays tiers exigeant l'accord préalable du client ; l'annexe 3 précise que pour un site UE, les données sont traitées dans l'UE, et que support technique et client sont assurés dans l'UE. (https://www.hetzner.com/AV/DPA_en.pdf ; https://www.hetzner.com/AV/subcontractors.pdf, consulté le 04/12/2026)
- Sous-traitants (annexe 3, version 1.3 du 08/08/2024) : Hetzner Finland Oy (location de bâtiment, support technique, Finlande) ; pour les États-Unis : Hetzner US LLC, NTT Global Data Centers Americas, QTS Investment Properties Hillsboro ; pour Singapour : Hetzner Singapore Pte. Ltd. et NTT Global Data Centers SG1. Aucun sous-traitant allemand listé. (https://www.hetzner.com/AV/subcontractors.pdf, consulté le 04/12/2026)
- Lieu des sauvegardes : les Backups sont des copies du disque du serveur, liées à lui ; la doc ne donne pas de lieu distinct, non trouvé dans la doc officielle de lieu séparé de celui du serveur.

## 10. Offre managée de conteneurs ou PaaS

- Non, pour ce que j'ai lu : les pages Cloud ne présentent que serveurs, réseaux, stockage, Load Balancers ; le journal 2025-2026 ne cite aucun PaaS ni service de conteneurs managé ; les « one-click apps » sont des images préinstallées sur un serveur (Docker CE, Coolify, GitLab CE, Grafana, etc.) que le client administre. Un tutoriel communautaire décrit Kubernetes managé via un tiers (Edka), hors offre Hetzner. (https://www.hetzner.com/cloud/, https://docs.hetzner.cloud/whats-new, consulté le 04/12/2026)
- Je n'ai pas lu de page officielle qui dise explicitement « Hetzner ne propose pas de PaaS » ; la conclusion repose sur l'absence dans les pages et le journal.

## Non trouvé / non tranché

- Prix actuel des Volumes au Go ; prix de la Floating IPv4 ; confirmation du prix de l'IPv4 après le 01/04/2026.
- Tarif exact du trafic excédentaire (libellé « par heure » à l'affichage) ; disponibilité réelle des plans (mention « unavailable »).
- Falkenstein pour CPX22 et au-dessus et pour CX/CAX (non listé sur les pages produits).
- Appel d'API précis pour modifier les règles de firewall (hcloud) ; lieu distinct des sauvegardes ; tableau avant/après des hausses.
