## Dots, lines and nothing else

A road map, a circle of friends, the DART, the links between web pages: draw a dot for each thing and a line for each connection, and they all look alike. That is a **graph**. The dots are *nodes*, the lines are *edges*. If a line has a number, such as minutes or kilometres, the graph is **weighted**. If it goes one way only, it is **directed**.

(In the Leaving Certificate graphs are not on the list by name. They are, though, the best example of abstraction, and Dijkstra’s algorithm is a favourite for a project on modelling.)

Here are the travel times, in minutes, between six villages:

!net A=40,90 B=140,30 C=140,150 D=250,30 E=250,150 F=350,90 A-B:7 A-C:3 C-B:2 B-D:4 C-E:8 D-E:1 D-F:6 E-F:3 400x190 | Which is the quickest way from A to F?

## How does a computer store it?

As a **matrix**, a table with a number for each pair, or as a **list of neighbours**:

```text
A: B 7, C 3
B: A 7, C 2, D 4
C: A 3, B 2, E 8
D: B 4, E 1, F 6
E: C 8, D 1, F 3
F: D 6, E 3
```

The matrix answers “Is there a road from B to E?” at once, but it is mostly empty. For a map with thousands of villages, each with three or four roads, the list is far smaller.

## Two ways of visiting everything

**Breadth-first:** first all the neighbours, then their neighbours. Like a ring in water. It uses a **queue**.

**Depth-first:** go on and on until there is no more way, then back to the last fork. Like exploring a cave with a rope. It uses a **stack** (or recursion).

::: Both from A, neighbours in alphabetical order
? In what order are the villages visited?
Breadth-first: A, then B and C, then D (from B), E (from C), then F
Depth-first: A, B, C, E, D, F
= A B C D E F and A B C E D F
:::

Look at the depth-first one. From B you go to C (A has been visited), from C to E, from E to D, from D to F. Always the alphabetically first one that you have not seen.

If all edges count the same, breadth-first finds the way with the *fewest edges*. With minutes on the edges that is no longer enough.

## Dijkstra: be patient and take the smallest

Edsger Dijkstra had the idea in 1956, in a café, in about twenty minutes. The rule: *of all villages not yet finished, take the one with the smallest distance so far. Finish it, and look whether its neighbours can be reached more quickly through it.*

| Finished | A | B | C | D | E | F |
| start | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| A | **0** | 7 | 3 | ∞ | ∞ | ∞ |
| C | | 5 | **3** | ∞ | 11 | ∞ |
| B | | **5** | | 9 | 11 | ∞ |
| D | | | | **9** | 10 | 15 |
| E | | | | | **10** | 13 |
| F | | | | | | **13** |

Look at B. At first it had 7, straight from A. By way of C it is only 3 + 2 = 5. So the 7 is crossed out. The *direct* road is not always the quickest.

To find the way itself, note with every improvement *where you came from*, and go backwards: F from E, E from D, D from B, B from C, C from A. So the route is **A – C – B – D – E – F, 13 minutes**. It uses more roads than any other sensible route.

**Why is it right?** When C is finished with 3, could there be a shorter way to it that we have not seen? It would have to go through some other village, and all of those are already 3 or more away. As no road takes less than zero minutes, it cannot become shorter. That is also why Dijkstra fails with *negative* weights.

## A*: with a nose for the goal

Dijkstra spreads out evenly in all directions. If you drive from Athlone to Galway, it also looks at Dublin. **A\*** adds a guess to each distance: how far is it still to the goal *as the crow flies*? Villages in the wrong direction get a large total and come later.

> total = distance so far + estimate to the goal

The estimate must never be **too large**, or A\* may miss the best way. The straight line is always safe, since no road is shorter than that. If the estimate is 0 everywhere, A\* is just Dijkstra again.

## In code

```py
import heapq
roads = {"A": {"B": 7, "C": 3}, "B": {"A": 7, "C": 2, "D": 4},
         "C": {"A": 3, "B": 2, "E": 8}, "D": {"B": 4, "E": 1, "F": 6},
         "E": {"C": 8, "D": 1, "F": 3}, "F": {"D": 6, "E": 3}}
best = {"A": 0}
todo = [(0, "A")]
while todo:
  dist, here = heapq.heappop(todo)
  for there, minutes in roads[here].items():
    if dist + minutes < best.get(there, 999):
      best[there] = dist + minutes
      heapq.heappush(todo, (best[there], there))
print(best)
---
{'A': 0, 'B': 5, 'C': 3, 'E': 10, 'D': 9, 'F': 13}
```

The heap hands over the smallest item each time. Change one road, run it again, and see whether you can predict the result beforehand.

## Check yourself

1. The road C–B is closed. How long does A to F take now?
2. Which structure belongs to breadth-first, and which to depth-first?
3. Can the shortest way have more edges than another way?

*Answers: 1. 14 minutes, by C and E: 3 + 8 + 3. 2. A queue, a stack. 3. Yes. Our example shows it.*
