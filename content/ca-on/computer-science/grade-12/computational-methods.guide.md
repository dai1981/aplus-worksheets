## Twenty-five stops before supper

A courier in Barrie has 25 parcels in the van. In which order should she drive? A computer could try every order and take the best one. With 5 stops there are 120 orders. With 25 there are more than 15 septillion, a number with 26 digits. A computer that tests a billion a second would need hundreds of millions of years.

So the problem has an answer, a computer can find it, and still nobody can wait for it. Such a problem is called **intractable**. The art is to do something sensible anyway.

## Three words for “difficult”

| Word | Meaning | Example |
| solvable and tractable | there’s a quick algorithm | sorting, the shortest route between two points |
| intractable | there’s an algorithm, but it takes far too long | the best round trip through many stops |
| unsolvable | there can’t be an algorithm for all cases | the halting problem: will this program ever stop? |

Alan Turing proved the last one in 1936, before there was a computer to run a program on.

## A heuristic: good enough by noon

A heuristic is a rule of thumb. For the courier: *always drive to the nearest stop that is left.*

```py
def nearest_first(start, stops):
    here = start
    left = stops[:]
    route = []
    while left:
        nxt = min(left, key=lambda s: abs(s - here))
        left.remove(nxt)
        route.append(nxt)
        here = nxt
    return route

route = nearest_first(0, [-3, 2, 8, -12])
print(route)
here = 0
total = 0
for s in route:
    total += abs(s - here)
    here = s
print(total, "km")
---
[2, -3, -12, 8]
36 km
```

All stops lie on one road here, so you can check it by hand. The best tour is 2, 8, −3, −12 with 8 + 20 = 28 km. The heuristic was quick, but its way is 8 km too long. That is the deal: **fast, usually good, no guarantee.**

## Six methods and how to recognize them

| Method | Listen for | Example |
| divide and conquer | “split it in half” | merge sort, binary search |
| backtracking | “go back to the last fork” | sudoku, a maze, the eight queens |
| heuristic | “good enough” | GPS, chess programs |
| data mining | “find a pattern in lots of data” | which goods sell before a storm |
| performance modelling | “what would happen if …” | how many checkouts does a store need? |
| pipelining | “the next one starts before the first is done” | an assembly line, a CPU |

::: Which method?
? A program fills in a sudoku. It tries a 4, gets stuck six fields later, takes the 4 back and tries a 7.
It makes a decision
It finds out that this leads nowhere
It returns to the decision
= Backtracking
:::

## Pipelining on pancake day

Mixing takes 2 minutes, frying 3, serving 1. One person who makes 10 pancakes one after another needs 10 × 6 = 60 minutes. Three people in a row need 6 minutes for the first pancake. After that one comes out every 3 minutes: 6 + 9 × 3 = 33 minutes.

Why every 3 and not every 2? Because the slowest station sets the pace. That is the **bottleneck**, and making any *other* station faster doesn’t help at all.

## Thinking concurrently

Which parts could run at the same time? Ask of each part: does it need the result of another one?

- Resize 500 photos: independent. Eight cores, nearly eight times as fast.
- Add up a long column in which each line builds on the last: dependent. More cores don’t help.

And when two parts change the same thing, there’s danger. Two ticket windows both see “1 seat left” and both sell it. This is a *race condition*, and it’s the reason why databases lock a record for a moment.

## Simulating what you can’t try

How many snow ploughs does a town need? You can’t order ten storms to find out. A **simulation** throws dice instead: random snowfall, random breakdowns, a thousand winters in one second.

A model leaves things out. If yours forgets that drivers have to sleep, it will tell you that two ploughs are enough. Always ask of a model: *what isn’t in it?*

## Where it leads

In ICS4U you’re also asked to look at research and careers. Much of modern machine learning grew up in Canada. Geoffrey Hinton of the University of Toronto shared the 2024 Nobel Prize in Physics for work on artificial neural networks. He has also become one of the most prominent people to warn about the risks. You can learn both from him: how to build a method, and how to ask what it might do.

**Your turn:** pick a problem from your own week, such as the cleaning rota, the seating plan for a wedding or the timetable for exams. Is it tractable? If not, write down a heuristic in one sentence, and one case in which it goes wrong.
