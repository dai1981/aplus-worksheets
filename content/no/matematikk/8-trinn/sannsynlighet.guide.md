## Skriv utfallsrommet først
Kast to terninger. Det er 6 · 6 = 36 like sannsynlige par. Hvor mange gir summen 8? (2, 6), (3, 5), (4, 4), (5, 3), (6, 2): fem. P(sum 8) = {5/36}.
(3, 5) og (5, 3) er to *ulike* utfall. Tenk at én terning er rød og én er blå.
| Sum | 2 | 3 | 4 | 5 | 6 | 7 |
| Par | 1 | 2 | 3 | 4 | 5 | 6 |
Fra 7 går det nedover igjen: 5, 4, 3, 2, 1.
## Gange langs, legge sammen mellom
!tree pose(rød(rød,blå),blå(rød,blå)) | To trekk fra en pose.
Posen har 3 røde og 2 blå, og kula legges *ikke* tilbake.
- Rød, rød: {3/5} · {2/4} = {3/10}
- Rød, blå: {3/5} · {2/4} = {3/10}
- Blå, rød: {2/5} · {3/4} = {3/10}
- Blå, blå: {2/5} · {1/4} = {1/10}
Alle greinene blir 1 til sammen. Bruk det som kontroll. Én av hver farge: {3/10} + {3/10} = {3/5}.
## Det motsatte er ofte enklere
P(minst én blå) = 1 − P(rød, rød) = 1 − {3/10} = {7/10}.
## Teori mot forsøk
En tegnestift kan lande med spissen opp eller på skrå. Her finnes ingen symmetri å regne på. Da må du kaste mange ganger og bruke **relativ frekvens**. Etter 200 kast er 124 opp: sannsynligheten er omtrent 0,62.
::: Lykkehjulet på julemessa
? Hjulet har 20 felt. Ett gir 200 kr, tre gir 50 kr og resten ingenting. Det koster 25 kr å spille. Lønner det seg i lengden?
200 · 1 + 50 · 3 = 350 kr på 20 spill
350 : 20 = 17,50 kr per spill
= Nei, du taper i snitt 7,50 kr
:::
## Feilslutninger
- «Fem kron på rad, nå *må* det bli mynt.» Nei, mynten husker ikke.
- «Det blir regn eller ikke, altså 50 %.» Nei, to utfall er ikke alltid like sannsynlige.
## Bursdag på samme dag
Hvor mange må være i et rom før det er mer enn 50 % sjanse for at to har samme fødselsdag? Gjett. Undersøk så noen klasser og fotballtropper på rundt 23. Noter hvor mange som har et par. Læreren kan hjelpe med å forklare hvorfor tallet er så lite.
