## Hitta formeln på tre rader
Talföljden är 7, 11, 15, 19.
1. Ökningen är 4. Skriv 4n.
2. Sätt in n = 1: det blir 4, men vi ska ha 7.
3. Lägg till 3. Formeln är 4n + 3.

Kontrollera på fjärde talet: 4 × 4 + 3 = 19. Rätt.
## När startar vi räkna?
Antalet **hopp** till figur 20 är 19. Räknar du 7 + 19 × 4 = 83 får du samma som formeln: 4 × 20 + 3 = 83. Räknar du med 20 hopp blir det ett för mycket.

!hopp 7 +4 +4 +4 | Fyra tal men bara tre hopp emellan.
## Två formler, samma mönster
Ett bord med plats för fyra. Ställ n bord i rad: två platser per bord och två på kortändarna, 2n + 2. En annan räknar 4 på första bordet och 2 för varje nytt: 4 + 2(n − 1). Sätt in n = 6. Båda ger 14.
## Mönster som inte är jämna steg
|n|1|2|3|4|5|
|n²|1|4|9|16|25|
|2 gånger varje gång|2|4|8|16|32|
|triangeltal|1|3|6|10|15|

På alla rader ändras ökningen. Då räcker inte en formel av typen 4n + 3.
## Baklänges i formeln
::: Vilken figur?
? En figur med 4n + 3 stickor är byggd av 103 stickor. Vilket nummer har den?
4n = 100
= figur 25
:::

Finns det en figur med 90 stickor? 4n skulle vara 87. Det går inte jämnt ut, alltså nej.
## Programmera ett mönster
```
sätt tal till 7
upprepa 10 gånger
  säg tal
  ändra tal med 4
```
Programmet säger 7, 11, 15 och så vidare. Vilket är det tionde talet? Räkna med formeln: 43. Vad ändrar du om varje tal ska dubblas?
## Varning för snabba slutsatser
1, 2, 4 … Nästa är 8? Eller 7, om ökningen är 1, 2, 3? Tre tal räcker inte för att vara säker. Därför behöver man veta **hur** mönstret byggs.
## Stolar i aulan
Rita en aula där varje rad har två stolar fler än den framför. Bestäm hur många första raden har. Skriv formeln och räkna ut hur många som får plats på 12 rader.
