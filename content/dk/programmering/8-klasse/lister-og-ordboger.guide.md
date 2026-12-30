## Hvorfor begynder den ved 0?
Tænk på en lineal. Den første centimeter begynder ved 0. Indekset siger, hvor *langt* elementet er fra begyndelsen.
!cells mel sukker æg smør | t[0] er mel, og t[-1] er smør.
```py
t = ["mel", "sukker", "æg", "smør"]
t.append("kakao")
print(t[1], t[-1], len(t))
print(t[1:3])
---
sukker kakao 5
['sukker', 'æg']
```
Længden er 5, men det sidste indeks er 4. Den forskel på én giver flere fejl end noget andet i programmering.
## Ordbogen slår op på navn
```py
fødselsdag = {"Ida": 14, "Noah": 3}
fødselsdag["Ali"] = 27
print(fødselsdag["Ida"])
print("Emma" in fødselsdag)
---
14
False
```
Spørg med `in`, før du slår op. Ellers stopper programmet med KeyError, hvis navnet mangler.
| Vælg liste | Vælg ordbog |
| rækkefølgen betyder noget | du søger på navn |
| kø, playliste | telefonbog, priser |
## Tæl ord
```py
tekst = "rap rap rap og rap"
antal = {}
for ord in tekst.split():
    antal[ord] = antal.get(ord, 0) + 1
print(antal)
---
{'rap': 4, 'og': 1}
```
`get(ord, 0)` betyder: Giv mig tallet, eller 0 hvis ordet er nyt. Prøv med første side af en bog. De hyppigste danske ord er små: og, i, at, det.
## Løb igennem på to måder
```py
priser = {"is": 32, "bus": 24}
for vare in priser:
    print(vare, "koster", priser[vare])
---
is koster 32
bus koster 24
```
Løkken giver dig *nøglen*. Værdien henter du selv. Lav en indkøbsliste, hvor du kan skrive en vare og få prisen, og læg priserne sammen til sidst. Hvad skal der ske, hvis varen ikke findes? Beslut det, før du koder.
## Fælden med to navne
`b = a` laver *ikke* en ny liste. Begge navne peger på den samme. Ændrer du b, ændrer a sig. Skriv `b = a.copy()`, hvis du vil have din egen.
