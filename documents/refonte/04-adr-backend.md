# 04 bis — Hébergement du backend : ADR proposés

4 décembre 2026, chantier 4 bis. Le point de départ est l'étude 04 du studio, statuée : SSE au premier
plan, `api` à processus unique, `worker` séparé, Valkey et FCM retirés. Sept brouillons d'ADR, proposés ce
jour-là et acceptés le 7 décembre 2026, sont dans `documents/adr/backend-01` à `backend-07`. Chaque capacité, quota et tarif a été
vérifié à la source officielle le 4 décembre 2026. Les fiches détaillées sont dans les notes de la
session, hors du dépôt.

Le mainteneur a tranché deux points le 4 décembre : **le fournisseur est Hetzner**, où il a déjà un
compte, et **PostgreSQL tourne sur la VM plutôt que chez Neon**. Il l'a fait après avoir vu le pour et
le contre.

## Les options comparées

| | **H — VM Hetzner, PG sur la VM** | A — VM et PG managé Scaleway (étude 04) | A′ — Serverless Containers Scaleway | B — Vercel et Neon | C — VM Hetzner et Neon |
|---|---|---|---|---|---|
| L'étude 04 tient-elle telle quelle ? | oui | oui | non : le `worker` ne peut pas être une boucle, et les Jobs n'ont pas de réseau privé | non : SSE coupée toutes les 5 à 13 min, interrogation de la base par flux, tâches en bêta | oui |
| Ce qu'il faut exploiter | la VM et la base | la VM | aucun serveur, mais des déclencheurs cron et une route de migration | aucun serveur | la VM |
| Restauration de la base | à la minute près sur 7 jours, par WAL-G, **à construire** | sauvegarde horaire, sans PITR | sauvegarde horaire, sans PITR | PITR 7 jours | PITR 7 jours |
| Exposition de la base, CLOUD Act | aucune ; Allemagne, société allemande | réseau privé ; France | réseau privé ; France | publique ; société américaine | publique ; société américaine |
| Coût TTC, 10 / 50 / 500 joueurs | **12,9 / 12,9 / ≈ 25 €** | 32,5 / 32,5 / ≈ 69 € | 32,9 / 32,9 / ≈ 92 € | ≈ 34 / 46 à 66 / 141 à 345 € | ≈ 29 / 29 / 96 € |

## Recommandation

**Héberger l'architecture de l'étude 04 telle quelle sur une VM Hetzner CX23, à Nuremberg, sous
`docker compose` :**
- `caddy`, seul exposé ;
- `api`, à processus unique ;
- `worker`, en boucle ;
- PostgreSQL 17, sans port publié, archivé par WAL-G sur une Storage Box de Hetzner (BX11), en
  Allemagne.

**Coût : 12,9 € TTC par mois**, dans le cadre fixé par le mainteneur le 5 décembre : 10 joueurs
simultanés au plus, les offres les moins chères, et une montée de taille seulement au vu du trafic
(ADR 05).

Tout ce que l'étude a posé en mémoire reste en mémoire. `LISTEN/NOTIFY` et les migrations sont
locaux, et le déploiement du cadrage (§14.1) redevient exact : la CI ouvre le port 22 à sa propre IP
le temps du déploiement, ce qui règle le problème de port soulevé par l'étude. Le prix à payer : la
base est à exploiter. Il faut environ une journée de mise en place, une alerte sur l'archivage, et un
exercice de restauration avant le premier testeur.

## Décisions

1. **[V, tranché le 4 décembre] Une VM Hetzner CX23 à Nuremberg.** Le compose de l'étude 04 y tourne,
   sans Valkey, avec `postgres` et `pg-backup`. A′ et B sont écartés pour des raisons techniques
   (ADR 01).
2. **[T] On garde Python 3.13 et FastAPI** : 88 % de la source survit, et aucun langage n'est partagé
   avec le client C# (ADR 02).
3. **[V, tranché le 4 décembre] PostgreSQL 17 sur la VM.** **[T]** WAL-G archive chaque minute et fait
   une sauvegarde de base par jour, gardée 7 jours, chiffrée, sur la Storage Box, dont les instantanés
   servent de seconde couche. Une seule séquence pour `capture_event` et `game_event`, et un
   verrou de ligne sur la partie : ensemble, ils rendent le curseur du flux sûr. Le schéma des quatre
   tables et la requête de rejeu sont dans l'ADR 03.
4. **[T]** Deux environnements, le poste et la production. Un tag promeut l'image construite sur
   `main`, par SSH derrière un pare-feu ouvert le temps du déploiement. Le modèle de Spell Army ne
   s'applique qu'à moitié : il n'y a pas de préproduction (ADR 04).
5. **[V, cadre fixé le 5 décembre] 10 joueurs simultanés au plus, et les offres les moins chères** :
   CX23 et Storage Box BX11, sans la sauvegarde de VM de Hetzner. **[T]** La facture est bornée par
   la capacité, et la taille ne monte que sur un signal observé (ADR 05).
6. **[T]** Les données restent en Allemagne et le DPA de Hetzner se coche dans le compte. `caddy` sert
   la politique de confidentialité et la page de suppression sur `arpendo.fr` (ADR 06).
7. **[T]** Le code et l'infra sont allégés, pas réécrits. #47 et #48 sont retouchées, #37 et #49
   ajustées, #80 et #92 inchangées (ADR 07).

## Contradictions avec les documents de référence (fichier et §)

**La décision du mainteneur l'emporte** (sortie 2 de la règle `decisions-vs-doc`). L'amendement
revient au chantier 9, par `/contradiction`.

- **`01-cadrage.md` §13.6 et §13.7 (rang 1), sur la base managée.**
  - Avant (§13.6) : « Choisir h3-pg = s'imposer un PostgreSQL auto-hébergé, donc sauvegardes,
    correctifs et HA à sa charge. Inacceptable à moins de 8 h/semaine. »
  - Avant (§13.7) : « PostgreSQL | **Managé** ».
  - Après : PostgreSQL 17 sur la VM Hetzner, sauvegardé par WAL-G (ADR 03).
  - Cascade : #47, #48.
- **`01-cadrage.md` §13.0, §13.7 et §13.11 (rang 1), sur le fournisseur, le schéma et la
  sauvegarde.**
  - Avant : « Fournisseur retenu : Scaleway pour les deux » (§13.7) ; « PostgreSQL managé — UE …
    PITR » (§13.0) ; « PITR du service managé » et « Le serveur est jetable par construction »
    (§13.11).
  - Après : tout sur une VM Hetzner. La restauration à un instant donné passe par WAL-G, et la VM
    porte la base.
  - Fait vérifié au passage : l'offre managée de Scaleway n'a pas de PITR. Le §13.7 promettait donc
    ce que son propre fournisseur n'offre pas.
- **`01-cadrage.md` §13.7 (rang 1), sur les déclencheurs propres à Scaleway** : le CDN et le WAF Edge
  Services, le passage de DEV1 en BASIC2, l'échelle DEV1 et DB-DEV. Ils sont à remplacer à la
  publication publique.
- **`04-chiffrage.md` §1 à §3 (rang 4)** : la facture passe de 27,05 € à 10,72 € HT par mois (ADR 05).
- **Levées** : le §13.10 (port 22 face aux runners sans IP fixe, relevé par l'étude 04), par la règle
  de pare-feu temporaire (ADR 04). Le §13.9, règle 3, et le §14.1 restent exacts.

## Questions restées ouvertes

Aucune question de vision ne reste ouverte : le fournisseur et la base sont tranchés. **À vérifier,
sans décision :**
- la disponibilité de CX23 à Nuremberg, dans la console : la page produit affichait « currently
  unavailable » sans session ;
- l'existence d'une alerte de facturation chez Hetzner (#37) ;
- le moyen de surveiller l'âge de la dernière sauvegarde de base : Sentry Crons au plan Developer
  n'est pas vérifié ;
- la région de stockage de Sentry, pour le registre de traitement ;
- la commande `hcloud` exacte qui ouvre et ferme le 22 (#47) ;
- le plafond du processus unique, d'environ 50 lots/s, à mesurer au test de charge ;
- l'exercice de restauration chronométré, avant le premier testeur (#48).
