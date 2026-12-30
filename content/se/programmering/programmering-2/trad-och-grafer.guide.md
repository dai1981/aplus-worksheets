## Snabbaste vägen hem med båt
!pic sed-farjor no,ka,vi,va | Vikterna är restider i minuter.
Direktbåten känns självklar, men ibland är två korta turer snabbare. Dijkstras algoritm hittar den bästa vägen genom att alltid gå vidare från den nod som just nu är närmast start.

::: Dijkstra för hand
? Kanter: A–B 7, A–C 2, C–B 3, B–D 4, C–D 9. Hitta kortaste vägen från A till D.
A klar med 0. B får 7, C får 2.
C klar med 2. B förbättras till 5, D får 11.
B klar med 5. D förbättras till 9.
D klar med 9.
= 9 minuter via A–C–B–D.
:::
Regeln som gör att det fungerar: när en nod är klar kan ingen omväg bli kortare, eftersom alla vikter är noll eller större. Med negativa vikter faller resonemanget.

## I kod med en prioritetskö
```py
import heapq
g = {"A": {"B": 7, "C": 2}, "B": {"D": 4}, "C": {"B": 3, "D": 9}, "D": {}}

def dijkstra(start):
    klart, ko = {}, [(0, start)]
    while ko:
        d, n = heapq.heappop(ko)
        if n in klart:
            continue
        klart[n] = d
        for m, v in g[n].items():
            heapq.heappush(ko, (d + v, m))
    return klart

print(dijkstra("A"))
---
{'A': 0, 'C': 2, 'B': 5, 'D': 9}
```

## Bredd eller djup?
| | Bredden först | Djupet först |
| hjälpstruktur | kö | stack eller rekursion |
| hittar minst antal kanter | ja | nej |
| minne | kan bli stort | växer med djupet |
| passar till | närmaste träffen | labyrinter, cykler, beroenden |

## Matris eller lista?
En graf med 1 000 noder kräver en miljon rutor som matris. Har varje nod i snitt fyra grannar är nästan alla rutor noll. Då är en grannlista mycket sparsammare. Matrisen vinner när grafen är tät eller när du ofta frågar ”finns kanten?”.

## Ta bort i ett sökträd
- Ett löv tas bort direkt.
- En nod med ett barn ersätts av barnet.
- En nod med två barn ersätts av det minsta värdet i höger delträd, och det tas bort därifrån.
Kontrollera efteråt med inorder. Kommer värdena i ordning är trädet helt.

## Uttryck som träd
!tree ·(+(3,4),−(9,2)) | Postorder ger 3 4 + 9 2 − ·, inorder ger uttrycket utan parenteser.
Så läser en kompilator matematik. Värdet räknas ut nerifrån: 7 gånger 7 är 49.

## Övning: minsta möjliga elnät
Rita sex stugor och skriv ut avstånden. Alla ska få el med så lite kabel som möjligt. Välj om och om igen den kortaste kabeln som inte skapar en rundväg. Jämför med en kompis: kan två olika nät ha samma totala längd?
