## Bokstav först, siffra sedan
En ruta på kartan får namn av kolumnen och raden: C4. Alla menar samma ruta.

!orterkarta 6x5 skola:B2 bibliotek:E4 B2>E2>E4 | Från skolan till biblioteket: tre rutor åt höger och två uppåt.
## Program med svängar
En robot som har en framsida behöver andra ord. Den kan bara gå framåt och vända.
```
gå 3 steg
vänd vänster
gå 2 steg
```
Samma väg som ovan, om roboten börjar med att titta åt höger.
## Ordningen avgör
Byt plats på första och sista raden: gå 2, vänd vänster, gå 3. Då hamnar roboten i en helt annan ruta. Prova på rutat papper. Alla steg är rätta, men i fel ordning.
## Upprepa sparar rader
En kvadrat är fyra likadana delar: gå och vänd.
```
upprepa 4 gånger
  gå 2 steg
  vänd höger
```
Utan upprepningen behövs åtta rader.
## Felsök som en programmerare
- Läs en rad i taget.
- Flytta en pjäs på kartan för varje rad.
- Stanna vid den första raden där pjäsen hamnar fel.
- Ändra bara **en** sak och prova igen.
::: Vilken rad är fel?
? Roboten i A1 tittar åt höger och ska till C2. Programmet är: gå 2, vänd höger, gå 1.
Efter första raden: C1. Vänd höger betyder nedåt.
= Rad två ska vara vänd vänster
:::
## Säg var något är
”Den ligger där borta” räcker inte. ”Den ligger mellan soffan och bokhyllan, bakom den gröna korgen” räcker. Två lägesord är ofta bättre än ett.
## Vik ett plan på instruktion
Skriv instruktioner för att vika ett pappersplan. Låt någon som inte ser dig följa dem. Vilken rad behövde du skriva om?
