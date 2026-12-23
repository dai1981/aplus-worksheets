## Definition and call

```csp
PROCEDURE price(tickets, isMember) {
  cost ← tickets * 12
  IF (isMember) {
    cost ← cost - 5
  }
  RETURN(cost)
}
DISPLAY(price(3, true))
DISPLAY(price(1, false))
---
31 12
```

- **Parameters** stand in the *definition*: `tickets`, `isMember`. They are empty places.
- **Arguments** stand in the *call*: `3`, `true`. They fill the places, in the same order.

::: What is wrong?
? DISPLAY(price(true, 3))
The order is swapped: tickets becomes true.
= The arguments must be in the order of the parameters. The computer does not go by names or by sense.
:::

## RETURN or DISPLAY?

DISPLAY shows something to a *human being*. RETURN gives something to the *program*. If you want to go on calculating with it, it must be RETURN.

| | You can write … |
| with RETURN | `total ← price(3, true) + price(1, false)` |
| with DISPLAY only | just `price(3, true)` in a line by itself |

And: RETURN **ends** the procedure at once. Whatever stands below it is not run any more.

::: Dead code
? A procedure contains the three lines `x ← x + 1`, `RETURN(x)`, `DISPLAY("done")`. When does "done" appear?
= Never.
:::

## Calls within calls: from the inside to the outside

::: f(f(3))
? f(n) returns `n * 3 + 4`.
Inside: f(3) = 13
Outside: f(13) = 39 + 4 = 43
= 43
:::

::: The blank, backward
? f(n) returns `n * 4 + ?`, and f(1) + f(3) shows 34.
f(1) = 4 + ?, f(3) = 12 + ?
16 + 2 × ? = 34
2 × ? = 18
= 9
:::

::: And with a square
? f(n) returns `n * ? + 6`, and f(f(4)) shows 60. Which of the numbers 2, 3, 4, 5 is it?
Try 3: f(4) = 18, f(18) = 54 + 6 = 60 ✓
= 3. If a variable appears twice, trying out the choices is quicker than algebra. That is allowed!
:::

## Procedural abstraction

You use `LENGTH(aList)` without knowing how the length is found. That is enough: *what* it does, *what* goes in, *what* comes out. This has three advantages, and the exam asks for each of them:

1. **Readable:** `IF (isLeap(year))` can be understood at once.
2. **Reusable:** write once, call often.
3. **Changeable:** if you make the inside faster, nothing changes for the callers, *as long as* it still gives the same results.

::: Recognize repetition
? In a program the same five lines stand in four places, only with a different number each time. What do you do?
= Make a procedure of it, with this number as a *parameter*. A parameter makes a solution for *one* case into a solution for *many*.
:::

## Local variables

```csp
x ← 1
PROCEDURE change(n) {
  n ← n + 10
  RETURN(n)
}
y ← change(x)
DISPLAY(x)
DISPLAY(y)
---
1 11
```

Only the *copy* called n was changed, not x. If you write only `change(x)` without storing the result, it is lost.

## Libraries and APIs

A **library** is a collection of finished procedures. The **API** describes how to use them: names, parameters, results.

::: Read an API
? *randomColor(n)*: returns a list of n color names. n must be from 1 to 10. What do you get from randomColor(3), and what may happen with randomColor(12)?
= A list with three names. For 12 the description promises nothing: an error or nonsense is possible. That is why the documentation must also state the *limits*.
:::

Why libraries? Less work, and the code has been tested by thousands. But you should know *who* maintains it and under what license.

## For the Create task

You need a procedure of **your own** that

- has at least one **parameter** which *influences* what it does,
- contains **sequencing, selection, and iteration**,
- and is **called** in your program.

```csp
PROCEDURE countOver(scores, limit) {
  n ← 0
  FOR EACH s IN scores {
    IF (s > limit) {
      n ← n + 1
    }
  }
  RETURN(n)
}
DISPLAY(countOver([8, 3, 9], 5))
DISPLAY(countOver([8, 3, 9], 8))
---
2 1
```

Everything is in here: the parameter `limit`, a loop, an IF, and a result. The two calls with *different* arguments lead to *different* results: exactly what you will be asked to explain.

**Take it further:** change countOver so that it returns not the number but the *list* of the scores over the limit. Which three lines must be changed? *(The start value, the line in the IF, and what the name promises.)*
