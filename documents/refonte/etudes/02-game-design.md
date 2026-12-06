# 02 — Game design et équilibrage du MVP

Étude du 4 décembre 2026 : on retire, on n'ajoute pas, sur une vraie carte en Unity 6.3. Avis :
`game-designer`, `systems-designer`, `economy-designer`, `ux-designer`. Grilles : `/balance-check`,
`/design-review`, `/consistency-check`, sur `01-cadrage.md` (**C**), `02-specification-ux.md` (**UX**)
et le glossaire. Décisions du mainteneur prises le 4 décembre, après une première version.

**La boucle tient, à condition de corriger quatre réglages.** Telle qu'elle est écrite, elle a deux
stratégies dominantes : rouler en ville capture 8 fois plus que marcher, et un verrou de vol de 1 min
rend la traque gagnante. S'y ajoutent deux défauts : le joueur qui garde l'app ouverte est avantagé,
et la dérive GPS produit des captures fantômes. **Corrections :** un plafond de vitesse à 25 km/h, un
verrou de vol par victime, un filtre de précision GPS et un échantillonnage à la distance en
arrière-plan. Rien n'est retiré du périmètre : durées, points et vol restent tels qu'ils sont.

## 1. La boucle et ses nombres

Une tuile H3 de résolution 10 a une arête de 75,9 m et mesure 131 m de côté à côté ; sa corde moyenne
(π·A/P) vaut **103 m**, soit 9,7 tuiles par km de trajet neuf. Chaque position capture la tuile qui
la contient, sans rayon ni filtre de précision écrit.

| Tuiles neuves par heure | App ouverte (1 Hz) | En poche (un point / 30 s) |
|---|---|---|
| Marche, 5 km/h | 48, une toutes les 1,24 min | 48 |
| Vélo, 18 km/h | 174 | 120 |
| Voiture en ville, 40 km/h | 386 | 120 |

**Cas limites**, sur une semaine :

- **Très actif** (2 h de vélo par jour) : 1 700 à 2 400 tuiles ; **passif** (20 min de marche) :
  112 au plus, 16 s'il refait le même trajet.
- **Ville dense** : couvrir un quartier coûte trois fois plus de rue par tuile ; **zone rurale** : les
  allers-retours divisent le rendement par deux.
- **Dix joueurs dans un même quartier** : 210 tuiles dans 1 km de rayon, saturées en moins de deux
  jours ; sortir rapporte alors 48 à 170 neutres par heure, et le groupe se disperse.

**Le vol dépend de la distance entre les joueurs, et c'est voulu.** Une partie courte se joue entre
joueurs proches, qui se volent. Une partie longue se joue entre joueurs éloignés, qui ne se croisent
pas : le score y mesure l'exploration. Un marcheur à 1 h par jour peint environ 300 tuiles par
semaine, un rayon de 1,2 km. Il n'y a rien à équilibrer entre ces deux usages.

**Stratégies dominantes et blocages** (verdict `/balance-check` : *CRITICAL ISSUES*) :

1. **Motorisé.** Sous 50 km/h, voiture et bus en ville capturent 8 fois plus que la marche. **Remède :
   plafond à 25 km/h**, la limite d'assistance des vélos électriques en Europe ; marche, course et vélo
   ordinaire passent.
2. **Traque.** Un chasseur qui suit un marcheur gagne 120/T − 48 tuiles d'écart par heure sur lui
   (T : verrou, en minutes) : +48 à 1 min, −8 à 3 min, −24 à 5 min. La traque est perdante au-delà de
   2,5 min. **Remède : un verrou par victime**, de 3 min jusqu'à 4 h de partie et de 5 min au-delà.
   On ne vole la même personne qu'une fois par période, mais on peut voler les autres entre-temps :
   dans une partie d'une heure, les vols ne sont plus limités que par la marche, et suivre une seule
   personne ne rapporte plus. Le bandeau « Cette tuile est à Alice. Tu pourras la reprendre dans… »
   (UX §7.3) dit déjà cette règle. Coût : une date par couple voleur-victime, 90 au plus par partie.
3. **App ouverte contre poche.** Côte à côte, le joueur à 1 Hz prend 98 % des tuiles neutres ; à vélo,
   la poche perd 30 % des captures : le jeu pousse à regarder l'écran. **Remède partiel :** en
   arrière-plan, un point tous les 50 m au plus (réglage du plugin Kotlin, neutre pour un marcheur).
4. **Dérive GPS.** À 1 Hz, la moyenne sur 3 positions couvre 2 s : un saut de 25 m affiche « Trop
   vite » à un marcheur ; en poche, elle couvre 60 s et ne filtre rien : un saut de 50 m tombe une fois
   sur deux dans une autre tuile (capture ou vol fantôme). **Remède :** vitesse mesurée sur 30 s de
   déplacement net, et seules capturent les positions dont la marge d'erreur annoncée par Android
   reste sous un seuil réglable, 30 m au départ, à ajuster pendant les tests.

Rien à ajouter ailleurs : le retard d'un joueur arrivé en cours est celui du temps perdu, et un
absent se fait voler, comme le veut C §4.2.

## 2. Caméra et gestes

Ils sont **à écrire en Unity**, et remplacent C §7.3 et §7.4. Référence : Pokémon GO.

| Geste | Effet |
|---|---|
| Glisser à un doigt, 24 dp ou plus | Mode **libre**, la carte se déplace, sans inertie |
| Pincer | Zoom ; en mode **suivi**, centré sur le marqueur, et le suivi reste actif |
| Tourner à deux doigts | La carte pivote ; le suivi reste actif |
| « Recentrer » | Mode suivi tout de suite, glissement de 600 ms vers le marqueur |
| Ligne de l'onglet Joueurs | Mode libre, glissement vers la dernière tuile capturée du joueur |
| Tap, double tap, appui long, inclinaison | **Rien** : retirés |

**Deux états** : « Retour » n'est qu'une animation. **L'orientation est manuelle** : la carte ne
tourne jamais seule, ni selon la boussole ni selon la direction de marche ; la boussole et ses quatre
parades sont retirées. **Inclinaison fixe** de 30° au plus, **zoom de 6 à 18**, jamais de retour
automatique. Avec TalkBack, un doigt explore l'écran : la capture étant passive, le jeu n'en dépend
pas, mais boutons et lignes de l'onglet Joueurs doivent être des nœuds nommés.

## 3. Sécurité et triche

**Sécurité.** La capture ne demande jamais l'écran, et rien n'attire vers un lieu (tuiles uniformes,
C §16). Deux choses désignent une personne plutôt qu'une zone : la fraîcheur à la minute de la
dernière capture, avec le saut de caméra, et la carte en direct, qui dessine un trajet tuile après
tuile. Le mainteneur l'accepte : le code ne se partage qu'entre personnes de confiance (C §16).

**Triche.** C'est un petit jeu entre amis : pas de sécurité avancée. Une position marquée `isMock`
(fournie par une application de position fictive) ne capture rien ; une falsification plus en amont y
échappe, et on l'accepte. L'intérêt de tricher reste faible : l'enjeu est social et privé (ni
classement mondial, ni statistique cumulée, ni récompense), les tuiles du tricheur restent volables,
et le plafond à 25 km/h divise par deux le rendement d'un faux trajet. Le recours est une partie sans
le tricheur. **Surtout pas au MVP** : signalement, bannissement, contrôle d'intégrité, classement
global.

## Décisions

Arrêtées par le mainteneur le 4 décembre 2026.

1. **Rien n'est retiré du périmètre** : les huit durées, le score à 100 points par tuile (affiché en
   tuiles et en points) et la fraîcheur à la minute restent tels qu'écrits.
2. **Verrou de vol par victime** : 3 min pour les parties de 4 h au plus, 5 min au-delà. Il remplace
   le verrou par joueur (C §4.2).
3. **Plafond de vitesse à 25 km/h**, mesuré sur 30 s de déplacement net.
4. **Conditions de capture** : la marge d'erreur annoncée sous un seuil réglable (30 m au départ) ;
   position non `isMock` ; rejeu dans l'ordre de l'horodatage, borné ; en arrière-plan, un point tous
   les 50 m au plus.
5. **Caméra** : deux états, orientation manuelle à deux doigts, aucune orientation automatique,
   inclinaison fixe, zoom de 6 à 18, gestes de la section 2.
6. **Classement** : le score seul. Une égalité donne le même rang, sans départage. Une partie à un
   joueur n'a aucun cas particulier.
7. **Le MVP est fini, du point de vue du jeu,** quand deux parties se terminent par le timer : une
   partie d'une heure à au moins cinq joueurs réunis, où le vol a lieu, et une partie d'un mois à au
   moins cinq joueurs éloignés, dont on peut s'absenter puis revenir. Dans les deux, le classement
   égale le décompte des tuiles possédées à `ends_at`, recalculé depuis le journal des captures, et
   aucun joueur n'a dû ouvrir l'app pour capturer.

## Contradictions avec les documents de référence (fichier et §)

- **C §4.2 et glossaire « Verrou de vol »** : le verrou par joueur (`last_steal_at` sur la
  participation) devient un verrou par victime ; les paliers 1, 2 et 5 min deviennent 3 et 5 min.
  L'argument « traque non rentable » de C §4.2 est faux à 1 min.
- **C §4.3, §12.5 et glossaire « Plafond de vitesse »** : 50 km/h sur 3 positions devient 25 km/h sur
  30 s. « La conduite urbaine capture lentement » (C §4.3) est faux, et contredit UX §6 (« Ne joue pas
  au volant »).
- **C §7.3, §7.4 et UX §3.4** : trois états et l'orientation par boussole deviennent deux états et une
  orientation manuelle ; le marqueur n'est plus orienté selon le cap.
- **C §11.1 contre C §2 et §7.5** : le flux ne doit tracer personne, mais la carte en direct le fait ;
  la distinction « poussé » contre « consulté » ne tient pas. Écart accepté par le mainteneur.
- **UX §9 contre UX §7.1** : le tableau des scores met les points en avant, alors que le header place
  les tuiles avant les points.
- **Renvois erronés** : C §11.1 cite §7.4 au lieu de §7.5, et C §5.1 cite §8.3 au lieu de §8.4.
- **UX §7.4, « Rôle »** : le paragraphe place le flux et le départ définitif dans la feuille, que son
  propre corps et le glossaire en excluent.

## Questions restées ouvertes

1. **Les entrées du flux d'activité** (C §11.3) : le « rythme exceptionnel » n'a pas de seuil, et le
   choix des entrées (bilan périodique, changement de tête, paliers, vols agrégés, bascule de
   domination) n'a pas été étudié. Le sujet demande sa propre étude.
2. **Partie d'une heure jouée ensemble** : même avec un point tous les 50 m en poche, le joueur qui
   garde l'app ouverte prend la plupart des tuiles neutres disputées. À observer en test.
3. **Sur un vrai téléphone** : le seuil de précision GPS, 25 km/h pour les cyclistes rapides, le
   lecteur d'écran de Unity 6.3, les bâtiments 3D qui cachent des tuiles (direction artistique).
4. **Laissé à l'architecture** : limitation de débit, taille d'un lot, bornes d'horodatage, plafond de
   lignes par partie, purge à 30 jours.
