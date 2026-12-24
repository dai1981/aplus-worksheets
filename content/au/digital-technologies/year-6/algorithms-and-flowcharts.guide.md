## Is it a leap year?

In 2028 there's a 29th of February. In 2100 there isn't! The rule has three storeys: divisible by 4: yes. But if by 100: no. But if by 400: yes after all. In a sentence that gives you a headache. As a chart it's clear:

!chart Start ; /Input_year ; ?Divisible_by_400? => Leap_year => Go_on_asking ; End | The first question deals with 2000 and 2400.

The second part, *Go on asking*, is a chart of its own: by 100? → no leap year. By 4? → leap year. Otherwise not.

::: Four years
? 2000, 2024, 2100, 2027
2000 ÷ 400 = 5, no remainder. 2024: not by 100, but by 4. 2100: by 100, not by 400.
= yes, yes, no, no
:::

## Remainder: a secret weapon

*%* gives the **remainder** when you divide. If *n % 4* is 0, then n is divisible by 4.

::: Work it out
? a) 23 % 5 b) 40 % 8 c) 7 % 10
= a) 3 b) 0 c) 7. (10 goes into 7 zero times, so 7 is left)
:::

What else it's good for: *n % 2* tells you even or odd. *day % 7* turns round once a week. *n % 10* is the last digit.

## In words that look like a program

**Pseudocode** isn't a real language. It only has to be clear to people:

```text
input year
if year % 400 = 0 then
    output "leap year"
else if year % 100 = 0 then
    output "no leap year"
else if year % 4 = 0 then
    output "leap year"
else
    output "no leap year"
```

::: Why does 400 come first?
? What would happen with 2000 if *year % 100 = 0* stood at the top?
= It would say "no leap year" and stop. Special cases belong at the top
:::

## A loop in the chart

!chart Start ; n_=_3 ; loop n_>_0 => Print_n,_then_n_−_1 ; Print_"Lift-off" ; End | The way back leads to the question, not to the start.

::: What's printed?
= 3, 2, 1, Lift-off
:::

::: And if the arrow led back to the box n = 3?
= 3, 3, 3, 3 ... for ever
:::

## Two algorithms, one task: which is better?

*Add up all the numbers from 1 to 100.* **A:** a loop, 100 rounds. **B:** 100 × 101 ÷ 2.

::: Compare
= Both give 5050. A is easy to understand and can also be changed (*only the even ones*). B needs one step, even for a million
:::

*Better* can mean: faster, easier to read, or easier to change. Say which one you mean!

## Draw so that others can read it

From top to bottom · one start, one end · **Yes** and **No** on every arrow that comes out of a diamond · short words in the boxes · no arrows that cross.

## Three storeys of your own

Find a rule with exceptions to its exceptions: who may play in the oval when? How much is the bus? When is netball cancelled? Draw it as a chart, write it as pseudocode, and hunt for a case that lands in the wrong place. If you can't find one in five minutes, give it to someone who loves arguing.
