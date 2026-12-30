## En kasse med navn på
```py
liv = 3
liv = liv - 1
print(liv)
---
2
```
I matematik er »liv = liv − 1« umuligt. I Python læses det fra *højre*: Regn liv − 1 ud, og læg svaret tilbage i kassen.
## Plus kan to ting
```py
print(2 + 3)
print("2" + "3")
print("ha" * 3)
---
5
23
hahaha
```
Tal lægges sammen, tekst sættes sammen. Derfor er typen vigtig.
## Aldersfælden
```py
svar = "13"
print(int(svar) + 5)
---
18
```
Uden `int()` stopper programmet, for man kan ikke lægge 5 til en *tekst*. Alt, hvad der kommer fra `input()`, er tekst, også når det ligner et tal.
## Heltalsdivision og rest
::: Hvor mange busser?
? 77 elever, 30 pladser i hver
77 // 30 giver 2
77 % 30 giver 17
= 2 fulde busser, og 17 elever mangler plads, så bestil 3
:::
Resten er også god til at spørge »er tallet lige?«: `n % 2 == 0`. Og 100 minutter er `100 // 60` time og `100 % 60` minutter.
## Vælg type
| Oplysning | Type | Hvorfor? |
| antal mål | int | hele tal |
| højde i m | float | 1,62 |
| postnummer | str | man regner ikke med det |
| er logget ind | bool | ja eller nej |
Husk punktum i Python: `1.62`, ikke `1,62`. Skriver du komma, laver Python *to* tal.
## Byt om på to kasser
Du vil bytte a og b. Skriver du `a = b` og så `b = a`, er den ene værdi væk. Brug en tredje kasse: `c = a`, `a = b`, `b = c`. Tænk på to glas med saft og mælk. Python har også en genvej: `a, b = b, a`. Spor begge måder med tal i en tabel.
## Gode navne
`x7` siger intet. `antal_point` fortæller en historie. Brug små bogstaver og understregning, og undgå æ, ø og å, så koden også virker på andres maskiner. Kan du læse din kode om et halvt år? Så er navnene gode nok. Konstanter som `MAKS_LIV` skrives med store bogstaver, så alle kan se, at de skal have lov at være i fred.
