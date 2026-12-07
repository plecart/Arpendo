# Décisions d'architecture (ADR)

Les décisions techniques d'Arpendo : hébergement, base, backend, authentification, client, CI et
livraison. Ce dossier est une source de vérité, au rang que lui donne `.claude/pipeline.config.md`
(« Sources de vérité »). Les § du cadrage qu'un ADR remplace y renvoient.

Chaque ADR porte son statut en tête, avec sa date.

| Statut | Normatif | Sens |
|---|---|---|
| Accepté | oui | La décision vaut. |
| Accepté sous réserve du contrat Mapbox | oui | La décision vaut. Elle suppose le client Unity et le SDK Mapbox pour Unity : voir « La réserve du contrat Mapbox » ci-dessous. Un repli sur Flutter + Mapbox passe l'ADR à « Remplacé ». |
| Proposé | non | Brouillon à arrêter par le mainteneur. |
| Remplacé par … | non | Un ADR plus récent porte la décision. |

**La réserve du contrat Mapbox** tombe à deux conditions : le prix du SDK Mapbox pour Unity écrit,
et un essai qui a tourné sur un vrai téléphone. **Depuis le 8 décembre 2026, elle ne tient plus
qu'à l'essai sur un vrai téléphone** : le mainteneur tient pour vraie, et suffisante, la réponse
écrite de Mapbox du 7 décembre. Ce jour-là, Mapbox a répondu par écrit au mainteneur
(`documents/refonte/questions-mapbox.md`, « Réponse reçue le 7 décembre 2026 ») : le SDK
pour Unity relève du plan standard à l'usage, avec un palier gratuit et sans engagement minimum, et
le projet devrait rester dans ce palier à son échelle — une dizaine de joueurs en test fermé, puis
quelques milliers d'utilisateurs mensuels —, sans passer par le service commercial. La réponse ne
donne pas le seuil exact du palier gratuit : elle renvoie à la page de tarification. Elle ne répond
pas aux questions sur le jeton temporaire, la télémétrie, la lecture des conditions produit et le
dépôt public.

**Un ADR accepté ne se réécrit pas sur le fond.** Pour changer une décision, un nouvel ADR le
remplace, et son statut devient « Remplacé par » suivi du nom du nouvel ADR. Le § du cadrage qui
renvoyait à l'ancien renvoie au nouveau. Son statut, ses renvois et ses citations d'un autre
document se corrigent en place, avec une ligne « **Corrigé le** JJ mois AAAA : … » qui dit ce qui
a changé. Les notes « Amendé le … » sont antérieures à l'acceptation : elles datent de la rédaction.
Les corrections faites au versement des vingt premiers, avant le merge de la PR #146, n'ont pas de
ligne propre : l'inventaire des contradictions et cette PR les tracent.

**Un ADR se cite par le titre de sa section**, faute de § numérotés : « ADR backend-09,
« Décision » ».

Les vingt premiers ont été proposés du 4 au 6 décembre 2026 et acceptés le 7 décembre 2026. Leur
genèse est dans `documents/refonte/` : les synthèses `04-adr-backend.md`,
`04-adr-authentification.md` et `08-adr-client.md`, et l'inventaire des contradictions
`09-inventaire-des-contradictions.md`, qui liste les écarts corrigés au versement.
