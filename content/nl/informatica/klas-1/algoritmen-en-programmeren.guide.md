## De kassa van het pontje
Een pontje over de rivier kost € 1 voor een voetganger en € 2 met fiets. Kinderen tot 4 jaar mogen gratis mee. Een kassa die dat zelf kan, heeft drie bouwstenen nodig. Meer zijn er niet, ook niet in een grote game.

| Bouwsteen | Op het pontje |
| volgorde | eerst vragen, dan rekenen, dan tonen |
| keuze | met of zonder fiets? |
| herhaling | voor elke volgende reiziger opnieuw |

## Eerst tekenen, dan typen
!tree Jonger_dan_4?(gratis,Fiets_mee?(€_2,€_1)) yn | Elke vraag heeft precies twee antwoorden.

## Python kiest één tak
Bij if, elif en else loopt Python van boven naar beneden. Zodra een voorwaarde klopt, voert hij dat blok uit en slaat de rest over.
```py n
leeftijd = 3
fiets = True
if leeftijd < 4:
    print("gratis")
elif fiets:
    print("2 euro")
else:
    print("1 euro")
---
gratis
```
De peuter heeft een fietsje, maar betaalt toch niets: regel 3 klopte al. Draai je de eerste twee vragen om, dan moet hij € 2 betalen. De volgorde van je vragen maakt dus uit.

## Inspringen is geen versiering
De vier spaties aan het begin van een regel horen bij het programma. Ze zeggen: deze regel hoort bij de if of de lus erboven.
```py
for i in range(3):
    print("tuut")
print("vertrek")
---
tuut
tuut
tuut
vertrek
```
Zet je vier spaties voor de laatste regel, dan roept de schipper drie keer “vertrek”.

## for als je het aantal weet, while als je wacht
```py
plaatsen = 12
groepen = 0
while plaatsen >= 5:
    plaatsen = plaatsen - 5
    groepen = groepen + 1
print(groepen, plaatsen)
---
2 2
```
Volg de variabelen in een tabel, dat heet **tracen**.

| Ronde | plaatsen | groepen |
| begin | 12 | 0 |
| 1 | 7 | 1 |
| 2 | 2 | 2 |

Na ronde 2 is 2 >= 5 niet waar, dus de lus stopt. Vergeet je de regel die plaatsen kleiner maakt, dan stopt hij nooit.

## Tel met range
::: Welke getallen?
? Wat krijgt i in range(2, 11, 3)?
Begin bij 2, met stappen van 3: 2, 5, 8, 11.
Het eindgetal 11 doet niet mee.
= 2, 5 en 8
:::

De stappen heten hier 3. Zonder derde getal is de stap 1, zonder eerste getal begin je bij 0.

## Maak het af
Breid de kassa uit: op zondag kost alles het dubbele, behalve voor peuters. Teken eerst waar de nieuwe ruit komt. Test met drie reizigers: een peuter, een wandelaar en iemand met een fiets op zondag. Klopt één van de drie niet, dan staat je vraag op de verkeerde plek.
