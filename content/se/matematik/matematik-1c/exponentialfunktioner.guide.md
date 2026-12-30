## C och a har var sitt jobb
y = C · aˣ. När x = 0 är y = C, startvärdet. a är vad du multiplicerar med för varje steg i x.

!fn -2 5 0 26 1 5 3*2**x 20*0.6**x | En växande (a = 2, start 3) och en avtagande (a = 0,6, start 20).

Ingen av kurvorna når x-axeln. Den är en asymptot.
|a|Beteende|Procent per steg|
|1,08|växer|+8 %|
|1|konstant|0 %|
|0,93|avtar|−7 %|
|3|växer|+200 %|
## Från två punkter till formel
(2, 45) och (5, 1 215). Dela: 1 215 : 45 = 27 på tre steg, så a³ = 27 och a = 3. Sätt in: 45 = C · 9 ger C = 5. y = 5 · 3ˣ. När x = 0 inte är givet är alltså **kvoten** första draget.
## Byta tidsenhet
En bakteriekultur fördubblas var tredje timme: y = C · 2^{t/3} med t i timmar. Per timme är faktorn 2^{1/3} ≈ 1,26, alltså 26 %. Per dygn 2⁸ = 256. Samma process, tre beskrivningar.
::: Halveringstid
? Ett läkemedel har halveringstiden 6 h. En patient får 400 mg. Hur mycket finns kvar efter 15 h?
Antal halveringar: 15 : 6 = 2,5
400 · 0,5^2,5
≈ 71 mg
:::
## Linjär, potens eller exponentiell?
- y = 2x: konstant skillnad
- y = 2ˣ: konstant kvot
- y = x²: varken eller

Vid x = 10 är värdena 20, 1 024 och 100. Vid x = 20 är de 40, över en miljon och 400. Exponentialfunktionen vinner till slut mot varje potens.
## Lös grafiskt
När är 20 · 0,6ˣ = 5? Exakt lösning kräver logaritmer, som kommer i nivå 2c. Tills dess: rita kurvan och linjen y = 5 och läs av, eller använd räknarens lösare. x ≈ 2,7.
## Kaffets temperatur
Mät temperaturen på en kopp te var femte minut. Dra bort rumstemperaturen från varje värde och räkna kvoterna. Är de nästan lika är det **skillnaden** mot rummet som avtar exponentiellt. Skriv modellen och förutsäg när teet är 40 °C.
