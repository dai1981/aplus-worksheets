## True or false? There is no "a bit"

People say: "It’s sort of warm." Computers can’t do anything with that. *temperature > 20* is **true**, or it is **false**. No third thing.

::: Decide
? temperature is 20. a) temperature > 20 b) temperature < 25 c) temperature = 20
= a) false b) true c) true
:::

## A line helps

!line 0 10 1 6 | Lives: the dot is at 6. Everything to the right of it is *more than 6*.

::: On the line
? For which whole numbers from 0 to 10 is *lives > 6* true? For which is *lives < 3* true?
= 7, 8, 9, 10; and 0, 1, 2
:::

::: The gap
? A game says: *if lives > 3 say Strong. If lives < 3 say Weak.* What does it say when lives is 3?
= Nothing at all! 3 is neither. That is a hole in the program
:::

Holes like this are typical. Always ask: *And what about the number itself?*

## AND, OR, NOT

A swimming pool: *You may go on the big slide if you are over 1.20 m **and** can swim.*

| Taller than 1.20 m | Can swim | **and** | **or** |
| yes | yes | true | true |
| yes | no | false | true |
| no | yes | false | true |
| no | no | false | false |

::: Which word belongs there?
? a) *You get in free if you are under 4 ___ over 80.* b) *The safe opens if the key is in ___ the number is right.*
= a) or: nobody can be both! b) and
:::

**not** turns it round: *not raining* is true when *raining* is false.

::: Untangle
? It is Sunday. It is dry. Is it true? a) Sunday **and** raining b) Sunday **or** raining c) Sunday **and not** raining
= a) false b) true c) true
:::

## A ladder of questions

```blocks
if score > 90
  say Gold
else
  if score > 60
    say Silver
  else
    say Bronze
```

::: Who gets what?
? 95, 90, 61, 12
95 > 90: Gold. 90 > 90 is false, but 90 > 60: Silver. 61 > 60: Silver. 12: neither <!--wrong-->
= Gold, Silver, Silver, Bronze
:::

::: The ladder upside down
? Somebody asks first *score > 60: Silver*, and only then *score > 90: Gold*. What does a player with 95 get?
95 > 60 is true at once
= Silver! Nobody ever gets Gold. Begin with the **hardest** condition
:::

## Test like a pro

For *if age > 11* you need no hundred tests. Three are enough: **10, 11, 12**. One before the edge, the edge, one after it.

::: Which three?
? *if height < 150*
= 149, 150, 151
:::

## A greenhouse that thinks

```blocks
forever
  if temperature > 28
    open the window
  else
    close the window
```

::: A day in the greenhouse
? 8 a.m. 15 degrees, 11 a.m. 28 degrees, 2 p.m. 33 degrees, 7 p.m. 22 degrees. When is the window open?
= Only at 2 p.m. At 11 it is exactly 28, not more
:::

::: Improve it
? The window should open only if it is hot **and** there is no storm. How does the condition go?
= *temperature > 28 and not stormy*
:::

With a **micro:bit**, which can feel how warm it is, you could really build it, with a small motor and a shoe box.
