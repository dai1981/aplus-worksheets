## Skär i ordet kanelbulle
```py
ord = "kanelbulle"
print(ord[:5], ord[5:], ord[-3:])
print(ord[::-1])
print(ord[1:9:2])
---
kanel bulle lle
ellublenak
aebl
```
Tänk att siffrorna sitter mellan tecknen, som streck på en linjal: 0 före k, 5 mellan l och b. Då är det självklart att [:5] och [5:] passar ihop utan att något försvinner.

## Oföränderlig eller inte?
| Typ | Går att ändra på plats? | Exempel |
| str | nej | "hej" |
| tuple | nej | (59, 18) |
| list | ja | [3, 1, 2] |
| dict | ja | &#123;"a": 1&#125; |
En strängmetod som upper ändrar alltså inte originalet. Den ger en ny sträng som du måste spara. Med listor är det tvärtom: sort ändrar listan och returnerar None. Därför förstör lista = lista.sort() allting.

## Två dimensioner
```py
karta = [["."] * 3 for _ in range(2)]
karta[0][2] = "X"
print(karta)
fel = [["."] * 3] * 2
fel[0][2] = "X"
print(fel)
---
[['.', '.', 'X'], ['.', '.', '.']]
[['.', '.', 'X'], ['.', '.', 'X']]
```
I den andra varianten är raderna samma lista två gånger. Det är ett av de vanligaste felen när man programmerar spelplaner.

::: Räkna rutor
? En matris har 6 rader och 9 kolumner. Hur skriver du det sista elementet, och hur många finns det?
Rader har index 0 till 5 och kolumner 0 till 8.
6 · 9 = 54
= m[5][8] eller m[-1][-1], och 54 element.
:::

## Listbyggare
`[p * 1.25 for p in priser if p > 0]` läses högt: ”p gånger 1,25 för varje p i priser om p är större än noll”. Behöver du läsa raden tre gånger är en vanlig loop bättre.

## Gå igenom en ordbok
```py
fjall = {"Kebnekaise": 2096, "Sarek": 2089, "Helags": 1796}
for namn, hojd in sorted(fjall.items(), key=lambda x: x[1]):
    print(namn, hojd)
---
Helags 1796
Sarek 2089
Kebnekaise 2096
```
Uppslag i en ordbok går i stort sett lika fort med tio som med tio miljoner nycklar. En sökning i en lista tar längre tid ju längre listan är.

## Övning: ordräknaren
Klistra in en låttext du själv har skrivit eller en egen dagbokssida. Räkna hur ofta varje ord förekommer och visa de fem vanligaste. Glöm inte att göra allt till små bokstäver och ta bort skiljetecken först.
