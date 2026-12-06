# 03 — Direction artistique et UX du MVP en Unity

Étude du 4 décembre 2026. Avis : `art-director`, `technical-artist`, `unity-shader-specialist`,
`ux-designer`, `accessibility-specialist`, `unity-ui-specialist`. Grilles : `/art-bible`,
`/asset-spec`, `/ux-design`, `/ux-review`. Base : « Relevé », la spec UX, les maquettes
`claude-design-v2`, l'essai Unity (`01-moteur.md`) et l'étude 02.

**Ce qui reste valable, ce qu'il faut refaire.** L'identité tient presque entière : couleurs joueur,
accent, jetons, ton, icônes, marqueur capsule, contour d'hexagone, et les règles d'écran. Tombe
seulement ce qui passait par Mapbox. Le minimum à refaire tient en cinq pièces :
- un fond de carte en matériaux Unity ;
- les hexagones et la capture en shader ;
- le marqueur en modèle Unity ;
- l'interface en UI Toolkit ;
- le pont vers TalkBack.

**Curseur entre jeu et sobriété, validé par le mainteneur le 4 décembre 2026 : « une maquette
d'architecte en papier ».** Un décor en volume mais muet, une seule chose vivante (le marqueur), un
seul moment de jeu (la capture). Ni particules ni post-traitement.

## 1. La carte mise en scène

- **Fond.** Un shader Unlit URP, sans éclairage, aux couleurs globales. Le mode sombre remplace
  `lightPreset` par six `Shader.SetGlobalColor` au changement de thème (`uiMode`, lu par le plugin
  Kotlin), sans échange de matériau.
- **Quatre surfaces : sol, eau, bâti, routes.** Les parcs fondent dans le sol, car leur vert heurte
  le vert pomme et l'émeraude. Il n'y a ni bord de route, ni libellé.
- **Bâti en relief, plafonné vers 15 m, toits à la couleur du territoire** (variante B, retenue).
  - Le toit prend la couleur du joueur, coupé à la frontière exacte de la tuile, puisque la règle se
    joue à la tuile. Les murs restent neutres, et le toit aussi sur une tuile libre.
  - Le CPU redessine à chaque capture une texture de propriété de la zone affichée (environ 2 m par
    texel). Le shader du bâti la lit par fragment.
  - À 4 m, le relief était invisible au zoom de jeu. À 15 m et 30° d'inclinaison, un bâtiment masque
    8,7 m derrière lui, sur une tuile de 131 m.
  - **Murs colorés ? À décider sur la box, avec de vrais bâtiments.** Un mur assombri sort de la
    palette : le vert pomme assombri tombe à 11,8 de l'ocre, et en deutéranopie l'ocre assombri n'est
    plus qu'à 1,2 de la brique. Un mur de la couleur du toit efface le relief.
- **Hexagones.** Un maillage et un matériau par paquet de cellules ; `color_id` passe par les
  sommets, et une table globale porte les dix couleurs. Le shader trace un contour de 1 dp, sauf entre
  deux tuiles du même joueur.
- **Capture.** Dès que le joueur entre dans l'hexagone, celui-ci prend sa couleur en entier, sans
  remplissage radial (mainteneur, 4 décembre). La pulsation du contour et l'haptique restent, jamais
  sur un lot.
- **Marqueur en volume** : la capsule de l'identité, coque inversée intégrée, bandeau teinté par
  instance.
  - Il est ombré en deux tons peints dans sa texture : sans ombrage, un objet 3D se lit comme un
    autocollant.
  - Il ne suit pas le cap et tourne avec la caméra quand la carte pivote (étude 02).
  - Son liseré `#1A1D18` vaut pour les deux modes ; sur sol sombre, la coque crème le détache (16,5:1).
  - Sa respiration est gardée.
- **Retirés** : particules, VFX Graph, bloom, SSAO, ombres, éclairage, HDR. L'URP garde le MSAA 4x et
  le SRP Batcher.
- **Batterie (cadrage §9.1).** Le seul coût continu est le rendu écran allumé : plafond de
  30 images/s, `OnDemandRendering` au repos. Son comportement sous Android est discuté, **à mesurer**.
  La respiration est la première retirée si la mesure l'exige.

## 2. Palette et lisibilité, calculées

OKLab ×100 ; daltonismes simulés selon Machado 2009, sévérité 1. Les couleurs sont celles de la
maquette, sauf le mur (nouveau) et la route sombre (corrigée).

| Surface | Clair | Sombre | ΔE min. aux 10 joueurs, en clair : normal / pire daltonisme | En sombre : idem |
|---|---|---|---|---|
| Sol | `#E9E7E1` | `#191D1A` | 19,8 / 13,4 | 28,9 / 22,3 |
| Eau | `#DCE2E8` | `#10161C` | 17,7 / 11,7 | 30,8 / 25,5 |
| Toit d'une tuile libre | `#E3E0D7` | `#232722` | 18,1 / 11,4 | 25,0 / 18,4 |
| Mur | `#D9D5CA` | `#2E332D` | 15,6 / 8,3 | 20,6 / 14,1 |
| Route | `#FFFFFF` | **`#3C403C`** | 26,1 / 20,5 | 16,2 / 10,3 |

- **La route sombre de la maquette, `#4A514A`, échoue** : ΔE 11,4 face à l'émeraude, 7,2 en
  deutéranopie. Tout gris plus clair fait pire.
- **Joueurs entre eux, inchangé** : 17,1 en vision normale, de 9,1 à 10,3 selon le daltonisme.
- **Toits colorés** : exactement la couleur du joueur, donc aucune nouvelle couleur. La ligne « Mur »
  du tableau vaut aussi entre un toit coloré et les murs qui le bordent.
- **L'opacité de 60 % hors ligne est retirée.** Elle rapproche l'ocre et l'émeraude à ΔE 6,1 sur sol
  clair. Le bandeau (priorités 5 et 6) et le header figé disent la coupure.
- **Sur sol sombre**, la brique, l'émeraude et la prune tombent à 2,3–3:1 : le contour `#EDEAE0` à
  30 % est obligatoire.
- **L'accent** reste à 18,3 et 19,4. `danger` et `warning` restent interdits sur la carte.
- **Pas de filtre daltonien** : les motifs `pattern_id` restent post-MVP.

## 3. Écrans du MVP en Unity

- **L'interface garde la direction « Relevé ».** Une piste « jetons de plateau » a été montrée au
  mainteneur, qui l'a écartée le 4 décembre : pièces cerclées d'encre, tranche dure, chiffres
  condensés, accent jaune.
- **Transposés tels quels** : démarrage, safe areas, bandeau unique et ses priorités, modale de
  confirmation, header et son repli au-delà de 1,1, feuille Partie, bandeau réactif, états vides, de
  chargement et d'erreur.
- **Simplifiés** :
  - pas de `Hero` (un fondu) ni de cascade ;
  - une feuille à un seul cran ;
  - **la pile d'activité réduite à une ligne**, lue comme un seul nœud ;
  - pas de podium ;
  - un indicateur unique au lieu des squelettes.
- **Gardés** :
  - la pastille de delta et le bilan de retour (cadrage §4.1) ;
  - le curseur de durée à huit crans.
- **Technique** :
  - UI Toolkit : flex pour les 200 %, USS pour les deux thèmes, `picking-mode: Ignore` vers la carte ;
  - Roboto embarqué (Apache 2.0) ;
  - Phosphor en police d'icônes ;
  - la saisie Android à prototyper d'abord, avec UGUI en repli pour les seuls champs.
- **Accessibilité** :
  - L'essai prouve le focus TalkBack et `fontScale` 2,0 à chaud. Il ne prouve ni le texte prononcé,
    ni le double tap, ni le focus dans une modale, ni la mise en page à 200 %.
  - Six nœuds sur l'écran Jeu, aucun sur la carte.
  - Le plugin Kotlin lit `ANIMATOR_DURATION_SCALE`, que Unity ignore.
- **Ressources** : un modèle et sa texture, trois shaders (fond, bâti, hexagones), une table de dix
  couleurs, une texture de propriété, deux jeux de couleurs de fond, deux polices, plus le signe et
  l'icône existants.

## Décisions

1. **« Relevé » maintenu** : palette joueur et chrome inchangés, sans « jetons de plateau ». Aucune
   art bible nouvelle.
2. **Curseur « maquette d'architecte », validé par le mainteneur** le 4 décembre 2026.
3. **Fond unlit en couleurs globales par mode** (§2) : route sombre `#3C403C`, parcs et bord de route
   retirés. Variante B : bâti plafonné vers 15 m, toits à la couleur du territoire, murs neutres.
4. **Mode sombre de la carte gardé.** Retirés : particules, VFX Graph, post-traitement, ombres,
   éclairage, HDR, et l'opacité de 60 % hors ligne.
5. **Hexagones et capture en shader.** La tuile capturée se colore en entier. Le marqueur est en
   volume, ombré en deux tons peints, avec un liseré unique.
6. **UI Toolkit, Roboto embarqué**, et les simplifications du §3.
7. **Rendu plafonné à 30 images/s**, à la demande au repos, sous réserve de la mesure.

## Contradictions avec les documents de référence (fichier et §)

- **`03-identite-visuelle.md`** :
  - §1.3 : Roboto à 0 octet ;
  - §1.4 : `lightPreset` ;
  - §1.6 : glTF et l'aplat `KHR_materials_unlit`.
- **`02-specification-ux.md`** :
  - §0 : la portée Flutter ;
  - §1.2 : la police système ;
  - §1.5, règle 2 ;
  - §1.6 : `MediaQuery` et la cascade ;
  - §1.8 : `phosphor_icons` ;
  - §2.5 : les crans ;
  - §3.2 : le style Standard ;
  - §3.3 : `FillLayer`, les 60 % et le remplissage radial ;
  - §3.4 : `LocationPuck3D` et le marqueur unlit ;
  - §7.2.1 : la pile ;
  - §7.4 : `Hero` ;
  - §7.5 : la ligne « Hors ligne » ;
  - §9 : le podium ;
  - §13.2 : les squelettes ;
  - §14, décisions 5 et 13 ;
  - §15.
- **`01-cadrage.md` §7.2** :
  - le style Standard et les 60 % ;
  - le fond « clair dans tous les cas », contraire à la spec UX §1.5 ;
  - la validation face au fond, déclarée inutile puis exigée à ΔE 15.
- **`maquettes/claude-design-v2/carte-jeu-sombre.svg`** : la route `#4A514A`, sous ΔE 15.

## Questions restées ouvertes

1. **Sur la box, avec de vrais bâtiments** : colorer aussi les murs ou non, et confirmer le plafond de
   15 m.
2. **SDK Mapbox v3** :
   - Peut-on remplacer les matériaux et la hauteur d'extrusion sans le modifier ?
   - Le shader du bâti peut-il recevoir la position monde ? Variante B en dépend.
   - Où loger l'attribution à côté de la pile et de « Partie » ?
3. **Retour au nord** : l'étude 02 n'en prévoit pas. Sans bouton de plus (plafond du §7.0 de la spec),
   « Recentrer » pourrait remettre aussi le nord. À trancher avec l'étude 02.
4. **Sur téléphone réel** :
   - temps de trame à 3 000 hexagones, et MSAA ;
   - batterie, avec et sans respiration ;
   - TalkBack : texte prononcé, double tap, focus ;
   - header à 200 % ;
   - saisie ;
   - lisibilité au soleil.

*Sources publiques consultées le 4 décembre 2026 : documentation Mapbox pour Unity (texturage),
référence de script Unity 6 `OnDemandRendering`, fil Unity sur son comportement sous Android.*
