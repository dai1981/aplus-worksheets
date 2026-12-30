## Hvorfor starter det på null?
Indeksen er ikke et nummer, men en *avstand fra starten*. Det første elementet er null skritt unna.
!cells Bodø* Fauske Mosjøen Steinkjer | Nordlandsbanen: indeks 0, 1, 2 og 3. Lengden er 4.
```py
by = ["Bodø", "Fauske", "Mosjøen", "Steinkjer"]
print(by[1], by[-1], len(by))
print(by[1:3])
---
Fauske Steinkjer 4
['Fauske', 'Mosjøen']
```
`by[4]` gir IndexError. Den siste indeksen er alltid lengden minus én.
## Endre lista
| Kode | Gjør |
| `by.append("Levanger")` | legger til bakerst |
| `by.insert(0, "Narvik")` | setter inn foran |
| `by.remove("Fauske")` | tar bort første treff |
| `by.sort()` | sorterer, æøå kan havne feil |
| `"Bodø" in by` | True eller False |
Ikke fjern elementer fra en liste mens du går gjennom den. Da hopper løkka over noen.
## Ordboka slår opp på navn
```py
fjell = {"Galdhøpiggen": 2469, "Gaustatoppen": 1883}
fjell["Slogen"] = 1564
for navn in fjell:
    if fjell[navn] > 1800:
        print(navn, fjell[navn], "moh.")
---
Galdhøpiggen 2469 moh.
Gaustatoppen 1883 moh.
```
Bruk **liste** når rekkefølgen betyr noe, og **ordbok** når du leter etter noe med et navn. Å finne én person blant en million i en ordbok går like fort som blant ti.
## Telle med ordbok
```py
stemmer = ["ja", "nei", "ja", "ja", "blank"]
antall = {}
for s in stemmer:
    antall[s] = antall.get(s, 0) + 1
print(antall)
---
{'ja': 3, 'nei': 1, 'blank': 1}
```
`get(s, 0)` betyr «hent verdien, eller 0 hvis den ikke finnes». Mønsteret dukker opp overalt.
## Et klistremerke, ikke en kopi
`b = a` gir *samme* liste to navn. Endrer du b, endres a. Skriv `b = a[:]` for en ekte kopi.
## Ordteller
Lim inn en tale eller en nyhetsartikkel. Del med `split()`, gjør om til små bokstaver, og finn de ti vanligste ordene. De blir «og», «i» og «det». Lag en liste over ord som skal hoppes over. Hva forteller de som er igjen? Sammenlikn to partier eller to aviser om samme sak.
