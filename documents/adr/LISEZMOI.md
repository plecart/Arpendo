# Décisions d'architecture (ADR)

Les décisions techniques d'Arpendo : hébergement, base, backend, authentification, client, CI et
livraison. Ce dossier est une source de vérité, au rang que lui donne `.claude/pipeline.config.md`
(« Sources de vérité »). Les § du cadrage qu'un ADR remplace y renvoient.

Chaque ADR porte son statut en tête, avec sa date.

| Statut | Normatif | Sens |
|---|---|---|
| Accepté | oui | La décision vaut. |
| Accepté sous réserve du contrat Mapbox | oui | La décision vaut. Elle suppose le client Unity et le SDK Mapbox pour Unity. La réserve tombe quand le prix du SDK est écrit et qu'un essai a tourné sur un vrai téléphone. Un repli sur Flutter + Mapbox passe l'ADR à « Remplacé ». |
| Proposé | non | Brouillon à arrêter par le mainteneur. |
| Remplacé par … | non | Un ADR plus récent porte la décision. |

**Un ADR accepté ne se réécrit pas.** Un nouvel ADR le remplace, et son statut devient
« Remplacé par » suivi du nom du nouvel ADR. Le § du cadrage qui renvoyait à l'ancien renvoie au
nouveau.

**Un ADR se cite par le titre de sa section**, faute de § numérotés : « ADR backend-09,
« Décision » ».

Les vingt premiers ont été proposés du 4 au 6 décembre 2026 et acceptés le 7 décembre 2026. Leur
genèse est dans `documents/refonte/` : les synthèses `04-adr-backend.md`,
`04-adr-authentification.md` et `08-adr-client.md`, et l'inventaire des contradictions
`09-inventaire-des-contradictions.md`, qui liste les écarts corrigés au versement.
