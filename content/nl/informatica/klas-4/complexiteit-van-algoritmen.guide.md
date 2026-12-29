## Iedereen geeft iedereen een hand
Op een verjaardag met 10 gasten zijn er 45 handdrukken. Met 20 gasten zijn het er 190. Twee keer zo veel gasten, ruim vier keer zo veel handen. In een kring van honderd mensen ben je de halve avond bezig. Dat gevoel van “dit loopt uit de hand” kun je in de informatica precies benoemen.

## Vijf snelheden naast elkaar

| n | log₂ n | n · log₂ n | n² | 2ⁿ |
| 8 | 3 | 24 | 64 | 256 |
| 16 | 4 | 64 | 256 | 65.536 |
| 32 | 5 | 160 | 1024 | ruim 4 miljard |

!fn 0 10 0 60 2 10 x x*x 2^x | Onderaan n, in het midden n², en 2ⁿ die bij 4 nog gelijk is aan n² en daarna wegschiet.

## Big-O lezen uit code
```py
def paren(lijst):
    stappen = 0
    for a in lijst:
        for b in lijst:
            stappen = stappen + 1
    return stappen

print(paren(range(10)), paren(range(20)))
---
100 400
```
- Eén lus over n elementen: O(n).
- Een lus in een lus: O(n²).
- Twee lussen **na** elkaar: n + n, en dat is nog steeds O(n).
- Halveert het probleem elke ronde: O(log n).
- Geen lus, altijd evenveel werk, zoals lijst[5]: O(1).

## Waarom constanten verdwijnen
Algoritme A doet 100n stappen, B doet n². Bij n = 10 wint B: 100 tegen 1000. Bij n = 100 zijn ze gelijk. Daarna wint A altijd, en steeds ruimer. Big-O kijkt naar dat “uiteindelijk”. Voor kleine lijsten mag je dus gerust iets eenvoudigs kiezen.

::: Een snellere computer kopen
? Een O(n²)-programma verwerkt in een uur 10.000 adressen. Je koopt een computer die 4 keer zo snel is. Hoeveel adressen gaan er nu in een uur?
Er kunnen 4 keer zo veel stappen, dus n² mag 4 keer zo groot.
Dan mag n zelf 2 keer zo groot, want 2 × 2 = 4.
= 20.000, en niet 40.000
:::

## Ruilen: geheugen voor tijd
Zit er een dubbele in een lijst? Vergelijk elk paar en je zit op O(n²). Onthoud wat je al gezien hebt in een set en je bent in één keer rond. Je betaalt met geheugen.
```py
def dubbel(lijst):
    gezien = set()
    for x in lijst:
        if x in gezien:
            return True
        gezien.add(x)
    return False

print(dubbel([4, 9, 2, 9]))
---
True
```

## Waar computers op stuklopen
Een pakketbezorger met 20 adressen heeft meer mogelijke routes dan je in een mensenleven kunt controleren. Voor zulke problemen kent niemand een snelle methode die altijd de beste route geeft. Bezorgdiensten nemen genoegen met een route die bijna de beste is. Dit onderwerp keert terug in domein B en, als je school het kiest, in het keuzethema algoritmiek, berekenbaarheid en logica.

## Meet het zelf na
Laat het programma `paren` lopen met 500, 1000 en 2000 elementen en meet de tijd met de module time. Deel telkens de tijd door de vorige. Komt er ongeveer 4 uit? Schrijf op waarom het nooit precies klopt.
