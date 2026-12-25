## Everything that is connected

Towns and highways. People and friendships. Web pages and links. Courses and their prerequisites. A **graph** needs only two things: nodes and the edges between them.

| Kind | Meaning | Example |
| undirected | the edge works both ways | Highway 17 |
| directed | only one way | “ICS3U before ICS4U” |
| weighted | the edge has a number | minutes, kilometres, dollars |

A tree is a graph, too: connected, and with no way to walk in a circle.

## How do you store it?

!net A=60,40 B=180,40 C=300,40 D=120,130 E=240,130 A-B:4 A-D:2 B-D:1 B-C:5 B-E:8 D-E:7 C-E:3 360x165 | Five stops on a snow plough’s route, with minutes.

| Way | What it looks like | Good if |
| adjacency list | A: B 4, D 2 | there are few edges, as with roads |
| adjacency matrix | a table with one row and one column for each node | there are many edges |

A graph of 1000 towns needs a matrix with 1 000 000 fields, and nearly all of them would be empty.

## Two ways to visit everybody

**Breadth-first** goes in rings, like a wave in a pond: first all neighbours, then their neighbours. It uses a **queue**.

**Depth-first** follows one path until it ends, then steps back to the last fork. It uses a **stack**, or recursion.

```py
from collections import deque
g = {"A": ["B", "D"], "B": ["A", "C", "D", "E"], "C": ["B", "E"],
     "D": ["A", "B", "E"], "E": ["B", "C", "D"]}

def breadth(start):
    seen = [start]
    q = deque([start])
    while q:
        for n in g[q.popleft()]:
            if n not in seen:
                seen.append(n)
                q.append(n)
    return seen

def depth(node, seen):
    seen.append(node)
    for n in g[node]:
        if n not in seen:
            depth(n, seen)
    return seen

print(breadth("A"))
print(depth("A", []))
---
['A', 'B', 'D', 'C', 'E']
['A', 'B', 'C', 'E', 'D']
```

In both, the list *seen* is what saves you. Without it, A sends you to B and B sends you back to A, for ever.

## Dijkstra: always finish the nearest one

What is the quickest way from A to C on the plough’s map? Fewest edges would be A–B–C, 9 minutes. Dijkstra’s algorithm looks at the **total time**.

| Finished | A | B | C | D | E |
| start | 0 | ∞ | ∞ | ∞ | ∞ |
| A | **0** | 4 | ∞ | 2 | ∞ |
| D | | 3 | ∞ | **2** | 9 |
| B | | **3** | 8 | | 9 |
| C | | | **8** | | 9 |

1. Of all the nodes that aren’t finished, take the one with the smallest number.
2. Finish it. Its number won’t change any more.
3. Look at its neighbours: is the way *through this node* shorter? Then write down the new number, and where it came from.

In the third row B drops from 4 to 3: the detour through D is quicker than the direct road. From C you go backwards: C came from B, B from D, D from A.

::: The answer in full
? Quickest way from A to C?
A–D–B–C
2 + 1 + 5
= 8 minutes, one less than with fewer edges
:::

It works only if no edge is negative. With minutes and kilometres that’s no problem.

## A*: with a sense of direction

If you look for a way from Toronto to Ottawa, Dijkstra also searches toward Windsor. It doesn’t know that it’s the wrong direction. The algorithm A* adds an estimate to each node: how far is it still, in a straight line? That way it looks at far fewer nodes.

The estimate must never be **too high**. A straight line is safe, because no road can be shorter.

## Which algorithm?

| Question | Algorithm |
| the fewest bus changes | breadth-first |
| Is there any way out of this maze? | depth-first or breadth-first |
| the shortest drive | Dijkstra |
| the shortest drive on a huge map, fast | A* |
| In what order can I take my courses? | topological sorting, a cousin of depth-first |

## Map your own week

Make a graph of six places in your town with the minutes you need on foot. Run Dijkstra by hand from your home. Then add −20 °C and remove every path that isn’t cleared in winter. Which distances change? You’ll see what a navigation app has to know besides the map.
