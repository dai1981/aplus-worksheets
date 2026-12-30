## Regler som du redan följer
”Du får åka om du är 140 cm och har bälte.” ”Rabatt för den som är under 18 eller student.” Det lilla ordet i mitten avgör allt. I vardagen är vi slarviga med och och eller, men en dator är det aldrig.

## Tre grindar i bild
!gate AND OR NOT | Insignalerna kommer från vänster, svaret går ut till höger.
| Grind | Minnesregel |
| AND | båda måste säga ja |
| OR | en räcker, två går också bra |
| XOR | precis en, inte båda |
| NOT | tvärtom |

## Eller betyder inte ”antingen eller”
Frågar kaféet ”mjölk eller socker?” kan du svara båda. OR fungerar så. Menar du ”välj en av dem” är det XOR. Trappans två strömbrytare är ett bra exempel: lampan byter läge varje gång du trycker på någon av dem, alltså lyser den när de står olika.

## Parenteser räddar villkoret
```py
alder = 12
langd = 150
forald = True
print(alder >= 15 or forald and langd >= 140)
print((alder >= 15 or forald) and langd >= 160)
---
True
False
```
Python räknar and före or, ungefär som gånger före plus. Skriv parenteser även när de inte behövs, så slipper läsaren fundera.

::: Fyll i en rad
? Vad blir NOT (A AND B) när A = 1 och B = 0?
A AND B: båda är inte 1, alltså 0.
NOT vänder: 1.
= 1
:::

## Vänd på en hel mening
Motsatsen till ”jag har nyckel och mobil” är inte ”jag har varken nyckel eller mobil”. Det räcker att en saknas. Regeln heter De Morgans lag: inte (A och B) är samma sak som inte A eller inte B.

## Addera med två grindar
!pic sed-halvadderare | Summan kommer från XOR och minnessiffran från AND.
Adderar du två bitar blir 1 och 1 lika med tio i binär form. Just då säger XOR 0 och AND 1. Kedjar man ihop många sådana kopplingar kan processorn addera stora tal.

## Bygg en regel för hemmet
Skriv en regel för när musiken får spelas högt, med minst ett och, ett eller och ett inte. Gör en sanningstabell med alla kombinationer. Hittar du ett läge där regeln blir orimlig?
