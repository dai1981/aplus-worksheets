## Typen er en kontrakt
Å si at noe er en `int`, er å love at pluss betyr addisjon. For `str` betyr det liming. Samme tegn, ulikt løfte. Python er **dynamisk typet**, men *strengt*: "3" + 4 gir TypeError i stedet for å gjette.
```py
print(7 / 2, 7 // 2, -7 // 2, 7 % 3, -7 % 3)
print("ab" * 3, [0] * 4)
print(type(4 / 2))
---
3.5 3 -4 1 2
ababab [0, 0, 0, 0]
<class 'float'>
```
Merk −7 // 2: Python runder *nedover*, ikke mot null. Da stemmer alltid a = b · (a // b) + a % b.
## Prioritet
| Høyest | `**` |
| | `-x` |
| | `* / // %` |
| | `+ -` |
| | `== != < > in` |
| | `not` |
| | `and` |
| Lavest | `or` |
`-2 ** 2` er −4, for potensen går først. Er du i tvil, sett parentes. Koden skal leses av mennesker.
## Flyttall i en modell
```py
s = 0
for i in range(10):
    s = s + 0.1
print(s == 1, abs(s - 1) < 1e-9)
---
False True
```
Sammenlikn *aldri* flyttall med ==. Bruk toleranse eller `math.isclose`. I en simulering med en million steg kan avrundingen vokse, og da hører den med i vurderingen av usikkerhet.
## Sant og nesten sant
Tomme ting er usanne: 0, "", [], None. `if navn:` betyr «hvis navn ikke er tomt». `and` og `or` stopper så snart svaret er gitt. Derfor er `if b != 0 and a / b > 2:` trygt, men i omvendt rekkefølge krasjer det.
Sjekk på None med `is None`, for 0 kan være en gyldig måling.
## Hint til leseren
`def effekt(u: float, i: float) -> float:` endrer ikke kjøringen, men verktøy kan varsle når du sender tekst. Skriv enheten i navnet eller i en kommentar.
## Ta vare på presisjonen
Regn ut 1 − cos(x) for x = 10⁻⁸ direkte og som 2·sin²(x/2). Hvilket svar er riktig, og hvorfor forsvinner sifrene i det første? Finn tilsvarende feller i en modell du har laget, for eksempel når to nesten like temperaturer trekkes fra hverandre.
