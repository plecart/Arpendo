# Dossier de faits : Godot ou Flutter pour Arpendo

Établi le 2026-12-01. Faits seulement, aucune recommandation. Toutes les sources ont été consultées le 2026-12-01 (colonne « Source » : URL ; date de la source entre parenthèses quand la page la donne). Les pages ont été lues par un extracteur automatique (résumé de page), pas en texte intégral : les citations sont à revérifier avant de s'y appuyer pour une décision irréversible. « n.v. » = non vérifié.

## A. Godot sur Android

### A0. Version stable courante

| Fait | Source |
|---|---|
| Dernière stable : 4.7.2-stable, publiée le 2026-08-18, version de maintenance (« stability and usability issues ») | https://api.github.com/repos/godotengine/godot/releases/latest ; https://github.com/godotengine/godot/releases/tag/4.7.2-stable |
| Android : minSdk 24, targetSdk 36, compileSdk 36, NDK 29.0.14206865 (étiquette 4.7.2-stable) ; minSdk et targetSdk surchargeables (`export_version_min_sdk`, `export_version_target_sdk`) | https://raw.githubusercontent.com/godotengine/godot/4.7.2-stable/platform/android/java/app/config.gradle |
| Doc d'export : Android Studio Iguana 2023.2.1 ou plus, OpenJDK 17, Platform 35, Build-Tools 35.0.1, NDK r28b (28.1.13356709), CMake 3.10.2 | https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html |
| Format AAB exigé pour Google Play ; l'export AAB et tout plugin Android exigent « Use Custom Build » (build Gradle) | https://developer.android.com/games/engines/godot/godot-export |

### A1. Localisation en arrière-plan

| Plugin / fait | Dépôt, activité, licence, version visée | Source |
|---|---|---|
| PraxisMapper/GodotGPSPlugin : GPS Android sans Google Play Services, `StartListening()`, signal de position. README sans mention d'arrière-plan ni de service de premier plan. 21 commits, 20 étoiles. **Archivé par son propriétaire le 2026-09-08**. MIT. Godot 4.2.1+ | github.com/PraxisMapper/GodotGPSPlugin | https://github.com/PraxisMapper/GodotGPSPlugin |
| PraxisMapper/PraxisGodotComponents : tuiles de serveur PraxisMapper, Plus Codes, `location_changed`, tuiles hors ligne. 104 commits, 5 étoiles. **Archivé le 2026-09-08**. MIT. Godot 4.2+ | github.com/PraxisMapper/PraxisGodotComponents | https://github.com/PraxisMapper/PraxisGodotComponents |
| KarimIbrahim/Godot-Geolocation-Android : LocationManager, sans Play Services, plugin v2. Arrière-plan : non mentionné dans les résultats ; licence, date de dernier commit : n.v. | github.com/KarimIbrahim/Godot-Geolocation-Android | https://github.com/KarimIbrahim/Godot-Geolocation-Android (via recherche web) |
| Lunatik Games, « Godot Android GPS Provider » : payant (itch.io), compatibilité annoncée Godot 4.4 à 4.6. Arrière-plan : n.v. | lunatik-games.itch.io | https://lunatik-games.itch.io/godot-android-gps-provider |
| Recherche d'un plugin Godot à service de premier plan (API GitHub : « godot background location foreground service » → 0 dépôt ; recherches web) | Aucun plugin trouvé qui déclare un service de premier plan + localisation en arrière-plan. Absence non prouvée (couverture de la recherche limitée) | https://api.github.com/search/repositories?q=godot+background+location+foreground+service |

Écrire son propre plugin :

| Fait | Source |
|---|---|
| Plugin v2 (depuis Godot 4.2) = bibliothèque Android (AAR) dépendant de `org.godotengine:godot` (Maven Central) ; classe d'init étendant `GodotPlugin`, méta-donnée `org.godotengine.plugin.v2.<Nom>` dans le manifeste ; méthodes appelées depuis GDScript annotées `@UsedByGodot` ; signaux via `getPluginSignals()` ; export via `EditorExportPlugin`. Gradle obligatoire | https://docs.godotengine.org/en/stable/tutorials/platform/android/android_plugin.html |
| Même page : ne mentionne ni service, ni service de premier plan ; elle décrit des hooks du manifeste (`_get_android_manifest_element_contents`, `..._application_element_contents`, `..._activity_element_contents`) | idem |
| Modèle de départ : m4gr3d/Godot-Android-Plugin-Template (MIT, 99 étoiles, push 2025-12-11) ; exemples m4gr3d/Godot-Android-Samples (MIT, push 2026-10-01) ; aucun exemple de service cité | https://api.github.com/search/repositories?q=godot+android+geolocation+OR+location+plugin ; https://github.com/m4gr3d/Godot-Android-Samples |
| Un service Android est un composant déclaré dans le manifeste d'une AAR ; la doc Godot ne dit pas s'il peut survivre à la destruction de l'activité Godot : n.v. (pas de doc ni de test consultés) | n.v. |
| Notifications moteur `APPLICATION_PAUSED/RESUMED/FOCUS_OUT` existent sur Android ; la doc ne dit pas ce que fait la boucle principale en arrière-plan | https://docs.godotengine.org/en/stable/classes/class_mainloop.html |
| Un seul moteur Godot par processus ; `android:process` permet de changer de processus | https://docs.godotengine.org/en/stable/tutorials/platform/android/android_library.html |

### A2. Connexion Google, FCM, Keystore, autorisations

| Besoin | Plugin / état | Source |
|---|---|---|
| Google (Credential Manager) | NiqueWrld/GodotGoogleSignIn : Credential Manager, jeton d'ID, Godot 4.2+ (construit pour 4.5.1), MIT, 18 étoiles, push 2026-01-19, 7 commits, aucune release | https://github.com/NiqueWrld/GodotGoogleSignIn |
| Google (Credential Manager) | olivierpons/hqf-godot-google-signin : Rust (godot-rust) + `JavaClassWrapper`, Godot 4.7+, MIT, 0 étoile, push 2026-11-18 | https://api.github.com/search/repositories?q=godot+google+sign-in+android+credential+manager&per_page=8&sort=stars |
| FCM | idooo/GodotAndroidPushNotificationPlugin : Godot 4.3+, enregistrement du jeton FCM, permission notifications Android 13+ demandée ; **réception et affichage de messages non documentés** ; MIT ; 1 étoile ; 4 commits ; push 2026-03-03 | https://github.com/idooo/GodotAndroidPushNotificationPlugin |
| FCM | vaibhavdhake123/godot-fcm-android : Godot 4, MIT, 0 étoile, push 2025-10-26 | https://api.github.com/search/repositories?q=godot+android+plugin+firebase+messaging&per_page=8&sort=stars |
| Keystore (stockage sécurisé) | Recherche API GitHub « godot android keystore secure storage plugin » : 0 résultat. Aucun plugin trouvé | https://api.github.com/search/repositories?q=godot+android+keystore+secure+storage+plugin |
| Autorisations d'exécution | Moteur : `OS.request_permission(name)`, `OS.request_permissions()` (« dangerous », Android seulement), `OS.get_granted_permissions()` ; les permissions doivent être cochées à l'export. Cas `ACCESS_BACKGROUND_LOCATION`, exemption batterie : n.v. | https://docs.godotengine.org/en/stable/classes/class_os.html |
| Mécanisme générique | Le moteur peut appeler des classes Java depuis GDScript (`JavaClassWrapper`, `AndroidRuntime`) ; 4.7 : GDScript peut implémenter des interfaces Java | https://godotengine.org/releases/4.7/ |

### A3. Accessibilité Android

| Fait | Source |
|---|---|
| AccessKit (lecteur d'écran) fusionné pour le bureau : PR #76829, fusionnée le 2025-04-08, jalon 4.5, étiquettes Windows/Linux/macOS | https://github.com/godotengine/godot/pull/76829 |
| **Android : PR #117785 « [Android] Add initial AccessKit support », fusionnée le 2026-09-26 (commit a69a4ed) ; jalon passé de 4.7 à 4.8 le 2026-08-12 ; rétroportage vers 4.7 non indiqué.** Donc absente de la stable 4.7.2 selon le jalon (n.v. par lecture du code de l'étiquette 4.7.2) | https://github.com/godotengine/godot/pull/117785 |
| Suivi : PR #125343 « Fix hover events dispatch to the engine » (Android), fusionnée le 2026-11-11 ; plantage au survol attribué à un bogue de l'adaptateur AccessKit, corrigé en amont (AccessKit/accesskit#803) | https://github.com/godotengine/godot/pull/125343 ; https://github.com/godotengine/godot/pull/117785 |
| iOS : PR #119750 fusionnée le 2026-09-27 ; AccessKit mis à jour en 0.23.1 (PR #123870, 2026-09-27) | https://api.github.com/search/issues?q=repo:godotengine/godot+accesskit+android&per_page=10&sort=updated |
| Notes de version 4.7 : ne mentionnent ni AccessKit ni TalkBack (seulement une navigation par repères pour lecteur d'écran, non liée à Android) | https://godotengine.org/releases/4.7/ |
| Témoignages (Godot 4.4.1 et 4.5, forum) : TalkBack ne fonctionne pas ; en mode embarqué (fragment), les nœuds ne reçoivent pas le focus | https://forum.godotengine.org/t/european-market-compliance-android-embedded-mode-talkback-on-godot-node-view-is-not-focusable/130058 ; https://forum.godotengine.org/t/question-about-accessibility-on-android/122578 |
| Texte agrandi (échelle de police système Android) : aucune API trouvée dans `OS` ; aucune doc consultée ne dit que Godot suit ce réglage. Proposition générale ouverte #983 « accessibility features… UI scaling » (maj 2025-04-08) | https://docs.godotengine.org/en/stable/classes/class_os.html ; https://github.com/godotengine/godot-proposals/issues/983. Suivi du réglage système : n.v. |
| Le texte d'un champ éditable via lecteur d'écran sur Android : n.v. | n.v. |

### A4. Batterie

| Fait | Source |
|---|---|
| `OS.low_processor_usage_mode` (défaut false) : « only refreshing the screen if needed » ; peut améliorer l'autonomie mobile ; `low_processor_usage_mode_sleep_usec` défaut 6900 µs | https://docs.godotengine.org/en/stable/classes/class_os.html |
| Comportement en arrière-plan de la boucle de rendu sur Android : non décrit dans la doc consultée ; mesure de consommation : n.v. | n.v. |
| 4.7 : Perfetto devient l'outil de traçage par défaut des builds Android ; mode « picture-in-picture » Android | https://godotengine.org/releases/4.7/ |

### A5. Taille, SDK, pages de 16 Ko

| Fait | Source |
|---|---|
| Google Play : toute app ciblant Android 15 (API 35)+ doit gérer les pages de 16 Ko sur appareils 64 bits ; **à partir du 2027-02-01, les mises à jour sans support seront refusées** | https://developer.android.com/guide/practices/page-sizes |
| Google : NDK r28+ compile aligné 16 Ko par défaut ; AGP 8.5.1+ requis pour l'alignement zip | idem |
| Godot : PR #106358 « Add support for 16 KB page sizes, update to NDK r28b », fermée/fusionnée le 2025-05-15, jalon 4.5. L'étiquette 4.7.2 utilise NDK 29 | https://api.github.com/search/issues?q=repo:godotengine/godot+%2216+KB%22+android+is:pr+is:merged&per_page=8&sort=updated ; https://raw.githubusercontent.com/godotengine/godot/4.7.2-stable/platform/android/java/app/config.gradle |
| Alignement des bibliothèques des plugins tiers (AAR, `.so` éventuels) : à contrôler plugin par plugin ; non vérifié pour ceux de A2 | n.v. |
| Taille : bibliothèque `godot-lib.4.7.2.stable.template_release.aar` = 103 251 267 octets (toutes architectures, non compressée) ; `Godot_v4.7.2-stable_android_release.perfetto.apk` = 107 415 229 octets | https://api.github.com/repos/godotengine/godot/releases/tags/4.7.2-stable |
| Taille d'un APK/AAB exporté minimal (arm64 seul) en 4.7 : **non mesurée** ; ordres de grandeur de forum pour Godot 4 : ~19 Mo « standard », ~13 Mo avec la plupart des modules retirés (anciennes versions) | https://forum.godotengine.org/t/godot-4-android-build-size-difference/58593 (via recherche web) |
| Android : binaires non « strippables » par `strip` ; option `debug_symbols=no` ; désactiver la 3D réduit le binaire d'environ 15 % (compilation personnalisée) | https://docs.godotengine.org/en/stable/engine_details/development/compiling/optimizing_for_size.html |
| Google Play exige des binaires 64 bits (armeabi-v7a seul interdit) | https://developer.android.com/games/engines/godot/godot-export |

### A6. HTTP, SSE, internationalisation

| Fait | Source |
|---|---|
| `HTTPClient` : lecture par morceaux (`read_response_body_chunk()`, `read_chunk_size` 65536, `poll()` obligatoire) ; **la doc ne mentionne ni SSE ni `text/event-stream`** ; pas de client SSE intégré trouvé | https://docs.godotengine.org/en/stable/classes/class_httpclient.html |
| Proposition ouverte #1221 « Expose request's body send progress in HTTPClient » (maj 2026-01-26) ; aucune proposition SSE trouvée | https://github.com/godotengine/godot-proposals/issues/1221 |
| i18n : `TranslationServer`, `tr()`, `tr_n()` (pluriels), contexte, pseudo-localisation, miroir RTL automatique ; la page ne cite ni CSV ni gettext PO | https://docs.godotengine.org/en/stable/tutorials/i18n/internationalizing_games.html |

## B. Une carte du monde dans Godot

### B1. Mapbox

| Fait | Source |
|---|---|
| SDK Mapbox pour Godot : aucun trouvé. Seul résultat : Toshiwoz/GodotMapLoader (« Loads maps from Mapbox and renders it in 3D »), MIT, 51 étoiles, dernier push 2019-07-12 ; entrée de la bibliothèque d'assets pour Godot 3.1 | https://api.github.com/search/repositories?q=mapbox+godot&per_page=10 |
| Conditions d'utilisation (maj 2024-03-31) : licence « non-exclusive, non-transferable, non-sublicensable, revocable » ; clé d'API requise par requête ; aucun article explicite interdisant d'autres moteurs de rendu ; ni autorisation ni interdiction explicite du cache hors ligne ; usage hors production « limited to internal development… » | https://www.mapbox.com/legal/tos |
| **Product Terms (conditions de produit, daté « October 20, 2026 » sur la page des mentions légales) : le texte n'a pas pu être lu** ; c'est là que seraient les règles par API (tuiles vectorielles, Standard). n.v. | https://www.mapbox.com/legal/product-terms |
| Doc API Vector Tiles : facturation « per tile request » ; pas de mention de bibliothèques tierces ni de condition | https://docs.mapbox.com/api/maps/vector-tiles/ |
| Tarifs : Maps SDK mobile gratuit jusqu'à 25 000 MAU (puis 4,00 $/1 000 MAU de 25 001 à 125 000) ; Vector Tiles API gratuit jusqu'à 200 000 requêtes/mois (puis 0,25 $/1 000) ; Raster Tiles API gratuit jusqu'à 750 000/mois | https://www.mapbox.com/pricing |
| Le style Mapbox Standard est rendu par les SDK Mapbox ; son usage hors SDK Mapbox (et donc dans un rendu Godot maison) : n.v. | n.v. |

### B2. Extensions Godot 4 de cartes

| Extension | État | Source |
|---|---|---|
| yuiseki/maplibre-native-godot | GDExtension MapLibre Native, Godot 4.3 ; **Linux, Windows, macOS seulement** ; copie CPU des pixels à chaque image (« bottleneck is the CPU memcpy ») ; MIT ; 3 étoiles ; push 2026-09-18 ; 64 commits | https://github.com/yuiseki/maplibre-native-godot |
| Godotiles (Rust, GDExtension, flux de tuiles du monde réel en 3D) | Existe (store Godot) ; plateformes, licence, support Android : n.v. | https://store.godotengine.org/asset/ziv/godotiles/ |
| Geodot (boku-ilen) | GDExtension C++/GDAL, fichiers rasters/vecteurs géoréférencés locaux, pas des tuiles réseau ; Android : n.v. | https://github.com/boku-ilen/geodot-plugin |
| PraxisMapper `MapTile` | Contrôle affichant des tuiles d'un serveur PraxisMapper (pas un fournisseur général) ; archivé | https://github.com/PraxisMapper/PraxisGodotComponents |
| GD_GPS_Game (tommasocretu) | Prototype « façon Pokémon GO », OpenStreetMap 3D bas-polygone ; pas une sortie publique | https://github.com/tommasocretu/GD_GPS_Game (via recherche web) |
| Lecteur MVT / PMTiles en GDScript ou GDExtension pour Godot 4 avec Android | Recherche API GitHub « godot tiles openstreetmap » : 0 résultat ; aucun lecteur trouvé. Absence non prouvée | https://api.github.com/search/repositories?q=godot+tiles+openstreetmap&per_page=10 |
| Proposition MapLibre dans godot-proposals | 0 résultat | https://github.com/godotengine/godot-proposals/issues?q=maplibre |

### B3. Fournisseurs de tuiles pour un rendu maison

| Fournisseur | Conditions et prix au premier palier | Source |
|---|---|---|
| MapTiler Cloud | Gratuit : 100 k requêtes API/mois, 5 k sessions/mois ; libellé « suitable for testing, PoC, prototyping, personal, or non-commercial use » ; dépassement = service suspendu. Palier Flex : 30 $/mois (500 k requêtes API, 25 k sessions) | https://www.maptiler.com/cloud/pricing/ (usage commercial du palier gratuit : n.v.) |
| Stadia Maps | Gratuit : 200 000 crédits/mois, « Commercial use not allowed ». Starter : 20 $/mois, 1 000 000 crédits, 3 c/1 000 crédits en plus, usage commercial permis. Fond vectoriel standard : 1 crédit par tuile | https://stadiamaps.com/pricing/ |
| Protomaps / PMTiles auto-hébergé | PMTiles = archive unique, requêtes HTTP Range, hébergeable sur stockage statique (S3). Planète ≈ 120 Go, zooms 0 à 15, constructions quotidiennes ; `pmtiles extract` pour une région ; produit ODbL dérivé d'OSM, attribution OSM requise ; hotlinking déconseillé | https://docs.protomaps.com/pmtiles/ ; https://docs.protomaps.com/basemaps/downloads |
| tile.openstreetmap.org | Politique : usage au mieux, sans SLA, blocage possible sans préavis ; User-Agent propre à l'application obligatoire (valeurs par défaut de bibliothèque interdites) ; attribution visible ; téléchargement en masse et préchargement interdits ; **« Offline use is not permitted »** ; cache : respecter les en-têtes, au moins 7 jours sinon | https://operations.osmfoundation.org/policies/tiles/ |

### B4. H3 côté client

| Liaison | État | Source |
|---|---|---|
| TYBLHQY/h3-godot (« H3 Godot ») | Dépôt avec sous-module godot-cpp (probablement GDExtension C++, non déclaré) ; usage `H3Core.new()` ; Linux et Windows listés, Android non mentionné ; Apache-2.0 (une page de la bibliothèque d'assets parle d'AGPLv3 : contradiction non levée) ; 3 étoiles ; 20 commits ; cible Godot 4.4 | https://github.com/TYBLHQY/h3-godot |
| Autres liaisons GDScript/GDExtension H3 | Recherche API : 0 résultat | https://api.github.com/search/repositories?q=godot+h3+uber+gdextension&per_page=8&sort=stars |
| Plugin générique : la bibliothèque H3 est en C, Apache 2 (usable via GDExtension à compiler soi-même pour Android : faisabilité n.v.) | n.v. |

### B5. Jeux GPS sans vrai fond de carte

| Exemple | Fait | Source |
|---|---|---|
| PraxisMapper Godot Library Demo | Démos Godot avec carte stylisée (cellules Plus Codes) ; APK sur itch.io, pas sur Google Play (constaté par recherche) | https://cerol.itch.io/praxismapper-demos |
| Territory Run (Anshi-2004) | Flutter + flutter_map/OSM, H3 résolution 9 (~174 m), FastAPI/PostGIS ; 1 étoile ; phases 0-1 faites | https://github.com/Anshi-2004/Territory-Run |
| Autres jeux commerciaux à grille abstraite (sans fond de carte) | n.v. | n.v. |

## C. Précédents

| Fait | Source |
|---|---|
| Jeu de localisation publié sur Google Play fait avec Godot : **aucun confirmé**. Les résultats : démos PraxisMapper (itch.io), prototypes GitHub. Vitrine officielle Godot : aucun jeu GPS parmi les titres mobiles listés (Spooky Express, Bricks Breaker RPG, Rift Riff, Boxbound, Callbreak, etc.) | https://godotengine.org/showcase/ ; https://cerol.itch.io/praxismapper-demos |
| Avec Flutter : dépôts de hobby (Territory Run, Trackt, Run & Mark, Conquer, Territory Runner) ; aucun titre publié sur Google Play ni retour d'expérience trouvé | https://github.com/Anshi-2004/Territory-Run ; https://github.com/DevAnuragT/Trackt ; https://github.com/shravanrbangera/Conquer |
| Pokémon GO et Ingress Prime : Unity (sources secondaires : Wikipédia miroir, LittleSis, G2) ; Pikmin Bloom : moteur non confirmé ; Quixote Biker (Unity + Mapbox, itch.io) | https://en.wikipedia.org/wiki/Niantic_Labs ; https://razomgames.itch.io/quixote-biker/devlog/1544101/quixote-biker-devlog-10-gps-mapbox |
| Ce qu'utilisent les petits studios pour ce genre : n.v. (aucune enquête ni source consultée) | n.v. |

## D. Rester sur Flutter

| Sujet | Fait | Source |
|---|---|---|
| Flame | v1.38.2 publiée le 2026-08-27 ; Flutter >=3.41 ; MIT ; 10 829 étoiles ; push 2026-12-01 ; 88 tickets ouverts | https://pub.dev/api/packages/flame ; https://api.github.com/repos/flame-engine/flame |
| flutter_scene | v0.24.6 publiée le 2026-11-24 ; « 3D game engine for Flutter, built on Flutter GPU » ; Flutter >=3.47 ; 43 versions ; README : « pre-1.0 and evolving quickly », ruptures possibles en version mineure ; Android listé supporté, exige Flutter GPU activé par méta-donnée `io.flutter.embedding.android.EnableFlutterGPU` ; MIT ; ~1,1 k étoiles | https://pub.dev/api/packages/flutter_scene ; https://github.com/bdero/flutter_scene |
| Impeller | Activé par défaut sur Android API 29+ ; en dessous, ou sans Vulkan, repli sur l'ancien rendu OpenGL. La page ne dit rien de la 3D | https://docs.flutter.dev/perf/impeller |
| mapbox_maps_flutter | v3.36.0 publiée le 2026-11-26 ; minSdk Android 21 ; classe `ModelLayer` (« A 3D model ») documentée ; couches personnalisées : types circle, line, fill, raster, heatmap, hillshade, sky, fill-extrusion ; Standard style pris en charge ; 381 étoiles. Guide dédié aux modèles 3D : page introuvable (404). Couches personnalisées natives (hôte de rendu personnalisé) : n.v. | https://pub.dev/api/packages/mapbox_maps_flutter ; https://docs.mapbox.com/flutter/maps/api/latest/mapbox_maps_flutter/ModelLayer-class.html ; https://github.com/mapbox/mapbox-maps-flutter |
| Rive | Paquet `rive` 0.14.11 publié le 2026-08-03 ; état des fonctions Android, perf : n.v. | https://pub.dev/api/packages/rive |
| Tracelet | v3.8.10 publiée le 2026-11-12 ; « background geolocation plugin for Flutter », géorepérage, SQLite, synchro HTTP, exécution sans interface (iOS et Android) ; dépôt github.com/Ikolvi/Tracelet ; fiabilité sur surcouches constructeur : n.v. | https://pub.dev/api/packages/tracelet |

### Voie hybride : Godot comme bibliothèque

| Fait | Source |
|---|---|
| Doc officielle « Godot as an Android library » (4.7) : AAR Maven Central `org.godotengine:godot:<version>` ; intégration par `GodotFragment`, `GodotActivity` ou instance `Godot` ; projet Godot placé dans `assets` de l'application ; un seul moteur par processus ; les changements automatiques de taille/orientation ne sont pas gérés et peuvent faire planter (verrouiller l'orientation ou gérer `configChanges`) ; la page n'indique pas de niveau de maturité | https://docs.godotengine.org/en/stable/tutorials/platform/android/android_library.html |
| Plugin d'exécution (`GodotPlugin` enregistré via `GodotHost#getHostPlugins`) pour échanger des signaux entre l'application hôte et GDScript | idem |
| Témoignage : en mode embarqué (fragment), TalkBack ne donne pas le focus aux nœuds Godot (Godot 4.4.1/4.5.1) | https://forum.godotengine.org/t/european-market-compliance-android-embedded-mode-talkback-on-godot-node-view-is-not-focusable/130058 |
| flutter_godot 0.0.3 (Flutter 3.35, Godot 4.4.1), publié le 2025-08-24, **marqué discontinued** sur pub.dev ; Android seulement ; arrêts occasionnels à la réouverture ; BSD-3-Clause | https://pub.dev/packages/flutter_godot ; https://pub.dev/api/packages/flutter_godot |
| libgodot (pub.dev) 0.0.1, publié le 2025-08-31, aucun dépôt renseigné | https://pub.dev/api/packages/libgodot |
| FlutDot : intégration via export Web de Godot ; export Android natif « planned » | https://github.com/Celpear/FlutDot (via recherche web) |
| LibGodot côté moteur : tickets ouverts #119079 (Linux, gestionnaire de plantage) et #124796 (use-after-free de `ResourceLoader`), maj 2026-12-01 et 2026-11-29. Statut officiel de LibGodot sur Android : n.v. | https://api.github.com/search/issues?q=repo:godotengine/godot+libgodot&per_page=6&sort=updated |

## Ce qui n'a pas pu être vérifié

1. Texte des Product Terms de Mapbox (règles par API, usage de Standard et des tuiles hors SDK Mapbox) ; la page des mentions légales n'a rendu que les Conditions générales.
2. Qu'un service de premier plan Android déclaré par une AAR de plugin Godot survit à la fermeture de l'activité Godot ; aucun test ni exemple trouvé.
3. Existence d'un plugin Godot pour Keystore, `ACCESS_BACKGROUND_LOCATION`, exemption d'optimisation de batterie : recherches API vides, absence non prouvée.
4. Date et contenu d'activité (dernier commit) de plusieurs dépôts : les pages n'affichent pas les dates ; seules les dates `pushed_at` de l'API sont données quand elles existent.
5. Présence ou non d'AccessKit Android dans le binaire 4.7.2 (déduite du jalon 4.8 de la PR, pas du code) ; prise en charge du texte agrandi à 200 % ; accessibilité d'un champ éditable.
6. Taille réelle d'un APK/AAB minimal arm64 en 4.7.2 ; consommation de batterie ; comportement de rendu en arrière-plan sous Android.
7. Alignement 16 Ko des bibliothèques natives des plugins tiers cités.
8. Usage commercial du palier gratuit MapTiler (le tableau comparatif n'a pas pu être lu intégralement).
9. Jeux de localisation Godot ou Flutter sur Google Play : aucune page de store consultée ; absence de précédent non prouvée. Moteur des jeux Niantic : sources secondaires seulement.
10. Fonctionnement de Godotiles et Geodot sur Android ; lecteurs MVT/PMTiles pour Godot.
11. Maturité de LibGodot et de l'intégration Godot-dans-Flutter au-delà de paquets abandonnés ou à version 0.0.x.
12. Fiabilité de Tracelet sur surcouches constructeur ; performances de `flutter_scene` et de Rive sur Android bas de gamme.
13. Tarifs et conditions consultés par extraction automatique : les chiffres sont à revérifier avant tout engagement.
