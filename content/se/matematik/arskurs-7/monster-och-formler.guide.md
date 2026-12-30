## Differensen är lutningen
5, 8, 11, 14. Differensen 3 står framför n. Sedan jämför du 3n med talföljden och justerar.
|n|1|2|3|4|
|3n|3|6|9|12|
|talet|5|8|11|14|
|skillnad|2|2|2|2|

Skillnaden är densamma i varje kolumn. Då vet du att 3n + 2 håller.
## Avtagande talföljder
50, 46, 42, 38. Differensen är −4. −4 · 1 = −4, och vi behöver 50: lägg till 54. Formeln är 54 − 4n. När blir talet noll? 4n = 54 ger 13,5. Alltså aldrig exakt noll: tal 13 är 2 och tal 14 är −2.
## Figurer som växer i ytan
!rects 1x1 2x2 3x3 4x4 | Rutorna är 1, 4, 9, 16. Kanten växer jämnt, ytan gör det inte.

Lägg en ram runt en n × n-kvadrat. Ramen har 4n + 4 rutor. För n = 1: 8 rutor runt en. För n = 5: 24. Härled den själv: fyra sidor med n rutor och fyra hörn.
## Två uttryck, samma figur
Någon räknar ramen som (n + 2)² − n². Det är hela den stora kvadraten minus den lilla. Sätt in n = 5: 49 − 25 = 24. Olika sätt att se ger olika formler, men de måste ge samma tal.
::: Vilken plats?
? På vilken plats i talföljden 7n − 3 finns talet 200?
7n = 203
= n = 29
:::
## Bevisa att något inte finns
Finns 100 i talföljden 7n − 3? Då skulle 7n vara 103. 103 delat med 7 går inte jämnt. Talet finns inte. Det är ett riktigt litet bevis.
## Läs formler från verkligheten
En barrskog planteras med 2 400 träd och 150 dör varje år: 2 400 − 150n. Vad betyder n = 0? Hur länge kan modellen vara rimlig? Efter 16 år vore alla borta, men så går det sällan i en skog.
## Mönster i kod
```
for n in range(1, 6):
    print(3*n + 2)
```
Programmet skriver fem tal. Vilka? Ändra koden så att den skriver 50, 46, 42 och framåt. Vad händer om du byter 6 mot 101?
