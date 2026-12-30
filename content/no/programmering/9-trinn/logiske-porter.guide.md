## Setninger som bare er ja eller nei
«Jeg går ut hvis det er sol *og* jeg er ferdig med leksene.» Begge må være sanne. «Jeg tar jakke hvis det regner *eller* blåser.» Én holder, begge er også greit.
!gate AND OR NOT | Tre porter er nok til å bygge alle de andre.
| A | B | AND | OR | XOR | NAND |
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 |
Lysbryteren øverst og nederst i trappa er XOR: Å vippe *hvilken som helst* av dem endrer lyset.
## Skiheisen
```py
port_lukket = True
vind = 14
nodstopp = False
print(port_lukket and vind < 18 and not nodstopp)
---
True
```
I sikkerhetssystemer er alle vilkårene bundet med AND. Ett nei stopper alt.
## Ikke-regelen
«Ikke (A og B)» er det samme som «ikke A eller ikke B». Det kalles De Morgans lov. Sier læreren «dere har ikke gjort *både* lesing og skriving», kan én av dem være gjort.
```py
for a in (0, 1):
    for b in (0, 1):
        print(a, b, (not (a and b)) == ((not a) or (not b)))
---
0 0 True
0 1 True
1 0 True
1 1 True
```
## Feil mange gjør i Python
`if svar == "ja" or "j":` er *alltid* sant, for teksten "j" regnes som sann. Skriv `if svar == "ja" or svar == "j":`.
## Fra porter til pluss
Å legge sammen to biter: Summen er XOR, og mente er AND. Kobler du åtte slike etter hverandre, kan maskinen addere byte. En prosessor har milliarder av porter, men ingen magi.
Antall rader i sannhetstabellen er 2ⁿ. Fire innganger gir 16.
## Sikring i dørlåsen
En bank vil at hvelvet åpnes når minst to av tre ansatte snur nøkkelen. Skriv vilkåret med A, B og C. Lag sannhetstabellen, og test med et program. Tegn så kretsen med porter. Hvor mange trenger du, og klarer noen i klassen det med færre?
