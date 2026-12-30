## En maskine med navn
!flow 3_og_4 ; areal ; 12 | Noget ind, noget ud. Hvad der sker indeni, kan du glemme bagefter.
```py
def areal(l, b):
    return l * b

print(areal(3, 4) + areal(2, 5))
---
22
```
Fordi funktionen *returnerer*, kan du regne videre. Havde den kun brugt print, var svaret vist på skærmen og så væk.
## return mod print
Forestil dig, at du beder en ven regne noget ud. **print** er at råbe svaret ud i lokalet. **return** er at give dig en seddel med svaret. Kun med sedlen kan du regne videre.
## Byg kagen af lag
```py
def moms(pris):
    return pris * 0.25

def total(pris):
    return pris + moms(pris)

print(total(80))
---
100.0
```
Ændres momsen en dag, skal du kun rette *ét* sted. Det er den bedste grund til funktioner.
## Hvad er det, der kaldes?
| Ord | I eksemplet |
| parameter | pris |
| argument | 80 |
| kald | total(80) |
| returværdi | 100.0 |
## Hvad hedder den?
Et godt navn er et udsagnsord eller et spørgsmål: `beregn_moms`, `er_myndig`. Hedder den `gør_ting`, gør den nok for meget. Kan du ikke forklare en funktion i én sætning, så del den i to.
## Lån af andre
```py
import math
print(math.sqrt(81), math.ceil(2.1))
---
9.0 3
```
`ceil` runder op. Den er god til busser og malerbøtter, for du kan ikke købe 2,1 bøtte. Python har hundredvis af moduler, så søg, før du selv skriver noget, en anden allerede har testet. Læs dog altid, hvad funktionen lover, og prøv den med et tal, hvor du kender svaret.
## Standardværdi
`def hils(navn, sprog="dansk")` kan kaldes med ét eller to argumenter. Skriv funktionen, så den siger hej, hello eller hola. Hvad skal den gøre ved et sprog, den ikke kender?
