## Plates after the wedding

In the kitchen behind the wedding tent somebody washes plates and puts each on the pile. Somebody else takes plates off. From where? From the top, of course. The plate that was washed last goes out first. Nobody gets at the lowest plate as long as others lie on it. This is a **stack**, and the rule is called **LIFO**: last in, first out.

| Word | Plates | In Python |
| push | put one on | `s.append(x)` |
| pop | take one off | `s.pop()` |
| top | the uppermost | `s[-1]` |
| peek | only look at it | `s[-1]`, without removing |
| underflow | taking from nothing | `pop` on an empty list: IndexError |
| overflow | the shelf is full | hardly happens with lists |

The **end** of the list is the top. If you work with `insert(0, x)` and `pop(0)`, it is a stack as well, but each time all elements have to move up.

## Trace it with a pencil

| Step | Stack, top on the right |
| push 4 | 4 |
| push 9 | 4 9 |
| pop → 9 | 4 |
| push 7 | 4 7 |
| push 2 | 4 7 2 |
| pop → 2 | 4 7 |

::: Order of leaving
? Push A, push B, pop, push C, push D, pop, pop, pop. In which order do they leave?
B goes first, with A lying below. Then C and D are put on.
D, C, A.
= B D C A
:::

::: Impossible order
? 1, 2, 3 are pushed in this order, with pops at any time. Can they leave in the order 3 1 2?
For 3 to be the first, all three must be on the pile: 1 2 3.
After the 3, the 2 lies on top; the 1 is under it.
= no; after 3 only 2 can follow
:::

## The two functions that the board wants

```py
def push(s, x):
    s.append(x)

def pop(s):
    if s == []:
        print("Underflow")
    else:
        return s.pop()

st = []
push(st, 10)
push(st, 25)
print(pop(st), pop(st))
pop(st)
---
25 10
Underflow
```

The question whether the stack is empty must come **before** the `pop`. Without it a mark is lost, and in real life the program is.

## The usual 3-mark question

“A dictionary holds names and marks. Write `PUSH` that puts the names with more than 75 marks on a stack, and `POP` that takes all of them off and displays them. When the stack is empty, print *Stack Empty*.”

```py
def PUSH(D):
    S = []
    for k in D:
        if D[k] > 75:
            S.append(k)
    return S

def POP(S):
    while S:
        print(S.pop(), end=" ")
    print("Stack Empty")

D = {"Om": 76, "Joy": 45, "Tina": 89}
POP(PUSH(D))
---
Tina Om Stack Empty
```

`while S:` means: as long as something is in it. Note the order of the output: Tina was the last in and is the first out. Whoever writes “Om Tina” has read a queue.

Read three things out of the text of the question: **What** is pushed (the name, the marks, the whole record)? **Which** elements? What is to be **printed**, what **returned**?

::: What is pushed?
? L has the records `["Pen", 10]`, `["Bag", 900]`, `["Shoe", 1500]`. Push only the *names* of things above 500. Which line belongs in the loop?
The price is r[1], the name r[0].
= if r[1] > 500: S.append(r[0])
:::

## Where stacks work in secret

- **Undo.** Every step is pushed. Ctrl+Z pops the last one.
- **The Back button** of the browser.
- **Calling functions.** If f calls g, and g calls h, then h must be finished first. Python keeps a stack of calls. If a function calls itself without end, this stack becomes full: *RecursionError*, a real overflow.
- **Brackets.** Every opening bracket is pushed, and every closing one must match the one on top.

```py
def ok(t):
    s = []
    pair = {")": "(", "]": "["}
    for c in t:
        if c in "([":
            s.append(c)
        elif c in pair:
            if s == []:
                return False
            if s.pop() != pair[c]:
                return False
    return s == []
print(ok("(a[1] + 2)"), ok("(a[1)]"))
---
True False
```

At the end the stack must be empty, otherwise a bracket has remained open.

## Turning round

What is pushed letter by letter comes out the other way round: “NAMO” becomes “OMAN”. A stack is a machine for reversing. A decimal number can be turned into binary with it too: push the remainders, then pop them. Now you see why one reads the remainders from below.

## Not to be confused

The line at the ticket window is a **queue**: first in, first out. In your syllabus only the stack is examined. But in a multiple-choice question FIFO is always the wrong answer that looks right.

## A tower of matchboxes

Paste numbers from 1 to 6 on matchboxes. One partner reads out orders, the other builds: push 3, push 5, pop. At the same time the first one follows the list in Python. After ten orders compare. Then the riddle: with a single stack, which orders of leaving are possible for four boxes? There are 24 orders in all, and only 14 of them can be achieved. Find one that is impossible, and explain it to the rest of the table with the boxes in your hand.
