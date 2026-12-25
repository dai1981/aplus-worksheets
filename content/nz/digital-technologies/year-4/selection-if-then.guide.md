## Is sport on today?

It is seven o'clock. Rain on the roof. Every coach asks the same question, and has two plans ready.

```blocks
if the field is under water
  play in the hall
else
  play on the field
```

That is **selection**. The program chooses. Only **one** of the two plans happens. Never both, never none.

!chart Start ; ?Is_the_field_under_water? => Play_in_the_hall => Play_on_the_field ; Go_home_happy ; End | Two ways, and after them everybody goes on together

## True or false, nothing else

After *if* comes a **condition**. It must be true or false.

| Condition | goals = 7 |
| goals > 5 | true |
| goals > 7 | **false** |
| goals < 10 | true |
| goals = 7 | true |

::: The tricky one
? Is 7 more than 7?
= No. It is the same. **More than** does not include the number itself
:::

How do you remember which way the sign points? The open side is at the bigger number. The greedy pīwakawaka opens its beak to the big worm.

## Follow just one path

::: Your turn
? *score is 12. If score > 15 then say "Ka pai!" else say "Give it another go."* What does it say?
= 12 > 15 is false, so it jumps over the first line: "Give it another go."
? Now the score is 15.
= Still "Give it another go." 15 is not more than 15
? And at 16?
= "Ka pai!"
:::

A good tester tries just these three: one below, the number itself and one above. If the coach wanted 15 to win as well, you have found a bug.

## Set, change, then look

Sometimes the number moves before the question is asked.

::: Slow down
? *Set points to 6. Change points by 5. If points > 10 then say "Level 2".*
= 6 + 5 = 11, and 11 > 10 is true: "Level 2". If you look only at the 6, you get it wrong
:::

## If with no else

```blocks
if hungry
  eat an apple
go on reading
```

There is no *else* here. If you are not hungry, nothing extra happens. And in both cases you go on reading, because that line is not inside the *if*.

::: Look at the spaces
? What if *go on reading* were moved in, under *eat an apple*?
= Then only hungry people would read
:::

## Make a decision machine

Choose something your family decides every day: togs or no togs, bus or bike. Write one *if* and one *else*. Then look for the day on which your rule is silly. Yes, you will find one. Now make it better.

## For families

Speak in *if* and *else* for an evening: "If the dishes are done by seven, we play a game, else we go straight to stories." Ask what happens **at** seven exactly. It is a small question that programmers get wrong every week.
