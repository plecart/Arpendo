# 01 — Moteur du client

Étude du 3 décembre 2026, close le 4 décembre. Règles du mainteneur : aucune projection de temps,
Godot 4.8 admis, game feel en critère premier. Le 3 décembre, il a imposé **une vraie carte
navigable**. Avis consultés : `technical-director`, `godot-specialist` et `unity-specialist`. Les
faits viennent du dossier de la refonte (`E:\Projets\Arpendo\documents\refonte\dossier-moteur-faits.md`)
et ont été revérifiés à la source quand la conclusion en dépend.

**Verdict : Unity 6.3 LTS (6000.3.30f1) avec le SDK Mapbox pour Unity v3.2.0.** Deux essais
l'ont validé, et le mainteneur l'a confirmé le 4 décembre.

## Le SDK Mapbox est-il compatible avec Godot et/ou Unity ?

**Non pour Godot ; oui pour Unity, au prix du style Standard.**

- **Godot** n'a ni SDK ni plugin maintenu : le seul, GodotMapLoader, date de 2019 et vise Godot 3.
  Les conditions produit de Mapbox (20 octobre 2026, §2.9.1) imposent les « Mobile SDKs » de Mapbox
  comme **moyen exclusif** d'accès dans une app mobile. Lire des tuiles Mapbox depuis Godot irait
  contre ces conditions. C'est notre lecture, pas un avis juridique.
- **Unity** a un SDK officiel, maintenu par Mapbox (v3.2.0, Android et iOS, URP obligatoire). Il
  fabrique des maillages Unity à partir des tuiles. On garde les vraies rues, les bâtiments 3D, et
  des maillages à soi, donc les hexagones, sous les routes. On perd le style Standard, ses slots,
  `lightPreset`, les libellés réglables et `LocationPuck3D`.
- **Dans tous les cas**, les conditions imposent l'attribution (logo, « © Mapbox »,
  « © OpenStreetMap », « Improve this map », §1.4), un cache limité à 30 jours (§2.8.1) et un SDK
  publié dans les 12 derniers mois (§2.9.2).

## Les options sur une vraie carte

| | Flutter + Mapbox | **Unity + SDK Mapbox v3** | Godot + tuiles raster (MapTiler, Stadia, Google) |
|---|---|---|---|
| **Carte** | Native, style Standard | Vectorielle en maillages, rues et bâtiments 3D | Images plates, floues à l'inclinaison ; aucun volume |
| **Hexagones sous les routes** | Slot `bottom` | Ordre des maillages | Deux styles superposés |
| **Game feel** (animations, effets, caméra, gestes, 3D) | Celui d'une app de cartes | Moteur complet | Moteur complet, mais la carte reste plate |
| **Accessibilité** (`02-specification-ux.md` §1.2) | Native | TalkBack et `fontScale` (Unity 6) | La taille de police système n'est pas suivie |

Seul Unity réunit une vraie carte et le game feel d'un moteur.

**Prix.** Unity Personal est gratuit sous 200 000 $ de revenus et de financement sur 12 mois, et
Godot est sous licence MIT : les deux sont gratuits pour ce projet. Le SDK Unity n'est pas un
« Qualified SDK » au sens du §2.9.2 : il est vraisemblablement facturé à la tuile, avec 200 000
tuiles vectorielles gratuites par mois, puis 0,25 $ le millier.

## Les deux essais (4 décembre 2026, émulateur Android 16 x86_64)

Comptes rendus et captures dans `E:\Projets\Arpendo-essai-unity\`.

- **Essai 1, la carte** (`COMPTE-RENDU.md`) : les quatre points tiennent. On voit les rues autour
  d'une position GPS et les hexagones sous les routes. Le jeton se change à chaud : un jeton invalide
  coupe les tuiles, le suivant les rétablit. TalkBack fonctionne, et `fontScale` à 2,0 s'applique à
  chaud. Trois contournements, sans modifier le code C# du SDK :
  - désactiver le Compatibility Mode d'URP, refusé par Unity 6.3 ;
  - brancher une source de tuiles maison qui relit le jeton, car le SDK n'a pas d'API pour en
    changer ;
  - un cache en mémoire seule, faute de `libsqlite3.so` en x86_64.
- **Essai 2, la capture app fermée** (`COMPTE-RENDU-CAPTURE.md`) : les cinq points tiennent. Le
  plugin Kotlin (environ 320 lignes, sans Play Services) tourne dans son propre processus :
  - le service de premier plan se pilote depuis le C# ;
  - la capture continue une fois l'app balayée, avec une file d'envoi ;
  - la reprise au redémarrage se fait si « Toujours autoriser » est accordé ;
  - les quatre autorisations sont gérées ;
  - `isMock` est lu sur chaque position.

  Contournement : réactiver `android.builtInKotlin`.

**Points de vigilance.** Le SDK vise Unity 2022.3 et ses deux contournements, l'URP et le jeton,
dépendent de son fonctionnement interne : chaque montée de version devra repasser l'essai 1. Le SDK
a un périmètre étroit et une petite équipe, et Niantic a abandonné son propre SDK de cartes Unity en
2025. Restent à écrire : la connexion Google et FCM en Kotlin, et le flux SSE en C#.

## Décisions

1. **Vraie carte navigable obligatoire** (mainteneur, 3 décembre 2026) : le monde stylisé est
   écarté.
2. **Moteur : Unity 6.3 LTS (6000.3.30f1) avec le SDK Mapbox pour Unity v3.2.0**, confirmé par le
   mainteneur le 4 décembre 2026 après deux essais concluants. Godot est écarté : il n'a pas accès à
   Mapbox (§2.9.1). Flutter est écarté pour son game feel.
3. **Unreal n'a pas été évalué.** La mission ne nommait que Godot et Unity, et l'étude ne l'a pas
   relevé. Un contrôle rapide après coup a montré qu'il n'existe pas de SDK Mapbox officiel pour
   Unreal : Mapbox serait exclu, comme avec Godot. Une vraie carte resterait possible avec l'ArcGIS
   Maps SDK for Unreal Engine (Esri, v2.4.0, Android), qui n'a pas été évalué. **Le mainteneur
   garde Unity en le sachant** (4 décembre 2026).
4. **Studio configuré** (commit `f523cc8`) : Unity déclaré dans `project.yaml` et `CLAUDE.md`, et
   les 10 agents Godot et Unreal retirés.

## Contradictions avec les documents de référence (fichier et §)

- **`01-cadrage.md` §13.1** : Flutter est remplacé par Unity. Le socle Flutter du dépôt (`app/`)
  est à remplacer. L'encadré sur les « couches custom Three.js » n'a plus d'objet.
- **`01-cadrage.md` §7.2, `02-specification-ux.md` §3.2 et §15** : le style Standard, le slot
  `bottom`, `lightPreset`, `show*Labels` et `LocationPuck3D` n'existent pas dans le SDK Unity. La
  mise en scène de la carte et la faisabilité SDK sont à respécifier.
- **`01-cadrage.md` §13.2** : Tracelet n'existe qu'en Flutter. `LocationProvider` devient un plugin
  Kotlin maison, et les parades constructeurs et le filtre de Kalman sont à écrire.
- **`01-cadrage.md` §12.5** : l'anti-triche comptait sur la détection multicouche de Tracelet ;
  `isMock` ne repère pas une position falsifiée en amont.
- **`01-cadrage.md` §16 et `04-chiffrage.md`** : Mapbox y est compté au MAU ; avec Unity, il serait
  compté à la tuile.
- **`archive/decision-jeton-mapbox.md`** : le jeton renouvelable ne tient que grâce à une source de
  tuiles maison.

## Questions restées ouvertes

1. **Sur de vrais téléphones ARM64** : la capture tient-elle 24 h, y compris sous les surcouches
   Xiaomi et Samsung ? Il faudra aussi vérifier le cache disque Mapbox, le double tap TalkBack, le
   vrai GPS et sa consommation, le GPS adaptatif (§9.1) et la revue Google Play (§9.3).
2. **Direction artistique (07)** : la mise en scène de la carte dans Unity est à concevoir, avec un
   ΔE d'au moins 15 face aux couleurs joueur (`01-cadrage.md` §7.2).
3. **Game design (06)** : la caméra et les gestes de jeu remplacent la machine à trois états
   (`01-cadrage.md` §7.3).
4. **ADR client (08) et backend (04)** : la route du jeton Mapbox est maintenue. Il faut un client
   SSE en C#, et une analyse de la facture Mapbox à la tuile.
5. **Conditions Mapbox** : notre lecture des §2.9.1 et §2.9.2 est à confirmer auprès de Mapbox.

*Sources consultées les 3 et 4 décembre 2026 : Mapbox Product Terms et tarifs, dépôt
`mapbox/mapbox-unity-sdk`, documentation et tarifs Unity 6, conditions de MapTiler, tarifs de Google
Map Tiles, annonces de Godot 4.8, ArcGIS Maps SDK for Unreal Engine.*
