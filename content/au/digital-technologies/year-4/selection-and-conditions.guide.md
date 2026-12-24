## You must be this tall

At the show there's a sign in front of the Ferris wheel: *You must be **taller than** 120 cm*. Priya is exactly 120. "Sorry," says the man. "It says *taller than*." Is that fair? It's exact. Computers are like that man.

::: Three children
? *height > 120?* – Jonah 119, Priya 120, Kai 121
= false, false, true
:::

## The signs

| Sign | Say | Is it true for exactly 120? |
| > 120 | greater than | no |
| < 120 | less than | no |
| = 120 | equal to | yes |

The crocodile isn't much help here. Better: the **big** open side always points to the bigger number. Read from **left to right**, like a sentence: *height – is greater than – 120*.

::: True or false?
? lives = 3. a) *lives > 3* b) *lives = 3* c) *lives < 5* d) *5 > lives*
= a) false b) true c) true d) true (the same as c, read from the other side!)
:::

## A condition is a question, not a job

*lives = 0* doesn't **make** lives 0. It **asks**: is it 0? The answer is only ever *true* or *false*.

## Two at once

```blocks
if height > 120 and ticket = yes then
  say "Hop on!"
else
  say "Not today"
| Both have to be true.
```

::: Who may get on?
? a) 130 cm, no ticket b) 121 cm, ticket c) 110 cm, ticket
= only b. With **and** one *no* is enough to stop you. With **or** one *yes* would be enough
:::

## More than two ways

The UV index in Australia tells you how strong the sun is:

```blocks
if uv < 3 then
  say "Low. Have fun!"
else
  if uv > 10 then
    say "Extreme! Stay in the shade."
  else
    say "Hat, shirt, sunscreen."
| An if in the else of another one.
```

::: What does it say?
? uv is a) 2 b) 3 c) 10 d) 11
3 is not < 3. 10 is not > 10.
= a) Low b) Hat, shirt, sunscreen c) Hat, shirt, sunscreen d) Extreme
:::

## Test numbers

For *uv > 10* test **10** and **11**. For *uv < 3* test **2** and **3**. If the edges are right, the middle's right as well.

::: Which would you test?
? *if age > 12 then teenager*
= 12 and 13
:::

## Make a machine that decides

Choose: a lunch box that says whether it's healthy, a dog door that recognises your dog, a fishing ruler (*under 40 cm: put it back!*). Write the conditions with **>**, **<** or **=**, and list your edge numbers. Then let someone else feed your machine. Does it ever say something that you didn't want?
