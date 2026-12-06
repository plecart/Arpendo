# Essai 2 : capture GPS app fermée, plugin Kotlin dans Unity 6.3 — compte rendu

**Verdict :** oui. Sur l'émulateur Android 16, un plugin Kotlin embarqué dans une app Unity 6.3 continue de capturer et d'envoyer les positions une fois l'app balayée et le moteur Unity arrêté, et il reprend après un redémarrage. La tenue sur 24 h sur de vrais Xiaomi et Samsung reste à prouver.

## Versions

Unity **6000.3.30f1**, IL2CPP x86_64, Development Build · AGP **9.1.1**, Gradle **9.3.1** (livré avec Unity), Kotlin **2.2.10** (Kotlin intégré d'AGP 9), OpenJDK 17 de Unity · compileSdk et targetSdk 36, minSdk 26 · `LocationManager` (`GPS_PROVIDER`), **sans Play Services** · Émulateur Pixel 9 Pro XL, Android 16 (API 36), image Google Play BE2A.250530.026.D1 · Récepteur : Python 3.12, `http.server`. Aucun téléchargement : export Gradle par Unity, puis compilation `--offline` sur le cache existant.

Code : `capture/projet/Assets/Plugins/Android/CaptureGps.androidlib` (4 fichiers Kotlin, environ 320 lignes, aucune classe Unity) et `Assets/Capture/Scripts/EssaiCapture.cs`. Le service et le récepteur de démarrage tournent dans un processus séparé, `:capture`.

## Les cinq points (preuves dans `captures-capture/` et `journaux-capture/`)

| Point | Résultat | Preuve |
|---|---|---|
| 1. Service de premier plan | **Tenu** | Service déclaré avec `foregroundServiceType="location"`, `FOREGROUND_SERVICE_LOCATION` et `android:process=":capture"` (`03-manifeste-fusionne.txt`). `dumpsys` affiche `isForeground=true types=0x8` et une notification `ONGOING_EVENT\|NO_CLEAR\|FOREGROUND_SERVICE` : « Capture du territoire active · 59 positions reçues · 58 envoyées » (`11-…dumpsys.txt`, `21-volet-app-balayee.png`). Le C# appelle `demarrer` (1 service actif) puis `arreter` (0 service, notification retirée, partie marquée inactive) : `50a/50b-…png`, `50-logcat-…txt`. *Réserve* : à l'arrêt, 3 positions restent en file sans être envoyées, car l'essai ne vide pas la file avant de s'arrêter. |
| 2. Capture app balayée | **Tenu** | Avant le balayage, le processus Unity (pid 16812) charge `libunity.so` et `:capture` (pid 16995) ne la charge pas. Après le balayage des récentes, le processus Unity a disparu, la tâche n'est plus dans les récentes et `onTaskRemoved` est journalisé (`20-processus-avant-apres-balayage.txt`, `20a/20b-…png`). 30 positions du trajet `geo fix` arrivent au récepteur, toutes du pid 16995. Récepteur coupé pendant 50 s : les envois échouent (`SocketTimeoutException`), la file monte à 11, puis part en un lot de 14 positions, HTTP 200, au retour du récepteur (`10-logcat-…txt`, `recepteur-lots.jsonl`). |
| 3. Reprise au redémarrage | **Tenu** | Après `adb reboot`, avec une partie active et « Toujours autoriser » : `BOOT_COMPLETED` est reçu environ 13 s après la fin du démarrage. Le service repart au premier plan (`origine=BOOT_COMPLETED`, pid 3094) sans qu'on ouvre l'app. 11 positions arrivent, dont celle restée en file avant le redémarrage (`40-logcat-…txt`, `40-volet-…png`). Contre-épreuve : on retire l'autorisation d'arrière-plan et on redémarre, le journal donne `« Toujours autoriser » absent : service non relancé` (`41-…txt`). |
| 4. Autorisations | **Tenu** | Les autorisations sont demandées depuis Unity. La base et les notifications passent par `Permission.RequestUserPermissions` (boîtes système `10a`, `11b`). L'arrière-plan passe par la même API : Android 16 ouvre la page « Allow all the time » (`12a`). L'exemption de batterie passe par l'intent Kotlin, avec la boîte « Let app always run in background? » (`13a`). Les lectures Kotlin (`checkSelfPermission`, `areNotificationsEnabled`, `isIgnoringBatteryOptimizations`) et celles d'Unity concordent. Le niveau du §9.3 passe de 1 à 2+3, puis à 2, puis à 4 (`13b-tout-accorde.png`). `OnApplicationFocus` relit l'état au retour des réglages (« Toujours » accordé) et de la boîte de batterie (exemptée). Pour la batterie, aucun rappel n'existe : seule cette relecture voit le changement. *Non testé* : le refus définitif après deux refus. |
| 5. Positions simulées | **Tenu** | Chaque position porte `isMock` (API 31+, sinon `isFromMockProvider`), journalisé et envoyé. Avec un fournisseur de test (`cmd location providers add-test-provider gps`), on obtient 3 positions `mock=true`. Avec `adb emu geo fix`, on en obtient 64 `mock=false` (`30-logcat-…txt`, `recepteur-lots.jsonl`). *Constat* : `geo fix` injecte sous la couche de localisation et n'est donc pas signalé. `isMock` ne détecte que les applis de position fictive, pas un GPS falsifié en amont. |

## Écueils

- **Kotlin dans Unity 6.3.** Unity écrit `android.builtInKotlin=false` dans le projet Gradle, et le plugin classique `org.jetbrains.kotlin.android` échoue avec AGP 9.1.1 (le nouveau DSL produit une erreur de cast vers `BaseExtension`). *Contournement* : `Assets/Plugins/Android/gradleTemplate.properties` remet `android.builtInKotlin=true` après les propriétés d'Unity. C'est vérifié par une réexportation sans retouche (`04-`, `05-…log`).
- Le GNSS de l'émulateur répète la dernière position toutes les 5 s, ce qui donne des doublons. Le GPS adaptatif et la détection d'immobilité du §9.1 ne sont pas couverts par cet essai.
- `pm revoke` de l'arrière-plan tue le processus. Le système a ensuite relancé seul le service `START_STICKY`.

## Ce qu'un émulateur ne peut pas prouver

- **La tenue sur 24 h.** L'essai a duré environ 10 minutes. Le Doze profond, les compartiments App Standby et les quotas réseau en arrière-plan n'ont pas joué.
- **Les surcouches Xiaomi** (autostart, économiseur MIUI/HyperOS) **et Samsung** (applis « en veille prolongée »), ainsi qu'Oppo et Huawei, tuent les services. Seuls de vrais appareils, utilisés plusieurs jours, peuvent le mesurer.
- **Le vrai GPS** (perte de signal, précision, consommation) et **une build ARM64.** Seul x86_64 a été construit.
- **La revue Google Play** de la localisation en arrière-plan (déclaration et vidéo).
