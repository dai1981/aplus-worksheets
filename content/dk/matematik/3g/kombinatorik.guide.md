## To spørgsmål afgør alt
Betyder rækkefølgen noget? Må det samme vælges igen?
| Situation | Antal |
| rækkefølge, med gentagelse | nʳ |
| rækkefølge, uden gentagelse | P(n, r) = {n!//(n − r)!} |
| ingen rækkefølge, uden gentagelse | K(n, r) = {n!//(r!(n − r)!)} |
En pinkode er den første, en sejrsskammel den anden og et udvalg den tredje.
::: Udvalg
? 2 af 13 til en komité
{(13 · 12)//2}
= 78
:::
## Bevis for K(n, r)
Vælg r *med* rækkefølge: P(n, r) måder. Hver gruppe på r personer er nu talt r! gange, én gang for hver opstilling. Divider med r!. ∎
Derfor er K(n, r) = K(n, n − r): At vælge 2, der kommer med, er at vælge 11, der bliver hjemme.
## Pascals trekant
| n | K(n, 0), K(n, 1), … |
| 1 | 1, 1 |
| 2 | 1, 2, 1 |
| 3 | 1, 3, 3, 1 |
| 4 | 1, 4, 6, 4, 1 |
Hvert tal er summen af de to over sig: 4 = 1 + 3 og 6 = 3 + 3.
!graph 2 6 0:1 1:4 2:6 3:4 4:1 | Række 4: Så mange måder kan 0, 1, 2, 3 og 4 krone komme på i fire møntkast.
(a + b)³ = a³ + 3a²b + 3ab² + b³. Koefficienterne *er* K(3, r), for man skal vælge, hvilke parenteser b tages fra.
## Binomialfordelingen
n uafhængige forsøg, hver med sandsynligheden p for succes: **P(X = r) = K(n, r) · pʳ · (1 − p)ⁿ⁻ʳ**. Middelværdien er np, og spredningen er √(np(1 − p)).
Et gæt på 10 spørgsmål med fire svar: P(X = 3) = 120 · 0,25³ · 0,75⁷ ≈ 0,25. Middelværdien er 2,5.
## Hypotesetest
Nulhypotesen er, at mønten er fair: p = 0,5. Du får 62 krone i 100 kast. Under nulhypotesen er spredningen 5, så 62 ligger 2,4 spredninger fra 50. Det er i den **kritiske mængde** ved signifikansniveau 5 %. Hypotesen *forkastes*. Er det et bevis på snyd? Nej: I 5 % af alle fair forsøg sker det alligevel.
## Tjek med små tal
Er du i tvivl om modellen, så skriv alle muligheder op for 3 af 4. Der er 4 grupper og 24 rækkefølger. Så ser du, hvilken formel der tæller det, *du* vil tælle. Med store tal kan man ikke se fejlen.
## Lotto
7 af 36 tal: K(36, 7) = 8.347.680. Én række om ugen vinder i snit hver 160.000. år. Regn selv.
