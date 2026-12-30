## Plasser og valg
Tegn én strek for hver plass som skal fylles, og skriv hvor mange valg som finnes på hver. Gang til slutt.
| Oppgave | Plasser | Antall |
| telefonkode, 4 siffer | 10 · 10 · 10 · 10 | 10 000 |
| samme, ingen like | 10 · 9 · 8 · 7 | 5040 |
| medaljer til 8 løpere | 8 · 7 · 6 | 336 |
| 5 bøker i en hylle | 5 · 4 · 3 · 2 · 1 | 120 |
Den siste skrives **5!** og leses «fem fakultet».
## Betyr rekkefølgen noe?
Gull, sølv og bronse til Ane, Bo og Carl er noe annet enn til Carl, Bo og Ane. Men en komité på tre er den samme uansett hvem som ropes opp først.
For komiteen teller du som om rekkefølgen betydde noe, og deler på antall måter tre personer kan stokkes på: 336 : 6 = 56.
!tree rekke(A(B,C),B(A,C)) | Begynnelsen på alle rekkefølger av tre: Hver gren deler seg i to.
## Alle mot alle
12 lag i en serie skal møtes én gang. 12 · 11 : 2 = 66 kamper. Spiller de hjemme *og* borte, blir det 132. Hvorfor deler vi på 2? Fordi Brann–Viking og Viking–Brann er samme kamp når det bare spilles én.
## Tell det du ikke vil ha
Hvor mange tresifrede koder har *minst én* sjuer? Alle: 1000. Uten sjuer: 9 · 9 · 9 = 729. Resten: 271. Å telle direkte er mye mer arbeid.
::: Bokstaver som gjentas
? På hvor mange måter kan bokstavene i ordet OTTO stokkes?
4! = 24, men de to O-ene er like, og de to T-ene er like.
24 : 2 : 2
= 6 måter
:::
Skriv dem opp for å kontrollere: OOTT, OTOT, OTTO, TOOT, TOTO, TTOO.
## Sannsynlighet får hjelp
Hva er sjansen for å tippe de tre medaljevinnerne i riktig rekkefølge? Én av 336. Kombinatorikken gir nevneren.
## La maskinen liste opp
```
for a i [1, 2, 3, 4]
  for b i [1, 2, 3, 4]
    hvis a er ulik b
      skriv a, b
```
Hvor mange linjer skrives ut? Regn først, tenk som maskinen etterpå. Svaret er 12.
## Isbar
En isbar har 6 smaker. Hvor mange ulike begre med to kuler finnes, når to like er lov og rekkefølgen er likegyldig? Mange svarer 15 eller 36. Skriv opp i system, og forklar hvorfor det blir 21. Hva med tre kuler?
