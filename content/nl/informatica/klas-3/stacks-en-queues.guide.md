## Ctrl+Z begrijpt je
Je typt “dijk”, maakt het vet, en typt “en”. Eén keer Ctrl+Z haalt “en” weg, nog een keer haalt het vet weg. Altijd de **laatste** handeling eerst. Onder de knop zit een stapel handelingen.

Bij de bakker werkt het andersom. Je trekt een nummertje, en wie het eerst kwam wordt het eerst geholpen. Zou de bakker een stack gebruiken, dan ging de eerste klant pas ’s avonds naar huis.
!draw 360 170 ; r 20 110 90 32 O K 2 ; r 20 78 90 32 B K 2 ; r 20 46 90 32 G K 2 ; t 65 131 "krat 1" 13 W ; t 65 99 "krat 2" 13 W ; t 65 67 "krat 3" 13 W ; > 65,40 65,14 R ; t 90 24 "eruit" 13 ; o 200 110 15 B ; o 245 110 15 O ; o 290 110 15 G ; t 200 145 "laatste" 12 ; t 290 145 "eerste" 12 ; > 312,110 345,110 R ; t 330 96 "eruit" 13 ; t 245 70 "rij bij de bakker" 13 | Bij de stapel gaat de laatste krat er het eerst af, bij de rij mag de eerste het eerst.

## Volg een stack met pen en papier

| Opdracht | Stack, top rechts | Eruit |
| push(4) | 4 | |
| push(9) | 4 9 | |
| pop | 4 | 9 |
| push(1) | 4 1 | |
| pop | 4 | 1 |
| pop | leeg | 4 |

Nog een pop op een lege stack geeft een fout: **underflow**. Kijk daarom eerst of er iets op ligt.

## Dezelfde opdrachten, andere uitkomst
::: Stack en queue naast elkaar
? Erin gaan achter elkaar A, B, C. Dan gaan er twee uit. Wat blijft er over?
Stack: eerst C eruit, dan B. Over: A.
Queue: eerst A eruit, dan B. Over: C.
= Bij de stack A, bij de queue C
:::

## In Python
```py
from collections import deque
stapel = []
stapel.append("a")
stapel.append("b")
print(stapel.pop())
rij = deque(["Noor", "Sem", "Imane"])
rij.append("Bram")
print(rij.popleft())
print(len(rij))
---
b
Noor
3
```
Met een gewone lijst kun je ook `pop(0)` doen, maar dan schuift alles één plek op. Bij een lange rij kost dat veel tijd. Daarom is er deque.

## Haakjes controleren
Een editor kleurt haakjes die niet kloppen. Dat gaat met een stack: een openend haakje erop, een sluitend haakje haalt het bovenste eraf. Passen ze bij elkaar?

| Tekst | Wat gebeurt er? |
| `(a[1])` | [ hoort bij ], ( hoort bij ). Stack leeg: goed. |
| `(a[1)]` | bovenop ligt [, maar er komt een ). Fout. |
| `((a)` | klaar, maar er ligt nog een ( op. Fout. |

Tellen alleen is niet genoeg: in de tweede regel zijn er van elke soort precies genoeg.

## Wachten met voorrang
Op de huisartsenpost geldt niet zuiver “wie het eerst komt”. Iemand met pijn op de borst gaat voor een verstuikte teen. Dat is een **prioriteitsqueue**: iedereen krijgt een urgentie, en pas bij gelijke urgentie telt de tijd.

## Bouw je eigen terugknop
Leg briefjes neer met de namen van websites. Eén stapel is “terug”, een tweede “vooruit”. Klik je op terug, dan gaat het bovenste briefje naar de andere stapel. Bezoek je een nieuwe site, wat gebeurt er dan met de stapel “vooruit”? Controleer het in je echte browser.
