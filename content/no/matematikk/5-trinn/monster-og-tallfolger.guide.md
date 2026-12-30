## Bord på rekke
Rundt ett bord er det plass til 4. Setter du bord inntil hverandre, forsvinner noen plasser i midten.
| Bord | 1 | 2 | 3 | 4 |
| Plasser | 4 | 6 | 8 | 10 |
Hvorfor to nye hver gang? Fordi hvert nye bord gir én plass på hver langside. De to på endene er alltid der. For 20 bord: 20 · 2 + 2 = 42.
## To slags regler
- **Fra forrige til neste:** «legg til 2».
- **Rett fra nummeret:** «gang nummeret med 2, og legg til 2».
Den første er lett å se. Den andre er mye raskere når du skal langt fram.
!cells 4 6 8 10 ? noidx | Skrittet er 2, så regelen begynner med 2 · nummer.
## Finn det andre leddet
Følgen 5, 8, 11, 14 øker med 3. Tregangen er 3, 6, 9, 12. Alle tallene i følgen er 2 større. Regel: 3 · n + 2. Nummer 50: 152.
## Når det ikke er like skritt
| Følge | Skrittene |
| 1, 4, 9, 16, 25 | 3, 5, 7, 9 |
| 1, 3, 6, 10, 15 | 2, 3, 4, 5 |
| 3, 6, 12, 24 | doble |
| 1, 1, 2, 3, 5, 8 | summen av de to forrige |
Den øverste er kvadrattallene. Den nederste heter Fibonacci-følgen. Tell spiralene i en furukongle, så finner du ofte 8 og 13.
::: Gjerdet
? Et gjerde med 1 seksjon har 2 stolper. Hver ny seksjon trenger 1 stolpe til. Hvor mange stolper har 35 seksjoner?
Alltid én mer enn antall seksjoner.
= 36 stolper
:::
## La en løkke telle
```
tall = 5
gjenta 10 ganger
  skriv tall
  tall = tall + 3
```
Følg programmet med papir: Det skriver 5, 8, 11 … Hva må du endre for å få 100, 95, 90?
## Test regelen
En regel må stemme for *alle* figurene du kjenner. Prøv den på nummer 1, 2 og 3 før du stoler på den for nummer 50.
## Fliser rundt et bed
Tegn et kvadratisk bed på 1 · 1, 2 · 2 og 3 · 3 ruter. Legg fliser rundt hele kanten. Hvor mange trengs? 8, 12, 16 … Finn regelen for et bed på 10 · 10, og forklar hvor de fire hjørnene gjemmer seg i formelen.
