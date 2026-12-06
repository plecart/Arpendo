# Google Play : outils et obligations pour la piste de test interne (recherche du 4 décembre 2026)

Recherche en ligne en lecture seule : rien n'a été installé. Une recherche dans le catalogue de plugins du mainteneur a aussi été faite.

## Outils
Aucun n'est officiel : ni Google ni Anthropic ne publient de skill ou de serveur MCP pour la Play Console.

**Catalogue de plugins.** Seul `n360-app-release` s'en approche : une checklist de 19 phases avant soumission, communautaire. Il n'envoie rien vers Google Play.

**Projets communautaires**, données GitHub lues le 4 décembre 2026 :
- `tamtom/play-console-cli` (CLI `gplay`, 304 étoiles, dernier push le 16 novembre 2026) et `tamtom/gplay-cli-skills` (fichiers SKILL.md, 53 étoiles). Build Gradle et releases internal, beta et production. Exigent un compte de service.
- `lusky3/play-store-mcp` (35 étoiles). Déploiement sur une piste, promotion, fiches, avis, testeurs. Exige un compte de service. Ne gère ni Data safety ni les déclarations de permissions.
- `AgiMaulana/GooglePlayConsoleMcp`, paquet PyPI `google-play-mcp` (7 étoiles, un seul auteur).
- `wajahatkarim3/play-data-safety-skill` (29 étoiles). Prépare le formulaire Data safety à partir du code et des SDK, et produit un CSV à importer. N'exige aucune clé. Le résultat est à relire.

**Constat.** Aucun outil ne fait les déclarations de permissions ni celles des services de premier plan : elles se remplissent dans la Console, à la main. Si l'un de ces outils est installé, lui donner un compte de service limité aux pistes de test.

## Obligations
Les pages citées sont l'aide officielle de Google pour les développeurs Play.

| Obligation | Ce qu'en disent les pages | Lecture retenue |
|---|---|---|
| Data safety | Les pages se contredisent : la piste interne seule en est exemptée selon la page 9845334 et une partie de la page 10787469, mais la politique 10144311 l'exige de toute app, sans exception | La piste interne seule en est exemptée. Le remplir tout de suite quand même, car il devient obligatoire au test fermé |
| Localisation en arrière-plan | Déclaration avec vidéo de 30 s, exigée dès les pistes de test, internes comprises (page 9214102) | Exigée dès la piste interne. La vidéo montre l'avertissement dans l'app puis la demande d'autorisation |
| Service de premier plan `location` | Déclaration et vidéo exigées dès que l'app vise Android 14, API 34 ou plus (page 13392821) | Exigée dès le premier AAB, donc dès la piste interne |
| 12 testeurs pendant 14 jours | Toujours en vigueur pour les comptes personnels créés après le 13 novembre 2023, sur un test fermé (page 14151465) | Ne bloque pas la piste interne, mais bloque le passage en production. Les testeurs internes ne comptent vraisemblablement pas parmi les 12 |
| Politique de confidentialité | Un lien est exigé de toute app, dans la Console et dans l'app (pages 10144311 et 9859455) ; aucune page ne parle de la piste interne | Prévoir dès le départ une URL publique de politique de confidentialité |
