## Can it be solved at all?

Before you choose a method there are two questions.

**1 Is it computable?** Alan Turing proved in 1936 that there are problems which *no* program can ever solve. The most famous: *Will this program ever stop?*

::: The proof as a trick
Suppose there were a program HALT(p) which always tells correctly whether p stops. Then I build TROUBLE: "Ask HALT about me. If it says I stop, loop for ever. If it says I don’t, stop."
? What does HALT say about TROUBLE?
= Whatever it says is wrong. So HALT can’t exist
:::

**2 Is it tractable?** That is, can it be done in *reasonable* time (polynomial)? Or is it **intractable**, such as O(2ⁿ)? Then you will have to be satisfied with good instead of perfect.

::: Timetables
? 30 parcels, in which order? Trying all orders is 30 × 29 × 28 × …
= About 265 with 30 noughts. Computable, yes. Tractable, no
:::

## Backtracking: as far as you can, then one step back

Four queens on a 4 × 4 board, none may attack another.

!draw 440 210 ; r 130 10 45 45 L+K 0 ; r 175 10 45 45 Y+K 0 ; r 220 10 45 45 L+K 0 ; r 265 10 45 45 W+K 0 ; r 130 55 45 45 W+K 0 ; r 175 55 45 45 L+K 0 ; r 220 55 45 45 W+K 0 ; r 265 55 45 45 Y+K 0 ; r 130 100 45 45 Y+K 0 ; r 175 100 45 45 W+K 0 ; r 220 100 45 45 L+K 0 ; r 265 100 45 45 W+K 0 ; r 130 145 45 45 W+K 0 ; r 175 145 45 45 L+K 0 ; r 220 145 45 45 Y+K 0 ; r 265 145 45 45 L+K 0 ; t 197 40 "Q" 22 ; t 287 85 "Q" 22 ; t 152 130 "Q" 22 ; t 242 175 "Q" 22 | A solution: one queen in each row, none on the same column or diagonal

```py
def ok(cols, c):
    r = len(cols)
    for i in range(r):
        if cols[i] == c or abs(cols[i] - c) == r - i:
            return False
    return True

def solve(n, cols):
    if len(cols) == n:
        return cols
    for c in range(n):
        if ok(cols, c):
            answer = solve(n, cols + [c])
            if answer:
                return answer
    return None

print(solve(4, []))
print(solve(8, []))
---
[1, 3, 0, 2]
[0, 4, 7, 5, 2, 6, 1, 3]
```

::: Where is the "going back"?
= In `return None`: the for loop one level up then takes the *next* c. The call stack remembers all junctions for us
:::

::: How much does it save?
? Each queen in any column: 8 to the power of 8. How many are that?
8 × 8 × 8 × 8 × 8 × 8 × 8 × 8 = 16,777,216
= Nearly 17 million. Backtracking cuts off entire branches early, and needs some hundreds of steps to get to the first one
:::

## Heuristics: rules of thumb

*Always drive to the nearest one next.* That isn’t always the best, but quick, and often only a little longer.

::: Show that it can go wrong
? Along a road: start at 0, houses at −3, 2, 7 (in km). Nearest first?
0 → 2 → −3 → 7: 2 + 5 + 10 = 17
0 → −3 → 2 → 7: 3 + 5 + 5 = 13
= 17 instead of 13. A heuristic gives a **good enough** answer, with no guarantee
:::

Where else? Virus scanners (it *behaves* like a virus), chess, satnavs (A*).

## Divide and conquer

Split up → solve the parts → put them together. Binary search (throws one half away), merge sort, quick sort.

::: What is the condition?
= The parts must be of the *same kind* as the whole, only smaller, and independent of each other. Then recursion fits like a glove
:::

## Data mining

Looking for patterns in masses of data that *nobody has asked about beforehand*.

::: For and against
? A supermarket finds that whoever buys nappies on a Friday often buys beer too.
= For: better stock, offers that fit. Against: a pattern is not a reason (*correlation ≠ causation*); privacy; and whoever searches for long enough will always find some sort of coincidence
:::

## Modelling, visualisation, pipelining, thinking concurrently

| Method | Use it when … | Example |
| performance modelling | trying it out for real is dear or dangerous | 50,000 visitors at once on a ticket site |
| visualisation | figures alone say nothing | a heat map of accidents |
| pipelining | steps follow one another, with many items | sandwiches on a line |
| concurrency | parts don’t depend on each other | rendering each frame of a film separately |

::: Concurrent or not?
? a) add up two halves of a list b) follow a chain of 1,000 clues, each of which needs the one before c) 200 web pages to load
= a) yes, then add the two sums b) no c) yes
:::

::: The price of concurrency
? Two threads both do `stock = stock − 1`. The stock is 5. Why can it be 4 at the end?
= Both read 5, both write 4. The access has to be locked. It is harder to write, and to test, as the fault turns up only now and then
:::

## Abstraction at this level

::: Give two sorts
? The map of the Tube is the usual example. Find a better one from programming.
= **Data abstraction**: you use a *stack* with push and pop, and don’t care whether there is an array or a linked list behind it. **Procedural abstraction**: `sort(list)` says *what*, not *how*
:::

::: Which method? Six cases
? a) sudoku b) route for a van with 40 stops c) shopping habits d) sort 10 million rows e) will a bridge stand up to a storm? f) find a word in a sorted dictionary
= a) backtracking b) heuristic c) data mining d) divide and conquer e) modelling f) divide and conquer (binary)
:::
