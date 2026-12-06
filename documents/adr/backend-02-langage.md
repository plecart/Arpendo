# ADR backend-02 — Langage de l'API

**Statut : Accepté** le 7 décembre 2026 · proposé le 4 décembre 2026 · chantier 4 bis · voie T.

## Contexte

Le cadrage §13.5 a choisi Python et FastAPI, et a écarté TypeScript parce que son argument principal
— partager le langage avec le client — tombait avec un client en Dart. Depuis le 4 décembre, le client
est en Unity et en C# (étude 01), avec un plugin Kotlin. Le mainteneur pratique TypeScript sur Spell
Army : Next.js, Drizzle, Vercel.

Le code existant, relevé le 4 décembre 2026 (`wc -l`) : **2 148 lignes de source** (migration
comprise) et **4 516 lignes de tests**. Seuls `/health` et `/version` sont exposés.

| Ce qui tombe avec Valkey, quelle que soit l'option | Ce qui sert tel quel ou presque |
|---|---|
| `core/bus.py` (207) et `core/valkey.py` (49) ; `tests/test_bus.py` (277) | réglages typés, journaux JSON, identifiant de requête, Sentry et son filtrage, santé, version, boucle du `worker`, Alembic, moteur et sessions SQLAlchemy asynchrones, Dockerfile, et les tests de chacun |
| Le magasin de `core/rate_limit.py` (199), à changer — pas sa table de dimensions | |

## Options

1. **Garder Python 3.13 et FastAPI.**
2. **Passer à TypeScript** (Node, comme Spell Army), avec `h3-js` pour les cellules.

## Décision

**[T] Garder Python 3.13 et FastAPI.**
- Le changement ne rapporte rien. Aucun des deux langages n'est partagé avec le client : C# n'est ni
  l'un ni l'autre. La charge reste liée aux entrées-sorties (§13.5). `h3-py` est le binding officiel
  d'Uber.
- Il coûte la réécriture d'environ 1 900 lignes de source et 4 200 lignes de tests : c'est ce qui
  reste une fois Valkey retiré.
- L'hébergement ne le demande pas. Vercel exécute FastAPI sans configuration (Python 3.12 à 3.14,
  ASGI, `StreamingResponse` documenté), et une VM, Hetzner retenue comme Scaleway, exécute l'image
  actuelle.
- La familiarité avec TypeScript compte. Mais le critère du cadrage était de pouvoir relire ce que
  l'IA produit, et le dépôt est déjà en Python, sous Pydantic, mypy strict et Ruff.

## Conséquences

- Les trois conditions du §13.5 restent : Pydantic à chaque frontière, mypy strict bloquant, Ruff.
- Le client C# et le serveur Python appliquent la même règle de capture : localement en C#, avec
  autorité côté serveur (étude 04 §1). La règle s'écrit donc deux fois, quel que soit le langage du
  serveur. Une table de cas partagée (positions, résultats attendus), lue par les deux suites de tests,
  garde les deux écritures alignées.
- Aucune contradiction avec le §13.5 : la décision le confirme.

## Sources

- `documents/reference/01-cadrage.md` §13.5 ; `livrables/01-moteur.md` (studio), décision 5.
- Vercel, runtime Python : https://vercel.com/docs/functions/runtimes/python (consulté le
  4 décembre 2026).
