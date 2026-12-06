# Refonte — inventaire des contradictions avec les documents de référence (chantier 9b)

> Phase 0 rendue le 06/12/2026. Phase 1 close le 07/12/2026 : les réponses du mainteneur suivent. Elles
> l'emportent sur tout « statut proposé » des sections 2 et 3.

## Réponses du mainteneur (phase 1)

Données le 07/12/2026 à la session du chantier 9b, en réponse à une série de questions groupée.

### Méthode : voie A, les ADR deviennent source de vérité

- **Les ADR acceptés deviennent normatifs.** Ils passent dans un dossier officiel, `documents/adr/`, et
  entrent dans la table « Sources de vérité » de `.claude/pipeline.config.md`. Ils portent la décision
  technique. Le rang exact, et la mise à jour de `CLAUDE.md` et de `.claude/rules/decisions-vs-doc.md`
  qui lisent cette table, se fixent dans la PR 1, par la voie T.
- **Les § du cadrage qu'un ADR remplace se réduisent à un renvoi** vers cet ADR, avec une ligne au journal
  §18 pour chaque décision remplacée. Le chiffrage d'hébergement renvoie à `backend-05`.
- **Le reste est amendé en place** par `/contradiction` : cadrage produit, spec UX, identité, glossaire.
- **Ce que la refonte n'a pas revu reste tel quel.** Une PR n'amende que ses lignes de 1.1, leurs
  populations (1.2) et les défauts de 1.3 qui tombent dans les mêmes §.
- **Le raisonnement ne va pas dans le document normatif.** Il va dans `documents/archive/` ou dans le
  corps de la PR.

### Réserve Unity/Mapbox (1.8-5) : tout amender, les lignes U/M à part

- **Les 35 lignes `U`, `M` et `U+M` de 1.1 sont amendées maintenant.** Elles partent seules dans la PR 3,
  mergée en dernier.
- **Le mécanisme propre à Unity ou au SDK Mapbox vit dans les ADR** « acceptés sous réserve du contrat
  Mapbox ». Le document normatif énonce la règle, indépendante du moteur, et renvoie à l'ADR : c'est la
  sortie (1b) de `decisions-vs-doc` partout où elle suffit.
- **Un repli sur Flutter + Mapbox** consiste à annuler la PR 3 et à passer les 9 ADR sous réserve à
  « remplacé ».
- **La réserve tombe** quand le prix du SDK Mapbox pour Unity est écrit et qu'un essai a tourné sur un
  vrai téléphone. Les questions à Mapbox (`documents/refonte/questions-mapbox.md`) ne sont pas encore
  envoyées.

### Découpage : trois PR, puis le PRD, puis les issues

Les ids de lignes sont ceux de 1.1. Pour les recompter : la règle « U/M ≠ `—` → PR 3 ; sinon spec UX
ou identité → PR 2 ; sinon PR 1 », appliquée par `awk` aux colonnes `document` et `U/M` de 1.1 (voir
« Dénombrement »).

| Ordre | Étape | Ce qu'elle fait | Ce qu'elle résorbe |
|---|---|---|---|
| 0 | PR #145 (chantier 9a) | Merge sur le go du mainteneur. Aucune branche du chantier 9b ne part avant | — |
| 1 | PR `docs(adr)` : ADR et cadrage | Verse les 20 ADR (section 2) dans `documents/adr/` et y corrige les écarts P-xx (1.5-15 à 1.5-26), ainsi que les mentions des téléphones Xiaomi et Samsung (1.8-6). Inscrit le dossier aux sources de vérité. Amende le cadrage, le chiffrage et le glossaire hors U/M, et balaie leurs populations (1.2). Corrige les défauts 1.3-1, 1.3-2, 1.3-4, 1.3-5 et 1.3-6. Retire du cadrage §19 la vérification du registrar, objet de la PR #115. Porte aussi le présent inventaire au dépôt | **64 lignes** : S06.1-3, S07.1-8, S08.1-4, S09.1, S10.1, S12.1-2, S13.1-2, S14.1, S15.1, S16.1, S17.1, S18.1, S18.3-4, S19.1-2, S19.4, S20.1, S21.1-2, S22.1, S24.5, S27.3, S28.1-3, S32.2-3, S35.1-3, S36.1, S37.1, S38.1-3, S39.1-3, S40.1-4, S41.1, S42.1, S43.1, S44.1-4 |
| 2 | PR `docs(spec-ux)` : spec et identité | `/audit-spec-ui` d'abord. Puis la spec UX et l'identité hors U/M, chaque valeur d'identité avec son miroir dans la spec (§1.2, §1.5, §1.6, §3.4.1, §4). Corrige les défauts 1.3-3 et 1.3-7, et applique les réponses 1.8-2, 1.8-3 et 1.8-7 | **26 lignes** : S11.1, S12.3, S18.2, S19.3, S21.3-4, S26.1, S27.1-2, S28.4-5, S30.1-2, S31.1, S32.1, S33.1, S34.1, S38.4-7, S40.5-7, S41.2, S42.2 |
| 3 | PR `docs(refonte)` : lignes Unity/Mapbox | Les lignes U/M de tous les documents, et les populations propres au moteur et au SDK : `Flutter`, `Dart`, `mapbox_maps_flutter`, `Tracelet`, `LocationPuck3D`, `lightPreset`, `Mapbox Standard`, `slot`, `MAU`. Mergée en dernier | **35 lignes** : S01.1-6, S02.1-4, S03.1, S04.1, S05.1-2, S23.1-3, S24.1-4, S25.1-2, S29.1-2, S45.1-6, S46.1-2, S47.1-2 |
| 4 | Corps du PRD #4 | Édition en place avec une ligne au journal, après le merge des PR 1 à 3. Applique les réponses 1.8-1, 1.8-4 et 1.8-6 | 1.6 : 69 stories, 43 passages hors stories |
| 5 | Issues | Réécriture par `/triage`, chacune après le merge du § dont elle dépend | 3.2 et 1.7 : 9 issues, 19 lignes |
| en parallèle, après l'étape 0 | PR `ci(deps)` | Refus de #132 et #143 par règles `ignore` et tests ; dégel de #116, #124, #142 et #144 | 3.3 |

Les 35 lignes U/M se répartissent ainsi : cadrage 14, spec UX 15, chiffrage 4, identité 2. Les 64
lignes de la PR 1 : cadrage 52, chiffrage 8, glossaire 4. Les 26 de la PR 2 : spec UX 25, identité 1.

### Sort des issues et des PR : approuvé

La section 3 s'applique telle qu'elle est écrite :
- aucune issue n'est fermée ;
- la PR #115 est fermée ;
- #132 et #143 sont refusées par des règles `ignore` ;
- #136 et #139 se ferment seules au retrait de Valkey et d'`app/` ;
- #116, #124, #142 et #144 sont dégelées.

### Points de vision tranchés (1.8)

| Point | Réponse | Effet |
|---|---|---|
| 1.8-1 Hexagones d'un compte supprimé | **Ils redeviennent libres**, par le même mécanisme que le départ définitif | Le journal garde les captures anonymes et un événement de neutralisation. Le cadrage §12.2 et la spec §8.3 restent vrais sur ce point. L'ADR backend-10 se corrige au versement, la story 75 du PRD se garde |
| 1.8-4 et 1.5-09 Page web de suppression | **Connectée à Google, sous `arpendo.fr`** | Remplace la décision « page web statique » du 05/12 (étude 04). La story 121 du PRD est réécrite, et les ADR backend-06 et backend-10 deviennent acceptés |
| 1.8-6 Téléphones de « MVP fini » | **Le Nothing Phone seul** | Le critère 2 de « MVP fini » (étude 04, M34) est réécrit : les essais se font sur le seul Nothing Phone, et le risque lié aux constructeurs (Xiaomi, Samsung) est accepté |
| 1.8-2 Tableau des scores | **Tuiles avant points, partout** | La spec §9 s'aligne sur la règle du §7.1 |
| 1.8-3 Cran de la feuille | **Un seul cran, à mi-hauteur (55 %)** | La raison donnée au §7.4 de la spec (garder la carte visible) tient |
| 1.8-7 « Recentrer » | **Il remet la position et le nord** | Spec §7.2 et cadrage §7.3 |

Conséquence sur la section 2 : **11 ADR acceptés, 9 acceptés sous réserve du contrat Mapbox, aucun
ouvert.**

## Lire cet inventaire

**Ce qui a été lu.** Sept relevés mécaniques de la phase 0 (non versés : chaque ligne ci-dessous
porte tout ce qu'il faut), faits sur :

- les huit livrables de la refonte :
  `documents/refonte/etudes/01-moteur.md`, `documents/refonte/etudes/02-game-design.md`,
  `documents/refonte/etudes/03-da-ux.md`, `documents/refonte/etudes/04-architecture-mvp.md`
  (« étude 04 »), les trois synthèses d'ADR `documents/refonte/04-adr-backend.md`,
  `documents/refonte/04-adr-authentification.md`, `documents/refonte/08-adr-client.md`, et
  `03-comptes-et-secrets.md` (privé, hors du dépôt public : nommé ici, jamais cité) ;
- les vingt ADR de `documents/refonte/adr/` : `backend-01-hebergement.md`,
  `backend-02-langage.md`, `backend-03-base-et-schema.md`, `backend-04-environnements-livraison.md`,
  `backend-05-cout.md`, `backend-06-donnees-rgpd.md`, `backend-07-existant-et-issues.md`,
  `backend-08-jeton-google.md`, `backend-09-sessions-et-routes.md`,
  `backend-10-compte-pseudo-suppression.md`, `backend-11-client-deux-processus.md`,
  `backend-12-menaces-tests-effets.md`, `client-01-depot.md`, `client-02-agents-et-editeur.md`,
  `client-03-tests-tdd.md`, `client-04-ci.md`, `client-05-prototypes.md`,
  `client-06-plugin-kotlin.md`, `client-07-reprise-flutter.md`, `client-08-pipeline.md` ;
- le registre `documents/refonte/00-plan.md` (décisions du mainteneur M01 à M47, propositions
  P01 à P16, écarts D1 à D12), le PRD #4 (121 stories) et les neuf issues du socle ;
- les cibles, lues bornées : `documents/reference/01-cadrage.md`, `02-specification-ux.md`,
  `03-identite-visuelle.md`, `04-chiffrage.md`, et le glossaire `UBIQUITOUS_LANGUAGE.md` (racine).

**Ids.** Une ligne d'inventaire est `Snn.k` : sujet `Snn`, ligne `k`. Les autres sections numérotent
`1.3-n`, `1.4-nn`, `1.5-nn`, `1.8-n`. Les sessions d'amendement citent ces ids.

**Colonne « sources ».** Ids des lignes de relevés fusionnées : `A-xx` (études 01 et 02), `A-HRn`
(points « hors rubrique » de A), `B-xx` (études 03 et 04), `C-xx` et `N-xx` (synthèses d'ADR et
comptes ; `N` = candidat trouvé par recoupement), `D-xx` (contradictions portées par les ADR),
`P-xx` (écarts entre ADR), `E` (registre), `F` (issues), `G` (PRD). Un même id peut nourrir deux
lignes quand la ligne de relevé portait deux décisions. Les registres `Mnn`, `Pnn` (sans tiret) et
`D1`…`D12` sont ceux du registre `00-plan.md`.

**Statut** (en tête de sujet) : `statuée JJ/MM (Mnn)` — le registre l'attribue au mainteneur ;
`proposée (ADR Proposé)` — porté par un ADR non accepté ; `constat JJ/MM` — un fait établi, pas une
décision. Conventions : le livrable `03-da-ux` est arrêté le 04/12, toutes ses décisions (simplifications
du §3 comprises) sont statuées (M21-M24) ; l'étude 04 est statuée le 05/12 (le livrable écrit 04/12 :
1.5-13), sauf ses passages d'hébergement, remplacés par M25-M26.

**Famille** : `T` technique (hébergement, base, backend, authentification, client, CI, livraison) ·
`R` règles du jeu · `D` direction artistique et interface · `P` périmètre du MVP (ce qui sort ou est
repoussé) · `C` coûts · `F` traces de la pile Flutter (API, paquet ou outil nommé dans une phrase
qui devient fausse sous Unity).

**U/M** — un seul test : *si le mainteneur repliait sur Flutter + Mapbox, l'amendement
deviendrait-il faux ?* `U` : oui, il suppose Unity (UI Toolkit, URP, shader, C#, projet Unity,
processus Unity + `:capture`, plugin Kotlin qui remplace Tracelet). `M` : oui, il suppose le SDK
Mapbox pour Unity, son prix sur devis ou son contrat. `U+M` : les deux. `—` : non. L'U/M de l'en-tête
est celui de la décision ; chaque ligne porte le sien. « U/M révisé » signale un classement qui
diffère du relevé, avec sa raison.

**Cascade** : ligne qu'aucun livrable n'affirme, trouvée par recoupement ; la PR du sujet l'amende
quand même. **« [à arbitrer] … tranché »** : arbitrage d'un relevé résolu par les règles de fusion.

**Citations.** Exactes, coupées à 200 caractères au plus par « … ». Dans un tableau, `¦` remplace
le `|` d'une ligne de tableau citée. Un § se cite par son numéro ou son titre, jamais par un numéro
de ligne. Les § historiques — journal du cadrage (§18) et « Répercussions » de l'identité (§4) — ne se
réécrivent pas : une PR y ajoute une entrée datée.

## Dénombrement

**Lignes de relevés lues, et où elles vont.** 208 lignes de contradiction (A, B, C, N, D) et 9 points
« hors rubrique » de A ; 12 écarts entre ADR ; le registre ; 9 issues ; le PRD.

| relevé | lu | 1.1 | 1.3 | 1.4 | 1.5 | 1.6 | 1.7 | 1.8 |
|---|---|---|---|---|---|---|---|---|
| A — études 01 et 02 | 25 lignes + 9 points hors rubrique | 18 (+ 5 points) | 4 (+ 1 point) | 3 (+ 3 points) | — | — | — | — |
| B — études 03 et 04 | 71 lignes | 65 | 1 | 4 | 1 | — | — | — |
| C — synthèses d'ADR, comptes | 38 lignes | 23 | — | 3 | — | 4 | 8 | — |
| N — recoupements de C | 13 lignes | 6 | — | 1 | — | 3 | 2 | 1 |
| D — vingt ADR | 20 fiches, 61 lignes, 12 écarts P | 44 lignes | — | 4 lignes | 12 écarts | 4 lignes | 9 lignes | — |
| E — registre | 47 décisions M, 16 propositions P, 12 écarts D | statuts | — | — | 12 écarts + 2 | — | — | — |
| F — issues | 9 issues | — | — | — | — | — | citations | — |
| G — PRD #4 | 121 stories, 51 passages hors stories | — | — | — | — | tout | — | — |

Chaque ligne de relevé a une section principale (comptée ci-dessus) ; certaines nourrissent en plus
une autre section : A-06 (1.4-04), D-09 (1.4-24), D-18 (1.5-20), A-22 (1.8-2), B-11 (1.8-3),
N-05 (1.8-4), E D2, D3, D6 et P07 (1.8-5 à 1.8-7), G story 75 (1.8-1).

**Après fusion : 125 lignes en 1.1, en 47 sujets** ; 25 sont des cascades.

Document cible × U/M (lignes de 1.1) :

| document | U | M | U+M | — | total |
|---|---|---|---|---|---|
| 01-cadrage.md | 6 | 3 | 5 | 52 | 66 |
| 02-specification-ux.md | 3 | 0 | 12 | 25 | 40 |
| 03-identite-visuelle.md | 1 | 0 | 1 | 1 | 3 |
| 04-chiffrage.md | 1 | 3 | 0 | 8 | 12 |
| UBIQUITOUS_LANGUAGE.md | 0 | 0 | 0 | 4 | 4 |
| **total** | **11** | **6** | **18** | **90** | **125** |

Document cible × statut du sujet :

| document | statuée | proposée | constat | total |
|---|---|---|---|---|
| 01-cadrage.md | 57 | 5 | 4 | 66 |
| 02-specification-ux.md | 39 | 1 | 0 | 40 |
| 03-identite-visuelle.md | 3 | 0 | 0 | 3 |
| 04-chiffrage.md | 9 | 0 | 3 | 12 |
| UBIQUITOUS_LANGUAGE.md | 4 | 0 | 0 | 4 |
| **total** | **112** | **6** | **7** | **125** |

Famille × U/M :

| famille | sujets | U | M | U+M | — | lignes |
|---|---|---|---|---|---|---|
| T | 17 | 5 | 0 | 9 | 27 | 41 |
| R | 5 | 0 | 0 | 0 | 14 | 14 |
| D | 12 | 2 | 0 | 9 | 18 | 29 |
| P | 9 | 0 | 0 | 0 | 27 | 27 |
| C | 2 | 0 | 6 | 0 | 4 | 10 |
| F | 2 | 4 | 0 | 0 | 0 | 4 |
| **total** | **47** | **11** | **6** | **18** | **90** | **125** |

Sujets par statut : 40 statués, 5 proposés (S09, S11, S14, S15, S47), 2 constats (S17, S45).

Cadrage, zone technique (§12 à §14, §16, §19) contre zone produit (§1 à §11, §15, §17, §18, §20) :

| zone du cadrage | U | M | U+M | — | total |
|---|---|---|---|---|---|
| technique | 5 | 3 | 4 | 34 | 46 |
| produit | 1 | 0 | 1 | 17 | 19 |
| chapeau (encadré d'ouverture, hors des deux zones) | 0 | 0 | 0 | 1 | 1 |

Autres sections : **1.3** 7 défauts · **1.4** 30 écartés · **1.5** 26 écarts · **1.7** 19 lignes
(8 issues ; U/M : 14 `—`, 1 `M`, 4 `U+M`) · **1.8** 7 points ouverts · **section 2** : 11 `accepté`,
9 `accepté sous réserve du contrat Mapbox`, 0 `ouvert` (après les réponses du 07/12) (U/M des ADR : 11 `—`, 7 `U`, 2 `U+M`).

PRD #4, stories par classe après tranchage des « ? » : 56 intactes (52 + 31, 59, 95, 101),
54 touchées, 8 hors MVP, 2 caduques, 1 ouverte (75) ; U/M des 69 non intactes : 52 `—`, 8 `U`,
8 `U+M`, 1 `M`. Passages hors stories : 51 (43 touchés, 5 hors MVP, 3 intacts ; U/M : 37 `—`,
11 `U`, 3 `U+M`).

**Commandes** (Git Bash, depuis la racine du dépôt) :

```sh
F=documents/refonte/09-inventaire-des-contradictions.md
grep -c '^| S[0-9]*\.[0-9]* ' "$F"     # lignes de 1.1
grep -c '^\*\*S[0-9]* — ' "$F"          # sujets
# document × U/M
awk -F'|' '/^\| S[0-9]+\.[0-9]+ /{d=$3;u=$8;gsub(/ /,"",d);gsub(/ /,"",u);print d,u}' "$F" | sort | uniq -c
# document × statut, famille × U/M (le statut et la famille viennent de l'en-tête du sujet)
awk -F'|' '/^\*\*S[0-9]+ — /{match($0,/statut : [^ ]+/);s=substr($0,RSTART+9,RLENGTH-9);match($0,/famille : [A-Z]/);f=substr($0,RSTART+10,1)} /^\| S[0-9]+\.[0-9]+ /{d=$3;u=$8;gsub(/ /,"",d);gsub(/ /,"",u);print d,s,f,u}' "$F" | sort | uniq -c
# sujets par famille et statut
awk '/^\*\*S[0-9]+ — /{match($0,/statut : [^ ]+/);s=substr($0,RSTART+9,RLENGTH-9);match($0,/famille : [A-Z]/);print substr($0,RSTART+10,1),s}' "$F" | sort | uniq -c
# cadrage : zone × U/M
awk -F'|' '/^\| S[0-9]+\.[0-9]+ / && $3 ~ /01-cadrage/ {u=$8;gsub(/ /,"",u);if (match($4,/[0-9]+/)) {n=substr($4,RSTART,RLENGTH)+0; z=((n>=12&&n<=14)||n==16||n==19)?"technique":"produit"} else z="hors-zone"; print z,u}' "$F" | sort | uniq -c
# cascades
awk -F'|' '/^\| S[0-9]+\.[0-9]+ / && $9 ~ /^ cascade/' "$F" | wc -l
# 1.3, 1.4, 1.5, 1.8, 1.7
for s in '1\.3-' '1\.4-' '1\.5-' '1\.8-'; do grep -c "^| $s" "$F"; done; grep -c '^| #' "$F"
# 1.6 : stories par classe, puis par U/M ; passages hors stories
awk -F'|' '/^### 1\.6/{f=1} /^### 1\.7/{f=0} f && /^\| [0-9]+ \|/{c=$4;gsub(/^ +| +$/,"",c);sub(/ \(.*/,"",c);u=$6;gsub(/ /,"",u);print c,u}' "$F" | sort | uniq -c
awk -F'|' '/^### 1\.6/{f=1} /^### 1\.7/{f=0} f && /^\| (Solution|Impl\.|Décisions|Test|Hors|Notes)/{c=$4;gsub(/^ +| +$/,"",c);sub(/ \(.*/,"",c);u=$6;gsub(/ /,"",u);print c,u}' "$F" | sort | uniq -c
# section 2 : statut proposé, puis U/M
awk -F'|' '/^\| `(backend|client)-/{s=$9;gsub(/^ +| +$/,"",s);sub(/ :.*/,"",s);print s}' "$F" | sort | uniq -c
awk -F'|' '/^\| `(backend|client)-/{u=$6;gsub(/ /,"",u);print u}' "$F" | sort | uniq -c
```

Le tableau des stories compte la classe « intacte » pour les quatre « ? » tranchés seulement ; les
52 intactes du relevé ne sont pas listées.

## 1. Contradictions

### 1.1 Par sujet

#### Famille T

**S01 — Le client passe de Flutter + `mapbox_maps_flutter` à Unity 6.3 LTS (6000.3.30f1) avec le SDK Mapbox pour Unity v3.2.0 ; Godot et Flutter sont écartés.** · statut : statuée 04/12 (M11) · famille : T · U/M : U+M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S01.1 | 01-cadrage.md | §13.1 | « ### 13.1 Framework mobile — Flutter » ; « ¦ SDK Mapbox ¦ **Officiel Mapbox**, v11.27 ¦ » | Client Unity 6.3 LTS, URP, SDK Mapbox pour Unity v3.2.0, module vecteur seul ; l'encadré « Support des animations complètes uniquement via couches custom Three.js » n'a plus d'objet | A-01, B-68, C-26, D-29 | U+M | Réécriture du § entier : tableau comparatif Flutter / React Native / Kotlin natif, ligne « Marqueur 3D ¦ `LocationPuck3D`, modèle glTF par URI » (voir S04), encadré « Budget du modèle » (voir S27.3). |
| S01.2 | 01-cadrage.md | §13.0 | « subgraph CLIENT["📱 CLIENT — Flutter (Dart), Android d'abord"] » ; « MAP["mapbox_maps_flutter (officiel)<br/>Style minimaliste sans texte<br/>Calque hexagones SOUS les routes<br/>LocationPuck3D — modèle glTF"] » | « **Unity 6.3, URP, SDK Mapbox v3.2**, module vecteur seul » ; « **Plugin Kotlin, processus `:capture`** : service de premier plan et file unique de lots » (étude 04 §1) | B-68, D-29 | U+M | Le nœud `LOC` (Tracelet) du même schéma : S02.2. « Calque hexagones SOUS les routes » reste vrai (ordre des maillages, 1.4-09). |
| S01.3 | 01-cadrage.md | §13.5 | « TypeScript (son argument principal — partager le langage avec le client — **tombe**, le client étant en Dart) » | « le client est en Unity et en C# » : l'argument tombe toujours, aucun langage n'est partagé (ADR backend-02) | D-27 | U | L'ADR backend-02 écrit « Aucune contradiction avec le §13.5 » : la conclusion tient, la prémisse « en Dart » est fausse. Même § : « **Dart serveur** (seul à partager le langage avec Flutter, … ». |
| S01.4 | 02-specification-ux.md | chapeau (« Portée ») | « **Portée :** MVP. Flutter + `mapbox_maps_flutter`, Android d'abord, français seul, 10 joueurs maximum, 2 écrans de fond + modales. » | Unity 6.3 LTS, UI Toolkit, SDK Mapbox pour Unity v3.2 ; le reste de la portée tient | B-05, N-11 | U+M | [à arbitrer] de B-05 tranché : contradiction, la portée nomme la pile et devient fausse. « 2 écrans de fond + modales » n'est pas touché (1.4-27). Le §0 cite `flutter-setup-localization` : population 1.2. |
| S01.5 | 02-specification-ux.md | §15.1 | « `GeoJsonSource` + `FillLayer` / `LineLayer` pour la couche hexagones ¦ `mapbox-flutter-patterns` — recommandation explicite au-delà de quelques centaines d'entités » | Le « Confirmé » valait pour `mapbox_maps_flutter` ; la faisabilité se réécrit pour le SDK pour Unity (questions 2 et 4 de `03-da-ux`, prototype de l'ADR client-01) | A-04, B-27 | U+M | [à arbitrer] de B-27 tranché : une ligne par sous-§ (§15.1, §15.2) ; §15.3 (motifs, post-MVP) n'est pas touché. Les lignes appuyées sur `mapbox-flutter-patterns` tombent ensemble. |
| S01.6 | 02-specification-ux.md | §15.2 | « **Slot `bottom`** et désactivation des libellés du style Standard depuis Flutter » ; « **`LocationPuck3D` et la coloration du modèle** » ; « **`lightPreset` du style Standard** exposé côté Flutter » | Les points « à vérifier » deviennent ceux du SDK pour Unity (matériau des bâtiments, position monde, cache, temps de trame à 3 000 hexagones) ; respécification : question ouverte 2 de `01-moteur` | A-04, B-27 | U+M | Le tableau compte neuf lignes (dont `fill-color-transition`, `fill-pattern`, `textScaler`, `IgnorePointer`), toutes écrites pour Flutter. La ligne « machine à trois états » relève aussi de S21.4. |

**S02 — La capture de position passe de Tracelet à un plugin Kotlin maison (processus `:capture`, `Capture.androidlib` et `Pont.androidlib`), toujours derrière `LocationProvider`.** · statut : statuée 04/12 (M11), précisée 05/12 (M30) · famille : T · U/M : U

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S02.1 | 01-cadrage.md | §13.2 | « **Retenu : Tracelet** — plugin fédéré Flutter, Apache 2.0, écrit à partir des API publiques. » | Plugin Kotlin maison, processus `:capture` (ADR client-06) ; parades constructeurs et filtre de Kalman à écrire ; seul `isMock` est lu (essai 2 de `01-moteur`) | A-05, A-06, B-68, C-27, D-30 | U | `LocationProvider` n'est pas contredite : le § prévoyait l'échange (« Changer d'implémentation (Transistor si revenus, ou service maison) devient un remplacement local »). Même § (A-06) : « **Détection de position simulée multi-couches** (`isMock`, satellites, horloge monotone) → c'est le garde-fou anti-triche de §12.5, gratuit. » devient fausse ; une falsification en amont échappe, accepté (M20). Titre « 13.2 … — Tracelet ». |
| S02.2 | 01-cadrage.md | §13.0 | « LOC["LocationProvider (interface abstraite)<br/>└─ impl. Tracelet — Apache 2.0<br/>Service premier plan + notif. permanente<br/>Kalman · détection isMock · reprise HTTP"] » | impl. plugin Kotlin `:capture` | A-HR6 | U | cascade. |
| S02.3 | 01-cadrage.md | §16 | « ¦ **Tracelet — bus factor de 1** ¦ Mainteneur unique, projet jeune, fiabilité 24 h non vérifiée sur Xiaomi/Samsung. **Parade : interface `LocationProvider`** (§13.2) ¦ » | Le risque devient celui du code maison : capture tuée par Doze et les surcouches Xiaomi et Samsung (étude 04 §5) | A-05 | U | cascade (remarque de A-05). |
| S02.4 | 04-chiffrage.md | §1 (« Ce qui est à 0 € ») | « ¦ **Licence de géolocalisation** ¦ Tracelet, Apache 2.0 (§13.2) ¦ » | Plugin Kotlin maison, sans licence tierce | A-05, D-48 | U | — |

**S03 — La couche hexagones devient des maillages par paquet de cellules : `color_id` porté par les sommets, une table globale de dix couleurs, un contour de 1 dp tracé par le shader.** · statut : statuée 04/12 (M21-M24 ; M11) · famille : T · U/M : U+M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S03.1 | 02-specification-ux.md | §3.3 | « **Implémentation retenue :** `GeoJsonSource` + `FillLayer` + `LineLayer` de contour, **pas des annotations**. » | « Un maillage et un matériau par paquet de cellules ; `color_id` passe par les sommets, et une table globale porte les dix couleurs. Le shader trace un contour de 1 dp » (`03-da-ux`, déc. 5) | B-14, D-36 | U+M | ADR client-08 : « Le SDK pour Unity n'a ni style Standard ni couche GL ». L'expression `['match', ['get', 'color_id'], …]` du même § tombe avec. Contour de 1 dp et absence de contour entre deux tuiles du même joueur : gardés. |

**S04 — Le marqueur du joueur n'est plus un `LocationPuck3D` à modèle glTF par URI : c'est un modèle de la scène Unity, capsule en volume, bandeau teinté par instance.** · statut : statuée 04/12 (M11, M23) · famille : T · U/M : U+M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S04.1 | 02-specification-ux.md | §3.4 | « **Le joueur** : `LocationPuck3D`, modèle glTF, orienté selon le cap (§7.4). » | « **Marqueur en volume** : la capsule de l'identité, coque inversée intégrée, bandeau teinté par instance. » (`03-da-ux`, déc. 5) | B-17 | U+M | La même phrase porte « orienté selon le cap » : S21.3. La ligne « Marqueur 3D » du cadrage §13.1 se réécrit avec S01.1. |

**S05 — L'AAB se construit en local ; le SDK Mapbox reste hors du dépôt public ; la CI ne construit que le backend (job `client` sans Unity).** · statut : statuée 05/12 (M35) · famille : T · U/M : U+M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S05.1 | 01-cadrage.md | §13.0 | « Tag → release → piste interne Play » (nœud `GH` du schéma CI/CD) | Pas de publication par la CI ; job `client` sans Unity : `dotnet test`, tests JVM, paires de `.meta`, garde de taille (ADR client-04) | C-28, D-31 | U+M | U/M révisé (C-28, D-31 : U) : la construction locale tient aussi à la licence du SDK Mapbox pour Unity, sans droit de redistribution. Le livrable ne dit pas si l'envoi sur la piste interne devient manuel. |
| S05.2 | 01-cadrage.md | §14.1 | « ¦ Publication ¦ Automatisée vers la **piste de test interne Google Play** à chaque tag ¦ » | « **AAB construit en local, SDK Mapbox hors du dépôt public.** La CI ne construit que le backend. » (étude 04, déc. 7) | B-49, C-29, D-31 | U+M | U/M révisé (B-49 : M ; C-29, D-31 : U) : la décision suppose la licence Unity (pas de GameCI) et le SDK propriétaire. Même § : `--dart-define` (S47.2), force update (S42.1). |

**S06 — L'hébergement passe de Scaleway à une VM Hetzner CX23 à Nuremberg (repli HEL1), sous `docker compose` ; FastAPI est gardé.** · statut : statuée 04/12 (M25) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S06.1 | 01-cadrage.md | §13.7 | « Fournisseur retenu : Scaleway pour les deux » (titre) ; « la base managée est alors raccordée au **réseau privé** du serveur et **n'expose aucune IP publique**. » | VM Hetzner CX23 à Nuremberg ; `caddy` seul exposé ; la base n'est exposée nulle part (conteneur sans port publié) | C-04, D-04 | — | L'ADR backend-01 ajoute un fait : l'offre managée de Scaleway n'a pas de PITR. Les raisons du §13.7 (données en UE) sont gardées, pas son choix (ADR backend-06). |
| S06.2 | 04-chiffrage.md | §1 | « Architecture : un serveur unique Scaleway en région Paris exécutant quatre conteneurs (`caddy`, `api`, `worker`, `valkey`), plus PostgreSQL managé sur réseau privé. » | Une VM Hetzner CX23 : `caddy`, `api`, `worker`, `postgres`, `pg-backup` | C-07, D-41 | — | La même phrase porte `valkey` (S08) et le PostgreSQL managé (S07) : réécrite d'un tenant. Lignes « Réseau privé », « Pare-feu », « DNS » du tableau « Ce qui est à 0 € » : même cause. |
| S06.3 | 04-chiffrage.md | §5 | « ¦ **5** ¦ Compte Scaleway ¦ Alerte globale à 50 € puis 100 € HT ¦ » | Équivalent chez Hetzner, « dont l'existence n'a pas été vérifiée » (ADR backend-07), ou alertes sur Mapbox et Sentry seules (ADR backend-05) : écart 1.5-20 | D-46 | — | Même § : « le serveur et PostgreSQL managé sont facturés à la **capacité provisionnée**. » (S07). |

**S07 — PostgreSQL 17 tourne dans un conteneur sur la VM, archivé par WAL-G vers une Storage Box BX11 (PITR 7 jours) ; la restauration à la minute est à construire, son exercice précède le premier testeur.** · statut : statuée 04/12 (M26) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S07.1 | 01-cadrage.md | chapeau (encadré d'ouverture) | « tout en **conteneurs Docker** (`caddy`, `api`, `worker`, `valkey`), plus **un seul service managé : PostgreSQL**. » | Tout sur une VM ; aucun service managé | D-10 | — | La même phrase porte `valkey` (S08) ; la suivante, « **25,82 € HT / mois** au MVP » (S44, 1.3-6). |
| S07.2 | 01-cadrage.md | §13.0 | « PG["PostgreSQL managé — UE<br/>H3 en BIGINT + colonnes parentes<br/>❌ aucune extension requise<br/>Sauvegardes automatiques + PITR<br/>🔒 réseau privé — aucune IP publique"] » | Conteneur `postgres` sur la VM, sans port publié ; PITR par WAL-G | C-03, D-10 | — | Même § : « plus un seul service managé : » (vue d'ensemble) et « **PostgreSQL est le seul service managé, et il n'a pas d'IP publique** ». |
| S07.3 | 01-cadrage.md | §13.6 | « **Choisir h3-pg = s'imposer un PostgreSQL auto-hébergé**, donc sauvegardes, correctifs et HA à sa charge. Inacceptable à moins de 8 h/semaine. » | PostgreSQL auto-hébergé : « La base devient la charge du mainteneur » (≈ une journée de mise en place, estimée) ; H3 reste en BIGINT, sans extension | C-01, D-01 | — | Le motif « auto-hébergé » du refus de h3-pg tombe ; le choix BIGINT reste (ADR backend-03). |
| S07.4 | 01-cadrage.md | §13.7 | « ¦ **PostgreSQL** ¦ **Managé** ¦ Sauvegardes automatiques, PITR et correctifs de sécurité sur la seule donnée irremplaçable du projet. … » | « PostgreSQL 17 … en conteneur `postgres` sur le réseau Docker interne, sans port publié » ; WAL-G vers Storage Box BX11, 7 jours | C-02, D-02, D-03 | — | Même § : « **Un serveur unique en Union européenne, exécutant `docker compose`, plus PostgreSQL managé.** » ; « **PostgreSQL managé est possible uniquement grâce à §13.6** » ; ligne de coût « **PostgreSQL managé** ¦ **DB-DEV-S** » (S44.1). |
| S07.5 | 01-cadrage.md | §13.11 | « ¦ **Sauvegarde du serveur** ¦ Snapshot de la VM. Le serveur est **jetable par construction** : il ne contient que des conteneurs reconstructibles depuis le dépôt. … » | « La VM n'est plus jetable au sens du §13.11 : elle porte la base » ; restauration à un instant donné par WAL-G, exercice gardé (#48) ; pas de sauvegarde de VM (ADR backend-05) | C-05, D-13, D-14, D-18, N-03 | — | Même § : « ¦ **Sauvegardes de la base** ¦ PITR du service managé + **exercice de restauration documenté**. » et « la VM et PostgreSQL managé sont facturés à la **capacité provisionnée**. » L'abandon du snapshot vient de l'ADR backend-05, non accepté (section 2). |
| S07.6 | 01-cadrage.md | §16 | « … Atténuation : serveur jetable et reconstructible par script (§13.11), moniteur d'uptime branché dès le jour 1, snapshot régulier. La donnée, elle, est protégée par le PITR du PostgreSQL managé » | VM plus jetable ; pas de snapshot de VM ; PITR par WAL-G | D-19 | — | Ligne « **Serveur unique = point de défaillance unique** ». |
| S07.7 | 01-cadrage.md | §19 | « Raccordement de l'instance PostgreSQL managée au Private Network, à valider à la création » | Sans objet : aucune instance managée | D-20 | — | — |
| S07.8 | 04-chiffrage.md | §6 | « **Raccordement de l'instance PostgreSQL managée au Private Network.** Toute l'architecture repose dessus » | Sans objet | D-47 | — | — |

**S08 — Valkey sort : l'`api`, processus unique, diffuse depuis sa mémoire et apprend les événements du `worker` par `LISTEN/NOTIFY` de PostgreSQL.** · statut : statuée 05/12 (M29) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S08.1 | 01-cadrage.md | §13.0 | « ⚠️ **Le chemin `worker → valkey → api → SSE` est la raison pour laquelle Valkey existe dès aujourd'hui.** » | « **Valkey reste dehors.** L'`api`, processus unique, diffuse depuis sa mémoire les captures qu'elle applique. Elle apprend les événements du worker (fin, neutralisation) par `LISTEN/NOTIFY` de PostgreSQL. » | B-41, N-04 | — | Même § : nœud « VLK["conteneur valkey<br/>1. Pub/Sub worker → api → SSE<br/>⚠️ indispensable dès aujourd'hui<br/>… » et ses flèches ; « `valkey` n'ont **aucun port publié** ». |
| S08.2 | 01-cadrage.md | §13.8 | « **2. Valkey — conteneur dédié, externe aux processus applicatifs.** Retenu **dès le MVP** : » | Pas de Valkey ; compteurs de débit et `tk.` en mémoire d'une `api` à processus unique (hypothèse liée à l'hébergement, ADR backend-01) | B-42, D-11, N-04 | — | Même § : « Pub/Sub → diffusion SSE ¦ ⚠️ **Obligatoire dès aujourd'hui, et pas seulement à partir de 2 instances.** » ; « Tout le reste — état de partie, scores, tuiles — passe par Valkey ou PostgreSQL. » ; « **Valkey tourne dans un conteneur, pas en service managé.** » |
| S08.3 | 01-cadrage.md | §13.10 | « ¦ **Valkey authentifié** ¦ Mot de passe obligatoire **même sans port publié** — défense en profondeur : un conteneur compromis ne doit pas donner le cache ¦ » | Ligne sans objet ; le mot de passe Valkey sort des secrets (#49) | D-11 | — | Même § : « ¦ **Un service = un conteneur** ¦ `caddy`, `api`, `worker`, `valkey`. … » ; jeton temporaire « mis en cache dans Valkey (§13.8) » (« Les deux risques externes chiffrés »). |
| S08.4 | 04-chiffrage.md | §1 (« Ce qui est à 0 € ») | « ¦ **Valkey** ¦ Conteneur sur le serveur, aucun coût marginal ¦ » | Ligne retirée | D-42, N-04 | — | — |

**S09 — Livraison : deux environnements (poste, production) ; un tag `v*` promeut l'image de `main` par SSH ; le pare-feu Hetzner n'ouvre le port 22 qu'à la CI, le temps du déploiement ; la CI ne détient que la clé SSH de déploiement, le jeton Hetzner et l'hôte.** · statut : proposée (ADR Proposé, backend-04) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S09.1 | 01-cadrage.md | §13.10 | « **Pare-feu du fournisseur** : seuls 443 (public) et 22 (restreint aux IP du porteur et de la CI) sont ouverts. » | 443 seul ouvert ; 22 ouvert par la CI à sa propre IP le temps d'un déploiement, fermé sinon ; secrets dans le `.env` du serveur (`root 600`) | B-53, C-10, D-17 | — | [à arbitrer] de B-53 tranché : contradiction ; la phrase portait déjà un défaut (les runners GitHub n'ont pas d'IP fixe), que l'ADR corrige — « levée » au sens de la synthèse. Même § (« Secrets », D-17) : « depuis un fichier `.env` appartenant à root, en permissions `600`, déposé par la CI. » devient fausse — [à arbitrer] de D-17 tranché : une CI qui ne détient que trois choses ne dépose pas les secrets. `fail2ban` : 1.4-25. |

**S10 — Le jeton de rafraîchissement n'a pas de rotation au MVP : expiration glissante de 90 jours, révocable en base ; `:capture` en est le seul détenteur.** · statut : statuée 05/12 (M30) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S10.1 | 01-cadrage.md | §12.1 | « jeton de rafraîchissement long (90 jours) avec **rotation et détection de réutilisation** (un jeton rejoué invalide toute la famille). » | « Pas de rotation au MVP » ; jeton opaque, SHA-256, 90 jours glissants, révocable (ADR backend-09) | B-45, C-15, D-21 | — | U/M révisé (B-45 : U?) : la règle tient en Flutter ; seul son motif (deux processus) tient au client. Justification voisine : « Un jeton unique de longue durée serait volable et irrévocable proprement. » |

**S11 — Une session peut mourir de l'extérieur pendant la capture : `:capture` la gère (bandeau, notification détachée qui reste affichée app fermée).** · statut : proposée (ADR Proposé, backend-11 ; la notification est statuée le 05/12, M37) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S11.1 | 02-specification-ux.md | §8 | « Se déconnecter à cet instant laisse un service actif avec une session morte — un état qu'il faut soit gérer par du code défensif, soit rendre impossible. **On le rend impossible.** » | « Une session meurt aussi de l'extérieur » ; « `:capture` doit donc gérer ce cas de toute façon » ; les boutons restent retirés pendant une partie | C-24, D-34 | — | U/M révisé (C-24 : —?) : une session meurt de l'extérieur quel que soit le client. La synthèse choisit la sortie (1b) : la PR peut restreindre la phrase à la déconnexion volontaire et écrire la mort externe dans un bloc voisin. L'état ajouté aux tables §2.4 et §10.2 : 1.4-26. |

**S12 — La suppression de compte efface aussitôt le pseudo, le `sub` Google et les jetons de session ; les captures restent au journal, anonymes ; la purge à 30 jours ne traite plus que le reste.** · statut : statuée 05/12 (M33) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S12.1 | 01-cadrage.md | §12.2 | « **Soft-delete + purge différée :** … 4. Compte désactivé immédiatement 5. **Purge complète à 30 jours** » | Effacement immédiat, `DELETE FROM account` dans la même transaction (ADR backend-10) | B-71, C-19, D-24 | — | « 2. Couleur libérée » et « 3. Hexagones neutralisés » : le livrable n'en dit rien ; « Les captures restent, anonymes » est ambigu — 1.8-1. |
| S12.2 | 01-cadrage.md | §12.3 | « ¦ Toutes données du compte ¦ **Purge immédiate** à la suppression de compte (+30 j de soft-delete) ¦ » | Effacement immédiat, sans délai de 30 jours ; captures gardées anonymes | C-20, D-25 | — | Même table : « Statistiques **nominatives** (rattachées à un `user_id`) » (S13.2). |
| S12.3 | 02-specification-ux.md | §8.3 | « Ton compte est désactivé immédiatement et toutes tes données sont effacées sous 30 jours. » | « l'effacement est immédiat » ; texte de la modale « à réécrire au chantier 9 » (ADR backend-10) | C-21, D-37 | — | La même modale dit « Tes hexagones redeviennent libres. » : dépend de 1.8-1. |

**S13 — La table des comptes est `account` et sa clé `account_id` (`user` est un mot réservé de PostgreSQL).** · statut : statuée 05/12 (M38) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S13.1 | 01-cadrage.md | §12.1 | « table `auth_identity` (`provider`, `provider_user_id`, `user_id`), et non un `google_id` collé sur la table `user`. » | « La table est `account` et sa clé étrangère `account_id` » ; `auth_identity` garde son nom | C-23, D-22 | — | Sortie (2) de `decisions-vs-doc` choisie par le mainteneur le 05/12 ; l'amendement n'est pas encore fait sur `main`. |
| S13.2 | 01-cadrage.md | §12.3 | « Statistiques **nominatives** (rattachées à un `user_id`) » ; « Un `user_id` reste un identifiant même sans coordonnées. » | `account_id` | D-26 | — | [à arbitrer] de D-26 tranché : contradiction ; `user_id` est un identifiant technique (nom de colonne), que M38 renomme. |

**S14 — Le fournisseur d'identité est borné par une contrainte `CHECK (provider IN ('google'))`.** · statut : proposée (ADR Proposé, backend-10) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S14.1 | 01-cadrage.md | §12.1 | « Ajouter Apple devient une ligne de configuration, pas un refactor. » | Ajouter Apple passe par une migration qui élargit la contrainte | D-23 | — | [à arbitrer] de D-23 tranché : contradiction au sens littéral ; la PR peut écrire « une migration d'une ligne, pas un refactor ». |

**S15 — La page web de suppression de compte se connecte à Google (Google Identity Services), servie par `caddy` sur `arpendo.fr`, avec deux chemins de l'`api` relayés.** · statut : proposée (ADR Proposé, backend-06 amendé, backend-10) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S15.1 | 01-cadrage.md | §13.7 | « l'absence de surface web classique (§13.10 — ni CORS ni cookies sur une API mobile) » | Une page web connectée appelle l'`api` par deux chemins relayés, « sans CORS » (même origine) | D-09 | — | [à arbitrer] de D-09 tranché : la phrase du §13.7 devient fausse ; celle du §13.10 sur CORS reste vraie (1.4-24). L'étude 04, statuée, voulait une « page web statique » : 1.5-09. Domaine : 1.8-4. |

**S16 — Rien n'est purgé à 12 mois au MVP : les événements de capture restent, et le journal recalcule le classement.** · statut : statuée 05/12 (M33) · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S16.1 | 01-cadrage.md | §12.3 | « ¦ **Événements de capture** (`capture_event`) ¦ **12 mois** après la fin de la partie ¦ » | « Rien à 12 mois au MVP. » ; « purge à 30 jours … du reste seulement » (étude 04 §2, Purges) | B-70 | — | cascade. Population « 12 mois » (1.2). L'étude 04 estime « environ 103 000 » événements pour dix joueurs très actifs sur un mois. |

**S17 — État des comptes tiers constaté le 06/12 : verrou de transfert et 2FA du compte registrar faits.** · statut : constat 06/12 · famille : T · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S17.1 | 01-cadrage.md | §19 | « **Verrou de transfert et 2FA sur le compte registrar** (§13.10), maintenant que les deux domaines sont réservés » | Fait (verrou laissé actif, M42) : à retirer des « Vérifications manuelles restant à la charge du porteur » | C-32 | — | Même proposition au critère 6 de #36. Les codes de récupération du compte registrar restent dus (M43) : 1.4-20. |

#### Famille R

**S18 — Le verrou de vol porte sur la victime : 3 min pour les parties de 4 h au plus, 5 min au-delà ; une date par couple voleur-victime.** · statut : statuée 04/12 (M14) · famille : R · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S18.1 | 01-cadrage.md | §4.2 | « **Verrou par joueur (et non par tuile) :** un joueur ne peut voler une tuile déjà possédée qu'une fois par période de recharge. Ce choix rend la traque **non rentable** … » | Verrou par victime, 3 min (≤ 4 h) et 5 min (au-delà) ; « traque non rentable » est faux à 1 min | A-11 | — | Même § : tableau des paliers 1, 2 et 5 min et colonne « Vols max théoriques » ; « Horodatage `last_steal_at` sur la participation du joueur — une valeur, pas un verrou par tuile. » ; `steal_cooldown_seconds`. La note « remplace l'ancien verrou de 5 min sur la tuile » reste vraie. |
| S18.2 | 02-specification-ux.md | §7.3 | « Le joueur entre dans un hexagone appartenant à un autre joueur alors que `last_steal_at` + recharge est dans le futur » | Déclencheur : la date du couple voleur-victime | A-HR1 | — | cascade ; [à arbitrer] de A tranché : contradiction (le déclencheur nomme le verrou par joueur). Le texte du bandeau tient (1.4-30). |
| S18.3 | UBIQUITOUS_LANGUAGE.md | entrée « Verrou de vol » | « Recharge par joueur — et non par tuile — qui n'autorise qu'un vol par période, figée à la création de la partie (`steal_cooldown_seconds`). » | Recharge par couple voleur-victime, 3 ou 5 min selon la durée | A-12 | — | — |
| S18.4 | UBIQUITOUS_LANGUAGE.md | entrée « Participation » | « qui porte son statut, sa couleur et son horodatage de dernier vol. » | L'horodatage de vol passe au couple voleur-victime | A-12 | — | cascade (remarque de A-12). |

**S19 — Le plafond de vitesse est de 25 km/h, mesuré sur 30 s de déplacement net.** · statut : statuée 04/12 (M15) · famille : R · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S19.1 | 01-cadrage.md | §4.3 | « **Moyenne glissante sur les 3 dernières positions**, jamais sur un écart isolé » ; « La **conduite urbaine (30-50 km/h) reste possible** — c'est assumé … » | 25 km/h sur 30 s de déplacement net ; la conduite urbaine ne capture plus | A-13, D-33 | — | Seuil du § : « **50 km/h.** ». [à arbitrer] de D-33 tranché : l'ADR backend-09 ne fait que citer la décision ; fusionné. |
| S19.2 | 01-cadrage.md | §12.5 | « **Le plafond de 50 km/h** élimine le GPS simulé grossier et exclut voiture et train. » | 25 km/h sur 30 s | A-14 | — | « exclut voiture et train » devient vrai a fortiori ; l'incohérence ancienne avec §4.3 se dissout (1.3-5). |
| S19.3 | 02-specification-ux.md | §7.3 | « La moyenne glissante dépasse 50 km/h **et** le joueur traverse des hexagones capturables » | Déclencheur à 25 km/h sur 30 s | A-HR1 | — | cascade. Même § : « **Le plafond de 50 km/h (§4.3) pose exactement le même problème** … » ; §14 (déc. 11) : population 1.2. |
| S19.4 | UBIQUITOUS_LANGUAGE.md | entrée « Plafond de vitesse » | « Seuil de 50 km/h calculé côté serveur en moyenne glissante sur 3 positions, au-dessus duquel les positions sont reçues mais ne capturent rien. » | 25 km/h mesurés sur 30 s de déplacement net | A-15 | — | — |

**S20 — En arrière-plan, un point de position tous les 50 m au plus ; une capture exige une marge d'erreur sous un seuil réglable (30 m au départ), une position non `isMock` et un rejeu borné.** · statut : statuée 04/12 (M16) · famille : R · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S20.1 | 01-cadrage.md | §9.1 | « Arrière-plan : mode économe, points espacés (10-30 s), envois groupés. » | Un point tous les 50 m au plus en arrière-plan | A-HR2 | — | cascade ; [à arbitrer] de A tranché : contradiction (l'espacement passe du temps à la distance). Lieu du filtre de précision : 1.4-05. |

**S21 — La caméra a deux états (suivi, libre) ; rotation manuelle à deux doigts, inclinaison fixe, zoom de 6 à 18 ; aucune orientation automatique ; le marqueur ne suit plus le cap et tourne avec la caméra.** · statut : statuée 04/12 (M17, M23) · famille : R · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S21.1 | 01-cadrage.md | §7.3 | « ### 7.3 Caméra — machine à trois états » ; « ¦ **Verrouillé** (défaut) ¦ La caméra suit le marqueur, orientée selon la boussole ¦ » | Deux états, suivi et libre ; « Retour » n'est qu'une animation ; orientation manuelle à deux doigts | A-10, A-16 | — | U/M révisé (A-10, A-16 : —?) : la règle tient en Flutter ; « à écrire en Unity » décrit l'implémentation. Les règles impératives du § (« Le zoom ne casse jamais le verrouillage », « Aucun retour automatique ») tiennent. « Recentrer » et le nord : 1.8-7. |
| S21.2 | 01-cadrage.md | §7.4 | « La caméra verrouillée s'oriente vers **la direction que regarde le joueur** (magnétomètre), pas vers le nord. » | « la carte ne tourne jamais seule » ; la boussole et ses quatre réserves techniques sont retirées | A-17 | — | U/M révisé (A-17 : —?). Le § entier tombe, titre compris (« Orientation par boussole »). |
| S21.3 | 02-specification-ux.md | §3.4 | « `LocationPuck3D`, modèle glTF, orienté selon le cap (§7.4). » ; « **Repli** : si le magnétomètre est absent ou incalibré, retour au nord sans casser le verrouillage (§7.4). » | « Il ne suit pas le cap et tourne avec la caméra quand la carte pivote » (`03-da-ux`) | A-18, B-34 | — | U/M révisé (A-18, B-34 : —?). `LocationPuck3D` relève de S04.1. |
| S21.4 | 02-specification-ux.md | §15.2 | « Toute la machine à trois états de la caméra (§7.3) en dépend » | Deux états | A-HR4 | — | cascade ; la ligne se réécrit aussi avec S01.6. |

**S22 — La carte en direct trace un trajet tuile après tuile, et le mainteneur l'accepte : l'écart avec le §11.1 est assumé.** · statut : statuée 04/12 (M20) · famille : R · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S22.1 | 01-cadrage.md | §7.5 | « … un flux est **poussé et répété automatiquement** à tous les joueurs, alors que §7.5 est **consulté à la demande**. Les deux règles ne se contredisent donc pas sur le fond » | « la distinction « poussé » contre « consulté » ne tient pas » ; écart accepté le 04/12 | A-21 | — | Citation de l'« Arbitrage du 10 août 2026 ». « **Décision de fond :** aucune position en temps réel n'est jamais diffusée. » reste vraie (la carte diffuse des tuiles). §11.1 et §2 : 1.4-02, 1.4-03. |

#### Famille D

**S23 — Le fond de carte n'est plus Mapbox Standard : un shader Unlit URP, sans éclairage, en couleurs globales ; quatre surfaces (sol, eau, bâti, routes), ni bord de route ni libellé.** · statut : statuée 04/12 (M11, M22) · famille : D · U/M : U+M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S23.1 | 01-cadrage.md | §7.2 | « le style retenu est **Mapbox Standard**, libellés désactivés, hexagones dans le slot `bottom` (`02-specification-ux.md` §3.2). » | « Un shader Unlit URP, sans éclairage, aux couleurs globales » (`03-da-ux`, déc. 3) ; Standard, slot `bottom`, `show*Labels` « n'existent pas dans le SDK Unity » (`01-moteur`) | A-02, B-28 | U+M | La règle « hexagones SOUS les routes » et la contrainte ΔE ≥ 15 restent (1.4-09). Le paragraphe sur l'identifiant de couche d'insertion en configuration devient sans objet. |
| S23.2 | 02-specification-ux.md | §3.2 | « **Décision :** **Mapbox Standard**, avec les libellés désactivés par configuration de style (`showPlaceLabels`, `showRoadLabels`, `showPointOfInterestLabels`, `showTransitLabels` à faux), … » | Fond unlit en couleurs globales, quatre surfaces ; « Le SDK pour Unity n'a ni style Standard ni couche GL » (ADR client-08) | A-03, B-13, D-35 | U+M | Même § : « Pourquoi pas un style personnalisé : il faudrait le maintenir. Pourquoi le slot … » (motif à réécrire). Le mode sombre du même § : S24.3. |
| S23.3 | 02-specification-ux.md | §14 (déc. 5) | « ¦ 5 ¦ Style Mapbox de base ¦ **Mapbox Standard**, libellés désactivés, slot `bottom` ¦ §3.2 ¦ » | Fond unlit en couleurs globales (§3.2 réécrit) | B-25 | U+M | Le §14 est un index ; il suit §3.2. |

**S24 — La carte garde un mode sombre, posé par six `Shader.SetGlobalColor` au changement de thème (`uiMode` lu par le plugin Kotlin), sans échange de matériau.** · statut : statuée 04/12 (M22, M24) · famille : D · U/M : U+M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S24.1 | 03-identite-visuelle.md | §1.4 | « Le style Mapbox Standard expose un `lightPreset` (`dawn` · `day` · `dusk` · `night`) sur l'import de style, par **le même appel de configuration** que la désactivation des libellés … » | « Le mode sombre remplace `lightPreset` par six `Shader.SetGlobalColor` au changement de thème (`uiMode`, lu par le plugin Kotlin), sans échange de matériau. » | A-HR5, B-02 | U+M | Le principe (carte sombre en mode sombre) est gardé ; seul le mécanisme change. |
| S24.2 | 02-specification-ux.md | §1.5 (règle 2) | « **La carte suit le mode.** Le style Mapbox Standard expose un `lightPreset` (`dawn` · `day` · `dusk` · `night`) sur l'import de style, **par le même appel de configuration que les libellés du §3.2**. » | Six `Shader.SetGlobalColor` ; « Le coût est donc nul » est à réécrire | B-07 | U+M | La revalidation ΔE en sombre, « inscrite au §15.2 », est faite par `03-da-ux` §2 (colonne « En sombre »). |
| S24.3 | 02-specification-ux.md | §3.2 | « Le client la pose à **`night`** quand le système est en mode sombre, à **`day`** sinon » | Six couleurs globales par mode | A-03, B-02 | U+M | cascade (remarques de A-03 et B-02). Même § : « Repli si `lightPreset` n'est pas exposé côté Flutter ». |
| S24.4 | 02-specification-ux.md | §14 (déc. 13) | « ¦ 13 ¦ **Le mode sombre habille-t-il la carte ?** ¦ **Oui** — `lightPreset: night` sur le style Standard, même canal de configuration que les libellés ¦ … » | Oui — six couleurs globales par mode | B-26 | U+M | La réponse « Oui » est gardée. |
| S24.5 | 01-cadrage.md | §7.2 | « **Le fond de carte ne fait pas partie de l'identité visuelle** et n'a pas changé avec elle : il reste **clair dans tous les cas**, y compris quand l'interface est en mode sombre. » | « Mode sombre de la carte gardé » (`03-da-ux`, déc. 4) | B-30 | — | [à arbitrer] de B-30 tranché : contradiction, la décision rend la phrase fausse ; elle l'était déjà face à la spec §1.5 règle 2 et §14 déc. 13. Une carte sombre se fait aussi en Flutter. |

**S25 — Le bâti est en relief, plafonné vers 15 m ; toits à la couleur du territoire, coupés à la frontière de la tuile ; murs neutres (variante B).** · statut : statuée 04/12 (M22) · famille : D · U/M : U+M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S25.1 | 02-specification-ux.md | §3.2 (hiérarchie) | « ¦ 2 ¦ Marqueur du joueur ¦ Le seul élément en volume ¦ … ¦ 5 ¦ Bâti, usage du sol ¦ Très faible contraste, quasi absent ¦ » | « **Bâti en relief, plafonné vers 15 m, toits à la couleur du territoire** (variante B, retenue). » | B-12 | U+M | cascade. U/M résolu (B-12 : U+M?) : la variante B s'écrit avec les bâtiments du SDK pour Unity et un shader qui lit la texture de propriété (faisabilité non vérifiée, P16). Murs neutres statués ; un essai sur de vrais bâtiments peut les rouvrir (P07). |
| S25.2 | 02-specification-ux.md | §3.4 | « C'est le seul élément en volume de toute l'interface — c'est ce qui en fait un jeu et pas une carte. » | « Un décor en volume mais muet, une seule chose vivante (le marqueur) » | B-33 | U+M | cascade. U/M résolu (B-33 : U+M?) : même raison que S25.1. |

**S26 — La tuile capturée prend sa couleur en entier dès l'entrée du joueur, sans remplissage radial ; pulsation et haptique sont gardées.** · statut : statuée 04/12 (M23) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S26.1 | 02-specification-ux.md | §3.3 | « **Remplissage radial de 300 ms** (`motion-map`) depuis le neutre — ou depuis la couleur de l'ancien propriétaire — vers la couleur du joueur. **Le remplissage part du point de contact du marqueur** … » | « Dès que le joueur entre dans l'hexagone, celui-ci prend sa couleur en entier, sans remplissage radial (mainteneur, 4 décembre). » | B-16 | — | La durée de 300 ms n'est pas dite : 1.4-11. La note « une couche éphémère animée depuis Dart rend le radial aussi bien » tombe avec. |

**S27 — Le marqueur est ombré en deux tons peints dans sa texture, avec une coque inversée intégrée et un liseré unique.** · statut : statuée 04/12 (M23) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S27.1 | 03-identite-visuelle.md | §1.6 | « Ombrage `KHR_materials_unlit` — un aplat pur — plus un liseré sombre obtenu par la technique du *backface hull* : une copie de la mesh agrandie de 3 %, normales inversées, matériau `#1A1D18`. » | « Il est ombré en deux tons peints dans sa texture : sans ombrage, un objet 3D se lit comme un autocollant. » ; « coque inversée intégrée » ; « liseré unique » | B-03 | — | U/M révisé (B-03 : U) : le motif écrit ne tient pas au moteur. [à arbitrer] de B-03 tranché : la coque inversée est la même technique ; seul « un aplat pur » devient faux ; le +3 % n'est pas dit. |
| S27.2 | 02-specification-ux.md | §3.4.1 | « ¦ Matériau ¦ `KHR_materials_unlit` — aplat pur, aucun spéculaire, aucune normal map ¦ » | Deux tons peints dans la texture | B-18 | — | U/M révisé (B-18 : U), même raison. |
| S27.3 | 01-cadrage.md | §13.1 (« Budget du modèle ») | « **320 à 400 triangles**, une seule mesh fermée, matériau `KHR_materials_unlit` (aplat pur, aucun éclairage à calculer), contour par *backface hull* à +3 %, aucune ombre portée. » | Deux tons peints ; « un modèle et sa texture » | B-36 | — | cascade. U/M révisé (B-36 : U). Le reste du § se réécrit avec S01.1. |

**S28 — L'opacité de 60 % hors ligne est retirée ; le bandeau (priorités 5 et 6) et le header figé disent la coupure.** · statut : statuée 04/12 (M21-M24) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S28.1 | 01-cadrage.md | §7.2 | « **L'opacité réduite à 60 % du mode hors ligne (§10) ne concerne que la couche hexagones** » | « **L'opacité de 60 % hors ligne est retirée.** Elle rapproche l'ocre et l'émeraude à ΔE 6,1 sur sol clair. » | B-29 | — | — |
| S28.2 | 01-cadrage.md | §10.1 | « ¦ **Au-delà de 5 min** ¦ Capture arrêtée, file locale purgée, carte **navigable** mais couche de jeu à **60 % d'opacité** ¦ … » | Couche à pleine opacité ; bandeau et header figé | B-35 | — | cascade. |
| S28.3 | 01-cadrage.md | §10.2 | « **Opacité réduite, pas désaturation.** » | Ni opacité réduite ni désaturation | B-15 | — | cascade (remarque de B-15) : la justification tombe avec l'opacité. |
| S28.4 | 02-specification-ux.md | §3.3 | « ¦ **Hors ligne > 5 min** ¦ `fill-opacity: 0.6` **sur la couche hexagones seule**. Le fond de carte, les routes et le contour restent inchangés ¦ §10 ¦ » | Retirée | B-15 | — | Même § : « L'opacité est **réservée au signal hors ligne** » n'a plus d'usage. |
| S28.5 | 02-specification-ux.md | §7.5 | « ¦ Hors ligne ¦ Couche à 60 %, bandeau 5 ou 6, carte navigable, capture selon la phase (§10.1) ¦ » | Bandeau 5 ou 6, carte navigable, capture selon la phase | B-22 | — | — |

**S29 — Roboto est embarquée dans l'APK (Apache 2.0) au lieu d'être lue comme police système.** · statut : statuée 04/12 (M24) · famille : D · U/M : U

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S29.1 | 03-identite-visuelle.md | §1.3 | « **Coût d'APK : 0 octet.** Aucune ressource embarquée, aucun chargement, aucun *flash of unstyled text*. » | « UI Toolkit, Roboto embarqué » ; ressources : « deux polices » | B-01 | U | La famille Roboto est gardée ; seul le « 0 octet / police système » tombe. |
| S29.2 | 02-specification-ux.md | §1.2 | « Famille : **Roboto**, la police système Android. … Coût d'APK **nul**, couverture française totale » | « Roboto embarqué (Apache 2.0) » | B-06 | U | « Décision **définitive** » vise la famille, gardée. |

**S30 — Ni transition d'élément partagé (`Hero`, remplacée par un fondu) ni cascade `motion-stagger`.** · statut : statuée 04/12 (M21-M24) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S30.1 | 02-specification-ux.md | §1.6 | « ¦ `motion-stagger` ¦ **30 ms par ligne, 8 lignes maximum** ¦ Arrivée d'une liste (§7.4) ¦ » | Jeton retiré | B-09 | — | Population `motion-stagger` : §7.2.2 et §8.2 (« même règle »). |
| S30.2 | 02-specification-ux.md | §7.4 | « **La pastille voyage avec la caméra.** Le déplacement se fait par **transition d'élément partagé** (`Hero`) : la pastille de 16 dp de la ligne quitte la liste … » | « pas de `Hero` (un fondu) ni de cascade » | B-20, B-21 | — | U/M révisé (B-20 : U?) : simplification sans motif lié au moteur. Même § (B-21) : « **Arrivée de la liste.** Les lignes apparaissent en cascade, `motion-stagger` — **30 ms par ligne, plafonnée à 8 lignes**. » |

**S31 — La feuille modale n'a plus qu'un cran.** · statut : statuée 04/12 (M21-M24) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S31.1 | 02-specification-ux.md | §2.5 | « **Deux points d'ancrage** : **mi-hauteur** (55 %) et **pleine** (92 % — jamais 100 %, … » | « une feuille à un seul cran » | B-11 | — | U/M révisé (B-11 : —?). Quel cran reste : 1.8-3 ; le §7.4 en dépend (1.4-16). |

**S32 — La pile d'activité est réduite à une ligne, lue comme un seul nœud.** · statut : statuée 04/12 (M21-M24) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S32.1 | 02-specification-ux.md | §7.2.1 | « ¦ Profondeur ¦ **4 entrées au maximum**, la plus récente **en bas** ¦ » | « **la pile d'activité réduite à une ligne**, lue comme un seul nœud » | B-19 | — | U/M révisé (B-19 : U?) : aucun motif lié au moteur n'est écrit. Dégradé d'opacité, `textScaler` 1,3 / 1,6, `IgnorePointer` : sans objet pour une ligne. |
| S32.2 | 01-cadrage.md | §11.1 | « … sous la forme d'une pile de quatre entrées dont les plus anciennes s'effacent progressivement, avec une modale au tap pour l'historique complet. » | Une ligne | B-19 | — | cascade (remarque de B-19). Le renvoi erroné du même § : 1.3-1. |
| S32.3 | UBIQUITOUS_LANGUAGE.md | entrée « Pile d'activité » | « qui affiche les 4 dernières entrées du flux avec un dégradé d'opacité » | Une ligne, la dernière entrée | B-19 | — | cascade. |

**S33 — Le tableau des scores n'a pas de podium.** · statut : statuée 04/12 (M21-M24) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S33.1 | 02-specification-ux.md | §9 | « ¦ **Partie terminée par le timer** ¦ Podium des 3 premiers (le premier plus haut et plus grand), puis la liste complète. … ¦ » | « pas de podium » | B-23 | — | Même § : squelette de podium au chargement (S34). Le tableau qui s'ouvre seul reste. |

**S34 — Un indicateur unique remplace les squelettes de chargement.** · statut : statuée 04/12 (M21-M24) · famille : D · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S34.1 | 02-specification-ux.md | §13.2 | « Règle générale : **squelette pour une structure connue, indicateur pour une action déclenchée par le joueur.** » | « un indicateur unique au lieu des squelettes » | B-24 | — | [à arbitrer] de B-24 tranché : le retrait vaut pour toutes les occurrences de squelette de chargement de la spec (1.2). |

#### Famille P

**S35 — La préproduction sort du MVP ; une migration se répète sur la dernière sauvegarde (`wal-g backup-fetch`).** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S35.1 | 01-cadrage.md | §13.7 | « **Base :** une **seconde base de données sur la même instance managée** » ; « **Application :** un **second projet `docker compose`** sur le même serveur » | Pas de préproduction ; deux environnements, le poste et la production (ADR backend-04) | D-07 | — | Sous-titre « Préproduction — sans second serveur ni seconde instance de base » ; « §13.11 exige un environnement de préproduction séparé ». |
| S35.2 | 01-cadrage.md | §13.11 | « ¦ **Préproduction** ¦ Second projet `docker compose` sur le même serveur + seconde base sur la même instance managée (§13.7). Coût nul, isolation **logique**. … ¦ » | Pas de préproduction ; migration rejouée sur la dernière sauvegarde | B-50, D-15, N-01 | — | — |
| S35.3 | 04-chiffrage.md | §1 (« Ce qui est à 0 € ») | « ¦ **Préproduction** ¦ Seconde base sur la même instance managée + second projet `docker compose` sur le même serveur (§13.7) ¦ » | Ligne retirée | D-42 | — | — |

**S36 — Strix sort du MVP.** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S36.1 | 01-cadrage.md | §13.10 | « **Strix** (agent de pentest autonome, Apache 2.0) — **à lancer sur la préproduction avant la mise en production, jamais avant d'avoir du code**. » | Hors MVP | B-51 | — | Le livrable ne nomme Strix que dans la liste des retraits. |

**S37 — La matrice de contrôle d'accès est remplacée par un test « non-participant → 403 » par route.** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S37.1 | 01-cadrage.md | §13.10 | « **Matrice de contrôle d'accès — à produire.** Croise *acteur* × *ressource* × *action*. » | Test « non-participant → 403 » par route ; « chaque route `/v1` non anonyme rend 401 sans jeton » (ADR backend-09, 12) | B-52 | — | [à arbitrer] de B-52 tranché : contradiction (« à produire » devient faux) ; le but — une référence de test par route — est tenu autrement. |

**S38 — Aucune notification système au MVP, ni push ni locale, hors celle, imposée, du service de capture ; le push doit rester ajoutable ; FCM, Firebase et les préférences par catégorie sortent.** · statut : statuée 05/12 (M31) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S38.1 | 01-cadrage.md | §12.6 | « ¦ **Préférences de notification par catégorie** (fin de partie / réengagement / événements) ¦ Ajouter le push de réengagement sans rendre impossible sa désactivation ¦ » | Non préparées au MVP : la table viendra avec le jeton d'appareil, « comme `auth_identity` » (étude 04, déc. 3) | B-47 | — | [à arbitrer] de B-47 tranché : contradiction ; la table du § liste ce qui est « Préparé » dès le MVP. |
| S38.2 | 01-cadrage.md | §13.0 | « FCM["FCM — push"] » ; « WRK -.-> FCM » | Nœud et flèche retirés | N-04 | — | cascade. Nœud `WRK` du même schéma : « Purge 72 h · bilans du flux · push » (S38, S39). |
| S38.3 | 01-cadrage.md | §14.2 | « **Limitées à l'essentiel au MVP** : fin de partie imminente, fin de partie et classement. » | « **Aucune notification système au MVP, à condition que le push reste ajoutable** » ; le joueur voit le classement en ouvrant l'app | B-46 | — | Même § : « C'est pourquoi les **préférences de notification par catégorie** existent dès le MVP (§12.6) » devient faux. « Le tableau des scores doit donc s'ouvrir de lui-même à la réouverture de l'app » est gardé. |
| S38.4 | 02-specification-ux.md | §9 | « À la réception de l'événement de fin (SSE si au premier plan, notification push sinon), l'écran Jeu se ferme et la feuille s'ouvre. » | SSE au premier plan ; sinon à la réouverture de l'app | B-66 | — | cascade. |
| S38.5 | 02-specification-ux.md | §10.3 | « Toute la mécanique d'alerte de §10.3 tombe silencieusement, et les notifications push de §14.2 avec elle. » | Sans push, seule la mécanique d'alerte tombe | B-62 | — | cascade (remarque de B-62). |
| S38.6 | 02-specification-ux.md | §11.1 | « Trois, et trois seulement, sur un canal distinct de celui de la capture : » | « Rien ne s'affiche dans le volet Android : ni push, ni notification locale à `ends_at`. » | B-62 | — | « le rang n'est donné qu'avec du réseau » (étude 04) n'a pas de phrase source identifiable. |
| S38.7 | 02-specification-ux.md | §12.1 | « ¦ **Notifications refusées** *(ajout)* ¦ **Jeu complet.** Perte du canal d'alerte et des notifications de fin ¦ … » | Perte du canal d'alerte seul | B-62 | — | cascade (remarque de B-62). |

**S39 — Le flux d'activité se réduit aux événements de structure (arrivée, départ, fin imminente, fin) ; bilans, paliers, changement de tête, vols agrégés, rythme, centre de gravité et bande de distance attendent le chantier 6 bis.** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S39.1 | 01-cadrage.md | §11.2 | « Chaque entrée est préfixée par **un horodatage** et **une bande de distance**. » | Horodatage seul ; la bande de distance attend le chantier 6 bis | B-59 | — | cascade. |
| S39.2 | 01-cadrage.md | §11.3 | « **Progression — le cœur du flux** - **Bilan périodique agrégé** … - **Changement de tête du classement** : « Bob passe en tête. » … - **Paliers de territoire** : 50, 100, 250, 500 tuiles. » | Événements de structure seuls ; le reste hors MVP | B-57 | — | — |
| S39.3 | 01-cadrage.md | §11.5 | « **Fréquence du bilan agrégé selon la durée de partie** » ; « ¦ 30 min – 4 h ¦ 5 min ¦ » | Pas de bilan au MVP | B-58 | — | « **Le flux est généré côté serveur, jamais côté client.** » reste vraie. |

**S40 — La partie part entière en gzip, puis en deltas ; ETag, pagination, agrégation par cellules parentes et requête par viewport sortent du MVP.** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S40.1 | 01-cadrage.md | §7.1 | « **Chargement des hexagones par viewport**, avec **agrégation par cellules H3 parentes** au dézoom (niveau de détail adaptatif). Charger tous les hexagones d'une partie mondiale est impossible. » | « la partie part entière en gzip, puis en deltas » | B-54 | — | L'étude ne chiffre pas la taille d'une partie entière. |
| S40.2 | 01-cadrage.md | §12.4 | « **Pagination plafonnée** sur toutes les réponses d'API. » ; « L'**agrégation par cellules parentes** (§7.1) absorbe la charge d'affichage. » | Sans pagination ni agrégation au MVP | B-56 | — | Les autres bornes du § (lots, horodatages, plafond de lignes, débit) sont gardées. |
| S40.3 | 01-cadrage.md | §13.6 | « Le viewport se traduit en quelques cellules parentes calculées côté backend, puis la requête devient `WHERE parent_res7 IN (...)` sur un index B-tree. » | Pas de requête par viewport | B-55 | — | [à arbitrer] de B-55 tranché : seule la phrase de requête est fausse ; le stockage des colonnes parentes n'est pas décidé (1.4-17). |
| S40.4 | 01-cadrage.md | §13.8 | « **Cache HTTP dès le jour 1 :** en-têtes de cache et ETags sur les réponses de viewport agrégées. » | Sans ETag au MVP | B-44 | — | — |
| S40.5 | 02-specification-ux.md | §3.3 | « ¦ ≥ 13 ¦ H3 res. 10 — la tuile réelle ¦ Requête viewport ¦ … ¦ < 9 ¦ H3 res. 5 ¦ Requête viewport agrégée ¦ » | Toutes les tuiles de la partie, sans agrégation | B-67 | — | cascade. |
| S40.6 | 02-specification-ux.md | §13.4 | « Toutes les réponses d'API sont paginées et plafonnées (§12.4). » | Sans pagination | B-65 | — | Les trois listes concernées (historique, flux, participants) perdent leur page suivante. |
| S40.7 | 02-specification-ux.md | §14 (déc. 7) | « ¦ 7 ¦ Rendu de l'agrégation au dézoom ¦ Propriétaire majoritaire, opacité pleine, seuil de 5 % ¦ §3.3 ¦ » | Sans objet au MVP | B-67 | — | cascade (remarque de B-67). |

**S41 — L'écran d'historique sort du MVP ; l'instantané de fin reste écrit.** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S41.1 | 01-cadrage.md | §15 | « Historique des parties terminées → au clic sur une ligne, le détail : qui a participé, points et nombre de tuiles » | Hors MVP | B-60 | — | §8.4 (instantané) tient. Spec §9 « elle reste ensuite consultable dans l'historique » : population 1.2. |
| S41.2 | 02-specification-ux.md | §8.2 | « Une ligne par partie terminée : durée, date de fin, **rang du joueur**, tuiles finales. » | Hors MVP | B-64 | — | [à arbitrer] de B-64 tranché : seul le §8.2 tombe ; la modale Paramètres reste. |

**S42 — Le force update n'a qu'un niveau (réponse 426, écran bloquant) ; la version recommandée sort.** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S42.1 | 01-cadrage.md | §14.1 | « ¦ Force update ¦ **Deux niveaux** : version minimale (écran bloquant vers le Store) et version recommandée (bandeau ignorable), pilotés par le serveur ¦ » | « force update à un niveau (réponse 426, écran bloquant) » | B-48, D-32 | — | U/M révisé (D-32 : U) : un seul seuil vaut aussi en Flutter. |
| S42.2 | 02-specification-ux.md | §11.2 | « **Version recommandée — bandeau.** Priorité 12 du bandeau unique (§2.4), **aucune action** : … » | Sortie du MVP ; la priorité 12 du bandeau se libère | B-63, C-30, D-40 | — | U/M révisé (C-30 : U? ; D-40 : U). [à arbitrer] de C-30 tranché : la phrase visée est celle-ci. La version minimale reste. |

**S43 — L'i18n du MVP se réduit à une table de chaînes `fr`.** · statut : statuée 05/12 (M34) · famille : P · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S43.1 | 01-cadrage.md | §3 | « ¦ Langues ¦ **Français seul au MVP**, architecture i18n complète dès le jour 1 ¦ » | « une table de chaînes `fr` » (étude 04 §4, « Dans le MVP ») | B-61 | — | [à arbitrer] de B-61 tranché : contradiction — l'étude statuée la range dans sa rubrique ; la pseudo-locale de test `fr-XA` reste (ADR client-07) ; « Aucune chaîne en dur » (§12.6) tient. U/M résolu (B-61 : —?). |

#### Famille C

**S44 — Le budget passe à 10,72 € HT (≈ 12,9 € TTC) par mois : CX23, Storage Box BX11 et domaines, pour 10 joueurs simultanés au plus ; la taille ne monte que sur signal observé (CPU > 70 %, disque > 70 %, plus de 40 lots/s).** · statut : statuée 05/12 (M27) · famille : C · U/M : —

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S44.1 | 01-cadrage.md | §13.7 | « ¦ **TOTAL** ¦ ¦ **27,05 € HT** ¦ » ; « **32,46 € TTC** » | « 10,72 HT, soit 12,86 TTC » ; CX23 puis CX33 sur signal (ADR backend-05) | C-06, D-05, D-06, D-08 | — | Même § : échelle « `DEV1-S 2 vCPU/2 Go (6,56 €) → DEV1-M …` » et « `DB-DEV-S 11,39 € → …` » ; déclencheurs « Instance hors gamme « Development » » (+10,23 €/mois) et « CDN / WAF de bordure » (+4,99 €/mois) : propres à Scaleway, hors budget, « à revoir » à la publication publique. |
| S44.2 | 04-chiffrage.md | §1 | « ¦ **TOTAL** ¦ ¦ **27,05 € HT** ¦ » | 10,72 € HT | C-07, D-41 | — | Le titre (« bêta fermée, ~50 joueurs ») compte des joueurs au total ; le cadre fixé compte des joueurs simultanés. |
| S44.3 | 04-chiffrage.md | §2 | « Sortie de la gamme « Development » : DEV1-S → BASIC2-A2C-4G. […] ¦ **+10,23 €/mois** » ; « Edge Services Starter + WAF ¦ **+4,99 €/mois** » | Montée de taille sur signal observé seulement ; CDN et WAF hors budget | C-08, D-44 | — | « Redis managé » (déclencheur : seconde instance d'API) tient comme déclencheur futur. |
| S44.4 | 04-chiffrage.md | §3 | « **TOTAL HT** ¦ **27,05 €** ¦ **42,27 €** ¦ **98,96 €** ¦ **304,02 €** » | « 12,9 / 12,9 / ≈ 25 € » TTC à 10, 50 et 500 joueurs (CX43 à 500) | C-09, D-45 | — | Colonnes différentes (50, 50-100, 500, 5 000 contre 10, 50, 500) ; lignes « Redis managé » et « Load Balancer » du même tableau. |

**S45 — Le prix du SDK Mapbox pour Unity est sur devis : aucun prix ni palier gratuit publié ; l'unité est le MAU ; la facture du mois doit être connue par écrit (critère 6 de « MVP fini »).** · statut : constat 05/12 · famille : C · U/M : M

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S45.1 | 01-cadrage.md | §13.7 | « ¦ Mapbox · Sentry · Tracelet ¦ ¦ 0,00 ¦ » | Mapbox hors du budget, « sur devis, étude 04 §3 » (ADR backend-05) | D-43 | M | [à arbitrer] de D-43 tranché : contradiction ; l'ADR ne décide pas, il reprend le constat de l'étude 04, qui fait foi. Tracelet sur la même ligne : S02. |
| S45.2 | 01-cadrage.md | §13.10 | « Le palier gratuit est de **25 000 MAU/mois** ; au-delà, 4 $ par millier. » | « Pour le SDK Unity, le prix est sur devis ; aucun prix ni palier gratuit n'est publié. » | B-40 | M | cascade. Le dispositif « aucun jeton dans l'APK » est gardé. |
| S45.3 | 01-cadrage.md | §16 | « Palier gratuit 25 000 MAU/mois, puis 4 $/millier ; Mapbox n'offre ni plafond ni restriction mobile. » | Prix sur devis ; contrat à obtenir par écrit | A-07, B-38, D-43 | M | U/M révisé (A-07 : U+M) : seul le SDK pour Unity et son prix sont supposés. La facturation « à la tuile » de `01-moteur` est démentie (1.5-03). « **Parade : aucun jeton dans l'APK** » est gardée. |
| S45.4 | 04-chiffrage.md | §1 (« Ce qui est à 0 € ») | « ¦ **Mapbox** ¦ Palier gratuit de **25 000 MAU/mois**. Le scénario le plus large du cadrage en compte 5 000 ¦ » | Prix sur devis ; hors de ce budget | D-43, N-10 | M | — |
| S45.5 | 04-chiffrage.md | §3 | « Mapbox ¦ 0,00 ¦ 0,00 ¦ 0,00 ¦ 0,00 » | Inconnu jusqu'au devis | D-43, N-10 | M | — |
| S45.6 | 04-chiffrage.md | §4 | « **Seuils :** premier euro à 25 001 MAU · 10 $ à 27 500 · 50 $ à 37 500 · **100 $ à 50 000** · 500 $ à 156 250. La progression est linéaire et douce — **Mapbox n'est pas un mur de croissance.** » | Grille du Maps SDK for Android, pas celle du SDK pour Unity : prix sur devis | A-08, B-37 | M | [à arbitrer] de B-37 tranché : contradiction ; « Les applications construites avec le Maps SDK for Android sont facturées au MAU » reste vraie en soi, mais le § en tire les seuils d'Arpendo. U/M révisé (A-08 : U+M). |

#### Famille F

**S46 — Les règles de l'interface ne nomment plus d'API ni de paquet Flutter : le plugin Kotlin lit `ANIMATOR_DURATION_SCALE` ; Phosphor est servi en police d'icônes.** · statut : statuée 04/12 (M21-M24) · famille : F · U/M : U

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S46.1 | 02-specification-ux.md | §1.6 | « Toutes les durées passent à **0 ms** si `MediaQuery.disableAnimations` est vrai (réglage système d'accessibilité). » | « Le plugin Kotlin lit `ANIMATOR_DURATION_SCALE`, que Unity ignore. » | B-08 | U | [à arbitrer] de B-08 tranché : la phrase nomme une API Flutter, elle devient fausse sous Unity ; la règle « zéro mouvement » est gardée. Population `MediaQuery`, `textScaler`, `IgnorePointer`, `Semantics`, `widget` (1.2). |
| S46.2 | 02-specification-ux.md | §1.8 | « **Jeu retenu : Phosphor, graisse `Regular`** (`phosphor_icons`, licence MIT). » | « Phosphor en police d'icônes » | B-10 | U | [à arbitrer] de B-10 tranché de même. Même § : « les `Icons.*` fournis par Flutter ». |

**S47 — Les chemins et outils du build ne sont plus ceux de Flutter : `minSdk` 26 posé par le script de réglages d'Unity et les `build.gradle` des bibliothèques de `client/` ; plus de `--dart-define`.** · statut : proposée (ADR Proposé, client-01, client-04, client-06) · famille : F · U/M : U

| id | document | § | avant (citation exacte) | après | sources | U/M | remarque |
|---|---|---|---|---|---|---|---|
| S47.1 | 01-cadrage.md | §1 | « **Android 8.0 (API 26) minimum** — `minSdk = 26` dans `app/android/app/build.gradle.kts`. » | `minSdk` 26 posé par `Reglages.Appliquer()` et par les `build.gradle` des bibliothèques Android de `client/` | C-25, D-28 | U | La valeur reste, le chemin change ; vraie tant qu'`app/` existe (retrait non statué, 1.5-11). Hors référence, même effet : `pipeline.config.md`, « Stack ». |
| S47.2 | 01-cadrage.md | §14.1 | « **`API_BASE_URL` est injectée au build**, en `--dart-define` » | Injection par le build Unity (mécanisme à fixer) | N-13 | U | cascade. |

### 1.2 Populations à balayer

Une décision qui rend fausses toutes les occurrences d'un terme se balaie en entier : la PR du
sujet relit chaque occurrence, pas seulement les lignes citées en 1.1. Comptes par ligne (une ligne
qui porte deux fois le terme compte une fois), équivalents à `grep -c` ; les § viennent de `grep -n`
rapporté au titre englobant. Expressions en syntaxe PCRE (`grep -P`), avec espace normale,
insécable ou fine là où le terme en porte une. Relevé le 06/12/2026 sur `main`.

| terme (expression) | document | lignes | § touchés | sujet · note |
|---|---|---|---|---|
| `Flutter` | 01-cadrage.md | 6 | §13.0, §13.1, §13.2, §13.5, §18 | S01, S02 ; §18 historique |
| `Flutter` | 02-specification-ux.md | 12 | chapeau, §1.8, §2.3, §3.2, §3.3, §7.2, §15.1, §15.2 | S01, S46 |
| `Dart` | 01-cadrage.md | 3 | §13.0, §13.5 | S01 |
| `Dart` | 02-specification-ux.md | 2 | §3.3, §15.2 | S01, S26 |
| `mapbox_maps_flutter` | 01-cadrage.md | 1 | §13.0 | S01 |
| `mapbox_maps_flutter` | 02-specification-ux.md | 1 | chapeau | S01 |
| `Tracelet` | 01-cadrage.md | 9 | §13.0, §13.2, §13.5, §13.7, §13.11, §16, §18 | S02 ; §18 historique |
| `Tracelet` | 04-chiffrage.md | 1 | §1 | S02 |
| `LocationPuck3D` | 01-cadrage.md | 2 | §13.0, §13.1 | S01, S04 |
| `LocationPuck3D` | 02-specification-ux.md | 2 | §3.4, §15.2 | S04, S01 |
| `lightPreset` | 02-specification-ux.md | 7 | §1.5, §3.2, §14, §15.2 | S24 |
| `lightPreset` | 03-identite-visuelle.md | 2 | §1.4 | S24 |
| `\bStandard\b` (dont « Mapbox Standard ») | 01-cadrage.md | 1 | §7.2 | S23 |
| `\bStandard\b` | 02-specification-ux.md | 7 | §1.5, §3.2, §14, §15.2 | S23, S24 |
| `\bStandard\b` | 03-identite-visuelle.md | 1 | §1.4 | S24 |
| `\bslot` | 01-cadrage.md | 1 | §7.2 | S23 |
| `\bslot` | 02-specification-ux.md | 6 | §1.5, §3.2, §14 | S23 ; l'occurrence du §1.5 (« slot de série de données ») est d'un autre sens |
| `\bslot` | 03-identite-visuelle.md | 2 | §1.2 | à exclure : « slot de série de données » |
| `(?i)valkey` | 01-cadrage.md | 15 | chapeau, §13.0, §13.7, §13.8, §13.10, §18.1, §18.7 | S08 ; §18 historique |
| `(?i)valkey` | 04-chiffrage.md | 2 | §1 | S08 |
| `Scaleway` | 01-cadrage.md | 11 | §13.7, §16, §18.1, §18.9, §18.10 | S06, S44 ; §18 historique |
| `Scaleway` | 04-chiffrage.md | 15 | chapeau, §1, §2, §5, §6, « Sources » | S06, S44 |
| `managé` | 01-cadrage.md | 26 | chapeau, §13.0, §13.6, §13.7, §13.8, §13.11, §16, §18, §18.1, §18.10, §19 | S07 ; au §13.8, « Valkey … pas en service managé » relève de S08 ; §18 historique |
| `managé` | 04-chiffrage.md | 8 | §1, §2, §3, §5, §6 | S07, S44 |
| `[Pp]réproduction` | 01-cadrage.md | 6 | §13.7, §13.10, §13.11 | S35, S36 |
| `[Pp]réproduction` | 04-chiffrage.md | 1 | §1 | S35 |
| `\bFCM\b` | 01-cadrage.md | 2 | §13.0 | S38 |
| `\bpush\b` | 01-cadrage.md | 8 | §4.4, §9.3, §12.6, §13.0, §14.2, §18.2 | S38 ; §4.4 (« Le départ **désabonne des notifications push** de la partie. ») et §9.3 (« notifications push de §14.2 tombent avec. ») tombent ; §18.2 historique |
| `\bpush\b` | 02-specification-ux.md | 4 | §9, §10.3, §11, §11.1 | S38 |
| `\bMAU\b` | 01-cadrage.md | 7 | §13.7, §13.10, §13.11, §16, §18.7 | S45 ; §18.7 historique |
| `\bMAU\b` | 04-chiffrage.md | 10 | §1, §4, §5 | S45 ; §5 : « Alerte **dès le premier dollar facturé** (seuil 25 000 MAU) » |
| `\bMAU\b` | 02-specification-ux.md | 1 | §12.2 | S45 (quota consommé par une carte instanciée : à relire) |
| `50\s?km/h` | 01-cadrage.md | 8 | §4.3, §12.4, §12.5, §13.2, §18, §18.2 | S19 ; §18 historique |
| `50\s?km/h` | 02-specification-ux.md | 3 | §7.3, §14 | S19 |
| `50\s?km/h` | UBIQUITOUS_LANGUAGE.md | 1 | entrée « Plafond de vitesse » | S19 |
| `(3\|trois)\s(dernières\s)?positions` | 01-cadrage.md | 2 | §4.3, §11.2 | S19 ; §11.2 à exclure (« trois positions différentes du lecteur ») |
| `(3\|trois)\s(dernières\s)?positions` | UBIQUITOUS_LANGUAGE.md | 1 | entrée « Plafond de vitesse » | S19 |
| `[Mm]agnétomètre` | 01-cadrage.md | 3 | §7.4 | S21 |
| `[Mm]agnétomètre` | 02-specification-ux.md | 1 | §3.4 | S21 |
| `[Bb]oussole` | 01-cadrage.md | 4 | §7.3, §7.4 | S21 |
| `trois\sétats` | 01-cadrage.md | 1 | §7.3 | S21 |
| `trois\sétats` | 02-specification-ux.md | 2 | §2.1, §15.2 | S21 ; §2.1 à exclure (bloc de marque) |
| `60\s?%` | 01-cadrage.md | 2 | §7.2, §10.1 | S28 |
| `60\s?%` | 02-specification-ux.md | 2 | §2.2, §7.5 | S28 ; §2.2 à exclure (« 60 % de l'écran ») ; le §3.3 écrit `fill-opacity: 0.6` (S28.4) |
| `\bHero\b` | 02-specification-ux.md | 1 | §7.4 | S30 |
| `\bHero\b` | 03-identite-visuelle.md | 1 | §4.1 | historique |
| `[Ss]quelette` | 01-cadrage.md | 2 | §13.1, §18.3 | à exclure de S34 : animation de squelette du modèle 3D (S01) |
| `[Ss]quelette` | 02-specification-ux.md | 9 | §5.3, §7.2, §7.4, §8.2, §9, §13.2 | S34 (toutes : squelettes de chargement) |
| `[Rr]otation` | 01-cadrage.md | 5 | §12.1, §13.10, §13.11, §18.7 | S10 au §12.1 seulement ; §13.10, §13.11, §18.7 : rotation des secrets, à exclure |
| `[Rr]otation` | 02-specification-ux.md | 1 | §7.2 | S21 : « Tout geste à deux doigts (zoom, rotation) est ignoré pour la » bascule en mode libre — à relire |
| `Three\.js` | 01-cadrage.md | 1 | §13.1 | S01 |
| `KHR_materials_unlit` | 01-cadrage.md · 02-specification-ux.md · 03-identite-visuelle.md | 1 · 1 · 1 | §13.1 · §3.4.1 · §1.6 | S27 |
| `glTF` | 01-cadrage.md | 5 | §13.0, §13.1, §18.3 | S01, S04 ; §18.3 historique |
| `glTF` | 02-specification-ux.md | 4 | §3.4, §15.2 | S04 |
| `glTF` | 03-identite-visuelle.md | 3 | §1.6, §4.1, §4.2 | §1.6 : 1.4-10 ; §4 historique |
| `FillLayer\|GeoJsonSource` | 02-specification-ux.md | 4 | §3.3, §15.1, §15.2, §15.3 | S03, S01 ; §15.3 post-MVP |
| `show[A-Za-z]*Labels` | 02-specification-ux.md | 1 | §3.2 | S23 |
| `radial` | 02-specification-ux.md | 2 | §3.3 | S26 |
| `radial` | 03-identite-visuelle.md | 1 | §4.1 | historique |
| `MediaQuery` | 02-specification-ux.md | 6 | §1.6, §2.3, §5, §7.1, §7.2 | S46 |
| `textScaler` | 02-specification-ux.md | 4 | §7.1, §7.2, §15.2 | S46 |
| `textScaler` | 01-cadrage.md | 1 | §18.4 | historique |
| `IgnorePointer` | 02-specification-ux.md | 5 | §7.1, §7.2, §15.2 | S46 |
| `\bSemantics\b` | 02-specification-ux.md | 6 | §2.5, §5.3, §7.1, §7.2, §7.4, §15.2 | S46 |
| `[Ww]idget` | 02-specification-ux.md | 6 | §3.3, §7.2, §12.2, §14, §15.2 | S46, S01 (« Aucun widget Mapbox n'est instancié ») |
| `phosphor_icons` | 02-specification-ux.md | 1 | §1.8 | S46 |
| `mapbox-flutter-patterns` | 02-specification-ux.md | 4 | §3.3, §15.1 | S01, S03 |
| `dart-define` | 01-cadrage.md | 1 | §14.1 | S47 |
| `12\smois` | 01-cadrage.md | 5 | §8.4, §12.3, §13.11 | S16 |
| `12\smois` | 04-chiffrage.md | 2 | §3, §5 | S16 |
| `last_steal_at` | 01-cadrage.md · 02-specification-ux.md | 1 · 1 | §4.2 · §7.3 | S18 |
| `PITR` | 01-cadrage.md | 5 | §13.0, §13.7, §13.11, §16 | S07 (PITR par WAL-G : le mot reste, le service managé tombe) |
| `\buser_id\b` | 01-cadrage.md | 4 | §12.1, §12.3 | S13 |
| `[Pp]odium` | 01-cadrage.md | 2 | §4.5, §8.4 | « sans podium » des parties abandonnées : reste vrai |
| `[Pp]odium` | 02-specification-ux.md | 4 | §8.2, §9 | S33, S41 |
| `[Pp]odium` | UBIQUITOUS_LANGUAGE.md | 1 | entrée « Classement » | règle de vocabulaire, reste vraie |
| `Strix` | 01-cadrage.md | 1 | §13.10 | S36 |
| `ETag` | 01-cadrage.md | 1 | §13.8 | S40 |

### 1.3 Défauts préexistants relevés en passant

Ils ne viennent d'aucune décision ; ils se corrigent dans la PR qui touche le §.

| id | document § | défaut | sources | se corrige avec |
|---|---|---|---|---|
| 1.3-1 | 01-cadrage.md §11.1 | « Répété, cela reconstitue un trajet en temps réel — soit exactement ce que §7.4 écarte. » : §7.4 est « Orientation par boussole » ; le renvoi visé est §7.5 (« Liste des participants ») | A-23 | S32.2 |
| 1.3-2 | 01-cadrage.md §5.1 | « l'instantané figé à la clôture (§8.3) protège déjà l'historique. » : §8.3 est « Reprise automatique », l'instantané est au §8.4 | A-24 | toute PR qui touche §5.1 |
| 1.3-3 | 02-specification-ux.md §7.4 (« Rôle ») | « … liste des participants (§7.5), flux d'activité (§11), code de partie (§6), départ définitif (§4.4). » : le corps du § (onglets « Joueurs », « Inviter », « ⚙ ») et le glossaire (« ni le flux d'activité ni le départ définitif n'y vivent ») les en excluent | A-25 | S30.2 |
| 1.3-4 | 01-cadrage.md §7.2 | « Le contraste des couleurs joueur n'a plus à être validé contre le fond de carte. » contre « **Aucune couleur du fond de carte ne doit tomber à moins de ΔE 15 d'une couleur joueur** » | A-HR8, B-31 | S23.1 ; `03-da-ux` §2 fait la validation (15,6 à 30,8 en vision normale) |
| 1.3-5 | 01-cadrage.md §12.5 et §4.3 | « exclut voiture et train » (§12.5) contre « La **conduite urbaine (30-50 km/h) reste possible** » (§4.3) ; le journal §18 avait corrigé « exclut la voiture » sans reprendre §12.5 | A-14 | se dissout avec S19 |
| 1.3-6 | 01-cadrage.md chapeau et §13.7 | « **25,82 € HT / mois** au MVP » (encadré d'ouverture) contre « **TOTAL** ¦ ¦ **27,05 € HT** » (§13.7) | population 9b | S07.1, S44.1 |
| 1.3-7 | 02-specification-ux.md §9 et §7.1 | « Chaque ligne : pastille · pseudo · **points** en `type-display` · tuiles en `type-caption`. » (§9) contre « **Le nombre d'hexagones est affiché avant les points, et jamais séparément.** » (§7.1) | A-22 | sens à choisir : 1.8-2 |

### 1.4 Relevé puis écarté (pas une contradiction)

| id | source | document § | raison |
|---|---|---|---|
| 1.4-01 | A-09 | `documents/archive/decision-jeton-mapbox.md`, « Ce qui a été retenu » | hors référence : archive non normative ; `01-moteur` ajoute une condition (source de tuiles maison), il ne nie aucune phrase ; la route `tk.` est gardée (M32) |
| 1.4-02 | A-19 | 01-cadrage.md §11.1 | phrase non rendue fausse : le flux reste agrégé et sans lieu ; c'est la carte qui trace (S22.1) |
| 1.4-03 | A-20 | 01-cadrage.md §2 | phrase non rendue fausse : « Tous les joueurs d'une partie voient l'état du territoire en temps réel. » |
| 1.4-04 | A-06 | 01-cadrage.md §12.5 | « lecture du flag `isMock` d'Android » reste vraie (essai 2 de `01-moteur`) ; la phrase fausse est au §13.2 (S02.1) |
| 1.4-05 | A-HR3 | 01-cadrage.md §4.3, §12.5 (filtre de précision) | vide : le livrable ne dit pas où se mesure la marge d'erreur ; « Le client ne recalcule rien » reste vraie si le serveur filtre |
| 1.4-06 | A-HR7 | 01-cadrage.md §7.2 | écart de citation de `01-moteur` : `LocationPuck3D` n'est pas au §7.2 (il est aux §13.0 et §13.1) |
| 1.4-07 | A-HR7 | 02-specification-ux.md §6 | renfort de l'argument de `02-game-design`, pas une cible : « Ne joue pas au volant » est confortée |
| 1.4-08 | A-HR9 | 01-cadrage.md §9.1, §9.3 | vérifications à faire sur appareil (`01-moteur`, question 1) |
| 1.4-09 | A-02, B-13 | 01-cadrage.md §7.2 ; 02-specification-ux.md §3.2 | précision : la règle « hexagones SOUS les routes » tient (ordre des maillages) ; la contrainte ΔE ≥ 15 est maintenue |
| 1.4-10 | B-04 | 03-identite-visuelle.md §1.6 (glTF, `socket_top`) | vide : le livrable ne dit ni que le format glTF ni que `socket_top` tombent |
| 1.4-11 | B-16 | 02-specification-ux.md §3.3, §14 (déc. 9) | vide : la durée de 300 ms (`motion-map`) n'est pas dite |
| 1.4-12 | B-32 | `documents/maquettes/claude-design-v2/carte-jeu-sombre.svg` | hors référence : maquette non normative (route `#4A514A`, remplacée par `#3C403C` dans `03-da-ux`) |
| 1.4-13 | B-43, D-12 | 01-cadrage.md §13.8 (« sans état »), §13.9 règle 1 | phrase non rendue fausse : à processus unique, un compteur en mémoire est global et sa perte est indolore ; le nonce n'est pas une session. Elle le deviendrait avec un second processus (l'ADR le dit : « les mettrait en base »). Les rôles de Valkey du même § : S08.2 |
| 1.4-14 | B-69 | 01-cadrage.md §13.8 (cache client), §10.2 ; 02-specification-ux.md §3.2 (« États ») | phrase non rendue fausse : un cache en mémoire seule (M32) reste un cache client ; aucun passage ne promet un cache disque |
| 1.4-15 | B (remarques) | 01-cadrage.md §13.0, §13.10 (Sentry) | vide : aucune phrase n'exclut Sentry côté app, que M34 fait revenir |
| 1.4-16 | B-11 | 02-specification-ux.md §7.4 (« Pourquoi un panneau glissant … ») | dépend du cran retenu (1.8-3) : fausse seulement si le cran plein reste |
| 1.4-17 | B-55 | 01-cadrage.md §13.6 (stockage des colonnes parentes) | vide : non décidé |
| 1.4-18 | B-71, N-06 | 01-cadrage.md §12.2 (points 2 et 3) | vide sur la couleur ; hexagones : point ouvert 1.8-1 |
| 1.4-19 | C-10 | 01-cadrage.md §13.9 (règle 3), §14.1 (« Déploiement backend ») | restent exacts selon la synthèse backend (« Levées ») |
| 1.4-20 | C-31 | 01-cadrage.md §13.10 (« codes de récupération stockés **hors ligne** ») | non-respect constaté (codes du compte registrar reportés, M43), pas une décision qui rend la phrase fausse ; les codes Google et GitHub sont imprimés (M41) |
| 1.4-21 | C-34 | `documents/refonte/00-plan.md`, tableau des décisions | hors référence : 1.5-12 |
| 1.4-22 | C-35 | `CLAUDE.md`, section MCP | hors référence ; dette : le jeton du DevKit est un `sk.` non révoqué ; l'ADR client-08 retire le MCP DevKit |
| 1.4-23 | N-09 | issue #31, journal (« Compte **Personal** ») | question ouverte postérieure (statut à déclarer avant le 01/02/2027) ; rien n'est faux aujourd'hui |
| 1.4-24 | D-09 | 01-cadrage.md §13.10 (CORS) | « **CORS** — mécanisme de **navigateur**. Une app mobile native n'y est pas soumise. » reste vraie ; les chemins relayés sont de même origine |
| 1.4-25 | D-16 | 01-cadrage.md §13.10 (« `fail2ban` actif ») ; #47 critère 6 | « devient inutile » n'est pas « retiré » : aucune décision de retrait |
| 1.4-26 | D-38 | 02-specification-ux.md §10.1 (`ongoing`), §10.2 (« Partie terminée ») | précision : la notification détachée est un état ajouté (session perdue, S11) ; les phrases citées décrivent le service en marche et la fin de partie. L'état s'ajoute aux tables §2.4 et §10.2 avec S11 |
| 1.4-27 | D-39, B-05 | 02-specification-ux.md chapeau, §2.1 | « 2 écrans de fond + modales » tient ; les « cinq écrans » de l'ADR client-02 sont un écart de citation |
| 1.4-28 | D (notes) | PRD #4 stories 24, 25, 27, 28, 30, 31, 32, 121 ; spec §2.4, §10.2 | précisions des ADR backend-11 et backend-12 |
| 1.4-29 | C (non-contradictions) | ADR client-04 et étude 04 déc. 7 ; authentification déc. 6 et étude 04 déc. 3 ; story 121 (mécanisme de la page) ; #36 critères 2, 4, 5 | précisions et vides comblés, selon les livrables eux-mêmes |
| 1.4-30 | A-HR1 | 02-specification-ux.md §7.3 (texte du bandeau) | « Cette tuile est à Alice. Tu pourras la reprendre dans… » tient ; seul le déclencheur change (S18.2) |

### 1.5 Contradictions entre livrables et entre décisions

La décision la plus récente du mainteneur l'emporte ; une proposition ne l'emporte pas sur une
décision statuée tant que son ADR n'est pas accepté.

| id | écart | citation 1 (date) | citation 2 (date) | ce qui l'emporte |
|---|---|---|---|---|
| 1.5-01 | D1 — date du choix d'hébergement | registre : « tranché par le mainteneur le 04/12 : VM Hetzner » ; synthèse backend : « a tranché deux points le 4 décembre » | journal du 05/12 : recommandation Scaleway Serverless Containers, puis « remplacée », « Arrêté les 4 et 5 décembre » | Hetzner (M25). La date, 04 ou 05/12, reste ambiguë, sans effet sur les amendements. L'étude 04 garde Scaleway, PostgreSQL managé, 32,46 € TTC et « Vercel et Neon à instruire » : passages périmés par M25-M26, non amendés |
| 1.5-02 | D2 — moteur | « le MVP reste en Flutter avec `mapbox_maps_flutter` » (03/12, remplacé) | « Le client est en Unity 6.3 LTS … » (04/12) ; puis, le 05/12 : « Tant que l'un des deux [contrat Mapbox, essai 72 h] peut encore renvoyer au repli Flutter, le chantier 9 attend » | Unity (M11), réversible ; le mainteneur n'a pas re-statué après le 05/12 : 1.8-5 |
| 1.5-03 | D3, B-39 — coût de Mapbox, prémisse de M11 | `01-moteur` : « il est vraisemblablement facturé à la tuile, avec 200 000 tuiles vectorielles gratuites par mois, puis 0,25 $ le millier » (04/12) | étude 04 : « Pour le SDK Unity, le prix est sur devis ; aucun prix ni palier gratuit n'est publié. » ; registre : « La prémisse fausse est la facturation de Mapbox à la tuile avec un palier gratuit » (05/12) | Le constat du 05/12 (S45). `01-moteur` et la section « Ce que la décision Unity impose » du registre ne sont pas amendés ; aucune décision du mainteneur ne suit la découverte |
| 1.5-04 | D4 — notifications | « **3** — notifications locales, à condition que le push reste ajoutable » (05/12, première statuation) | « aucune notification système au MVP » (05/12, amendement) | M31 |
| 1.5-05 | D5 — flux temps réel | « la SSE remplacée par une interrogation à curseur toutes les 5 s » (05/12, proposé) | « flux poussé en SSE » (05/12, statué) | M29 |
| 1.5-06 | D6 — « MVP fini » | « une partie d'une semaine à dix joueurs répartis » (04/12, proposé) ; critère 2 de l'étude 04 : un Xiaomi et un Samsung ARM64 (05/12, statué M34) | M19 (04/12) ; constat du 06/12 : un seul téléphone, un Nothing Phone, les deux autres « à acheter ou à emprunter » | M19 remplace la proposition. Le critère 2 statué n'est pas tenable sans achat ni emprunt : 1.8-6 |
| 1.5-07 | D7 — vraie carte ou monde stylisé | « une vraie carte navigable ; le monde stylisé est écarté » (03/12, M09) | « maquette d'architecte », fond unlit en couleurs globales, bâti plafonné vers 15 m (04/12, M21-M22) | Compatibles : la géométrie reste celle de la vraie carte (SDK), seul le rendu est stylisé. Le texte ne dit pas que le mainteneur y a vu un conflit |
| 1.5-08 | D8 — SDK Mapbox et dépôt public | « SDK Mapbox hors du dépôt public » (05/12, M35) ; étude 04 : « SDK en paquet local versionné » | ADR client-01 : SDK « référencé par URL git vers le dépôt public de Mapbox, donc jamais commité » (06/12, proposé) ; droit de référencer l'URL « à demander à Mapbox en plus » | M35 tient sous les deux mécanismes ; le mécanisme se tranche avec client-01 (section 2). La question n'est pas dans le brouillon `questions-mapbox.md` (1.5-23) |
| 1.5-09 | D9 — page web de suppression | étude 04 : « page web statique » (05/12, statuée) | ADR backend-06 amendé et backend-10 : la page se connecte à Google ; la synthèse authentification « corrige l'ADR backend-06 (décision 4) » (05/12, proposé) | L'étude statuée, tant que les ADR ne sont pas acceptés ; S15 et section 2 |
| 1.5-10 | D10 — jeton Mapbox | M32 : route `tk.` gardée (05/12) | étude 04 : un `pk.` servi par l'`api` remplacerait la source de tuiles maison « si le contrat le permet » (P15) | Pas de contradiction : ouvert, conditionné au contrat |
| 1.5-11 | D11, P14 — retrait du code Flutter | registre : « Le code Flutter de `app/` est retiré » | registre : « Si Unity est confirmé » ; « Aucune cascade … sur `app/` » ; ADR client-07 : retrait après le PR de reprise | Aucun acte de retrait statué : S47.1 reste vraie tant qu'`app/` existe |
| 1.5-12 | D12 — comptes | « Le compte développeur Google est débloqué (Play Console et Google Cloud accessibles). » (01/12, M04) | rectification du 06/12 : Google Cloud refuse le compte de la Play Console, aucun projet n'y existe | Le constat du 06/12 ; le tableau du registre n'est pas corrigé (C-34) |
| 1.5-13 | Date de l'étude 04 | livrable : « Étude du 4 décembre » ; « Statuées … le 4 décembre » | registre : étude lancée le 05/12, statuée le 05/12 | 05/12 (convention de cet inventaire). La synthèse backend, datée du 4, cite un cadre fixé le 5 (1.5-25) |
| 1.5-14 | Couverture de `03-da-ux` | « validé par le mainteneur » ne marque que le curseur | registre : livrable « arrêté » le 04/12 | Convention : toutes ses décisions statuées 04/12 (M21-M24) |
| 1.5-15 | P-01 — débit du rafraîchissement et essai à jetons d'une minute | ADR backend-09 : « `POST /v1/auth/refresh` … 20/h par compte » | ADR backend-12 : « `AUTH_ACCESS_TOKEN_TTL_SECONDS=60` … La capture doit tenir 24 h avec un jeton d'accès d'une minute. » ; ADR backend-11 : le jeton est rendu « s'il lui reste plus de 60 s » | Aucune décision statuée : avec 60 s, chaque appel rafraîchit et le débit renvoie 429. À régler dans les ADR (section 2) |
| 1.5-16 | P-02 — `.meta` et `.androidlib` | ADR client-04 : « tout fichier sous `client/Assets/` a son `.meta`, et tout `.meta` a son fichier » | ADR client-06 : « Unity ne pose qu'un `.meta`, celui du dossier ; les fichiers du dedans n'en ont pas. » | Aucune décision statuée : une exemption à écrire dans client-04 |
| 1.5-17 | P-03 — `just install-client` a deux sens | ADR client-01 : « Un `just install-client` clone l'étiquette en superficiel, vérifie le commit attendu et pose la copie dans `client/Packages/` » | ADR client-08 : « `just install-client` fait l'import Unity en batch » | Aucune décision statuée : renommer une recette |
| 1.5-18 | P-04 — la scène et l'isolement du SDK | ADR client-02 : la scène « contient la caméra, la racine (`Amorce`, `UIDocument`) et la carte du SDK avec ses composants » | ADR client-03 : « Sans le SDK, `Amorce` prend `CarteAbsente` … Le projet compile » ; client-01 : `Arpendo.Carte` compilée avec `ARPENDO_MAPBOX` seulement | Aucune décision statuée : incompatibles en l'état |
| 1.5-19 | P-05 — effet sur les issues | ADR backend-07 : « Les sept issues sont amendées par le chantier 9 », avec « Inchangée » pour #80 et #92 | synthèse backend : « #80 et #92 inchangées » (six issues) ; ADR backend-12 : « #36, #37, #39 ¦ Inchangées » ; synthèse authentification : « 6 issues retouchées, 3 inchangées », sans les nommer | Sort des issues : section 3 |
| 1.5-20 | P-06 — alertes de coût | ADR backend-05 : « La facture étant bornée par la capacité, les alertes restent sur Mapbox et Sentry (§13.11). » | ADR backend-07 : l'alerte globale « devient l'équivalent chez Hetzner, dont l'existence n'a pas été vérifiée » | Aucune décision statuée ; S06.3 |
| 1.5-21 | P-07 — taille de corps | ADR backend-09 : « **Corps** : du JSON, 4 Kio au plus. » | ADR backend-03 : « La limite de 64 Kio par lot » ; client-06 : « 300 points, 64 Kio » | Portée du « 4 Kio » à borner aux routes de la table de l'ADR 09 |
| 1.5-22 | P-08 — « critère 6 » de « MVP fini » | ADR client-01 : « le critère 6 du MVP veut un APK sans jeton » | `questions-mapbox.md` : « C'est le critère 6 de « MVP fini » de l'étude 04 » (coût connu par écrit) ; l'étude 04 : « la facture Mapbox du mois est connue par écrit » | L'étude 04 : l'énoncé de client-01 est à reprendre |
| 1.5-23 | P-09 — questions à Mapbox | ADR client-01 : question « référencer le SDK par son URL publique dans un dépôt public » | `questions-mapbox.md` (05/12) : six questions, la 6e sur la copie du SDK ; « Rien n'a été envoyé » | Lacune : la question manque au brouillon, qui n'est pas envoyé |
| 1.5-24 | P-10 — client SSE de repli | ADR client-05 : repli « OkHttp dans le plugin Kotlin du processus Unity » | ADR client-06 : `Pont.androidlib` n'en liste pas | Lacune, pas une contradiction |
| 1.5-25 | P-11 — dates de rédaction et de lecture | ADR 01, 02, 03, 05 (4 déc.) : étude 04 « statuée » ; ADR 03 cite des sources lues le 5 déc. | ADR 09 : étude 04 « statuée le 5 décembre 2026 » | Sans effet sur une décision |
| 1.5-26 | P-12 — fermeture du flux et prototype SSE | ADR backend-09 : le flux « se ferme à l'`exp` du jeton qui l'a ouvert » | ADR client-05 : « `timeout` ¦ à 0, aucune coupure sur 60 min » | Aucune décision statuée : critère du prototype à réécrire, ou serveur d'essai sans fermeture |

**Décisions statuées incompatibles : aucune paire.** Deux tensions opposent une décision statuée à un
constat, et reviennent au mainteneur : M11 reposait sur un coût « à la tuile », démenti le 05/12 sans
nouvelle décision (1.5-03, 1.8-5) ; le critère 2 de « MVP fini » (M34) demande deux téléphones que le
mainteneur n'a pas (1.5-06, 1.8-6).

### 1.6 PRD #4

**Structure** (relevée sur le corps de l'issue #4) : encadré d'ouverture · Énoncé du problème ·
Solution · User Stories (121, numérotation continue, six domaines et un bloc HITL) · Décisions
d'implémentation (huit sous-blocs : Architecture générale, Règles de construction, Modules construits,
Contrats et interfaces, Modèle de données, Sécurité et RGPD, Client mobile, Points de faisabilité) ·
Décisions de test (Ce qui fait un bon test ; Backend ; Application mobile ; Autorisation ;
Infrastructure) · Hors périmètre · Notes complémentaires · Journal de spec (9 entrées, toutes
antérieures à la refonte : historique, non touché).

**Dénombrement par section** (classes du relevé ; « ? » = non tranché par le relevé) :

| section | stories | intacte | touchée | hors MVP | caduque | ? |
|---|---|---|---|---|---|---|
| Socle technique (1-22, 119) | 23 | 7 | 15 | 1 | 0 | 0 |
| Compte & identité (23-34, 121) | 13 | 8 | 4 | 0 | 0 | 1 |
| Partie (35-59) | 25 | 17 | 6 | 1 | 0 | 1 |
| Territoire (60-80) | 21 | 12 | 6 | 2 | 0 | 1 |
| Carte & rendu (81-99) | 19 | 4 | 12 | 0 | 2 | 1 |
| Flux & notifications (100-112) | 13 | 3 | 5 | 4 | 0 | 1 |
| Exploitation & prérequis, HITL (113-118, 120) | 7 | 1 | 6 | 0 | 0 | 0 |
| **Total** | **121** | **52** | **54** | **8** | **2** | **5** |

**Les cinq « ? » tranchés ici** : 31, 59, 95, 101 → intactes (raison dans le tableau) ; 75 →
`[ouvert]` (1.8-1). Après tranchage : 56 intactes, 54 touchées, 8 hors MVP, 2 caduques, 1 ouverte.
Stories intactes, non listées : 2, 4, 7-8, 10, 13, 20, 23, 25, 27-30, 32, 34, 37-50, 52-53, 55, 60,
63-65, 69-73, 77, 79-80, 90, 92, 94, 99-100, 108, 112, 120.

**Stories non intactes** (classe : celle du relevé, « ? » tranché ; « touchée (partielle) » = le reste
de la story tient) :

| story | résumé | classe | décision | U/M |
|---|---|---|---|---|
| 1 | Monorepo, commandes install/test/lint/format/typecheck/build vertes sur un squelette `api` + `app` | touchée | S01, S47 ; ADR client-01 (projet dans `client/`), client-08 (commandes `just`, porte `just test-unity`) | U |
| 3 | Journal d'événements append-only publié sur un bus partagé entre worker et api | touchée | S08 (`LISTEN/NOTIFY`) | — |
| 5 | Listes paginées et plafonnées, lots bornés, horodatages bornés | touchée (partielle) | S40 (pagination) ; bornes de lot et d'horodatage gardées | — |
| 6 | UUIDv7, BIGINT, colonnes parentes H3 dénormalisées | touchée (partielle) | S40 (les colonnes parentes n'ont plus de lecteur nommé ; stockage non décidé, 1.4-17) | — |
| 9 | Déploiement SSH → pull → migration éphémère → redémarrage, arrêt gracieux SSE | touchée | S09 | — |
| 11 | Conteneurs durcis, dont Valkey authentifié sans port publié | touchée | S08, S06 | — |
| 12 | Préproduction logique (second projet compose, seconde base) | hors MVP | S35 | — |
| 14 | Script d'amorçage qui reconstruit le serveur en moins d'une heure | touchée | S07 (la VM porte la base, elle n'est plus jetable) | — |
| 15 | CI bloquante lint/format/typecheck/build/tests, 85 %, scan d'images, dépendances | touchée | S05 ; ADR client-04 — U/M révisé (U) : la CI sans build client tient aussi au SDK propriétaire (M35) | U+M |
| 16 | Versioning automatique et publication vers la piste interne Play à chaque tag | touchée | S05, S09 | U+M |
| 17 | Endpoint de version : écran bloquant (trop ancien) ou bandeau non fermable (dépassé) | touchée (partielle) | S42 | — |
| 18 | Thème de jetons de conception embarqué, `app/lib/ui/core/theme/` (livré par #34) | touchée | S01, S29 ; ADR client-07 (jetons relus en variables USS) | U |
| 19 | Architecture i18n complète, locale `fr` plus locale de test +30 % | touchée | S43 | — |
| 21 | Client HTTP unique côté app (jetons, espacement progressif, idempotence des lots) | touchée | S02, S10 (`:capture` seul émetteur des lots, le C# n'a que l'accès) ; ADR backend-11 | U |
| 22 | Pile de calques, safe areas, trois composants uniques (bandeau, feuille modale, confirmation) | touchée | S31 ; UI Toolkit (M24) | U |
| 119 | Jeton Mapbox temporaire d'une heure, quatre portées, un seul jeton partagé en cache Valkey, renouvelé côté app | touchée | S08 (cache en mémoire de l'`api`) ; route `tk.` gardée (M32) — U/M révisé (M) : seul « en cache Valkey » tombe, valable en Flutter | — |
| 24 | Identité Google dans une table d'identités abstraite (fournisseur, id fournisseur, utilisateur) | touchée | S13 | — |
| 26 | Jeton d'accès court + rafraîchissement long à rotation et détection de réutilisation | touchée | S10 | — |
| 33 | Suppression : désactivation immédiate, pseudo anonymisé, hexagones neutralisés, purge à 30 jours | touchée | S12 ; hexagones : 1.8-1 | — |
| 121 | Page web de suppression sans installer l'app | touchée | S15 ; domaine (« l'héberger sous `arpendo.com` est une décision du porteur ») : 1.8-4 | — |
| 31 | Paramètres : pseudo, adresse du compte Google affichée, version, liens juridiques | intacte (« ? » tranché) | vide : le serveur ne garde que `sub` ; rien n'empêche le client d'afficher l'adresse lue à la connexion | — |
| 35 | Accueil : bloc Rejoindre, bloc Créer (curseur à huit crans, encart de date de fin et de recharge de vol) | touchée | S18 ; curseur gardé | — |
| 36 | Créer une partie : huit durées, d'où découlent fin, verrou de vol, fréquence des bilans, expiration du code | touchée (partielle) | S18, S39 ; huit durées gardées (M13) | — |
| 51 | Tap sur un joueur : feuille fermée, caméra glisse vers sa dernière tuile, pastille voyageant | touchée | S30 (un fondu) — U/M révisé (U) : simplification sans motif lié au moteur | — |
| 54 | Départ définitif : créneau libéré, retiré du classement, désabonné des notifications, hexagones neutralisés | touchée (partielle) | S38 | — |
| 56 | Ligne de résultats figée à la clôture, conservée 12 mois | touchée | S16 | — |
| 57 | Tableau des scores qui s'ouvre seul, podium des trois premiers | touchée | S33 ; l'ouverture seule est gardée — U/M révisé (U) | — |
| 58 | Historique paginé des parties terminées dans les Paramètres | hors MVP | S41 | — |
| 59 | Table de statistiques dérivée à la clôture, agrégats anonymes / données nominatives | intacte (« ? » tranché) | vide : aucune décision ne la nomme | — |
| 61 | Vol d'une tuile adverse une fois par période de recharge par joueur (1, 2 ou 5 min) | touchée | S18 | — |
| 62 | Vitesse en moyenne glissante sur trois positions, plafond 50 km/h | touchée | S19 | — |
| 66 | GPS adaptatif : ~1 Hz au premier plan, points de 10 à 30 s en arrière-plan, veille à l'immobilité | touchée | S20 ; lots toutes les 3 s au premier plan (étude 04 §1) — U/M révisé (U) : la valeur vient de M16 | — |
| 67 | `LocationProvider` encapsule la géolocalisation, Tracelet seule implémentation | touchée | S02 | U |
| 68 | Mitigations constructeur, exemption batterie, détection de position simulée (`isMock`, satellites, horloge) | touchée | S02, S20 | U |
| 74 | Hexagones chargés par viewport, agrégés par cellules parentes, ETag | hors MVP | S40 | — |
| 75 | Neutralisation par lots, une fonction, appelée par le départ et par la suppression de compte | [ouvert] | 1.8-1 | — |
| 76 | Tâches planifiées dans le worker : fin, purge 72 h, purge 12 mois, purge 30 jours, bilans, push | touchée | S16, S12, S38, S39 | — |
| 78 | Test de charge du viewport joué sur la préproduction | hors MVP | S35, S40 ; un test du processus unique (~50 lots/s) subsiste (ADR backend-01) | — |
| 81 | Carte vue du dessus, Mapbox Standard sans libellé, `night` seulement pour le fond | touchée | S23, S24 ; inclinaison fixe (S21) | U+M |
| 82 | Hexagones opaques sous les routes (slot `bottom`), contour 1 dp absent entre deux tuiles du même propriétaire | touchée | S23, S03 | U+M |
| 83 | Couche hexagones = source GeoJSON + calques fill/line, expression sur `color_id` | touchée | S03 | U+M |
| 84 | Aucune couleur du fond à moins de ΔE 15 d'une couleur joueur, presets `day` et `night` | touchée | S23, S24 (route sombre `#3C403C`) | U+M |
| 85 | Capture animée : remplissage radial 300 ms, pulsation du contour, haptique ; lots sans animation | touchée | S26 — U/M révisé (U) | — |
| 86 | Hors ligne au-delà de 5 min : couche hexagones à 60 % d'opacité | caduque | S28 — U/M révisé (U) : motif ΔE 6,1, sans lien au moteur | — |
| 87 | Marqueur 3D glTF teinté par instance, orienté selon le cap ; aucun marqueur des autres | touchée | S04, S27, S21 | U+M |
| 88 | Caméra à trois états, libre dès 24 dp, recentrage animé | touchée | S21 | — |
| 89 | Caméra verrouillée orientée par boussole, cap GPS au-delà de ~5 km/h, nord sans magnétomètre | caduque | S21 | — |
| 91 | Puces du header empilées au-delà de `textScaler` 1,1 ; pile d'activité perd des entrées | touchée | S32, S46 (`textScaler`) | U |
| 93 | Un seul bandeau choisi par une table de priorité à treize entrées | touchée | S42 (priorité 12 libérée), S11 (entrée « session perdue ») | — |
| 95 | Table des états écrite une fois : bandeau au premier plan, texte de la notification permanente en arrière-plan | intacte (« ? » tranché) | précision : bandeau en C#, notification dans `:capture` ; les tables de cas partagées (ADR client-03, `contrats/`) tiennent la règle | — |
| 96 | « Carte masquée » : aucun widget Mapbox instancié, aucun coût de quota | touchée | S01 (carte du SDK pour Unity, pas de widget), S45 ; carte initialisée après le jeton (M32) | U+M |
| 97 | Transitions aux jetons de durée et de courbe ; 0 ms si animations désactivées | touchée | S46, S30 | U |
| 98 | États vide / chargement / erreur / hors ligne de chaque écran, squelette pour une structure connue | touchée | S34 — U/M révisé (U) | — |
| 101 | Aucune entrée de flux ne nomme un lieu ; toute entrée agrégée, jamais un vol à l'unité | intacte (« ? » tranché) | phrase non rendue fausse : le flux reste sans lieu ; c'est la carte qui trace (S22) | — |
| 102 | Neuf types d'entrées de flux | touchée (partielle) | S39 (4 types sur 9) | — |
| 103 | Fréquence du bilan périodique selon la durée de la partie | hors MVP | S39 | — |
| 104 | Entrée de flux horodatée, avec bande de distance à trois paliers calculée sur l'appareil | touchée (partielle) | S39 | — |
| 105 | Vol agrégé rendu à la deuxième personne par le client | hors MVP | S39 | — |
| 106 | Pile de quatre entrées en bas à gauche, dégradé d'opacité, annoncée par le lecteur d'écran | touchée | S32 — U/M révisé (U) | — |
| 107 | Modale « Activité » : liste complète paginée, état vide « Le premier bilan arrive dans N minutes » | touchée | S40, S39 | — |
| 109 | Exactement deux notifications push, canal distinct de celui de la capture | hors MVP | S38 | — |
| 110 | Préférences de notification par catégorie et registre d'appareils dès le MVP | hors MVP | S38 | — |
| 111 | Notification permanente : canal `capture`, titre « Arpendo », texte d'état (« N hex · temps restant ») | touchée | S11 (état « session perdue ») ; texte de l'étude 04 §1 — U/M révisé (U) : la story ne nomme pas l'émetteur | — |
| 113 | 2FA sur tous les comptes tiers dont Scaleway | touchée | S06, S17 | — |
| 114 | Alertes de coût : Mapbox dès le premier dollar, ratio MAU / joueurs actifs ; globale à 50 € puis 100 € HT | touchée | S45, S06.3 (1.5-20) | M |
| 115 | Exercice de restauration PITR de la base, snapshots réguliers du serveur | touchée | S07 | — |
| 116 | Rotation des secrets, correctifs hôte auto, matrice de contrôle d'accès | touchée (partielle) | S37 | — |
| 117 | Ouvrir le compte développeur Play, Play App Signing, déclaration de localisation, Data Safety | touchée | étude 04 §3-§4 : compte Play déjà ouvert ; déclaration du service de premier plan `location` ; diagnostics Sentry au Data safety (M34) | — |
| 118 | Vérifications manuelles dont le raccordement de l'instance PostgreSQL managée au réseau privé | touchée | S07 | — |

**Parties hors stories touchées** (phrase exacte du corps de l'issue) :

| bloc | phrase exacte | classe | décision | U/M |
|---|---|---|---|---|
| Solution | « Les tuiles adverses se **volent** en marchant dessus, sous un **verrou de vol** par joueur. » | touchée | S18 | — |
| Solution | « Un **flux d'activité** agrégé, sans lieu, donne à la partie son existence sociale » | touchée | S39 | — |
| Solution | « aucune position n'est jamais diffusée. » | intacte (« ? » tranché) | la carte diffuse des tuiles, pas des positions (S22) | — |
| Impl. — Architecture générale | « application Flutter (Android d'abord) + backend Python 3.13 / FastAPI + worker […] avec Valkey en conteneur et PostgreSQL 17 managé sur réseau privé sans IP publique. » | touchée | S01, S06, S07, S08 | U |
| Impl. — Architecture générale | « Le chemin worker → Valkey pub/sub → api → SSE existe dès le MVP. » | touchée | S08 | — |
| Impl. — Règles de construction | « Application sans état (pas sans cache) : trois niveaux de cache — client, Valkey partagé, mémoire locale pour l'immuable ou le périmable avec TTL (cadrage §13.8). » | touchée | S08 | — |
| Impl. — Modules (Partie) | « instantané & historique ; écrans Accueil, entrée en partie, feuille Partie, tableau des scores, historique, quitter. » | touchée | S41 | — |
| Impl. — Modules (Territoire) | « grille H3 & viewport » | touchée | S40 | — |
| Impl. — Modules (Territoire) | « côté app : `LocationProvider` (Tracelet + repli premier plan), capture locale (même règle que le serveur), évaluation des permissions. » | touchée | S02 ; règle de capture appliquée en C# (étude 04 §1) | U |
| Impl. — Modules (Flux) | « générateur de flux ; diffusion SSE ; push ; côté app : pile d'activité, modale Activité, notification permanente. » | touchée | S38, S39 | — |
| Impl. — Contrats | « L'entrée de flux transporte le centre de gravité du territoire du joueur concerné ; la bande de distance et l'horodatage relatif sont calculés côté client (cadrage §11.2). » | hors MVP | S39 | — |
| Impl. — Contrats | « Les vols agrégés sont une entrée unique ; la deuxième personne est un rendu client. » | hors MVP | S39 | — |
| Impl. — Contrats | « Les paramètres dérivés de la durée — fin, verrou de vol, fréquence des bilans — sont figés à la création et transmis au client à l'entrée en partie » | touchée | S18, S39 | — |
| Impl. — Modèle de données | « Table d'identités abstraite (fournisseur, identifiant fournisseur, utilisateur) ; statut de compte `active` / `banned` ; pseudos réservés à vie ; aucun champ de rôle. » | touchée | S13 ; pseudo jamais libéré, par empreinte (ADR backend-10) | — |
| Impl. — Modèle de données | « participation : `status` `active` / `left`, `left_at`, `last_steal_at`, `color_id`, `pattern_id`. » | touchée | S18 (une ligne par couple voleur-victime, étude 04 §1) | — |
| Impl. — Modèle de données | « Tuile : index H3 en BIGINT + deux colonnes parentes dénormalisées (res 7 et 5), propriétaire, horodatage ; événements de capture ; lots de positions (72 h) » | touchée | S40 ; tables `capture_event`, `game_event`, `position_batch` (étude 04 §1) | — |
| Impl. — Modèle de données | « préférences de notification par catégorie ; journal d'événements de domaine. » | touchée | S38 | — |
| Impl. — Sécurité et RGPD | « aucun anti-triche dédié au-delà du plafond de vitesse, de la fenêtre hors ligne et du drapeau `isMock`. » | touchée | S19, S20 ; S02 (`isMock` ne repère pas l'amont) | — |
| Impl. — Sécurité et RGPD | « Jetons de session : accès ~15 min, rafraîchissement 90 jours, rotation et détection de réutilisation, Keystore Android. » | touchée | S10 | — |
| Impl. — Sécurité et RGPD | « Matrice de contrôle d'accès à produire (anonyme / authentifié / participant / propriétaire). » | touchée | S37 | — |
| Impl. — Sécurité et RGPD | « Rétention : traces GPS 72 h, événements de capture et instantanés 12 mois, agrégats anonymes indéfiniment, données nominatives purgées avec le compte (+30 jours de soft-delete). » | touchée | S16, S12 | — |
| Impl. — Sécurité et RGPD | « Aucune position en temps réel n'est jamais diffusée ; la dernière tuile capturée d'un joueur et son horodatage sont visibles à la demande (arbitrage cadrage §7.5). » | intacte (« ? » tranché) | phrase non rendue fausse (S22 touche l'arbitrage, pas cette règle) | — |
| Impl. — Client mobile | « Flutter + `mapbox_maps_flutter` officiel ; style Mapbox Standard sans libellés, couche hexagones (GeoJSON + Fill + Line) dans le slot `bottom` avec repli ; `LocationPuck3D` glTF teinté […] » | touchée | S01, S23, S03, S04 | U+M |
| Impl. — Client mobile | « Tracelet derrière `LocationProvider` ; service de premier plan avec notification permanente ; GPS adaptatif ; file locale plafonnée à la fenêtre de 5 min. » | touchée | S02, S20 | U |
| Impl. — Client mobile | « Trois composants uniques : bandeau paramétré (table de priorité à 13 entrées), feuille modale (deux ancrages), modale de confirmation (`saisieRequise`). Un seul jeu d'icônes (Phosphor Regular). » | touchée | S31, S46, S42 | U |
| Impl. — Client mobile | « Aucune surface translucide au-dessus de la carte, aucun flou (UX §1.5, §2.4–§2.6). » | intacte (« ? » tranché) | phrase non rendue fausse ; la règle 2 du §1.5 (S24) ne la touche pas | — |
| Impl. — Client mobile | « Les points « à vérifier au démarrage de l'implémentation » de UX §15.2 sont à lever avant d'écrire l'écran Jeu ; chacun a un repli spécifié. » | touchée | S01.6 | U+M |
| Impl. — Points de faisabilité | « avant la première dépendance `mapbox_maps_flutter` » | touchée | S01 ; ADR client-01 | U+M |
| Décisions de test | « services externes (Google JWKS, FCM, Mapbox) doublés. » | touchée | S38 | — |
| Décisions de test | « le premier test de chaque type (unitaire pur api, intégration api sur PostgreSQL + Valkey de CI, unitaire Dart, widget Flutter) fait référence pour les suivants » | touchée | S08 ; S01 (domaine C# compilé deux fois, ADR client-03) | U |
| Test — Backend | « règles de capture (capture neutre, vol sous verrou par joueur, rejeu chronologique, plafond de vitesse en moyenne glissante sur trois positions […] » | touchée | S18, S19, S20 | — |
| Test — Backend | « générateur de flux (neuf types, agrégation, fréquence par durée, aucun lieu, centre de gravité, « une même série de vols ne produit jamais deux entrées ») » | touchée | S39 | — |
| Test — Backend | « Tests d'intégration sur les services de CI (PostgreSQL 17, Valkey 8) » | touchée | S08 | — |
| Test — Backend | « jeton Mapbox temporaire (Tokens API doublée, un seul appel par heure via le cache Valkey […] » | touchée | S08 — U/M révisé (M) : seul le cache change | — |
| Test — Backend | « authentification (rotation, détection de réutilisation, compte banni) » | touchée | S10 ; clé RSA locale, onze formes refusées (ADR backend-12) | — |
| Test — Backend | « viewport et agrégation (majorité, égalité, seuil 5 %, ETag) » | hors MVP | S40 | — |
| Test — Backend | « suppression de compte (anonymisation, purge) » | touchée | S12 | — |
| Test — Backend | « push (FCM doublé, préférences par catégorie, désabonnement au départ) » | hors MVP | S38 | — |
| Test — Backend | « purges de rétention » | touchée | S16 (72 h et 30 jours seulement) | — |
| Test — App | « Unitaires Dart sur les modules purs : capture locale (même règle que le serveur, compte à rebours du verrou), machine à états de la caméra (zoom ne casse jamais le verrou […] » | touchée | S01 (plus de Dart), S18, S21 | U |
| Test — App | « bande de distance et horodatage relatif, rendu à la deuxième personne des vols » | hors MVP | S39 | — |
| Test — App | « Widgets : bandeau […], repli du header au-delà de `textScaler` 1,1 […], annonce de la pile d'activité par `Semantics` […], curseur de durée à huit crans […] » | touchée | S46, S32 ; saisie à prototyper (ADR client-05) | U |
| Test — App | « **Non testé automatiquement**, par décision : Mapbox, Tracelet, service de premier plan, permissions Android réelles, notification permanente — ils exigent un appareil. » | touchée | S02 ; le Kotlin se teste sur la JVM (ADR client-06) | U |
| Test — Autorisation | « chaque endpoint nouveau cite, dans son test d'autorisation, sa ligne de la matrice de contrôle d'accès du cadrage §13.10 » | touchée | S37 | — |
| Test — Infrastructure | « le script de reconstruction du serveur exercé au moins une fois avant la mise en production. » | touchée | S07 (exercice de restauration avant le premier testeur) | — |
| Hors périmètre | « Animations de squelette via couches Three.js custom (cadrage §13.1). » | touchée | S01 (l'encadré Three.js n'a plus d'objet). Ce « squelette » est l'animation du modèle 3D, pas l'état de chargement de S34 : le rapprochement du relevé est écarté | U |
| Hors périmètre | « push de réengagement (§14.2) » | touchée | S38 (tout push sort du MVP) | — |
| Hors périmètre | « CDN/WAF de bordure et instance hors gamme « Development » avant la publication publique (§13.7) » | touchée | S44 | — |
| Notes | « instance PostgreSQL managée en version 17 raccordée au réseau privé (pipeline.config « Qualité »), Sentry et son moniteur d'uptime, FCM. » | touchée | S07, S38 | — |
| Notes | « Le thème Dart des jetons est livré (#34, story 18) : il n'existe pas de `tokens.json`, le module Dart *est* le fichier de jetons machine. » | touchée | S01 ; jetons relus en USS (ADR client-07) | U |
| Notes | « **Risque assumé le plus structurant** : Tracelet a un mainteneur unique ; l'interface `LocationProvider` est la parade » | touchée | S02 ; premier risque de l'étude 04 §5 : capture tuée par Doze, Xiaomi, Samsung | U |

### 1.7 Issues ouvertes

| issue | passage cité | après | sources | U/M |
|---|---|---|---|---|
| #31 | critère « 2FA activée sur le compte Google (Play Console et Google Cloud, un seul compte) » ; journal « Play Console et Google Cloud (clients OAuth) sont réunis sur un même compte, décision du porteur » | Google Cloud refuse le compte de la Play Console ; aucun projet ne s'y rattache (constat 06/12) | N-08, C-34 | — |
| #36 | critère 1 « 2FA activée sur GitHub, Scaleway (hébergeur **et** registrar : un seul compte), Sentry, Mapbox — app TOTP (**Aegis**) distincte du gestionnaire de mots de passe. » | Hetzner est l'hébergeur, Scaleway reste registrar ; l'app TOTP n'est pas constatée : la vérifier ou la retirer | C-36 | — |
| #36 | critère 3 « Codes de récupération des quatre services **imprimés**, en un seul lieu physique **distinct de là où vivent les mots de passe** ; … » | Google et GitHub : codes imprimés et gardés aussi dans le gestionnaire (M41) ; registrar : reportés (M43) | C-33 | — |
| #36 | journal « les mots de passe et les clés d'accès Mapbox vivent dans un **carnet papier** » | Le carnet papier n'existe plus ; coffre unique (M40, structure non recopiée ici) | C-37 | — |
| #37 | critères 3 et 4 « Scaleway : alerte globale de compte à 50 € puis 100 € HT. » ; « Aucune alerte sur la VM ni sur PostgreSQL managé (facturés à la capacité). » | Équivalent Hetzner non vérifié, ou alertes sur Mapbox et Sentry seules (1.5-20) ; PostgreSQL sur la VM (S07) | C-13, D-57 | — |
| #37 | « Mapbox : alerte dès le premier dollar facturé (seuil 25 000 MAU) » | Prix du SDK pour Unity sur devis, aucun palier publié (S45) | F (cascade) | M |
| #39 | « chaque tag construit l'app bundle signé par la clé d'upload … et l'envoie sur la piste interne » | AAB construit en local ; la CI ne construit que le backend (S05) | D-61 | U+M |
| #39 | « Les commits `type(scope): …` incrémentent la version (`pubspec.yaml` et `api`) » ; « Secret `MAPBOX_DOWNLOADS_TOKEN` en place pour le jour où `mapbox_maps_flutter` devient une dépendance » | Version portée par le projet Unity ; SDK par URL git (ADR client-01) ; plus de `--dart-define` au build de publication | N-12, D-61 | U+M |
| #47 | critère 1 « **Ressources Scaleway créées** : serveur **DEV1-S** + Block Storage 5K 20 Go, IPv4 flexible, **PostgreSQL 17 managé (DB-DEV-S)** — aux offres et tarifs du cadrage §13.7. » | VM Hetzner CX23, conteneur `postgres` + WAL-G, `pg-backup`, Storage Box (S06, S07) | C-11, D-53 | — |
| #47 | « pare-feu 443 + 22 restreint » | 443 ; 22 ouvert par la CI le temps d'un déploiement (S09) | D-53 | — |
| #47 | critère 3 « Préproduction déployée par le même workflow sur une cible distincte ; une migration y est validée avant la production. » | Pas de préproduction ; migration répétée sur la dernière sauvegarde (S35) | D-54, N-01 | — |
| #47 | critère 5 « Snapshot du serveur activé ; moniteur d'uptime Sentry branché. » | Pas de sauvegarde de VM (ADR backend-05) ; moniteur gardé | D-55, N-03 | — |
| #48 | « PITR activé sur l'instance PostgreSQL managée ; fréquence et rétention notées. » ; « Snapshot de la VM planifié » | Archivage WAL-G, rétention 7 jours ; le snapshot sort ; reconstruction par le script d'amorçage (S07) | C-12, D-56, N-03 | — |
| #48 | « Un exercice de restauration à un point dans le temps est **joué** sur la base de préproduction » | Joué dans un conteneur neuf, avant le premier testeur (S35, S07) | D-56, N-01 | — |
| #49 | critère 1 « un nouveau sous-§ « Matrice de contrôle d'accès » … quatre colonnes d'acteurs » | Test « non-participant → 403 » par route (S37) | D-59 | — |
| #49 | critère 2 « mot de passe Valkey, mot de passe PostgreSQL, DSN Sentry, secret GitHub `MAPBOX_DOWNLOADS_TOKEN` » | Le mot de passe Valkey sort (S08) ; entrent le jeton Hetzner, les clés SSH de déploiement et de la Storage Box, la clé WAL-G, `AUTH_ACCESS_TOKEN_KEY` | C-14, C-38, D-58 | — |
| #49 | critère 2, même passage : « secret GitHub `MAPBOX_DOWNLOADS_TOKEN` » | Sous réserve du contrat Mapbox et de la distribution du SDK pour Unity | C-38 | U+M |
| #80 | « Un cache du jeton partagé dans Valkey (`app.state.valkey`, cadrage §13.8 « cache partagé ») » | Cache en mémoire de l'`api` à processus unique (S08) ; le « Inchangée » de l'ADR backend-07 est démenti par ce passage | D-60, N-04 | — |
| #80 | « Côté app, le jeton est posé avant toute création de `MapWidget`, renouvelé avant expiration et au retour au premier plan, jamais persisté. » ; « la première dépendance `mapbox_maps_flutter` (story 81) — `MapboxOptions.setAccessToken` vient d'elle. » | Client Unity : le SDK pour Unity n'a pas d'API pour changer le jeton, le renouvellement passe par une source de tuiles maison (`01-moteur`) ; carte initialisée après le jeton (M32) | F (cascade) | U+M |

### 1.8 Points ouverts qui exigent le mainteneur

| id | question | pourquoi c'est de la vision | sources |
|---|---|---|---|
| 1.8-1 | À la suppression d'un compte, ses hexagones redeviennent-ils libres (cadrage §12.2 point 3 ; spec §8.3 « Tes hexagones redeviennent libres. » ; stories 33 et 75), ou restent-ils à un joueur anonyme (« Les captures restent, anonymes », ADR backend-10) ? | Ce que les autres joueurs voient sur la carte après le départ d'un compte. M33 garde les captures au journal « pour que les scores des autres restent justes », ce qui ne dit pas qui possède la tuile | N-06, B-71, G (story 75) |
| 1.8-2 | Au tableau des scores, les points ou les tuiles en avant (spec §9 contre §7.1 et §7.4) ? | Hiérarchie visuelle de l'écran de fin ; M18 classe au score seul sans dire quel nombre domine | A-22 (1.3-7) |
| 1.8-3 | La feuille à un seul cran s'ouvre-t-elle à mi-hauteur ou pleine ? | Ce que le joueur garde de la carte derrière la feuille (spec §7.4, « Pourquoi un panneau glissant ») | B-11 |
| 1.8-4 | La page web de suppression vit-elle sous `arpendo.com` (PRD story 121 : « une décision du porteur ») ou `arpendo.fr` (ADR backend-06) ? | Adresse publique déclarée à Google Play ; le PRD la donne comme choix du porteur | N-05 |
| 1.8-5 | Les lignes U, M et U+M s'amendent-elles avant le contrat Mapbox et l'essai sur un vrai téléphone, ou attendent-elles ? | Le registre du 05/12 écrit que le chantier 9 attend tant que l'un des deux peut renvoyer au repli Flutter ; 9b est lancé sans les lever (M47). C'est la méthode de la phase 1 (P13), un arbitrage de risque produit | E (D2, D3, risques), P13 |
| 1.8-6 | Le critère 2 de « MVP fini » (un Xiaomi et un Samsung ARM64) : acheter, emprunter, ou changer le critère ? | Périmètre et budget : le mainteneur n'a qu'un téléphone | E (D6) |
| 1.8-7 | « Recentrer » remet-il aussi le nord, maintenant que la rotation est manuelle ? | Geste et repère de l'écran Jeu (cadrage §7.3, spec §7.2) | E (P07, question DA) |

## 2. Les vingt ADR
_Statut proposé par la session de dialogue le 06/12/2026, à arrêter par le mainteneur._

Règle du statut proposé :
- `accepté` : U/M est `—`.
- `accepté sous réserve du contrat Mapbox` : U/M est `U`, `M` ou `U+M`. La réserve couvre aussi l'essai
  sur un vrai téléphone.
- `ouvert` : il reste une question de vision du mainteneur (1.8), ou une contradiction avec une décision
  statuée (1.5).

Un écart P-xx entre deux ADR (1.5-15 à 1.5-26) relève de la voie T : deux textes techniques qui ne
s'accordent pas, sans composante de goût ni de produit. Il se corrige dans le texte de l'ADR concerné,
dans la PR qui verse les ADR au dossier officiel, et ne laisse pas l'ADR ouvert. L'écart P-05 (effet sur
les issues) est réglé par le principe de portée de la section 3.

Dénombrement :
- **11 acceptés** : backend-01 à 10 et backend-12. backend-06 et backend-10 l'ont été après les
  réponses du 07/12.
- **9 acceptés sous réserve du contrat Mapbox** : backend-11, client-01 à 08.
- **Aucun ouvert.**

| ADR | titre | décision (≤ 150 car.) | statut des décisions qu'il porte | U/M | réserves écrites dans l'ADR | écarts avec un autre ADR | statut proposé |
|---|---|---|---|---|---|---|---|
| `backend-01-hebergement` | Modèle d'hébergement | VM Hetzner CX23 à Nuremberg, docker compose : caddy seul exposé, api à processus unique, worker, postgres sans port publié, pg-backup | statuées M25, M26, M27 ; le reste proposé | — | CX23 à NBG1 « à vérifier dans la console », repli HEL1 ; plafond ≈ 50 lots/s « estimé et non mesuré » ; compteurs et `tk.` en mémoire = hypothèse liée à l'hébergement | aucun | accepté |
| `backend-02-langage` | Langage de l'API | Garder Python 3.13 et FastAPI ; la règle de capture s'écrit en C# et en Python, alignée par une table de cas partagée | statuée M25 (FastAPI gardé) ; le reste proposé | — | aucune | aucun (« Aucune contradiction avec le §13.5 » est démenti : S01.3) | accepté |
| `backend-03-base-et-schema` | La base et le schéma du journal | PostgreSQL 17 en conteneur ; WAL-G vers Storage Box BX11 (7 j) ; verrou de ligne par partie ; séquence `journal_seq` ; 4 tables, requête de rejeu | statuée M26 ; schéma proposé | — | rejeu ≈ 100 000 lignes en moins d'une seconde « à mesurer » ; ≈ 1 journée de mise en place estimée ; exercice de restauration avant le premier testeur | P-07 (se règle dans backend-09) ; P-11 (dates, sans effet) | accepté |
| `backend-04-environnements-livraison` | Environnements et chaîne de livraison de l'API | Deux environnements ; un tag `v*` promeut l'image de `main` par SSH, pare-feu ouvert le temps du déploiement ; pas de préproduction | proposée (préproduction retirée : M34) | — | commande `hcloud` « se fixe à l'implémentation (#47) » ; sans préproduction « le premier joueur voit chaque version » | aucun | accepté |
| `backend-05-cout` | Coût mensuel | 10,72 € HT (≈ 12,9 € TTC) pour ≤ 10 joueurs simultanés ; montée de taille sur signal observé ; pas de sauvegarde de VM ; Mapbox hors budget | statuée M27 (cadre) ; calcul proposé | — | charge en ordres de grandeur non mesurés ; change 1 $ ≈ 0,86 € supposé ; disponibilité de CX23 ; Mapbox « sur devis » | P-06 (alertes de coût, avec backend-07) | accepté — P-06 corrigé au versement |
| `backend-06-donnees-rgpd` | Localisation des données, RGPD et pages web dues à Google Play | Hetzner seul sous-traitant, données en Allemagne ; DPA ; journaux sur la VM ; deux pages sur `arpendo.fr`, la suppression connectée à Google | statuée M25 (fournisseur) ; pages proposées | — | région de stockage de Sentry non vérifiée ; DPA à cocher avant le premier joueur | décision 4 amendée par backend-10 ; écart avec l'étude 04 statuée (1.5-09) | accepté — 1.8-4 et 1.5-09 tranchés le 07/12 : page connectée à Google, sous `arpendo.fr` |
| `backend-07-existant-et-issues` | Ce qui survit du code et de l'infra, et l'effet sur les issues | Code et infra gardés et allégés (≈ 88 % de la source) ; premier lot : retirer Valkey, réécrire la migration initiale, ajouter postgres, WAL-G, pg-backup | proposée (retrait de Valkey : M29) | — | alerte de facturation Hetzner non vérifiée (#37) ; PR #115 et Dependabot non traitées | P-05 (« Inchangée » contre « amendées ») ; P-06 | accepté — P-05 réglé par la section 3, P-06 corrigé au versement |
| `backend-08-jeton-google` | Vérifier le jeton d'identité Google | PyJWT ; `PyJWKClient` (cache 1 h) ; 7 contrôles bloquants ; nonce serveur à usage unique, 10 min, en mémoire ; seul `sub` est gardé | proposée | — | nonce en mémoire = hypothèse de processus unique ; le guide `documents/setup/google-oauth.md` (4 contrôles) est à mettre à jour | aucun | accepté |
| `backend-09-sessions-et-routes` | Sessions, révocation et contrat des routes | Accès JWT HS256 15 min ; rafraîchissement opaque, 90 j glissants, sans rotation, révocable ; une session par compte ; 9 routes, codes, débits | statuées M30, M36 ; le reste proposé | — | voleur simultané « non détecté », risque accepté ; une restauration PITR perd les sessions postérieures | P-01 (débit 20/h contre l'essai à jetons d'une minute) ; P-07 (portée des 4 Kio) ; P-12 (se règle dans client-05) | accepté — P-01 et P-07 corrigés au versement |
| `backend-10-compte-pseudo-suppression` | Compte, identité, pseudo et suppression | Tables `account`, `pseudo_claim`, `auth_identity`, `auth_session` ; pseudo immuable ; suppression immédiate en une transaction ; captures gardées anonymes | statuées M33, M38 ; le reste proposé | — | origine `https://arpendo.fr` à autoriser ; liste CSP à l'implémentation ; banni qui supprime puis se reconnecte : risque accepté | aucun | accepté — 1.8-1 tranché le 07/12 : les hexagones redeviennent libres, « captures anonymes » corrigé au versement |
| `backend-11-client-deux-processus` | La session entre les deux processus du client, et la session perdue | `:capture` garde seul le rafraîchissement ; le C# n'a que l'accès ; relais `Messenger` ; seul un 401 ou 403 du rafraîchissement perd la session | statuées M30, M37 ; le reste proposé | U | notification détachée « lu dans un résumé » ; déchiffrement après `BOOT_COMPLETED` ; à vérifier sur téléphone | P-01 (règle des 60 s ; se règle dans backend-09 ou 12) | accepté sous réserve du contrat Mapbox |
| `backend-12-menaces-tests-effets` | Menaces retenues, tests sans Google, effets sur le PRD et les issues | 14 menaces (7 retenues, 2 réduites, 5 acceptées) ; tests serveur sans Google (clé RSA locale, 11 formes refusées) ; effets sur stories et issues | proposée | — | émulateur avec Google Play « pas essayé » ; empreinte Play App Signing par une build de la piste interne ; essais Xiaomi et Samsung | P-01 ; P-05 | accepté — P-01 corrigé au versement, P-05 réglé par la section 3 |
| `client-01-depot` | Le dépôt du client et le SDK Mapbox | Projet Unity dans `client/` ; SDK par URL git `#v3.2.0` (repli : paquet embarqué ignoré) ; 3 verrous de version ; pas de LFS | statuées M11, M35 ; mécanisme proposé | U+M | « sous condition du prototype » (IL2CPP ARM64), sinon repli B ; droit de référencer l'URL à demander à Mapbox ; SDK à remplacer avant le 20/10/2027 | P-03 (se règle dans client-08) ; P-08, P-09 | accepté sous réserve du contrat Mapbox |
| `client-02-agents-et-editeur` | Ce qu'un agent fait dans Unity, et ce qui vit hors du code | Unity CLI + paquet Pipeline ; logique dans `Arpendo.Domaine`, MonoBehaviours minces, une scène ; build par scripts d'éditeur ; pas de YAML à la main | statuée M44 ; le reste proposé | U | verrou batch entre worktree et éditeur à vérifier ; seuils de durée à mesurer | P-04 (la scène porte la carte du SDK) | accepté sous réserve du contrat Mapbox — P-04 corrigé au versement |
| `client-03-tests-tdd` | Les tests du client et la boucle TDD | 4 assemblies ; domaine compilé par Unity et par `dotnet test` ; SDK derrière `ICarte` ; tables de cas partagées dans `contrats/` | proposée | U | durées à mesurer ; « Enter Play Mode » sans rechargement mesuré avant activation | P-04 (se règle dans client-02) | accepté sous réserve du contrat Mapbox |
| `client-04-ci` | Ce que la CI vérifie du client | Job `client` sans Unity ni SDK : `dotnet test`, `./gradlew test`, paires `.meta`, garde de taille ; ni GameCI ni Unity Build Automation | statuée M35 ; job proposé | U | durées à mesurer ; « Build Server » sous Personal non tranché | P-02 (contrôle des `.meta` contre les `.androidlib`) | accepté sous réserve du contrat Mapbox — P-02 corrigé au versement |
| `client-05-prototypes` | Les deux prototypes : le client SSE et la saisie de texte | Prototypes avant tout écran dépendant : SSE (`UnityWebRequest`, puis OkHttp, puis interrogation) ; saisie (UI Toolkit, puis UGUI, puis dialogue natif) | proposée (aspect du dialogue natif : voie V différée) | U | Xiaomi et Samsung à obtenir ; HTTP/2 sur SSE non documenté ; TLS 1.2 du Caddyfile à vérifier ; pseudos accentués invalides au format | P-12 ; P-10 (lacune) | accepté sous réserve du contrat Mapbox — P-12 corrigé au versement |
| `client-06-plugin-kotlin` | Le plugin Kotlin dans le dépôt | Deux `.androidlib` (`Capture`, `Pont`) sous `Assets/` ; harnais Gradle `client/android/` ; outils épinglés (Gradle 9.3.1, AGP 9.1.1, JDK 17) | statuée M30 ; le reste proposé | U | export sans `.meta` dans les dossiers ; h3-java natif sur ARM64 ; plantages de `:capture` dans Sentry | P-02 (se règle dans client-04) ; P-10 | accepté sous réserve du contrat Mapbox |
| `client-07-reprise-flutter` | Ce qui se reprend du socle Flutter avant son retrait | Reprendre les cas et valeurs, pas le code Dart : textes, filtrage Sentry, erreurs, démarrage, bandeau ; jetons relus en USS ; un PR avant le retrait d'`app/` | proposée (retrait d'`app/` non statué, 1.5-11) | U | plantages natifs : filtrage côté serveur de Sentry obligatoire ; `SVGImporter` lu en résumé | aucun | accepté sous réserve du contrat Mapbox |
| `client-08-pipeline` | Ce que le client Unity impose à la pipeline | Stack Unity 6.3 / C# 9 / Kotlin ; commandes `just` ; porte `just test-unity` avant `gh pr ready` ; skills Flutter et Mapbox GL retirés ; 3 agents du kit | statuées M45, M46 ; le reste proposé | U+M | taille de `Library/` par worktree à mesurer ; plugin en 0.1.10-beta | P-03 | accepté sous réserve du contrat Mapbox — P-03 corrigé au versement |

## 3. Sort des issues et des PR

_Proposé par la session de dialogue du chantier 9b le 06/12/2026, **approuvé tel quel par le mainteneur le 07/12/2026**._

### 3.1 Trois principes

- **Chaque ADR parle dans sa portée.** `backend-07` dit les effets de l'hébergement, `backend-12` ceux de l'authentification, `03-comptes-et-secrets.md` ceux des comptes. Un « inchangée » ne vaut que pour la portée de l'ADR qui l'écrit. Le sort d'une issue réunit donc toutes les retouches que les livrables lui demandent. Cela résout les six divergences relevées entre livrables (#36, #37, #39, #49, #80, #92) : aucune n'oppose deux décisions, chacune oppose deux portées.
- **Aucune issue ne se ferme.** Chacune garde un sujet vivant après la refonte. Le seul candidat à la fermeture est la PR #115, dont l'objet est absorbé par un amendement (3.3).
- **Une issue se réécrit après sa source.** Une issue dérive des rangs 1 à 4 (`.claude/pipeline.config.md`, « Sources de vérité »). Elle se réécrit, par `/triage`, quand le § dont elle dépend a été amendé et mergé. Avant cela, elle décrirait un document encore faux.

### 3.2 Les issues

| Issue | Sort proposé | Ce qui change | Fondement | U/M |
|---|---|---|---|---|
| #4 PRD | **Réécrire le corps**, en place, avec sa ligne de journal | 54 stories touchées, 8 hors MVP (12, 58, 74, 78, 103, 105, 109, 110), 2 caduques (86, 89), 5 à trancher (31, 59, 75, 95, 101), et les parties hors stories (Solution, décisions d'implémentation et de test, hors périmètre) — détail en 1.6 | Les quatre études, les trois synthèses d'ADR | stories 81 à 99 surtout `U+M` ; voir 1.6 |
| #31 Google Play | **Garder, retoucher** | Data safety : création de compte, identifiant `sub` Google, diagnostics Sentry (sans GPS ni capture d'écran), plantages natifs hors de `SetBeforeSend`. URL de suppression : la page connectée à Google. Le critère « un seul compte Google (Play Console et Google Cloud) » est faux : Google Cloud refuse le compte (constat du 06/12). Les 12 testeurs pendant 14 jours du test fermé sortent du MVP. Le statut de développeur, à déclarer avant le 01/02/2027, est un point ouvert de vision (1.8) | `adr/backend-12` (effets), `adr/client-07`, étude 04 (§ Périmètre), `03-comptes-et-secrets.md` | `—` (la ligne sur les plantages natifs : `U`) |
| #36 Comptes tiers | **Réécrire, réduire aux restes, ne pas fermer avant eux** | Critère 1 : Hetzner remplace l'hébergeur, la méthode TOTP est à vérifier. Critère 3 : les codes de secours sont aussi dans le coffre, par décision du mainteneur du 06/12 (M41), au prix de la séparation des facteurs. Critère 4 : non fait. Critère 5 : la sauvegarde du coffre entre. Critère 6 (vérification du registrar au cadrage §19) : retiré par la PR d'amendement du cadrage. Codes de secours Scaleway : reportés par le mainteneur (M43) | `03-comptes-et-secrets.md` §4 | `—` |
| #37 Alertes de coût | **Réécrire** | « Alerte Scaleway » devient l'équivalent Hetzner, dont l'existence reste à vérifier. Sentry : inchangé. Volet Mapbox : le palier de 25 000 MAU et l'alerte au premier dollar supposent le SDK Android ; pour le SDK Unity, le prix est sur devis | `adr/backend-07`, `04-adr-backend.md` | volet Mapbox `M` |
| #39 Release | **Réécrire** | Gardé : `release-please`, le tag qui promeut l'image du backend construite sur `main`. Retiré : la construction et la publication de l'AAB par la CI (M35), `pubspec.yaml` et `--dart-define`. La version du client vit dans le projet Unity. Le force update passe à un seuil unique (réponse 426) | `adr/backend-04`, `adr/backend-07`, `adr/client-04`, `adr/client-07`, étude 04 (décisions 6 et 7) | volet client `U` |
| #47 Déploiement | **Réécrire** | VM Hetzner CX23 (M25) ; `postgres` sur la VM, archivé par WAL-G sur une Storage Box (M26) ; plus de préproduction (étude 04, décision 6) ; port 22 ouvert par la CI le temps du déploiement (commande `hcloud`), ce qui rend `fail2ban` inutile ; le Caddyfile relaie `/v1/auth/nonce` et la page de suppression. Reste HITL | `adr/backend-01`, `03`, `04`, `07`, `12` | `—` |
| #48 Restauration | **Réécrire** | Le PITR managé devient l'archivage WAL-G (rétention de 7 jours). L'exercice se fait à une heure donnée, dans un conteneur neuf, avant le premier testeur (M26). Le snapshot de VM sort : la reconstruction passe par le script d'amorçage. Une restauration perd les sessions créées après l'instant visé | `adr/backend-03`, `07`, `09`, `12` | `—` |
| #49 Secrets | **Réécrire, label `ready-for-agent` retiré jusqu'au tri** | Nouvelle liste de secrets (`03-comptes-et-secrets.md` §3) : Valkey sort ; jeton d'API Hetzner, clés SSH (déploiement, Storage Box), clé WAL-G et `AUTH_ACCESS_TOKEN_KEY` entrent ; le secret Mapbox reste sous réserve du contrat. La matrice d'accès cède la place aux tests « non-participant → 403 » et « 401 sans jeton » par route | `adr/backend-07`, `adr/backend-12`, `03-comptes-et-secrets.md`, étude 04 (décision 6) | secret Mapbox `M` |
| #80 Jeton Mapbox | **Réécrire** | Gardé : la route du jeton `tk.` (M32). Le cache du jeton passe en mémoire de l'`api` : Valkey sort (M29). La carte s'initialise après le jeton. Côté client, la pose du jeton passe au C#, avant la carte du SDK Unity : `MapWidget` et `app/` sortent. L'issue attend l'issue d'authentification, qui n'est pas encore ouverte. Le « inchangée » de `backend-07` ne tient pas : le corps de l'issue décrit un cache Valkey et un client Flutter. Le contrat Mapbox dira si les jetons temporaires existent pour le SDK Unity | `adr/backend-07`, `adr/backend-12`, étude 04 (décision 4), registre (chantier 9) | `U+M` |
| #92 Journal | **Garder, ajouter un critère** | « Aucun secret » couvre aussi les jetons : ni `Authorization`, ni `id_token`, ni `refresh_token` au journal | `adr/backend-12` | `—` |

### 3.3 Les PR

| PR | Sort proposé | Raison |
|---|---|---|
| #145 | **Merger** sur le go du mainteneur (chantier 9a) | Elle verse la refonte dans le dépôt. Aucune branche du chantier 9b ne part avant son merge |
| #115 | **Fermer**, branche `docs/cadrage-verification-comptes-tiers` supprimée | Brouillon du 09/09/2026, un seul commit, vide, qui porte `Closes #36`. Son objet (retirer du cadrage §19 la vérification du registrar) passe dans la PR d'amendement du cadrage. #36 ne doit pas se fermer avant ses restes. La règle de `taille-pr.md` sur le refus sans état hors du dépôt vise les PR de bot, pas celle-ci |
| #132 `python` 3.13 → 3.15 | **Refuser par règle `ignore`** | `adr/backend-02` garde Python 3.13. La cause vit dans `api/.python-version`. Réexamen : quand une montée de Python est décidée |
| #143 `postgres` 17 → 19 | **Refuser par règle `ignore`** (versions majeures) | `adr/backend-03` fixe PostgreSQL 17 (compose, CI, VM). Réexamen : quand une montée majeure est décidée (`pg_upgrade` et WAL-G à reprendre) |
| #136 `valkey` (empreinte) | **Laisser ouverte** : elle se ferme seule quand Valkey sort du compose | Valkey sort (étude 04, décision 1 ; M29). Le jour où la PR qui le retire est poussée, la dépendance disparaît et le bot ferme sa PR, sans état hors du dépôt. Une règle `ignore` sur une dépendance qui va disparaître serait de la configuration morte |
| #139 `pub`, `/app` | **Laisser ouverte** : elle se ferme seule au retrait de `app/` | `app/` sort après la reprise des cas Flutter (`adr/client-07`). La PR de retrait retire aussi l'entrée `pub` de `.github/dependabot.yml` (`adr/client-08`), et le bot ferme sa PR |
| #116 `caddy` (empreinte), #124 `uv` 0.13, #142 `setup-uv` 10.4.2, #144 groupe « mineures » (12) | **Dégeler** : demander au bot un rebase, puis merger sur le go une fois la CI verte | La pile du backend est confirmée : FastAPI, Python 3.13, Caddy sous `docker compose` (`adr/backend-01`, `backend-02`). #116 et #124 étaient rouges sur la porte Trivy avant la PR #141 ; #142 et #144 sont vertes |

**Le refus de #132 et #143** suit la règle de `taille-pr.md`, « Format des messages » :
- deux règles `ignore` dans `.github/dependabot.yml`, chacune avec sa raison et sa condition de réexamen en commentaire ;
- un test qui fige la liste `ignore` ;
- un second test qui lit la cause là où elle vit (`api/.python-version`, l'image `postgres` du compose et de la CI) avec l'analyseur de l'écosystème, et qui rougit le jour où la cause tombe, vu rouge par mutation.

Aucun test de ce genre n'existe aujourd'hui. `api/tests/test_images.py` rend ces deux PR rouges, mais ne lit pas la configuration du bot. Le bot ferme ses PR de lui-même au push de la configuration. Il reste à le constater, puis à commenter chaque PR en citant le commit. C'est une petite PR `ci(deps)`, hors des amendements de documents.
