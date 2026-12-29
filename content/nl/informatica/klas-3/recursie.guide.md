## Het blik met het blik
Op een oud Nederlands cacaoblik staat een verpleegster met een dienblad. Op dat blad staat hetzelfde blik, met dezelfde verpleegster, met weer een blik. Kunstenaars noemen dat het **droste-effect**. In een programma heet het **recursie**: een functie waarin dezelfde functie voorkomt. Het verschil: het plaatje gaat door tot je niets meer ziet, een programma moet echt ergens stoppen.

## Vraag het aan degene vóór je
Je staat in een lange rij en wilt weten de hoeveelste je bent. Je tikt je voorganger aan: “De hoeveelste ben jij?” Hij weet het niet en tikt zijn voorganger aan. De eerste in de rij zegt: “Ik ben nummer 1.” Dan komt het antwoord terug, en ieder telt er één bij op.

| Deel | In de rij | In code |
| basisgeval | de voorste weet het meteen | `if n == 1: return 1` |
| kleinere vraag | aan je voorganger | `plek(n - 1)` |
| antwoord afmaken | tel er één bij op | `return plek(n - 1) + 1` |

## Kijk hoe de stapel groeit en krimpt
```py
def tel(n):
    if n == 0:
        print("start")
        return
    print("heen", n)
    tel(n - 1)
    print("terug", n)

tel(3)
---
heen 3
heen 2
heen 1
start
terug 1
terug 2
terug 3
```
Wat vóór de aanroep staat, gebeurt op de heenweg. Wat erna staat, wacht tot de binnenste klaar is.
!pic nld-aanroepen | Elke aanroep wacht op degene erboven.

## Vertrouw erop dat het kleinere geval klopt
Probeer niet alle lagen tegelijk in je hoofd te houden. Stel dat de functie al werkt voor een kortere lijst. Hoe maak je daar het hele antwoord van?

::: De som van een lijst
? som([5, 2, 8]) met som(l) = l[0] + som(l[1:]) en som([]) = 0
5 + som([2, 8])
som([2, 8]) = 2 + som([8]) = 2 + 8 + som([]) = 10
5 + 10 = 15
= 15
:::

## Drie manieren om vast te lopen
1. Er is geen basisgeval.
2. De invoer wordt niet kleiner: `f(n)` in plaats van `f(n - 1)`.
3. Je springt over het basisgeval heen: met `f(n - 2)` en stop bij 0 mis je bij oneven getallen de nul. Ook dan gaat het eeuwig door.

Python stopt na ongeveer duizend lagen met een RecursionError.

## Lus of recursie?
Tellen of optellen kan net zo goed met een for-lus, en die is vaak sneller. Recursie wint bij dingen die zelf uit kleinere stukken bestaan: mappen in mappen, bomen, een doolhof, merge sort. Pas ook op voor dubbel werk: `fib(n - 1) + fib(n - 2)` rekent dezelfde getallen steeds opnieuw uit.

## Tekenen met een regel
Teken een streep van 8 cm. Zet aan het eind twee strepen die half zo lang zijn, schuin naar links en rechts. Doe hetzelfde bij elk nieuw uiteinde. Stop onder de 1 cm: dat is je basisgeval. Hoeveel strepen heb je getekend? Tel per laag.
