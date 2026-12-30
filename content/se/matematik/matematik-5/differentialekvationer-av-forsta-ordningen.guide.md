## Den obekanta är en funktion
I y′ + 2y = 6 söker vi inte ett tal utan alla funktioner y(x) som gör ekvationen sann för **varje** x. Pröva y = 3: y′ = 0 och 0 + 6 = 6. Den duger, men det finns fler.
## Homogen plus partikulär
Den homogena y′ + ay = 0 har lösningen y = Ce⁻ᵃˣ. Varför inga andra? Sätt z = y · eᵃˣ. Då är z′ = (y′ + ay)eᵃˣ = 0, alltså är z konstant. Klart.

Lägg till **en** lösning till hela ekvationen. Skillnaden mellan två lösningar uppfyller ju den homogena.

y′ + 2y = 6 ger y = Ce^(−2x) + 3.

!fn 0 3 0 7 1 1 3+3*exp(-2*x) 3-3*exp(-2*x) 3+0*x | Oavsett start dras lösningarna mot y = 3.
|Högerled|Ansats för partikulärlösning|
|konstant|y = A|
|4x + 1|y = Ax + B|
|e³ˣ|y = Ae³ˣ|
|sin 2x|y = A sin 2x + B cos 2x|
::: Med begynnelsevillkor
? Lös y′ − 3y = 6x, y(0) = 1.
Ansats Ax + B: A − 3Ax − 3B = 6x ger A = −2 och B = −{2/3}
y = Ce³ˣ − 2x − {2/3}
1 = C − {2/3}
= y = {5/3}e³ˣ − 2x − {2/3}
:::
Sätt in villkoret i den **allmänna** lösningen, inte i den homogena.
## När ansatsen krockar
y′ − 2y = e²ˣ. Ansatsen Ae²ˣ ger 0 i vänsterledet. Multiplicera med x: Axe²ˣ, och A = 1. Det händer när högerledet redan löser den homogena ekvationen.
## Separabla ekvationer
{dy/dx} = xy. Samla: {dy/y} = x dx. Integrera: ln|y| = {x²//2} + C, alltså y = De^(x²/2). Konstanten ska in **när** du integrerar, inte efteråt.
## Riktningsfält
I varje punkt säger y′ = f(x, y) vilken lutning lösningen ska ha. Rita korta streck i ett rutnät för y′ = x − y. Följ dem med pennan från (0, 2). Eulers metod gör samma sak med räkning: nytt y = gammalt y + h · y′. Ta fyra steg med h = 0,5 och jämför med din kurva.
## Sätt in och kontrollera
Lösningen går alltid att pröva. Derivera ditt svar, stoppa in y och y′ i ekvationen och se att leden blir lika för alla x. Kontrollera villkoret separat. Du behöver aldrig undra om svaret är rätt, och på ett prov är det väl använda minuter.
