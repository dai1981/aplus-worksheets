## Een recept met een lege plek
In een pannenkoekenrestaurant hangt één recept: “beslag voor … personen”. De kok vult een getal in en weet hoeveel meel hij nodig heeft. Niemand schrijft voor elke tafel een nieuw recept. Zo is een **functie**: één keer opschrijven, elke keer een ander getal invullen.
!pic nld-functie | De parameters zijn de lege plekken, de argumenten vullen ze op.

```py
def meel(personen):
    return personen * 60

print(meel(4))
print(meel(28))
---
240
1680
```

## def is opschrijven, niet uitvoeren
Python leest de regel met def, onthoudt de naam en loopt door. Pas bij `meel(4)` springt hij naar binnen, rekent, en komt met 240 terug op precies dezelfde plek.
!flow meel(4) ; personen is 4 ; 4 × 60 ; 240 terug | De hele aanroep wordt vervangen door de uitkomst.

## return en print zijn geen tweeling

| | return | print |
| wat doet het? | geeft de waarde aan het programma | toont iets op het scherm |
| kun je ermee doorrekenen? | ja | nee |
| stopt de functie? | ja, meteen | nee |

`meel(4) + 100` werkt alleen omdat er return staat. Zonder return krijg je None terug, en None + 100 geeft een foutmelding.

## Wat binnen is, blijft binnen
```py
def verhoog(x):
    x = x + 1
    return x

n = 5
verhoog(n)
print(n)
n = verhoog(n)
print(n)
---
5
6
```
De x binnen de functie is een eigen, tijdelijke variabele. Buiten verandert er pas iets als je de uitkomst opvangt met `n = …`.

## Functies in elkaar steken
::: Van binnen naar buiten
? def dubbel(x): return 2 * x en def min3(x): return x - 3. Bereken dubbel(min3(10)) en min3(dubbel(10)).
Eerst de binnenste: min3(10) = 7, dan dubbel(7) = 14.
Andersom: dubbel(10) = 20, dan min3(20) = 17.
= 14 en 17. De volgorde maakt uit.
:::

## Een goede functie herken je zo
- De naam is een werkwoord of zegt wat eruit komt: `is_schrikkeljaar`, `totaalprijs`.
- Ze doet één ding. Heb je “en” nodig om haar uit te leggen, splits haar dan.
- Alles wat ze nodig heeft, komt binnen als parameter.
- Je kunt haar los testen met een waarde waarvan je de uitkomst kent.

## Lenen van een ander
Je hoeft niet alles zelf te schrijven. Een **module** is een doos vol functies.
```py
import math
print(math.sqrt(81))
print(math.ceil(28 / 5))
---
9.0
6
```
ceil rondt naar boven af: voor 28 leerlingen in busjes van vijf heb je 6 busjes nodig, ook al is het laatste niet vol.

## Schrijf een korting
Maak een functie `korting(prijs, leeftijd)`: onder de 12 jaar half geld, vanaf 65 jaar 10% eraf, anders de volle prijs. Test met 11, 12, 64 en 65. Waarom juist die vier? Omdat fouten graag precies op de grens zitten.
