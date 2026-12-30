## En eske med navn på
`poeng = 7` leses «poeng *får verdien* 7». Det er ikke en likning. Derfor gir `poeng = poeng + 1` mening: Ta det gamle, legg til én, legg tilbake i samme eske.
```py
poeng = 7
poeng = poeng + 1
poeng = poeng * 2
print(poeng)
---
16
```
## Fire typer til hverdags
| Type | Eksempel | Brukes til |
| int | 17 | antall |
| float | 3.75 | mål, penger |
| str | "Tromsø" | tekst |
| bool | True | ja eller nei |
Postnummer og telefonnummer er *tekst*, selv om de ser ut som tall. Regner du 0150 som tall, forsvinner nullen, og ingen legger sammen to telefonnumre.
## Fella med input
```py
a = "5"
b = "3"
print(a + b)
print(int(a) + int(b))
---
53
8
```
Alt fra `input()` er tekst. Pluss mellom tekster *limer*. Bruk `int()` for hele tall og `float()` for desimaltall.
Norske brukere skriver gjerne 2,5. Python vil ha 2.5. Et vennlig program bytter komma med punktum selv: `float(svar.replace(",", "."))`.
## Hele deler og rest
`//` og `%` er perfekte til tid, penger og partall.
```py
minutter = 200
print(minutter // 60, "t", minutter % 60, "min")
---
3 t 20 min
```
Et tall er partall når `n % 2 == 0`.
## Gode navn
`x` og `ting2` forteller ingenting. `antall_elever` gjør det. Bruk små bokstaver og understrek, og dropp æ, ø og å i variabelnavn hvis andre skal lese koden.
## Desimaltall er nesten riktige
0.1 + 0.2 blir 0.30000000000000004. Datamaskinen lagrer i totallsystemet, og der går ikke 0.1 opp. Derfor regner banken i hele øre.
## Lag en vekselautomat
Programmet får prisen og beløpet kunden gir. Det skal fortelle hvor mange 20-, 10-, 5- og 1-kroner som skal tilbake. Bruk `//` og `%` hele veien. Hva skal skje når kunden gir for lite? Test med minst fem tall du selv har regnet ut på forhånd.
