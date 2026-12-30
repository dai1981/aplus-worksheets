## Varför blir 5 + 5 plötsligt 55?
```py
a = "5"
b = "5"
print(a + b)
print(int(a) + int(b))
---
55
10
```
Citattecknen gör skillnaden. Med dem är 5 ett tecken, och plus klistrar ihop tecken. Utan dem är 5 ett antal, och plus räknar.

## Fyra sorters värden i mataffären
| Uppgift | Typ | Exempel |
| antal bananer | int | 6 |
| vikt i kilo | float | 1.35 |
| varans namn | str | "havregryn" |
| ekologisk? | bool | True |
Postnummer och telefonnummer består av siffror, men du räknar aldrig med dem. Spara dem som text, annars försvinner nollan i början.

## Likhetstecknet pekar åt vänster
I matematik säger x = x + 1 något omöjligt. I ett program betyder raden: räkna ut högra sidan och spara svaret i x.
```py
liv = 3
liv = liv - 1
liv = liv - 1
print(liv)
---
1
```
Läs högt ”liv får värdet liv minus ett” så blir det tydligt.

## Dela godis med // och %
::: Rättvis påse
? 47 geléhallon delas mellan 6 barn. Hur många får var och en, och hur många blir över?
47 // 6 ger 7, för 6 · 7 = 42.
47 % 6 ger 5, för 47 − 42 = 5.
= Sju var och fem över.
:::
Resten är användbar till mer än godis. Är tal % 2 lika med 0 är talet jämnt.

## Fråga användaren
```py
# input: 12
alder = int(input("Hur gammal är du? "))
print("Om tio år är du", alder + 10)
---
Om tio år är du 22
```
Glömmer du int kraschar programmet på raden med + 10, eftersom text och tal inte går att addera.

## Namn som hjälper
Skriv antal_biljetter i stället för x. Använd inte mellanslag, och undvik å, ä och ö i variabelnamn; Python klarar dem, men de ställer till besvär när koden flyttas.

## Skriv ett litet kvitto
Lagra pris och antal i två variabler och skriv ut totalen. Lägg sedan till en variabel för rabatt i procent. Vilka datatyper behövde du, och var blev det ett decimaltal?
