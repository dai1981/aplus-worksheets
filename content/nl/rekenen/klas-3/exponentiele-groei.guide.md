## Een nieuwtje gaat rond
Je vertelt een geheim aan twee mensen. Ieder vertelt het de volgende dag aan twee anderen. Na tien dagen horen er op één dag 1024 mensen van. Niet **plus** twee per dag, maar **keer** twee. Dat is het verschil tussen lineair en exponentieel.

!fn 0 7 0 100 1 10 2^x ~2+10*x | De rechte lijn ligt eerst boven, maar de kromme haalt hem in.

## De formule ontleed
Bij N = 500 · 1,04^t is 500 de beginhoeveelheid (t = 0) en 1,04 de groeifactor per tijdstap. Schrijf er altijd bij wat t betekent: jaren, uren of dagen. De macht hoort alleen bij 1,04 en niet bij 500.

| Verhaal | Begin | Groeifactor |
| 3% rente | bedrag | 1,03 |
| daalt 12% per jaar | nieuwprijs | 0,88 |
| verdubbelt elk uur | aantal | 2 |
| halveert elke 8 dagen | dosis | 0,5 per 8 dagen |

## Lineair of exponentieel? Test de tabel
Bekijk 80, 120, 180, 270. De verschillen zijn 40, 60 en 90: niet gelijk. De quotiënten: 1,5 en 1,5 en 1,5. Dus exponentieel, met factor 1,5 en volgend getal 405.

## Andere tijdstap, andere factor
::: Van uur naar dag
? Een bacterie verdubbelt elke 3 uur. Met welke factor groeit het aantal per dag?
24 : 3 = 8 verdubbelingen
2⁸ = 256
= Factor 256
:::

Je neemt dus een **macht** en geen product. En terug? De factor per uur is het getal dat tot de derde macht 2 oplevert: ongeveer 1,26. Het is dus geen 2 : 3.

## Afname raakt nooit helemaal op
Neem je een medicijn met een halfwaardetijd van 4 uur, dan is na 12 uur nog {1/8} deel over, 12,5%. Na nog 4 uur 6,25%. De grafiek kruipt naar nul maar komt er in het model nooit. In werkelijkheid houdt het bij het laatste molecuul op.

## Wanneer is het zover?
Hoe lang duurt het voordat € 1000 met 5% rente verdubbeld is? Probeer: 1,05¹⁴ ≈ 1,98 en 1,05¹⁵ ≈ 2,08. Na **15 jaar** is het meer dan dubbel. Een vuistregel uit de bankwereld: deel 70 door het percentage. 70 : 5 = 14.

## Grenzen aan de groei
Een vijver met eendenkroos dat elke dag verdubbelt, is op dag 30 vol. Wanneer was hij half vol? Op dag 29! Veel mensen zeggen dag 15. Verzamel gegevens over iets dat echt groeit, zoals schimmel op brood op een ruitjesplastic. Teken een grafiek. Tot welke dag past een exponentieel model, en waardoor stopt het?
