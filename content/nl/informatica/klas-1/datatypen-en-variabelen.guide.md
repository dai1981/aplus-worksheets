## Waarom 2 + 2 soms 22 is
```py
a = "2"
b = 2
print(a + a)
print(b + b)
---
22
4
```
Met aanhalingstekens is het tekst, en tekst plak je aan elkaar. Zonder is het een getal, en getallen tel je op. Het teken + is hetzelfde, maar het **type** bepaalt wat er gebeurt.

## Vier soorten waarden

| Type | Voorbeeld | Gebruik je voor |
| int | 28 | aantal leerlingen |
| float | 1.75 | lengte in meter |
| str | "3511 AB" | postcode, naam, telefoonnummer |
| bool | True | is de deur open? |

Een telefoonnummer bestaat uit cijfers en is toch tekst. Als getal zou de eerste nul verdwijnen: 0612… wordt 612… En niemand telt telefoonnummers op.

Let op de komma. In je schrift schrijf je 1,75, in Python 1.75. Typ je `x = 1,75`, dan krijg je geen foutmelding, maar twee losse getallen: 1 en 75.

## Een variabele is een etiket dat je kunt verplaatsen
```py
punten = 10
punten = punten + 5
print(punten)
---
15
```
In de wiskunde kan punten = punten + 5 nooit kloppen. In Python lees je = als “wordt”. Eerst rekent Python de rechterkant uit, 10 + 5, en daarna plakt hij het etiket op 15.

Kies namen die iets zeggen: `prijs_per_stuk` en niet `p2`. Spaties mogen niet in een naam en Python ziet verschil tussen `Prijs` en `prijs`.

## Vragen, omzetten, rekenen
```py
# input: 4
aantal = int(input("Hoeveel tosti’s? "))
print("Dat is", aantal * 2.5, "euro")
---
Dat is 10.0 euro
```
!flow input: "4" ; int: 4 ; keer 2.5 ; print | Het antwoord komt als tekst binnen en wordt daarna pas een getal.

Vergeet je int, dan krijg je bij "4" * 2.5 een TypeError. En bij "4" * 3 krijg je geen fout, maar 444. Dat is verraderlijker.

## Delen op drie manieren
Twintig eieren gaan in doosjes van zes.
- `20 / 6` geeft 3.333…: een float.
- `20 // 6` geeft 3: volle doosjes.
- `20 % 6` geeft 2: eieren die overblijven.

::: Minuten naar uren
? Een film duurt 135 minuten. Hoe schrijf je dat in uren en minuten met // en %?
135 gedeeld door 60 past 2 keer: 2 × 60 = 120.
Er blijft over: 135 − 120 = 15.
= 2 uur en 15 minuten
:::

Met `% 2` ontdek je ook of een getal even is: dan is de rest 0.

## Raad het type
Leg een vel papier over het antwoord en zeg hardop welk type je krijgt: `7 // 2`, `7 / 7`, `"7" * 2`, `7 > 2`. Controleer met `print(type(7 / 7))`. De tweede verrast bijna iedereen: delen met één streep geeft altijd een float, dus 1.0.
