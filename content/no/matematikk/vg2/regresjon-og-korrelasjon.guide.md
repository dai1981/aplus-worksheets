## Minste kvadraters metode
Regresjonslinja er valgt slik at summen av de *kvadrerte* loddrette avstandene er minst mulig. Et enkelt punkt langt unna trekker derfor hardt.
!fn 0 8 0 10 1 2 0.9*x+1.2 .,1,2.4 .,2,2.6 .,3,4.2 .,4,4.4 .,5,6.1 .,6,6.2 .,7,7.8 | Punktene ligger jevnt fordelt på begge sider.
## Tolke a og b
y = 0,9x + 1,2, der x er timer øving og y poeng: Hver ekstra time *henger sammen med* 0,9 poeng mer. b = 1,2 er modellens gjetning ved null timer. Har du ingen data der, bør du ikke legge vekt på den.
## r og r²
| r | Sammenheng |
| 0,95 | sterk, positiv |
| −0,8 | sterk, negativ |
| 0,3 | svak |
| 0 | ingen *lineær* |
r nær 0 kan skjule en perfekt parabel. r² forteller hvor stor del av variasjonen linja forklarer. r = 0,8 gir 64 %.
## Residualer
Residual = målt − modell. Tegn dem. Ligger de tilfeldig rundt null, er modelltypen god. Danner de en bue, bør du prøve en annen funksjon, også når r² er 0,97.
::: Velg modell
? Modell A (lineær) gir r² = 0,96 og residualer i en bue. Modell B (eksponentiell) gir r² = 0,95 og tilfeldige residualer. Hvilken velger du til en prognose?
Buen viser et mønster A ikke fanger
= B, særlig utenfor måleområdet
:::
Høyere grad på polynomet gir alltid høyere r², men kan svinge vilt mellom punktene. Det heter **overtilpasning**.
## Interpolere og ekstrapolere
Mellom målingene er modellen nokså trygg. Utenfor vokser usikkerheten fort. Verdensrekorder faller lineært en stund, men ingen løper 100 meter på null sekunder.
## Norske data
Hent en lang tidsserie fra Meteorologisk institutt eller SSB. Del den i to. Lag modell på *første* halvdel, og test den på den andre. Hvor lenge holdt den? Prøv tre modelltyper. Skriv en konklusjon som skiller mellom det dataene viser og det du tror er årsaken.
