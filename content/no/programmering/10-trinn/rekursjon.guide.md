## Dukken i dukken
Åpne en russisk dukke, og du finner en mindre. Gjenta til du kommer til den som *ikke kan åpnes*. Den siste er **basistilfellet**. Uten den ville du åpnet dukker for alltid.
```py
def ned(n):
    if n == 0:
        print("Hopp!")
        return
    print(n)
    ned(n - 1)

ned(3)
---
3
2
1
Hopp!
```
Bytt om `print(n)` og `ned(n - 1)`. Hva skjer? Tallene kommer *etter* hoppet, i stigende rekkefølge, for de skrives på vei tilbake.
## Tro på funksjonen
Den vanskelige biten er i hodet. Ikke følg alle kall. Spør i stedet:
1. Hva er det enkleste tilfellet, og er svaret riktig?
2. Hvis funksjonen *virker* for n − 1, hvordan lager jeg svaret for n?
3. Kommer jeg alltid nærmere basistilfellet?
## Stabelen vokser og krymper
!steps f(3) ; f(2) ; f(1) ; f(0) | Fire kall ligger oppå hverandre. Så får de svar i motsatt rekkefølge.
| Kall | Venter på | Gir |
| f(3) | f(2) | 3 · 2 = 6 |
| f(2) | f(1) | 2 · 1 = 2 |
| f(1) | f(0) | 1 · 1 = 1 |
| f(0) |  | 1 |
Python stopper ved omtrent 1 000 kall med RecursionError.
## Når passer det?
Når *problemet selv* er bygd slik: mapper i mapper, trær, snøfnugg-fraktaler, sudoku. Skal du bare telle til ti, bruk en løkke.
Snøkrystallen til Koch deler hver strek i tre og setter en trekant på midten, og gjør det samme på de nye strekene. Omkretsen vokser uten grense, men arealet gjør ikke det.
## Tårnet i Hanoi
Flytt n skiver ved å flytte n − 1 til side, flytte den største, og flytte n − 1 oppå. Antall flytt er 2ⁿ − 1. Med tre skiver sju, med ti skiver 1 023.
## Tegn et tre med skilpadden
Bruk `turtle`. En gren er: gå fram, sving venstre, tegn en *mindre* gren, sving høyre, tegn en mindre gren, gå tilbake. Stopp når grenen er kortere enn 5. Endre vinkelen og forkortelsen til det likner bjørk, og så til gran. Hvor mange grener tegner programmet med dybde 8?
