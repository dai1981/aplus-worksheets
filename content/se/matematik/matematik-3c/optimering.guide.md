## Fem steg från text till svar
1. Rita och namnge.
2. Skriv målfunktionen, det som ska bli störst eller minst.
3. Använd villkoret för att få **en** variabel.
4. Bestäm definitionsmängden.
5. Derivera, lös, kontrollera ändarna och svara på frågan.

Steg 4 glöms oftast, och det är där orimliga svar smiter in.
## Lådan utan lock
Ur en skiva 30 cm × 30 cm klipps kvadrater med sidan x. V(x) = x(30 − 2x)² = 4x³ − 120x² + 900x för 0 < x < 15. V′(x) = 12x² − 240x + 900 = 12(x − 5)(x − 15). x = 15 ger ingen låda. x = 5 ger V = 2 000 cm³.

!fn 0 15 0 2200 5 500 x*(30-2*x)**2 .,5,2000 | Volymen som funktion av x.
::: Konservburken
? En cylindrisk burk med lock ska rymma 500 cm³. Vilken radie ger minst plåt?
h = {500//πr²}
A(r) = 2πr² + {1 000//r}
A′(r) = 4πr − {1 000//r²} = 0
r³ = {250//π}
≈ 4,3 cm, och höjden 8,6 cm
:::
Höjden är lika med diametern. De flesta burkar i affären är smalare. Varför?
## Bevisa att det är ett minimum
A″(r) = 4π + {2 000//r³} är positiv för alla r > 0. Kurvan böjer uppåt överallt, så den enda stationära punkten är det globala minimet. En rad räcker, men den ska finnas med.
|Fråga|Målfunktion|
|kortaste väg|sträcka eller tid|
|billigast|kostnad|
|starkast balk|bredd · höjd²|
|störst vinst|intäkt − kostnad|
## Förenkla målet
Minsta avstånd från (0, 3) till y = x². Avståndet är √(x² + (x² − 3)²). Minimera uttrycket **under** roten i stället. x⁴ − 5x² + 9 ger 4x³ − 10x = 0 och x = ±√2,5. x = 0 är ett lokalt maximum.
## Livräddaren
Hon springer 6 m/s på sand och simmar 1,5 m/s. Den drunknande är 30 m ut och 80 m bort längs stranden. Ställ upp tiden som funktion av var hon hoppar i. Lös med digitalt verktyg. Varför är varken raka vägen eller den kortaste simturen bäst?
