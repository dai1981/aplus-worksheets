## Oppskriften i tre steg
Tangent til f(x) = x² − 3x i x = 4:
1. Punktet: f(4) = 4, altså (4, 4).
2. Stigningen: f′(x) = 2x − 3, så f′(4) = 5.
3. Likningen: y − 4 = 5(x − 4), y = 5x − 16.
!fn -1 6 -4 12 1 2 x^2-3*x ~5*x-16@2.4:5.6 .P,4,4 | Tangenten berører grafen i P.
Bland ikke f(4) og f′(4). Den ene er høyden, den andre brattheten.
## Baklengs
Hvor har grafen stigning 7? 2x − 3 = 7 gir x = 5. Punktet er (5, 10).
Hvor er tangenten vannrett? f′(x) = 0 gir x = 1,5.
| Oppgitt | Bruk |
| x-verdien | regn ut f og f′ |
| stigningen | løs f′(x) = a |
| parallell med y = 2x + 1 | løs f′(x) = 2 |
| punkt *utenfor* grafen | kall tangeringspunktet a |
::: Fra et punkt utenfor
? Finn tangentene til y = x² gjennom (1, −3).
Tangent i a: y = 2ax − a²
Sett inn punktet: −3 = 2a − a²
a² − 2a − 3 = 0, a er 3 eller −1
= y = 6x − 9 og y = −2x − 1
:::
## Normalen
Vinkelrett på tangenten: stigning −{1/5} i eksempelet. Lys som treffer et speil, måles fra normalen.
## Lineær tilnærming
Nær punktet er grafen nesten lik tangenten. For √x i 25: stigningen er {1/10}. √26 ≈ 5 + 0,1 = 5,1. Riktig: 5,099. Feilen vokser når du går lengre bort.
## Newtons metode
Vil du finne et nullpunkt, følger du tangenten ned til x-aksen, og gjentar derfra: ny x = x − {f(x)//f′(x)}. For x² − 2 fra 1,5: 1,41667, så 1,414216. Tallet på riktige sifre dobles omtrent hver gang.
## Skriv ferdig svaret
«Tangenten er 5» er ikke et svar. 5 er stigningen. Tangenten er ei *linje* og har en likning.
## Kan tangenten krysse grafen?
Ja. Tangenten til x³ i x = 1 er y = 3x − 2, og den møter grafen igjen i x = −2. En tangent beskriver bare hva som skjer *nær* tangeringspunktet. I et vendepunkt krysser den til og med grafen akkurat der den tangerer. Bildet fra sirkelen, der tangenten bare berører ett sted, passer altså ikke for alle kurver.
## Når Newton går seg vill
Programmer metoden. Prøv f(x) = x³ − 2x + 2 med start i 0. Hva skjer? Finn en startverdi som virker, og tegn tangentene i de første stegene. Lag en liste over tre ting som kan gå galt, og et forslag til hvordan programmet kan oppdage dem.
