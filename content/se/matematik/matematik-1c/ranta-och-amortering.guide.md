## Två sätt att betala tillbaka
Rak amortering: samma del av skulden varje gång, räntan krymper, betalningen blir mindre och mindre. Annuitet: samma **totala** belopp varje gång, först mest ränta och sedan mest amortering.
|År|Skuld|Amortering|Ränta 5 %|Betalar|
|1|100 000|10 000|5 000|15 000|
|2|90 000|10 000|4 500|14 500|
|3|80 000|10 000|4 000|14 000|
|10|10 000|10 000|500|10 500|
## Räntesumman på en rad
Räntorna 5 000, 4 500, … , 500 är tio tal med jämna steg. Medelvärdet är 2 750, summan 27 500 kr. En aritmetisk summa gör att du slipper addera tio rader.
## Kalkylarket tar över
```
A2: 100000
B2: 10000
C2: =A2*0,05
D2: =B2+C2
A3: =A2-B2
```
Dra ner raderna. Ändra räntan i **en** cell i stället för i varje rad genom att låsa den: `$F$1`. Vad händer med totalkostnaden om räntan går från 5 % till 7 %?
## Effektiv ränta
2 % i månaden låter lite. Per år: 1,02¹² ≈ 1,268, alltså 26,8 %, inte 24. Avgifter tillkommer. Lagen kräver att kreditgivare anger den effektiva räntan just för att lån ska gå att jämföra.
::: Månadssparande
? Du sätter in 500 kr i början av varje månad med 0,3 % månadsränta. Hur mycket finns efter tre månader?
500 · (1,003³ + 1,003² + 1,003)
500 · 3,018
≈ 1 509 kr
:::
## Ränteavdrag, skatt och inflation
Ett sparkontos vinst minskas av skatt, och pengarnas värde av inflation. 3 % ränta, 30 % skatt på räntan och 2 % inflation: 1,021 : 1,02 ≈ 1,001. Nästan inget kvar i köpkraft. Räkna alltid med alla tre innan du jubilerar.
## Kosta på sig en budget
Gör en månadsbudget för en student som just flyttat hemifrån. Slå upp aktuella siffror för studiemedel och hyra. Lägg in en oväntad utgiftspost på 3 000 kr. Jämför två lösningar: spara 250 kr i månaden i ett år, eller låna. Vad blir skillnaden i kronor?
