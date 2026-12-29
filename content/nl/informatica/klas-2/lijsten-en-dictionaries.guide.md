## Een ladekast en een sleutelbord
Achter de balie van een camping staan twee dingen. De **ladekast** heeft lade 0, 1, 2, 3… Je vindt iets als je het nummer weet. Aan het **sleutelbord** hangen haakjes met namen: “Zeehond”, “Scholekster”. Je zoekt op naam. In Python is de ladekast een lijst en het sleutelbord een dictionary.

## Waarom 0?
De index is geen rangnummer, maar een afstand: hoeveel laden ligt dit van het begin? De eerste ligt er 0 vanaf.
!cells 4 8 15 16 | Index 0 is het begin. Vier elementen, dus de laatste index is 3.

```py
peil = [4, 8, 15, 16]
print(peil[0], peil[-1])
print(peil[1:3])
print(len(peil))
---
4 16
[8, 15]
4
```
Denk bij een slice aan snijplaatsen tussen de laden: snij bij 1 en bij 3, en je houdt twee laden over. Het aantal is dus eindindex min beginindex.

## Lopen door een lijst
```py
temp = [18, 21, 25, 19, 27]
warm = 0
for t in temp:
    if t >= 20:
        warm = warm + 1
print(warm, "warme dagen")
---
3 warme dagen
```
Heb je het nummer van de dag ook nodig, gebruik dan `for i in range(len(temp)):` en `temp[i]`. Anders is de korte vorm beter leesbaar.

De hoogste zoeken gaat net zo: begin met het eerste element als “beste tot nu toe” en vervang het als je iets hogers ziet. Begin niet met 0, want in januari zijn alle temperaturen misschien onder nul.

## Zoeken op naam
```py
prijs = {"tosti": 2.5, "appel": 0.5}
prijs["soep"] = 3.0
prijs["appel"] = 0.6
for naam in prijs:
    print(naam, prijs[naam])
print("friet" in prijs)
---
tosti 2.5
appel 0.6
soep 3.0
False
```
Een nieuwe sleutel voegt iets toe, een bestaande sleutel overschrijft. Twee keer dezelfde sleutel kan dus niet. Vraag je `prijs["friet"]`, dan krijg je een KeyError. Kijk daarom eerst met `in`.

## Tellen met een dictionary
::: Turven
? Op volgorde komen binnen: bus, fiets, fiets, trein, fiets. Hoe ziet de dictionary eruit na elke stap?
Na bus: bus 1. Na fiets: bus 1, fiets 1.
Na de tweede fiets: bus 1, fiets 2. Na trein komt erbij: trein 1.
Na de laatste fiets staat fiets op 3.
= {"bus": 1, "fiets": 3, "trein": 1}
:::

In code: `aantal[x] = aantal.get(x, 0) + 1`. Met get krijg je 0 als de sleutel er nog niet is.

## Twee etiketten op één kast
`b = a` maakt geen kopie. Beide namen wijzen naar dezelfde lijst, dus `b.append(9)` verandert ook a. Wil je een echte kopie, schrijf dan `b = a[:]`.

## Maak een woordentrainer
Zet tien Engelse woorden met hun vertaling in een dictionary. Laat het programma ze een voor een vragen en bewaar de foute in een lijst. Aan het eind vraagt het alleen die lijst nog eens. Je hebt nu beide soorten nodig, elk waar hij goed in is.
