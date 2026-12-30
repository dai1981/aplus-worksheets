## Från sekant till tangent
Genomsnittlig lutning kräver två punkter. Vi vill ha lutningen i **en**. Låt den andra glida närmare.

!fn -1 3 -4 9 1 1 x*x 3*x-2 2*x-1 .,1,1 .,2,4 | Sekanten genom (1, 1) och (2, 4) har lutningen 3. När den andra punkten glider mot den första blir den tangenten med lutningen 2.

f′(a) = lim {f(a + h) − f(a)//h} när h → 0.
## Räkna steg för steg
f(x) = x² i punkten x = 3.
1. f(3 + h) = 9 + 6h + h²
2. Dra bort f(3): 6h + h²
3. Dela med h: 6 + h
4. Låt h → 0: **6**

Du får inte sätta h = 0 före steg 3. Då står det {0/0}.
## Hela funktionen på en gång
Byt 3 mot x. {(x + h)² − x²//h} = 2x + h → 2x. Nu vet vi lutningen i varje punkt: f′(x) = 2x. Samma arbete med x³ ger 3x² + 3xh + h² → 3x². Och {1/x} ger −{1//x(x + h)} → −{1//x²}.
|Symbol|Läses|
|f(3)|höjden vid 3|
|f′(3)|lutningen vid 3|
|{dy/dx}|y deriverat med avseende på x|
## Derivatan har enhet
s(t) i meter och t i sekunder ger s′(t) i m/s. T(t) i °C och t i minuter ger °C per minut. T′(10) = −1,5 betyder att det just vid tio minuter svalnar 1,5 grader i minuten.
::: Numerisk derivata
? Uppskatta f′(2) när f(x) = 2ˣ med h = 0,01 åt båda håll.
{2^2,01 − 2^1,99//0,02}
{4,02782 − 3,97237//0,02}
≈ 2,77
:::
Central differens är bättre än att bara gå åt ett håll, för felen tar nästan ut varandra.
## När derivatan saknas
|x| har en spets i noll: lutningen −1 från vänster och 1 från höger. En lodrät tangent, ett hopp eller ett hål ger inte heller någon derivata.
## Sträcka på en backe
Filma en boll som rullar nerför en ränna bredvid ett måttband. Läs av läget var tiondels sekund. Räkna ändringskvoter för allt kortare intervall runt en tidpunkt. Vilket värde verkar de gå mot, och när börjar mätfelen dominera?
## Två frågor att hålla isär
Medelfarten på en resa är en ändringskvot. Hastighetsmätarens siffra är en derivata. Du kan ha medelfarten 70 km/h utan att någon gång ha kört längre stunder i just 70, men någon gång måste mätaren ha visat det.
