## Raad het getal
Speel dit spel: iemand kiest een getal van 1 tot en met 100, jij raadt, en hij zegt “hoger” of “lager”. Begin je bij 1, 2, 3…, dan ben je lang bezig. Begin je bij 50, dan valt met één vraag de helft weg. Zonder het te weten doe je **binair zoeken**.
!steps 100 ; 50 ; 25 ; 12 ; 6 ; 3 ; 1 | Zoveel getallen blijven er hoogstens over. Na zeven keer raden heb je hem altijd.

## Lineair is soms de beste keuze

| | Lineair | Binair |
| lijst van 1000, slechtste geval | 1000 keer kijken | 10 keer kijken |
| moet gesorteerd zijn? | nee | ja |
| handig bij | een korte of rommelige lijst | vaak zoeken in een lange lijst |

Zoek je maar één keer in een ongesorteerde lijst, dan is eerst sorteren zonde van de moeite. Zoek je er duizend keer in, dan verdient het zich ruim terug.

## In code: let op de grenzen
```py
def zoek(lijst, x):
    links, rechts = 0, len(lijst) - 1
    while links <= rechts:
        m = (links + rechts) // 2
        if lijst[m] == x:
            return m
        if lijst[m] < x:
            links = m + 1
        else:
            rechts = m - 1
    return -1

print(zoek([3, 8, 12, 19, 27, 31], 27))
---
4
```
Vergeet je de + 1 of - 1, dan kan het programma eeuwig naar hetzelfde midden blijven kijken. Het antwoord −1 betekent: staat er niet in.

## Vier manieren om kaarten te sorteren
Neem de kaarten 7, 2, 9, 4.
- **Bubble**: vergelijk buren en wissel. Na één ronde: 2, 7, 4, 9. De grootste is naar achteren gedreven.
- **Selection**: zoek de kleinste en wissel hem naar voren: 2, 7, 9, 4.
- **Insertion**: zo sorteer je speelkaarten in je hand. Pak de volgende en schuif hem op zijn plek: 2, 7, 9, 4 en daarna 2, 4, 7, 9.
- **Merge**: maak twee stapels, sorteer die en rits ze in elkaar.

!cells links:_ 4* 9 / rechts:_ 2* 7 / samen:_ 2 4 7 9 noidx | Bij het ritsen hoef je alleen naar de twee voorste kaarten te kijken.

## Dubbel zo lang, hoeveel werk?
::: Een lijst groeit
? Bubble sort heeft voor 1000 namen 2 seconden nodig. Hoelang ongeveer voor 4000 namen?
De lijst is 4 keer zo lang.
Elke naam wordt met bijna alle andere vergeleken, dus het werk groeit met 4 × 4 = 16.
2 × 16 = 32.
= Ongeveer 32 seconden
:::

Merge sort zou in diezelfde tijd maar iets meer dan vier keer zo veel werk hebben. Bij vier kaarten merk je niets, bij vier miljoen namen scheelt het dagen.

## Eerlijk gesorteerd?
Sorteer je leerlingen op cijfer, dan wil je dat twee zessen op alfabet blijven staan als ze dat al deden. Zo’n methode heet **stabiel**. Bubble, insertion en merge zijn stabiel, selection niet altijd.

## Doe een wedstrijd
Schud twintig genummerde kaartjes. Groepje A sorteert met selection sort, groepje B met merge sort en vier handen. Tel de vergelijkingen, niet de seconden. Wie had er minder nodig? Doe het nog eens met een rij die al bijna goed ligt, en gebruik insertion sort. Wat valt je op?
