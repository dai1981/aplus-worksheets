## Bed naboen om hjælp
Du sidder i en biografrække og vil vide dit sædenummer. Spørg den til venstre: »Hvad har du?« Hun spørger videre. Den yderste siger »1«. Så kommer svarene tilbage, og hver lægger én til. **Den yderste er basistilfældet.**
```py
def plads(n):
    if n == 0:
        return 1
    return plads(n - 1) + 1

print(plads(6))
---
7
```
## Spor kald og svar
!steps plads(3) ; plads(2) ; plads(1) ; plads(0) | Ned ad trappen venter alle. Op igen kommer svarene 1, 2, 3, 4.
Skriv ét kald pr. linje, og ryk ind. Udfyld svarene *nedefra*.
## Tegn et spejl i et spejl
```py
def mønster(n):
    if n == 0:
        return ""
    return "(" + mønster(n - 1) + ")"

print(mønster(4))
---
(((())))
```
## Pas på dobbeltarbejdet
Fibonacci som `f(n-1) + f(n-2)` ser smuk ud, men regner det samme ud igen og igen.
| n | Antal kald |
| 5 | 15 |
| 10 | 177 |
| 20 | 21.891 |
Husker funktionen sine gamle svar i en ordbog, falder tallet til omkring n. Det hedder **memoisering**: Skriv svaret ned, så du ikke skal regne det to gange.
## Fejl, der går i ring
Glemmer du `n - 1`, spørger naboen *dig* om dit nummer. Python giver op efter cirka 1.000 kald med RecursionError. Kig efter to ting: Er der et basistilfælde? Kommer hvert kald *tættere* på det?
## Rekursion eller løkke?
Er problemet en *række*, så brug en løkke. Er det et *træ*, fx mapper i mapper, så er rekursion kortest. Skriv gerne begge dele for den samme opgave, og sammenlign: Hvilken kan du forklare til en ven på et minut? Hurtigst er ikke altid bedst. Læselig kode får færre fejl.
## Prøv
Skriv en funktion, der vender et ord: Tag det sidste bogstav, og sæt resten vendt bagefter. Hvad er basistilfældet? Et tomt ord. Test med »regninger« og med »otto«.
