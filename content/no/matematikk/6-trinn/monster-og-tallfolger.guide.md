## Figurtall
Legg knapper i trekant: 1, 3, 6, 10. Trekanttallene vokser med ett mer for hver rad. Legg to like trekanter inntil hverandre, så får du nesten et kvadrat, et rektangel på n ganger (n + 1).
Derfor er trekanttall nummer n lik n · (n + 1) : 2. Nummer 10: 10 · 11 : 2 = 55.
| Nummer | 1 | 2 | 3 | 4 | 5 |
| Trekanttall | 1 | 3 | 6 | 10 | 15 |
| Kvadrattall | 1 | 4 | 9 | 16 | 25 |
Legg sammen to trekanttall som er naboer: 6 + 10 = 16. Alltid et kvadrattall! Kan du vise hvorfor med knapper?
## Skriv formelen
Følgen 7, 11, 15, 19 øker med 4. Da begynner formelen med 4n. For n = 1 gir 4n bare 4, og vi trenger 7. Legg til 3: **4n + 3**. Prøv n = 4: 19. Stemmer.
## To like svar kan se ulike ut
Fyrstikker til n kvadrater på rekke:
- «Fire til det første, tre til hvert nytt»: 4 + 3 · (n − 1)
- «Én først, og så tre for hvert kvadrat»: 1 + 3n
Begge gir 31 for n = 10. Ulike øyne gir ulike formler, men de må gi samme tall.
!cells 4 7 10 13 16 noidx | Fyrstikker for 1 til 5 kvadrater.
::: Hvilket nummer?
? I følgen 4n + 3 står tallet 83. Hvilken plass har det?
4n = 80
n = 20
= Plass nummer 20
:::
## Mønstre som doubler seg
En bakterie deler seg hvert 20. minutt. Etter en time er det 8, etter to timer 64. Slike mønstre begynner forsiktig og eksploderer etterpå. Her hjelper ikke 4n + 3, for økningen er ikke lik hver gang.
## Program med funksjon
```
funksjon mønster(n)
  returner 4 * n + 3

for n fra 1 til 10
  skriv mønster(n)
```
Vil du ha et annet mønster, endrer du bare én linje.
## Hanois tårn
Lag tre ringer av papir i ulik størrelse på en stabel. Flytt stabelen til en ny plass, én ring om gangen, og aldri en stor oppå en liten. Du har tre plasser. Hvor få flytt trengs for 1, 2, 3 og 4 ringer? Finn regelen, og anslå for 10 ringer.
