## Een storm op papier
Toen Nederland de Deltawerken plande, bouwden ingenieurs in het Waterloopbos bij Marknesse havens en dijken op schaal na. Echte golven rolden er over dammetjes die je zo kon overstappen. Nu gebeurt veel van dat rekenen met de computer. Het idee is gelijk gebleven: test op een **model**, want een echte stormvloed kun je niet bestellen.

## Wat neem je mee?
Je wilt weten of een sloot overloopt bij een flinke bui.
!pic nld-polder | Alles wat het water niet verandert, laat je weg.

| Wel in het model | Niet in het model |
| regen per uur | kleur van het gras |
| wat het gemaal kan wegpompen | naam van de boer |
| hoeveel er in de sloot past | aantal eenden |

De getallen die je zelf kiest heten **parameters**. Wat er per stap verandert, zoals het peil, is de **toestand**.

## Reken in stapjes
```py
water = 100
for uur in range(1, 6):
    water = water + 40 - 25
    if water > 160:
        print("te hoog in uur", uur)
print(water)
---
te hoog in uur 5
175
```
Elk uur komt er netto 15 bij. Verander je de pomp naar 40, dan blijft het peil gelijk. Zo probeer je in een minuut tien pompen uit, zonder er een te kopen.

## Optellen of vermenigvuldigen?

| Week | elke week 50 erbij | elke week 2 keer zo veel |
| 0 | 50 | 50 |
| 1 | 100 | 100 |
| 2 | 150 | 200 |
| 3 | 200 | 400 |
| 6 | 350 | 3200 |

In het begin lijken ze op elkaar. Daarom schatten mensen exponentiële groei bijna altijd te laag in.

::: De vijver met kroos
? Kroos verdubbelt elke dag. Na 20 dagen is de vijver vol. Wanneer was hij half vol?
Een dag eerder was het de helft.
= Op dag 19. En op dag 18 was er nog maar een kwart bedekt.
:::

## Groei met een grens
Echte konijnen in een duin blijven niet verdubbelen: er is te weinig gras, en er zijn vossen. Een beter model remt af naarmate het voller wordt. Een model wordt vaak beter door één ding toe te voegen dat er echt toe doet, niet door alles toe te voegen.

## Toeval erbij
Het weer van volgende week kun je niet precies weten. Het KNMI rekent daarom vele keren, elke keer met een iets andere begintoestand. Komt er in 30 van de 50 berekeningen regen uit, dan is de kans 60%. Zo zie je meteen hoe zeker het model is.

## Geloof het niet zomaar
Vergelijk de uitkomst met een echte meting die je níét gebruikt hebt om het model te maken. Klopt het niet? Zoek de aanname die niet klopt. Een grafiek met drie cijfers achter de komma lijkt precies, maar wordt nooit beter dan de schattingen die je erin stopt.

## Simuleer een griepgolf
Zet twintig muntjes neer: kop is gezond, munt is ziek. Begin met één zieke. Per ronde kiest elke zieke met een dobbelsteen: bij 4, 5 of 6 steekt hij één gezonde aan. Na twee rondes is hij beter en doet niet meer mee. Teken het aantal zieken per ronde. Doe het drie keer. Hoe verschillend zijn de grafieken?
