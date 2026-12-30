## Porte i din hverdag
| Port | Eksempel |
| AND | mikroovnen: døren lukket *og* start trykket |
| OR | dørklokken: hoveddør *eller* bagdør |
| NOT | køleskabslampen: tændt, når kontakten *ikke* er trykket |
| XOR | trappelampen med en kontakt oppe og nede |
Prøv trappelampen: Skifter du én kontakt, skifter lyset. Skifter du begge, sker der intet.
!gate AND OR NOT | Symboler og sandhedstabeller.
## Byg en alarm
»Alarmen skal lyde, hvis den er slået til, og døren eller vinduet er åbent.«
::: Oversæt sætningen
? T = slået til, D = dør, V = vindue
Døren eller vinduet: D or V
Og slået til
= T and (D or V)
:::
Uden parentes ville Python læse `T and D or V` som (T and D) or V. Så lyder alarmen, hver gang vinduet er åbent, også når den er slukket. Parenteser er gratis, så brug dem.
```py
T, D, V = False, False, True
print(T and (D or V))
print(T and D or V)
---
False
True
```
## Hvor mange rækker?
To input giver 4, tre giver 8, fire giver 16. Det fordobles hver gang. Tæl binært fra 000 til 111, så glemmer du ingen rækker.
## »Ikke både … og«
»Ikke både is og kage« betyder »ikke is *eller* ikke kage«. not (A and B) er det samme som (not A) or (not B). Det hedder **De Morgans** regel. Lav tabellen, og kontrollér alle fire rækker.
## Leg med klassen
To elever er input og løfter armen for 1. En tredje er porten.
Den tredje siger højt, hvilken port hun er, og løfter armen, når resultatet er 1. Sæt så to porte efter hinanden, og lad resten af klassen gætte reglen.
## Fra port til computer
En AND og en XOR lægger to bit sammen: XOR giver summen, AND giver menten. Sæt nogle tusind sammen, og du har en lommeregner. Alt i en processor er i sidste ende de her få små idéer, brugt milliarder af gange.
