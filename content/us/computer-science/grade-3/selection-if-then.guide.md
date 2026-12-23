## Programs that decide

Every morning you make decisions: *If it is raining, then I take an umbrella. Else I leave it at home.* A program can do that, too. We call it **selection**: it *selects* one of two ways.

```blocks
if it is raining then
  take the umbrella
else
  take the sunglasses
```

You never do both. That is the most important thing on this page: **one way or the other, never the two of them.**

## The question must be true or false

After the word *if* there is a **condition**. The computer looks at it and gets one of two answers: true or false. "How is the weather?" is not a condition. "The temperature is below 32" is one.

| Sign | Read it as | Example with score 7 |
| > | is greater than | 7 > 5 is true |
| < | is less than | 7 < 5 is false |<!--wrong-->
| = | is equal to | 7 = 7 is true |

**A trick for < and >:** the wide side opens to the bigger number. The point looks at the smaller one.

::: The edge
? You may ride the roller coaster if your height > 48 inches. Ben is exactly 48 inches tall. May he ride?
Is 48 greater than 48? No. It is the same.
= No. If he should be allowed to, the sign would have to say height > 47.
:::

*The edge* is where most mistakes happen. So test your program with three numbers: one below, one above, and **the number itself**.

## See it as a flowchart

!chart Start ; ?Is_score_>_10? => Say_"Win" => Say_"Try_again" ; End | The diamond asks. Follow one arrow.

::: Take score 7 through the chart
? What does the sprite say?
Is 7 > 10? No. Go to the right.<!--wrong-->
= "Try again"
:::

## First change, then decide

Programs go from top to bottom. If the number changes *before* the question, use the new number.

```blocks
set coins to 4
change coins by 5
if coins > 8 then
  say You win!
else
  say Try again
```

::: Go line by line
? What does the sprite say?
coins is 4. Then 4 + 5 = 9. Is 9 > 8? Yes, true.
= "You win!" If you had used the old 4, you would be wrong.
:::

## If without else

Sometimes you need only one side: *If you find a coin, then pick it up.* And if there is none? Then nothing happens, and you go on.

## Decide again and again

Put an *if* into a loop, and your sprite keeps watching.

```blocks
forever
  if touching the wall then
    turn around
```

Without the loop the sprite asks *one* time, right at the start. It is not touching a wall yet. Then it never asks again and runs out of the picture! This bug happens to nearly everyone once.

## Find the bug

::: A door for grown-ups
? A program says: if age < 18 then "Come in" else "Stop." It should let in only people who are 18 or older. What is wrong?
Test it with 40: is 40 < 18? No, so "Stop."<!--wrong--> With 7: "Come in."
= The sign is the wrong way around. Either turn the sign or swap the two texts.
:::

::: True or false?
? Age is 14. Is *age < 14* true? Is *age = 14* true?
= The first is false, and the second is true.
:::

## Your own quiz

Write a program with words first: Ask, "What is 6 × 7?" *If the answer = 42, then say "Right!" and change score by 1, else say "Oh no, it was 42."* What would you have to do so that it asks five questions? (Think of the unit before this one.)

**In real life** a thermostat, an automatic door, and the light in the fridge all do nothing else than ask one small question, all day long. Can you say the condition for each?
