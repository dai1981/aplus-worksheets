## Function or procedure? Ask: "Do I get something back?"

- *"Fetch me the newspaper!"* You get something: a **function**.
- *"Ring the bell!"* Something happens, you hold nothing in your hand: a **procedure**.

```text
function area(w, h)              procedure greet(name)
    return w * h                     print("Hello " + name)
endfunction                      endprocedure

a = area(4, 5)                   greet("Sioned")
```

::: Notice how they are called
? What is wrong with a) `area(4, 5)` on its own b) `x = greet("Tom")`?
= a) The result comes, and nobody takes it. b) Nothing comes back that could be stored
:::

::: Which would you make?
? a) check whether a year is a leap year b) draw a line of 40 stars c) work out the postage d) empty the screen
= function: a, c. procedure: b, d
:::

## Local and global

| | Local | Global |
| made | inside a subprogram | in the main program |
| can be seen | only there | everywhere |
| lives | until the subprogram ends | until the program ends |

::: Why are local ones better? Two reasons
= Another subprogram can’t change them by accident; the same name can be used elsewhere. And: they take up memory only as long as they are needed
:::

```py
def add_vat(price):
    price = price * 1.2
    return price

price = 10
print(add_vat(price), price)
---
12.0 10
```

::: Why is the second still 10?
= Inside, *price* is a local copy. The one outside is another variable with the same name
:::

## Dice and other chances

`random(1, 6)` gives 1, 2, 3, 4, 5 or 6: **both ends are included**. In Python `random.randint(1, 6)` does the same. But beware: `random.randrange(1, 6)` goes only up to 5!

::: Write it
? a) a card value from 2 to 14 b) an even number from 2 to 20 c) a lottery number up to 59 d) heads or tails
= a) random(2, 14) b) 2 * random(1, 10) c) random(1, 59) d) `if random(0, 1) == 0 then …`
:::

::: Two dice: which one is right?
? A: `random(2, 12)` B: `random(1, 6) + random(1, 6)`
= B. With A, 2 would come as often as 7. With real dice 7 is six times as likely
:::

::: A random place in an array
? `names` has 30 entries.
= `names[random(0, 29)]`, or `random(0, names.length − 1)`
:::

Really random? No: *pseudo-random*. A formula calculates one number from the last, starting from a **seed**. With the same seed you get the same sequence.

```py
import random
random.seed(7)
a = [random.randint(1, 6) for i in range(5)]
random.seed(7)
b = [random.randint(1, 6) for i in range(5)]
print(a == b)
---
True
```

::: What is that good for?
= You can repeat a test exactly. In many games you type in a seed, and get the same world as your friend
:::

## In the exam: six marks for one function

> *Write a function* `grade` *that receives a mark from 0 to 100 and returns "Distinction" (from 70), "Merit" (from 55), "Pass" (from 40) or "Fail".*

```py
def grade(mark):
    if mark >= 70:
        return "Distinction"
    elif mark >= 55:
        return "Merit"
    elif mark >= 40:
        return "Pass"
    else:
        return "Fail"

for m in [70, 69, 40, 39]:
    print(m, grade(m))
---
70 Distinction
69 Merit
40 Pass
39 Fail
```

::: Where are the marks?
= Head with name and parameter (1), three comparisons in the right order (up to 3), **return** and not print (1), the end or indentation (1). Nowhere does it say *input*! The mark arrives by way of the parameter
:::

::: The dearest slip
? Pupil: `def grade(mark):` and then straight away `mark = int(input())`
= This overwrites what was handed over. If it says "receives", then there is no input in the function
:::

## Use what there is

::: Three functions, one after another
? `isEven(n)` gives True or False. Use it to count how many even numbers are in the array *nums*.
```text
count = 0
for i = 0 to nums.length - 1
    if isEven(nums[i]) then
        count = count + 1
    endif
next i
```
= You needn’t know *how* isEven works. That is precisely the point
:::
