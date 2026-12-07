# Arpendo — Chiffrage des coûts

*Annexe au document de cadrage (`01-cadrage.md`, §17 point 2).*

> **Ce document ne contient que ce que le projet va payer.** Le coût d'hébergement — la VM, la
> sauvegarde de la base, les domaines et la montée de taille — est décidé et calculé dans l'ADR
> `backend-05`, aux tarifs relevés à la source les 4 et 5 décembre 2026 : ce document y renvoie
> sans en recopier le détail.
>
> **Les autres tarifs ont été relevés à la source le 10 août 2026.** Les postes marqués ⛔ n'ont
> pas pu être vérifiés et ne sont pas chiffrés.

---

## 1. La facture d'aujourd'hui — MVP, 10 joueurs simultanés au plus

Architecture : une VM Hetzner CX23 exécutant `caddy`, `api`, `worker`, `postgres` et `pg-backup`,
plus une Storage Box BX11 pour les archives WAL-G (cadrage §13.7).

**10,72 € HT, soit environ 12,9 € TTC par mois** : la VM, la Storage Box et les domaines. Le détail
par poste est dans l'ADR `backend-05`, « Décision ».

> **TVA — tranché le 30 août 2026 : compte au nom d'un particulier, +20 %.** Le **TTC est donc le
> budget de référence**, pas le HT. L'ancienne branche « structure avec numéro de TVA
> intracommunautaire, autoliquidation » était inexacte : Scaleway SAS, qui garde les domaines, est
> français et facture la TVA française à une entreprise française comme à un particulier. Le seul
> régime qui rendrait la TVA récupérable est l'assujettissement au réel — hors de portée d'une
> auto-entreprise en franchise en base, d'où le choix du compte personnel.

### Ce qui est à 0 € et le restera

| Poste | Pourquoi c'est gratuit |
|---|---|
| **Mapbox** | Palier gratuit de **25 000 MAU/mois**. Le scénario le plus large du cadrage en compte 5 000 |
| **Licence de géolocalisation** | Tracelet, Apache 2.0 (§13.2) |
| **Sentry** | Plan Developer : 1 utilisateur, 5 000 erreurs/mois, 5 Go de logs, 5 M spans, rétention 30 jours, **1 moniteur d'uptime** |
| **TLS** | Caddy + Let's Encrypt, automatique |
| **DNS** | Gratuit : la zone d'un domaine enregistré chez Scaleway ne se facture pas. Le tarif de 0,007 €/h (**5,11 €/mois**) ne vise que la zone d'un domaine **externe** hébergée chez Scaleway — un registrar tiers fournit sa propre zone gratuitement, et un enregistrement A vers l'IPv4 suffirait. Ce n'est donc pas ce qui a fait choisir Scaleway comme registrar : c'est le prix au **renouvellement** (`.com` 12,34 contre 13,49 chez OVH ; `.fr` 5,98 contre 7,79, HT/an) |
| **Pare-feu** | Cloud Firewall de Hetzner, gratuit (ADR `backend-04`, « Sources ») |

### Frais hors abonnement

| Poste | Montant | Quand |
|---|---|---|
| Compte développeur Google Play | **25 $**, une seule fois | Avant la première publication |
| Compte développeur Apple | **99 $/an** | Phase 2 seulement — iOS est repoussé (§3) |

---

## 2. Ce que le projet paiera, et à quel signal exactement

Chaque dépense future est attachée à un **événement observable**, jamais à une intention.

| Déclencheur | Ce qu'on active | Delta |
|---|---|---|
| L'application quitte la piste de test interne pour une **publication publique** | CDN ou WAF de bordure | Hors budget du MVP, à chiffrer ce jour-là (ADR `backend-05`) |
| CPU au-dessus de 70 % en pointe, mémoire sous tension, ou disque rempli à plus de 70 % | VM d'une taille au-dessus | ADR `backend-05` |
| Plus de 40 lots/s en pointe | Plusieurs processus d'`api` sur la même VM | ADR `backend-01`, `backend-05` |
| Le quota de **5 000 erreurs/mois** de Sentry Developer est atteint | Sentry Team | **+26 $/mois** |
| Une **seconde instance d'API sur une seconde machine** devient nécessaire | Seconde machine, répartiteur de charge et Redis managé | À rechiffrer ce jour-là : le dernier chiffrage portait sur Scaleway |

---

## 3. Trajectoire de coût

Le coût d'hébergement à 10, 50 et 500 joueurs est projeté dans l'ADR `backend-05` (« Les autres options, pour
mémoire ») : **environ 12,9 € TTC par mois à 10 comme à 50 joueurs, environ 25 € TTC à 500**
(CX43). Ce sont des projections : le cadre fixé compte 10 joueurs simultanés au plus, et la taille
ne monte que sur un signal observé (§2). **C'est une estimation d'ingénierie, pas une donnée
vérifiée** — à recalibrer par le test de charge prévu en §13.11.

**Le budget de 150 €/mois accepté avant revenus** (cadrage §3) laisse donc une large marge. À
5 000 joueurs, **l'architecture change** : seconde machine, répartiteur de charge et cache
partagé. Ce palier est à rechiffrer le moment venu.

---

## 4. Mapbox — le seul poste dont la facture n'est pas bornée

Les applications construites avec le Maps SDK for Android sont facturées au **monthly active
user (MAU)**, catégorie *Maps SDKs for Mobile*.

| Tranche de MAU mensuels | Coût par tranche de 1 000 |
|---|---|
| **Jusqu'à 25 000** | **Gratuit** |
| 25 001 – 125 000 | 4,00 $ |
| 125 001 – 250 000 | 3,20 $ |
| 250 001 et au-delà | 2,40 $ |

**Deux règles de comptage qui comptent :** un utilisateur devient MAU dès qu'il **affiche une
carte** ; et **désinstaller puis réinstaller consomme un MAU supplémentaire**. Le ratio
MAU / joueurs réels n'est donc **jamais égal à 1**.

**Seuils :** premier euro à 25 001 MAU · 10 $ à 27 500 · 50 $ à 37 500 · **100 $ à 50 000** ·
500 $ à 156 250. La progression est linéaire et douce — **Mapbox n'est pas un mur de croissance.**

⚠️ **Le risque est l'abus d'un jeton, pas la croissance.** Deux canaux facturent qui détient un
jeton valide : les MAU ci-dessus (un SDK usurpé en fabrique à volonté) et les **requêtes directes
de tuiles** — 200 000 gratuites par mois, puis 0,25 $ le millier. Un total de 200 000 MAU
coûterait **640 $/mois**, sans aucun signal préalable. C'est le seul poste du projet capable de
produire une facture surprise à trois chiffres — d'où le dispositif du cadrage §13.10 : aucun
jeton dans l'APK, un jeton temporaire d'une heure émis par l'api aux sessions authentifiées,
coupure par suppression du secret serveur.

---

## 5. Alertes de budget à configurer

Classées par dégât maximal possible, pas par coût nominal.

| Priorité | Poste | Garde-fou |
|---|---|---|
| **1** | **Mapbox** | Alerte **dès le premier dollar facturé** (seuil 25 000 MAU). Aucun jeton dans l'APK : jeton temporaire d'une heure émis par l'api, secret serveur à portée minimale, coupure par suppression de ce secret (cadrage §13.10, `documents/setup/mapbox.md`). **Surveiller le ratio MAU / joueurs actifs réels** — une divergence est la signature d'un abus |
| **2** | **Sentry** | Filtrage entrant et échantillonnage configurés **dès le jour 1**, en même temps que le scrubbing PII (§13.10). 5 000 erreurs se consomment en heures si une exception boucle en arrière-plan |
| **3** | **CDN / WAF de bordure** *(une fois activé)* | Alerte à fixer avec l'offre choisie, à la publication publique |
| **4** | **Disque de la VM** | La base croît de façon monotone : la facture ne bouge pas, mais le disque se remplit. La purge des positions à 72 h (§12.3) **est un garde-fou**, pas seulement une obligation RGPD ; au-delà de 70 % de disque, la VM monte d'une taille (ADR `backend-05`) |
| **5** | Compte Hetzner | Alerte de coût à 50 € puis 100 € HT, posée dans la console (« Usage ») : un courriel, pas un plafond. Filet contre ce qu'un jeton d'API fuité provisionnerait hors de la capacité prévue (ADR `backend-05`) |

> **Ce qui n'a pas besoin d'alerte propre :** la VM, base comprise, et la Storage Box sont
> facturées à la **capacité provisionnée**. Leur facture est prévisible au centime et ne peut pas
> déraper toute seule. N'alerter que là où la facture peut surprendre — sinon on s'habitue à les
> ignorer.

---

## 6. À vérifier avant d'engager quoi que ce soit ⛔

1. ~~Raccordement de l'instance PostgreSQL managée au Private Network.~~ **Sans objet depuis le
   7 décembre 2026** : la base tourne en conteneur sur la VM, sans service managé (ADR
   `backend-03`).
2. ~~Régime de TVA applicable.~~ **Tranché le 30 août 2026** : compte particulier, +20 %, budget de référence en TTC.
3. ~~Comportement au dépassement des 5 M requêtes WAF sur les plans Starter et Professional.~~
   **Sans objet depuis le 7 décembre 2026** : le WAF de Scaleway n'est plus prévu ; le CDN ou WAF
   de bordure se choisit à la publication publique (§2).
4. **Taux de change EUR/USD du jour** — Sentry, Google Play et Apple sont facturés en dollars.
   La conversion « 26 $ ≈ 24 € » utilisée ici est un ordre de grandeur.
5. ~~Recherche « ARPENDO » sur les stores, disponibilité des domaines.~~ **Faites le 30 août
   2026** : aucune application de ce nom sur Play Store ni App Store, et `arpendo.com` comme
   `arpendo.fr` sont **réservés chez Scaleway** (cadrage §18.10).
6. **Revérifier les tarifs avant tout engagement pluriannuel.** Scaleway a augmenté ses prix au
   1er juin 2026, OVHcloud au 1er avril, Hetzner au 1er avril et au 15 juin. Toute liste de prix
   tierce est périmée par construction — c'est ce qui a produit les chiffres erronés de la
   première version de §13.7.

---

## Sources

- ADR `backend-05` et ses sources, pour l'hébergement (Hetzner, relevés des 4 et 5 décembre 2026)
- [Mapbox — Pricing](https://www.mapbox.com/pricing) (section *Maps SDKs for Mobile*)
- [Mapbox — Maps SDK for Android, Pricing guide](https://docs.mapbox.com/android/maps/guides/pricing/)
- [Scaleway — Tarifs Network](https://www.scaleway.com/fr/tarifs/network/) (DNS)
- [Sentry — Pricing](https://sentry.io/pricing/)
- [Silicon.fr — Scaleway augmente ses prix](https://www.silicon.fr/cloud-1370/scaleway-hausse-prix-227020) (détail des hausses du 1er juin 2026)
