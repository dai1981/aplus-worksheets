## Een teller die terugdraait
Een oude kilometerteller staat op 00000. Rijd je een kilometer achteruit, dan springt hij op 99999. Je kunt 99999 dus lezen als −1. Met die gedachte slaan computers negatieve getallen op. In acht bits is 0 − 1 gelijk aan 11111111.<!--wrong-->
!bits 11111111 | Met tekenbit is dit −1, zonder tekenbit 255. De bits zijn gelijk, de afspraak verschilt.

## De linkerbit is negatief geld
Je hoeft niet om te keren om zo’n getal te lezen. Geef de voorste bit gewoon het gewicht −128. De rest telt normaal.

| −128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 | is |
| 1 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | −12 |
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 12 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −128 |

::: Reken na
? Welk getal is 11110100?
−128 + 64 + 32 + 16 + 4 = −12.
= −12
:::

Hieruit zie je meteen waarom het bereik scheef is. Het laagste is −128, het hoogste is alles behalve de voorste bit: 127. De nul neemt een plaats in aan de positieve kant.

## Waarom juist zo?
Je zou ook gewoon een bit als minteken kunnen gebruiken. Dan heb je +0 en −0, en heeft de processor een aparte schakeling voor aftrekken nodig. Met two’s complement is aftrekken hetzelfde als optellen: 9 − 5 wordt 9 + (−5).

| | bits |
| 9 | 00001001 |
| −5 | 11111011 |
| samen | 1 00000100 |

De negende bit valt eraf en er blijft 00000100 over: 4.

## Snel een minteken zetten
Ga van rechts naar links. Neem alles over tot en met de eerste 1. Keer daarna alles om. Voor 01101000 (104): neem 1000 over en keer 0110 om tot 1001. Samen 10011000. Controle: −128 + 16 + 8 = −104.

## Overflow herken je aan het teken
Tel je 100 en 50 op in acht bits, dan komt er −106 uit. Twee positieve getallen die samen iets negatiefs geven: dat kan niet, dus er is overflow. Bij een positief en een negatief getal samen kan het nooit misgaan.

In 1996 ging de eerste Ariane 5-raket 37 seconden na de lancering verloren doordat een groot getal in 16 bits moest passen. En in 2038 raakt de teller vol van systemen die de seconden sinds 1970 nog in 32 bits bewaren.

## Python doet niet mee
```py
x = -12
print(x & 255)
print(format(x & 255, "08b"))
print(2 ** 100)
---
244
11110100
1267650600228229401496703205376
```
Python maakt getallen zo groot als nodig. Met `& 255` houd je alleen de laatste acht bits over, en zie je het patroon.

## Speel processor
Trek met z’n tweeën een getal van −60 tot 60. Schrijf ze allebei in acht bits, tel ze op en lees het antwoord terug. Controleer met een rekenmachine. Zoek daarna twee getallen die wél overflow geven.
