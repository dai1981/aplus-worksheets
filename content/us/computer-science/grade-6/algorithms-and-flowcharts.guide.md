## Two ways to write a plan

The same algorithm as **pseudocode**, that is, half English and half code:

```text
INPUT number
IF number MOD 2 = 0 THEN
    OUTPUT "even"
ELSE
    OUTPUT "odd"
ENDIF
```

and as a **flowchart**:

!chart Start ; /INPUT_number ; ?number_MOD_2_=_0? => OUTPUT_"even" => OUTPUT_"odd" ; End | A decision has one way in and two ways out.

Pseudocode is quick to type and close to a real program. A flowchart shows at a glance where the ways part. There is no "official" pseudocode. What counts is that somebody else can understand it.

## What is MOD?

**MOD** gives the *remainder* of a division. 17 MOD 5: five fits into 17 three times, that is 15, and 2 are left over. So 17 MOD 5 = 2.

| Useful for | Test |
| even or odd | n MOD 2 |
| Can it be divided by 7? | n MOD 7 = 0 |
| the last digit | n MOD 10 |
| the time after many hours | (hour + n) MOD 12 |

::: Quick ones
? 20 MOD 6, 35 MOD 7, 4 MOD 9
20 − 18 = 2. 35 − 35 = 0. Nine does not fit into 4 at all, so all 4 are left.
= 2, 0, 4
:::

## Three building blocks are enough

- **Sequence:** one step after the other.
- **Selection:** a choice (IF).
- **Iteration:** a repetition (loop).

It has been proved that *every* algorithm in the world can be built out of these three. A game, a rocket, a bank: nothing else is in there.

## A loop in a flowchart

!chart Start ; count_=_1 ; loop count_<=_4? => print_count,_then_count_=_count_+_1 ; End | Go around as long as the condition is true.

::: Trace it
? What is printed, and what is *count* at the end?
1, 2, 3, 4. After printing 4, count becomes 5. Is 5 <= 4? No, so out.<!--wrong-->
= Printed: 1 2 3 4. At the end count is **5**, and not 4!
:::

How do you see a loop in a chart? An arrow leads **back up**. How do you see a selection? The two ways only go **forward** and meet again.

## Check the process box first

A favorite trap: a rectangle comes *before* the diamond.

```text
INPUT n
n = n * 2
IF n > 15 THEN OUTPUT "big" ELSE OUTPUT "small"
```

::: Input 8
? What is the output?
n is doubled first: 16. Now ask: 16 > 15 is true.
= big. Whoever compares 8 with 15 gets "small," and that is wrong.
:::

## Trace tables for longer algorithms

```text
total = 0
n = 5
WHILE n > 0
    total = total + n
    n = n - 2
ENDWHILE
OUTPUT total
```

| Is n > 0? | total | n |
| start | 0 | 5 |
| yes | 5 | 3 |
| yes | 8 | 1 |
| yes | 9 | −1 |
| no | | |

The output is 9. Each time you write down only what *changes*. Do not write the new value over the old one; you will need to look back.

## Draw it so that others can read it

- One start, one end, from top to bottom.
- Write *Yes* and *No* on the arrows out of a diamond.
- One action per box.
- Lines must not cross if you can help it.

::: Find three mistakes
? A chart: oval "Start" → rectangle "Is age > 12?" → one arrow to "Print ticket" → parallelogram "End."
A question needs a diamond. A diamond has two arrows. The end is an oval.
= Wrong shape for the question, the No arrow is missing, wrong shape for the end
:::

## Which test numbers would you choose?

For "even or odd": an even number, an odd one, and **0**. For "over 15": 14, 15, 16. For a loop: what if it should run *zero* times? A good tester does not test much but tests *cleverly*.

**Your turn:** write pseudocode for this. A user types numbers until she types 0. Then the program shows how many numbers there were. (Should the 0 be counted? Decide, and make your plan do exactly that.)
