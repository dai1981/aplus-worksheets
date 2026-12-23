## Change first, ask later

In grade 4 you learned what a condition is. Now a variable changes *on the way*, and the question comes after that. The rule is simple and is still forgotten all the time: **use the value that the variable has at the moment of the question.**

```blocks
set energy to 12
change energy by -5
if energy > 10 then
  say Let's run!
else
  say I need a snack
```

::: Trace it
? What does the sprite say?
12 − 5 = 7. Is 7 > 10? No.<!--wrong-->
= "I need a snack." With the old value 12 you would get the wrong answer.
:::

## Changes inside a branch

A branch can change the variable as well. Then the next question sees a new value.

```blocks
set n to 8
if n > 5 then
  change n by 4
if n > 10 then
  change n by 1
say n
```

::: Two ifs, one after the other
? What is n at the end?
8 > 5 is true: n becomes 12. Then 12 > 10 is true: n becomes 13.
= 13
:::

Now compare with *if – else*. There you can only get into **one** of the two. Two single ifs are two separate questions. Both can be true, or none.

| | both parts can run? | none can run? |
| if … if … | yes | yes |
| if … else … | no | no |

## From words to conditions

"It costs $5. Children under 6 pay nothing. Groups of 10 or more pay $4 each."

!chart Start ; /Input_age,_group ; ?Is_age_<_6? => price_=_0 => Ask_about_the_group ; /Output_price ; End | The right-hand box contains a second question: is the group greater than 9? Then 4, else 5.

::: Test with four people
? Age 5 alone; age 6 alone; age 30 in a group of 10; age 4 in a group of 20.
Always ask the age first.
= $0, $5, $4, $0
:::

What if we asked about the group first? The four-year-old would pay $4. So the rule for *nobody pays* must come before.

**Did you notice?** Good tests lie at the edges: 5 and 6, 9 and 10.

## and, or, not

::: Combine
? A robot vacuum starts if (battery > 20 **and not** somebody is asleep) **or** the button is pressed. Battery is 80, the baby is asleep, and nobody presses the button.
First part: 80 > 20 is true. "Not asleep" is false. true and false → false.
Second part: false. false or false → false.
= It does not start.
:::

If you put a condition into words, watch out for this trap: "score > 5 or 10" makes no sense to a computer. You must say *score > 5* or *score = 10*, each one in full.

## A guessing game

This small program has everything: a variable, a loop, and selection.

```blocks
set secret to 7
set tries to 0
repeat until guess = secret
  ask What is your guess?
  change tries by 1
  if guess < secret then
    say Too small
  else
    if guess > secret then
      say Too big
say tries
```

::: Play it on paper
? The player types 4, 9, 7. What does she see?
4 < 7: "Too small." 9 > 7: "Too big." 7: neither, and the loop ends.
= Too small, Too big, 3
:::

**The clever player** always guesses the middle. With numbers from 1 to 100 she needs at most 7 tries: 100 → 50 → 25 → 12 → 6 → 3 → 1. In middle school this is called *binary search*.

## Find three bugs

A thermostat should turn on the heat below 65 degrees and turn it off otherwise.

1. *if temperature > 65 then heat on else heat off* → the sign is the wrong way around.
2. *if temperature < 65 then heat on* → nobody ever turns it off. The *else* is missing.
3. The *if* stands alone, without a loop → it checks only once, in the morning.

## Your project: a pet with feelings

The pet has the variable *food*, from 0 to 10. Each second food changes by −1. If you press the space bar, food changes by 3. What does the pet say if food < 3, if food > 8, and in between? What must *not* happen? *(Food must not go below 0 or above 10. So you need two more conditions.)* Draw the plan as a flowchart before you begin.
