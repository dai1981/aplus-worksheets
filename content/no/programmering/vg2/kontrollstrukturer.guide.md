## Bevis at løkka stopper
Finn noe som *må* bli mindre hver runde og ikke kan bli negativt. Finnes det ikke, vet du heller ikke om den stopper. Collatz-følgen (halver partall, 3n + 1 for oddetall) er berømt fordi ingen har bevist at den alltid når 1.
```py
n, steg = 27, 0
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    steg += 1
print(steg)
---
111
```
## for, while, break og else
```py
def er_primtall(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

print([n for n in range(30) if er_primtall(n)])
---
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```
Hvorfor er `d * d <= n` nok? Har n en faktor over kvadratroten, har den også en under.
| Valg | Når |
| `for x in data` | du skal innom alle |
| `for i in range(n)` | du trenger posisjonen |
| `while` | antall runder er ukjent |
| `while True` med break | sjekken hører hjemme midt i |
## Nøstede løkker og kostnad
Yttersløyfe n, innersløyfe m: n · m runder. Skal en modell oppdatere 1 000 · 1 000 ruter i 500 tidssteg, er det en halv milliard. Da er det på tide å tenke på NumPy.
## Diagrammet før koden
!chart Start ; /Les_x₀,_feil ; ?feil_>_grense => Newton-steg => Skriv_x ; End | I virkeligheten går pila fra Newton-steget tilbake til testen.
```py
x = 1.0
while abs(x * x - 2) > 1e-10:
    x = (x + 2 / x) / 2
print(round(x, 6))
---
1.414214
```
En trygg versjon har også et tak på antall runder. Metoden kan spinne, og da skal programmet *si fra*, ikke henge.
## Rekkefølgen i elif
Skriv de strengeste vilkårene først. Test grenseverdiene. Er 18 med eller ikke? Slike **én-feil** står bak svært mange virkelige feil.
Mer enn tre innrykk er et tegn på at noe bør bli en funksjon. Sjekk ugyldige tilfeller først, og gå ut tidlig.
## Finn røtter på to måter
Skriv halveringsmetoden og Newtons metode for x³ − x − 2. Tell runder til feilen er under 10⁻¹⁰. Finn en startverdi der Newton oppfører seg dårlig, og plott hvor mange runder den trenger for start fra −5 til 5. Hva er prisen for den trygge metoden?
