# Faits Scaleway pour l'hébergement d'Arpendo

Date de consultation : 04/12/2026 (sortie de `date` : Fri Dec 4 2026).

## Limite de méthode (à lire d'abord)

- Les pages de tarifs et la plupart des pages de documentation de scaleway.com répondent **HTTP 403** aux outils automatisés (WebFetch ; 403 aussi sur /en/pricing/, /en/pricing/virtual-instances-pricing/, /en/pricing/managed-databases-pricing/, /en/docs/.../manage-backups/). Je n'ai pas contourné ce blocage.
- Les faits ci-dessous viennent donc de **résumés de recherche restreinte à scaleway.com**, qui citent des pages officielles. Aucun prix n'a été lu directement sur la page. Chaque chiffre est à re-contrôler dans la console ou sur la page de tarifs avant décision.
- Les colonnes des tableaux de tarifs sont arrivées sans en-têtes : l'attribution de certaines lignes (nœud / gestion / Multi-AZ) est marquée comme incertaine.
- Les prix sont en euros, **hors taxes** (les tarifs Scaleway sont affichés HT ; l'FAQ Instances le dit explicitement pour l'IPv4). La TVA n'est pas incluse.
- Date de consultation de tout ce qui suit : 04/12/2026.

## Changement de prix en cours (contexte de tous les chiffres)

- Un billet d'avril 2026 annonce des hausses au 01/06/2026 ; DEV1-S passe de 0,0088 à 0,00898 €/h. (https://www.scaleway.com/en/blog/a-transparent-update-on-scaleway-pricing/, consulté le 04/12/2026)
- Un billet plus récent (« hardware supercycle ») annonce une seconde série de hausses **au 01/01/2027** ; la page /en/pricing/ le signale aussi. (https://www.scaleway.com/en/blog/navigating-the-hardware-supercycle-and-impact-on-scaleway-pricing/, consulté le 04/12/2026)
- Conséquence : les deux prix relevés par l'étude (DEV1-S 0,00898 et DB-DEV-S 0,0156) sont ceux d'avant le 01/01/2027 ; la facture de janvier sera plus haute.

## 1. Instances

- DEV1-S : 2 vCPU, 2 Go ; 0,00898 €/h HT, soit environ 6,55 €/mois (page de tarifs ; billet d'avril). Au 01/01/2027 : 0,008976 -> 0,010008 €/h selon le billet « supercycle » (environ 7,31 €/mois, calcul 730 h). L'écart 0,00898/0,008976 est un arrondi entre deux pages. (https://www.scaleway.com/en/pricing/virtual-instances-pricing/ ; https://www.scaleway.com/en/blog/navigating-the-hardware-supercycle-and-impact-on-scaleway-pricing/, consultés le 04/12/2026)
- DEV1-M : 3 vCPU, 4 Go, 300 Mbit/s ; 0,0202 €/h, environ 14,74 €/mois. Prix post-01/01/2027 : non trouvé. (https://www.scaleway.com/en/pricing/virtual-instances/, consulté le 04/12/2026)
- DEV1-L : 0,04284 -> 0,047767 €/h au 01/01/2027 ; DEV1-XL : 0,065076 -> 0,07256 €/h. vCPU/RAM non relevés. (billet supercycle, consulté le 04/12/2026)
- Gamme PLAY2 (bac à sable, sans SLA garanti) : PICO 1 vCPU / 2 Go 0,01428 €/h (~10,42 €/mois) ; NANO 2 vCPU / 4 Go 0,02754 €/h (~20,10 €) ; MICRO 4 vCPU / 8 Go 0,05508 €/h (~40,20 €). (https://www.scaleway.com/en/play2/ ; https://www.scaleway.com/en/pricing/virtual-instances/, consultés le 04/12/2026)
- Gamme PRO2 (production, SLA 99,99 %) : XXS 2 vCPU / 8 Go, 350 Mbit/s, 0,0561 €/h (~40,95 €) ; XS 4 vCPU / 16 Go 0,1122 €/h (~81,90 €) ; M 16 vCPU / 64 Go 0,44676 €/h (~326,13 €). (https://www.scaleway.com/en/pricing/virtual-instances/, consulté le 04/12/2026)
- IPv4 flexible : 0,004 €/h HT selon la FAQ Instances ; le billet d'avril annonce 0,005 €/h au 01/06/2026 (donc probablement le tarif actuel, non confirmé sur une page courante). Ordre de grandeur mensuel : 2,9 à 3,65 €. IPv6 routée flexible : gratuite ; jusqu'à 5 IPv4 flexibles routées. (https://www.scaleway.com/en/docs/faq/instances/ ; billet d'avril, consultés le 04/12/2026)
- Trafic sortant et IPv6 : la page de tarifs dit que les prix incluent le trafic sortant et l'IPv6 ; le stockage (local, bloc) et les IPv4 publiques attachées sont exclus. (https://www.scaleway.com/en/pricing/virtual-instances/, consulté le 04/12/2026) Plafond de bande passante par type : voir https://www.scaleway.com/en/docs/instances/reference-content/instances-bandwidth-overview/ (non lu).
- Volume bloc : prix à l'Instance **non trouvé**. Seul relevé : stockage local SSD 0,000049 -> 0,000054 €/Go/h au 01/01/2027. Prix du bloc des bases (voir §2) : 0,0993 €/Go/mois (5K IOPS).

## 2. Managed Database for PostgreSQL

- DB-DEV-S : 2 vCPU, 2 Go ; 0,0156 €/h (nœud principal). Le billet supercycle décompose : nœud 0,0136 + frais de gestion 0,002 (somme = 0,0156, mon inférence). Frais de gestion 0,002 -> 0,003 €/h au 01/01/2027 ; le nouveau prix du nœud seul **n'a pas été trouvé**. Mensuel actuel : environ 11,39 €. (https://www.scaleway.com/en/pricing/managed-databases/ ; billet supercycle, consultés le 04/12/2026)
- DB-DEV-S en Multi-AZ (HA) : lignes 0,0136 (nœud) et 0,0075 (gestion) €/h, hausse au 01/01/2027 : gestion 0,0075 -> 0,012, nœud 0,0136 -> 0,0203 (attribution incertaine, colonnes sans en-têtes). Le prix HA total n'est pas établi. (mêmes URL, 04/12/2026)
- DB-DEV-M : 3 vCPU, 4 Go ; trois valeurs horaires 0,0382 / 0,0183 / 0,0146 ; le billet suggère nœud 0,0183 et gestion Multi-AZ 0,0146, avec 0,0376 et 0,0222 au 01/01/2027. Attribution non confirmée. (mêmes URL, 04/12/2026)
- DB-GP-XS : 4 vCPU, 16 Go ; 0,1906 €/h dans une colonne ; autre ligne 0,0995 -> 0,1034 ; Multi-AZ 0,0729 -> 0,0933. Autres tailles : non relevées.
- Stockage : bloc 0,0993 €/Go/mois (5K IOPS) ou 0,1489 (15K IOPS), jusqu'à 10 To ; le SSD local n'existe que sur les anciens nœuds DB-DEV-X/DB-GP-X. Sauvegardes et snapshots : 0,03 €/Go/mois (donc **non gratuits au-delà** d'un éventuel quota, non trouvé). (https://www.scaleway.com/en/pricing/managed-databases/, consulté le 04/12/2026)
- Sauvegardes : activées par défaut, une par jour, conservées 7 jours (paramétrable). Deux types : sauvegardes logiques (export par base, restauration de minutes à plusieurs heures, jusqu'à « plusieurs heures » pour les grosses) et snapshots (copie disque, restauration en quelques minutes, uniquement avec volume bloc). Restauration vers la base d'origine ou une nouvelle, **dans la même région seulement**. (https://www.scaleway.com/en/docs/managed-databases-for-postgresql-and-mysql/how-to/manage-backups/, consulté le 04/12/2026)
- **Restauration à un instant donné (PITR) : non trouvée dans la doc officielle.** Deux recherches ciblées (docs, FAQ, CLI `scw rdb`, tutoriels) ne renvoient que sauvegardes quotidiennes et snapshots. Les seules mentions de PITR chez Scaleway sont des tutoriels pour une base auto-hébergée (pgBackRest ou Barman vers Object Storage). Je n'ai pas pu lire la page des sauvegardes (403) : l'absence est une absence de résultat, pas une négation écrite. (mêmes URL + https://www.scaleway.com/en/docs/tutorials/backup-postgresql-pgbackrest-s3/, consulté le 04/12/2026)
- Haute disponibilité : mode HA / Multi-AZ avec réplication existe (prix : voir ci-dessus, incomplet).
- Réseau privé : prix et modalités **non trouvés** dans ce que j'ai pu lire.
- Versions de PostgreSQL : la page de mises à jour cite PostgreSQL 16 et 17 ; la page d'API cite 11 à 15 (contradiction, pages anciennes, environ 400 jours). (https://www.scaleway.com/en/docs/managed-databases-for-postgresql-and-mysql/reference-content/pg-version-updates/, consulté le 04/12/2026)
- Extensions : PostGIS disponible (postgis, raster, tiger_geocoder, topology ; 3.5 sur PG 16 et 17), pgvector, Timescale, pgRouting, environ 25 autres. **`h3` : seulement dans la page de mises à jour des versions (H3 PG 4.2.3 sur PG 17, 4.1.4 sur PG 16), absent du tableau de référence des extensions ; une demande de fonctionnalité h3-pg existe sur feature-request.scaleway.com.** Statut réel non confirmé. (https://www.scaleway.com/en/docs/managed-databases-for-postgresql-and-mysql/reference-content/postgresql-extensions/ ; https://feature-request.scaleway.com/posts/484/add-h3-pg-postgres-extension, consultés le 04/12/2026)

## 3. Serverless Containers

- Modèle : facturation à la milliseconde, vCPU-s et Go-s, plus requêtes. Trafic entrant et sortant gratuits, stockage éphémère gratuit. (https://www.scaleway.com/en/pricing/serverless/ ; https://www.scaleway.com/en/docs/serverless-containers/faq/, consultés le 04/12/2026)
- Palier gratuit mensuel par compte : 400 000 Go-s et 200 000 vCPU-s. (mêmes URL)
- Tarifs : 0,000002 €/Go-s (page de tarifs ; le billet dit 0,000001 -> 0,000002 au 01/06/2026) ; 0,00001 €/vCPU-s, annoncé à 0,000014 au 01/01/2027. (https://www.scaleway.com/en/pricing/serverless/ ; billets, consultés le 04/12/2026)
- Prix par requête et palier de requêtes des Containers : **non trouvés** (seul Functions en a un dans les résultats).
- `min-scale` : 0 = instances arrêtées après 15 minutes d'inactivité ; 1 ou plus = instances gardées prêtes (réduit les démarrages à froid), avec impact sur le coût (l'instance reste facturée ; montant non publié séparément, à calculer avec les tarifs ci-dessus). (https://www.scaleway.com/en/docs/serverless-containers/concepts/, consulté le 04/12/2026)
- Délai d'expiration d'une requête HTTP : réglable de 10 secondes à 60 minutes ; au-delà, Serverless Jobs (24 h). Concurrence : cible souple 80 par instance ; échelle max 200. (https://www.scaleway.com/en/docs/serverless-containers/reference-content/containers-limitations/, consulté le 04/12/2026) La FAQ précise que le produit est conçu pour des requêtes HTTP, pas des tâches de fond longues.
- Streaming HTTP / SSE / WebSocket : **non trouvé dans la doc officielle** ; une connexion SSE de quelques minutes est compatible avec le plafond de 60 minutes mais rien ne confirme le streaming de la réponse.
- Déclencheurs : cron (syntaxe UNIX, fuseau réglable, UTC par défaut), SQS, NATS. Fréquence minimale et garanties de livraison cron : **non trouvées** ; relance jusqu'à 3 fois sur code >= 300 pour les déclencheurs de file. (https://www.scaleway.com/en/docs/serverless-containers/how-to/add-trigger-to-a-container/, consulté le 04/12/2026)
- Démarrage à froid publié pour Containers : **non trouvé**.

## 4. Serverless SQL Database

- Moteur PostgreSQL, mais la page dit de passer par Managed Databases si on exige la compatibilité stricte. Facturation à l'usage (vCPU, stockage), facturation dès 1 Go (~0,10 €/mois) même vide ; 0,000038 €/vCPU-s, sans changement au 01/01/2027. (https://www.scaleway.com/en/serverless-sql-database/, consulté le 04/12/2026)
- Mise en veille : inactive après 5 minutes sans requête, facturation du calcul arrêtée. Réveil : généralement moins de 5 secondes ; recommandation d'un minimum de 1 vCPU pour l'éviter. (https://www.scaleway.com/en/docs/serverless-sql-databases/concepts/, consulté le 04/12/2026)
- Extensions : plus de 30, dont PostGIS et pgRouting, **pas h3**. (https://www.scaleway.com/en/docs/serverless-sql-databases/reference-content/supported-postgresql-extensions/, consulté le 04/12/2026)
- Statut GA ou bêta, `LISTEN/NOTIFY`, restauration à un instant donné : **non trouvés**.

## 5. Container Registry

- Images privées : 0,027 €/Go/mois ; sortie inter-régionale 0,033 €/Go, intra-régionale et entrante gratuites. Aucun palier gratuit pour les images privées trouvé ; images publiques : franchise jusqu'à 75 Go. (https://www.scaleway.com/en/pricing/containers/, consulté le 04/12/2026)

## 6. Régions

- fr-par (Paris), nl-ams (Amsterdam), pl-waw (Varsovie), plus it-mil (Milan) ; chacune à trois zones. Serverless Containers y est listé disponible dans les quatre. Une maintenance d'infrastructure fr-par est annoncée le 08/12/2026, 09 h-19 h CET, touchant Functions et Containers. (https://www.scaleway.com/en/product-availability-by-region/ ; https://status.scaleway.com/, consultés le 04/12/2026)
- Disponibilité à Paris de Managed Database et Serverless SQL Database : non vérifiée sur la page de disponibilité.

## 7. RGPD

- Société : SCALEWAY S.A.S. (société par actions simplifiée, capital de 214 410,50 EUR selon les conditions particulières) ; la nationalité (France) découle de la forme SAS et des mentions « Paris, France », non d'une phrase des pages lues. (https://www-uploads.scaleway.com/Specific_Conditions_Containers_Services_v17072024_1fb3cf8bfe.pdf, consulté le 04/12/2026)
- DPA : version du 01/06/2024 ; Scaleway agit en sous-traitant, avec autorisation générale de recourir à des sous-traitants ultérieurs listés en ligne, et reste responsable de leur conformité. Clauses contractuelles types disponibles. (https://www-uploads.scaleway.com/DPA_2024_ENG_b0abb5cc26.pdf, consulté le 04/12/2026) Version plus récente éventuelle : non vérifiée.
- Sous-traitants : liste sur https://www.scaleway.com/en/subprocessorlist/ (consultée le 04/12/2026 via recherche) : colocations Equinix, Iron Mountain, Digital Realty (traitement en UE), Atempo (France, archivage Object Storage froid), BrainStorm Network (Canada, Dedibox VPS). Liste complète non lue.
- Lieu des données : propre à chaque produit ; ce que j'ai trouvé : Generative APIs « Paris », Transactional Email « UE ». Lieu des sauvegardes de Managed Database : les sauvegardes ne se restaurent que dans la même région ; l'hébergement de leur stockage n'est **pas trouvé**.

## 8. Cockpit

- Données de Scaleway collectées gratuitement ; rétention gratuite dans la période par défaut : 31 jours pour les métriques, 7 jours pour les journaux. Au-delà : métriques 0,0002 € par 10 millions d'échantillons/jour, journaux et traces 0,002 €/Go/jour (la page des services gérés donne un autre taux de métriques, 0,00002 €/million ; incohérence). Données personnalisées : ingestion payante (journaux 0,35 €/Go selon la page des services gérés). Page de doc d'environ 318 jours. (https://www.scaleway.com/en/docs/cockpit/reference-content/cockpit-pricing/ ; https://www.scaleway.com/en/pricing/managed-services/, consultés le 04/12/2026)
