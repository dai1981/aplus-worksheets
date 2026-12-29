## Het gemiddelde huis bestaat niet
In een straat verkopen vijf huizen voor 300, 310, 320, 330 en 1240 duizend euro. Gemiddeld is dat 500 duizend euro. Toch kostte geen enkel gewoon huis zoveel. Die ene villa trekt het gemiddelde omhoog. De mediaan, 320 duizend euro, vertelt beter wat je in deze straat kunt verwachten.

!draw 360 110 ; - 20,60 340,60 K 2 ; o 40 60 6 B ; o 53 60 6 B ; o 66 60 6 O ; o 79 60 6 B ; o 325 60 6 B ; - 125,50 125,70 R 3 ; t 60 88 "mediaan 320" 13 ; t 150 38 "gemiddelde 500" 13 ; t 305 88 "villa 1240" 13 | Prijzen in duizenden euro’s. Op de plek van het gemiddelde staat geen enkel huis.

## Welke maat past bij je vraag?

| Vraag | Neem |
| Hoeveel is het samen, eerlijk verdeeld? | gemiddelde |
| Wat is een gewoon geval? | mediaan |
| Welke maat schoen moet ik bijbestellen? | modus |
| Hoe ver ligt alles uit elkaar? | spreidingsbreedte |

::: Even aantal
? Wat is de mediaan van 6, 9, 3, 8?
Sorteer: 3, 6, 8, 9.
Er zijn twee middelste waarden: 6 en 8.
Neem het midden daarvan: 7.
= 7
:::

## De computer telt, jij controleert
In de spreadsheet heten ze `=GEMIDDELDE(B2:B29)`, `=MEDIAAN(B2:B29)`, `=MODUS(B2:B29)`, `=MIN(…)` en `=MAX(…)`. Kijk eerst naar MIN en MAX. Staat er bij lichaamslengte een hoogste waarde van 1720, dan heeft iemand millimeters ingevuld, of een komma vergeten. **Schoon** je data voordat je rekent:
- lege cellen: weet je het niet, of is het nul?
- dubbele rijen: heeft iemand twee keer op Verzenden geklikt?
- eenheden: overal cm, of soms m?
- spelling: *Voetbal*, *voetbal* en *voetbal* met een spatie zijn voor de computer drie sporten.

## Het dollarteken als spijker
Je zet in E1 het btw-percentage. In C2 komt `=B2*$E$1`. Sleep je die omlaag, dan wordt B2 vanzelf B3, maar $E$1 zit vastgespijkerd. Zonder dollartekens schuift ook het percentage mee naar E2, en daar staat niets. Dan is alles ineens 0.

| Verwijzing | Wat staat vast? |
| B2 | niets |
| $B$2 | kolom en rij |
| B$2 | alleen de rij |

## Een grafiek die liegt zonder te jokken
!trend 0 5 20 ma:12 di:13 wo:13 do:15 vr:16 | Met een as vanaf 0 zie je: rustig aan omhoog.

Laat je de as bij 12 beginnen, dan lijkt dezelfde lijn een raket. De getallen kloppen, de indruk niet. Kijk dus eerst naar de as, dan pas naar de vorm.

## Waar komt het vandaan?
Vraag je op het schoolplein tijdens het voetballen wat de leukste sport is, dan weet je de uitslag al. Een steekproef moet lijken op de hele groep. Let ook op wie níét antwoordt.

## Onderzoek je eigen klas
Bedenk een vraag met een getal als antwoord, zoals reistijd in minuten. Verzamel twintig antwoorden zonder namen. Bereken gemiddelde en mediaan. Liggen ze ver uit elkaar? Zoek dan de uitschieter en leg uit wat er aan de hand is.
