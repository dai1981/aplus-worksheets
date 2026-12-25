## Tall enough for the ride?

At the show, a wooden taniwha stands by the big ride. *You have to be taller than my tail: 120 cm.* The girl who works there looks once and says yes or no. Her condition is:

> height > 120

::: Three children
? Malia is 131, Jack is 118, and Sina is 120. Who gets on?
= Only Malia. Sina is **just as** tall as the tail, and not taller
:::

Sina is cross. Did the owner really want that? If the sign should let her on, it must say *120 or taller*. In a program you write **height > 119**, or **height ≥ 120**.

## Read the sign aloud

| Sign | Say | Example that is true |
| > | is more than | 9 > 4 |
| < | is less than | 4 < 9 |
| = | is the same as | 9 = 9 |

::: True or false?
? lives is 0. *lives > 0* / *lives = 0* / *lives < 1*
= False. True. True
:::

Two of them say the same thing here! For whole numbers, *lives = 0* and *lives < 1* mean the same, as long as lives never goes below zero.

## Three ways, not two

"Walk if it is under 1 km. Bike if it is under 4 km. Else take the bus."

```blocks
if distance < 1
  walk
else
  if distance < 4
    bike
  else
    take the bus
```

::: Which one?
? 0.6 km, 3 km, 4 km
= Walk. Bike. Bus, because 4 is not less than 4
? Why do we not have to ask "is it more than 1?" before the bike?
= Whoever arrives at the second question has already said no to the first
:::

## Two conditions at once

The flying fox: *you must be 8 or older **and** wear a helmet.* The wet-day rule: *stay inside if it rains **or** if there is thunder.*

| Age | Helmet | Flying fox? |
| 9 | yes | yes |
| 9 | no | no |
| 7 | yes | no |
| 7 | no | no |

**And** is strict: only one of the four lines gets through. **Or** is generous.

::: Now the wet day
? No rain, but thunder. In or out?
= In. With *or*, one true thing is enough
:::

## When do you look?

::: Watch the order
? *Set score to 8. If score > 10 then say "Bonus!" Change score by 5.* What does it say?
= Nothing. The program looks when score is still 8. It gets to 13 afterwards, too late
? How do you mend it?
= Change the score first and ask the question after it
:::

## For families

Rules on signs are conditions. At the pool, on the bus or at the playground, ask: "What about a child who is **exactly** that age?" Many signs do not say. Let your child write a better one.
