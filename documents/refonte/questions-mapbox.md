# Questions à poser à Mapbox avant tout engagement sur Unity

Brouillon rédigé par la session lead le 5 décembre 2026, à envoyer par le mainteneur au service
commercial de Mapbox (formulaire « Contact Sales » de la page de tarification du SDK pour Unity).
Rien n'a été envoyé. Le texte est en anglais parce que le destinataire l'est ; il ne contient ni
adresse ni identifiant de compte — à ajouter dans le formulaire, pas ici.

Pourquoi ces questions : la page de tarification du SDK pour Unity ne publie ni prix ni palier
gratuit, et la décision de passer le client sur Unity n'a pas de coût connu tant que Mapbox n'a
pas répondu par écrit. C'est le critère 6 de « MVP fini » de l'étude 04.

## Texte à envoyer

> Subject: Pricing and terms for the Maps SDK for Unity — small personal project
>
> Hello,
>
> I am a solo developer building a small location-based mobile game for Android as a personal,
> non-commercial project, with the Mapbox Maps SDK for Unity v3.2.0 on Unity 6.3. I expect a few
> dozen monthly active users during a private test, and I do not plan any revenue.
>
> Before committing to the SDK, I would like to confirm the following in writing:
>
> 1. **Pricing.** Your Unity pricing page refers to Sales, and your accounts guide says Unity
>    applications are billed by monthly active users. What is the price per MAU, and is there a
>    free tier comparable to the 25,000 free MAUs of the Maps SDKs for Mobile?
> 2. **Minimum commitment.** Does using the Unity SDK require a contract, a minimum monthly or
>    annual spend, or a specific plan?
> 3. **Temporary tokens.** My app receives a short-lived temporary token from my own server and
>    never ships a public token. The SDK is initialised only once that token is available. Is MAU
>    counting correct in that setup, and is it an accepted way to use the SDK?
> 4. **Telemetry.** I intend to disable location telemetry through the SDK's own
>    `TelemetryEnabled` option, without modifying any SDK code. Is that permitted?
> 5. **Product Terms.** My reading of sections 2.9.1 and 2.9.2 is that a mobile app must access
>    Mapbox maps through a Mapbox mobile SDK, and that the SDK version must have been released
>    within the last 12 months. Does the Maps SDK for Unity satisfy both, and is Unity 6 supported
>    for that purpose?
> 6. **Source repository.** My project's repository is public on GitHub. May the SDK package be
>    committed to it, or must it stay out of the repository and be installed locally? In
>    particular, may the project's package manifest reference your public GitHub repository by
>    URL (`https://github.com/mapbox/mapbox-unity-sdk.git#v3.2.0`), so that no SDK file is ever
>    committed?
>
> Thank you for your help.

## Ce qu'il faut obtenir

Une réponse écrite à chacune des six questions. Une réponse orale, ou un renvoi à une page qui ne
donne pas de prix, ne lève pas le verrou : la question 2 (un minimum de contrat) est celle qui
peut à elle seule renvoyer au repli Flutter, dont le palier gratuit de 25 000 MAU est publié.
