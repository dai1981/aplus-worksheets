## Öarna och färjorna
!pic sed-farjor | Fem öar och färjelinjerna mellan dem.
Kartan över en skärgård är full av grund, fyrar och stränder. För den som ska planera en resa räcker det att veta vilka öar som hänger ihop och hur lång tid det tar. Prickar och streck: då har du en graf.

## Kontrollräkna med grader
Varje kant har två ändar. Lägger du ihop alla noders grader får du därför alltid dubbelt så mycket som antalet kanter.

::: Stämmer ritningen?
? Fem noder har graderna 2, 2, 3, 2 och 1. Hur många kanter finns det?
2 + 2 + 3 + 2 + 1 = 10
10 : 2 = 5
= Fem kanter. Hade summan blivit udda vore något felräknat.
:::

## Samma graf, olika teckningar
!net A=40,40 B=180,40 C=110,110 D=250,110 A-B A-C B-C C-D 300x150 | Flytta noderna hur du vill. Så länge samma par hänger ihop är grafen densamma.

| | A | B | C | D |
| A | 0 | 1 | 1 | 0 |
| B | 1 | 0 | 1 | 0 |
| C | 1 | 1 | 0 | 1 |
| D | 0 | 0 | 1 | 0 |
Så kan en dator lagra den: en etta där det finns en kant. Tabellen är spegelvänd kring diagonalen eftersom kanterna går åt båda håll.

## Ringar på vattnet
Bredden-först-sökning sprider sig som ringar från en sten. Start är ring 0, grannarna är ring 1, deras nya grannar ring 2. Numret på ringen är det minsta antalet kanter dit.

| Från A | Ring |
| A | 0 |
| B och C | 1 |
| D | 2 |

## Kortast är inte alltid minst antal byten
Med vikter kan en omväg vara snabbare. Går den direkta färjan på 50 minuter men två korta turer på 15 och 20, vinner omvägen med en kvart. Fråga alltid: ska jag räkna kanter eller lägga ihop vikter?

## Gå längs varje bro precis en gång
Går det att rita figuren utan att lyfta pennan? Ja, om högst två noder har udda grad. I figuren ovan har C grad 3 och D grad 1, så det går, men bara om du börjar i den ena och slutar i den andra. Prova!

## Din egen graf
Rita ditt hem som en graf: rum är noder och dörrar är kanter. Vilket rum har högst grad? Kan du gå genom varje dörr exakt en gång?
