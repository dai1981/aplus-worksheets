## Bygd av potenser
Et polynom har bare ledd axⁿ der n er 0, 1, 2 … √x og {1/x} er ikke med. Leddet med høyest grad bestemmer hvordan grafen ser ut *langt ute*.
| Grad | Koeffisient | Venstre ende | Høyre ende |
| odde | positiv | ned | opp |
| odde | negativ | opp | ned |
| par | positiv | opp | opp |
| par | negativ | ned | ned |
En tredjegradsfunksjon har alltid minst ett nullpunkt, for den må krysse aksen på veien.
!fn -3 4 -8 12 1 4 (x+2)*(x-1)*(x-3) | f(x) = (x + 2)(x − 1)(x − 3): nullpunktene leses rett av faktorene.
## Polynomdivisjon
Del 2x³ − 3x² − 11x + 6 på x − 3.
1. 2x³ : x = 2x². Gang tilbake, trekk fra: 3x² − 11x.
2. 3x² : x = 3x. Trekk fra: −2x + 6.
3. −2x : x = −2. Resten blir 0.
Svaret er 2x² + 3x − 2 = (2x − 1)(x + 2).
Mangler et ledd, skriv 0x² for å holde kolonnene.
## Restsetningen
Resten når f(x) deles på x − a, er f(a). Du kan altså *sjekke* om divisjonen går opp uten å utføre den: f(3) = 54 − 27 − 33 + 6 = 0.
::: Finn k
? x³ + kx² − 4x + 4 skal være delelig med x − 2.
f(2) = 8 + 4k − 8 + 4
4k + 4 = 0
= k er −1
:::
## Gjett smart
Er koeffisientene hele, må et helt nullpunkt gå opp i konstantleddet. For x³ − 7x + 6 prøver du ±1, ±2, ±3 og ±6. f(1) = 0. Del, og løs andregradslikningen.
## Dobbelt nullpunkt
(x − 2)² gir at grafen bare *rører* aksen i 2. (x − 2)³ krysser, men flater ut underveis.
## Hvor mange nullpunkter?
Et polynom av grad n har høyst n reelle nullpunkter. Det kan ha færre: x⁴ + 1 har ingen.
## Beregn uten potenser
2x³ − 3x² − 11x + 6 kan skrives ((2x − 3)x − 11)x + 6. Det heter Horners metode og krever bare tre multiplikasjoner. Skriv den som et program for hvilket som helst polynom. Tell operasjoner mot den vanlige måten for grad 10. Hvor mye spares når et dataspill gjør det en million ganger?
