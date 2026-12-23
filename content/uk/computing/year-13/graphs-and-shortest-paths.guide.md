## Seven bothies in the hills

You are planning a walk between mountain huts. Numbers: hours.

!draw 440 230 ; - 50,120 150,45 K 2 ; - 50,120 150,190 K 2 ; - 150,45 150,190 K 2 ; - 150,45 270,45 K 2 ; - 150,190 270,190 K 2 ; - 270,45 270,190 K 2 ; - 270,45 390,120 K 2 ; - 270,190 390,120 K 2 ; o 50 120 18 L+K ; o 150 45 18 L+K ; o 150 190 18 L+K ; o 270 45 18 L+K ; o 270 190 18 L+K ; o 390 120 18 Y+K ; t 50 126 "A" 17 ; t 150 51 "B" 17 ; t 150 196 "C" 17 ; t 270 51 "D" 17 ; t 270 196 "E" 17 ; t 390 126 "F" 17 ; t 88 74 "4" 16 R ; t 88 172 "2" 16 R ; t 138 122 "1" 16 R ; t 210 36 "5" 16 R ; t 210 212 "8" 16 R ; t 284 122 "2" 16 R ; t 342 74 "6" 16 R ; t 342 172 "3" 16 R | From A to F, please, as quickly as possible

## Storing it

| | A | B | C | D | E | F |
| A | – | 4 | 2 | – | – | – |
| B | 4 | – | 1 | 5 | – | – |
| C | 2 | 1 | – | – | 8 | – |
| D | – | 5 | – | – | 2 | 6 |
| E | – | – | 8 | 2 | – | 3 |
| F | – | – | – | 6 | 3 | – |

::: What do you notice about this matrix?
= It is a mirror image along the diagonal: the graph is **undirected**. 8 edges, but 36 cells; with few edges an adjacency *list* takes less room: `A: {B: 4, C: 2}` …
:::

## Two ways to explore

**Breadth-first (queue):** ripples on a pond. **Depth-first (stack):** into the maze with one hand on the wall.

::: From A, neighbours in alphabetical order
Breadth-first: queue A → visit A, in with B, C → visit B, in with D → visit C, in with E → visit D, in with F → E → F
Depth-first: A → B → C → E → D → F
= Breadth: A B C D E F. Depth: A B C E D F
:::

::: Why does depth-first go from C to E and not to D?
= Because C has no edge to D. From B we went to C first (alphabetically), and there we go on as deep as possible
:::

::: Which one for what?
? a) fewest changes on a journey by train b) is there a way out of the maze at all? c) friends of friends
= a) and c) breadth-first: it finds what is *near* first b) either; depth-first needs less memory if it is wide
:::

## Dijkstra, step by step

**Rule:** always take the *unvisited* node with the smallest value. Improve its neighbours. Tick it off.

| Visited | A | B | C | D | E | F |
| start | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| A | **0** | 4 (A) | 2 (A) | ∞ | ∞ | ∞ |
| C | | 3 (C) | **2** | ∞ | 10 (C) | ∞ |
| B | | **3** | | 8 (B) | 10 (C) | ∞ |
| D | | | | **8** | 10 (C) | 14 (D) |
| E | | | | | **10** | 13 (E) |
| F | | | | | | **13** |

::: Follow the route back
F came from E, E from C, C from A
= A → C → E → F, 13 hours. In brackets there always stands *where from*: without it you know the length, but not the way
:::

::: Look at the C row
? B drops from 4 to 3. Why?
2 + 1 = 3, less than 4
= Going round by C is shorter than going directly. This is the heart of the algorithm (*relaxation*)
:::

::: At D: E would be 8 + 2 = 10 too. What do we do?
= Nothing: it is *not smaller*. So there are two equally short ways to F: A–C–B–D–E–F also takes 13 (2 + 1 + 5 + 2 + 3)
:::

```py
def dijkstra(graph, start):
    dist = {n: float("inf") for n in graph}
    dist[start] = 0
    todo = set(graph)
    while todo:
        u = min(todo, key=lambda n: (dist[n], n))
        todo.remove(u)
        for v in graph[u]:
            if dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]
    return dist

g = {"A": {"B": 4, "C": 2}, "B": {"A": 4, "C": 1, "D": 5},
     "C": {"A": 2, "B": 1, "E": 8}, "D": {"B": 5, "E": 2, "F": 6},
     "E": {"C": 8, "D": 2, "F": 3}, "F": {"D": 6, "E": 3}}
print(dijkstra(g, "A"))
---
{'A': 0, 'B': 3, 'C': 2, 'D': 8, 'E': 10, 'F': 13}
```

::: Why does Dijkstra not work with negative weights?
= It ticks a node off for good. A later edge of −5 could still make the way there shorter, and then it would be too late
:::

## A*: Dijkstra with a compass

Dijkstra looks in all directions. A* sorts by **f = g + h**: g is the way up to here, h an *estimate* for the rest, for example the distance as the crow flies.

::: Choose
? P: g = 6, h = 9. Q: g = 8, h = 4. Where does A* go on? And Dijkstra?
6 + 9 = 15; 8 + 4 = 12
= A*: Q. Dijkstra: P, since 6 is less than 8
:::

::: What must h fulfil?
= It must never be *too large* (**admissible**). Otherwise A* might pass by the best way. With h = 0 everywhere, A* is simply Dijkstra
:::

**Edsger Dijkstra** thought this up in 1956, in about twenty minutes, over a coffee on a café terrace in Amsterdam, without pencil and paper. *Without* paper, he said later, you are almost forced to avoid everything complicated.
