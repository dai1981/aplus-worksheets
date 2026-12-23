## Draw, fill in, write: three languages for one thing

You must be able to jump back and forth between a **diagram**, an **expression** and a **truth table**. In the exam one is given, and you want another.

## Diagram → expression: from the left, with brackets

!draw 440 190 ; - 20,40 90,40 K 2 ; - 20,80 90,80 K 2 ; f G+K "M90 25 L130 25 A35 35 0 0 1 130 95 L90 95 Z" ; - 165,60 270,60 K 2 ; - 20,150 120,150 K 2 ; p G+K 120,130 160,150 120,170 ; o 166 150 6 W+K ; - 172,150 230,150 K 2 ; - 230,150 230,120 K 2 ; - 230,120 270,120 K 2 ; f G+K "M262 40 Q300 90 262 140 Q330 140 360 90 Q330 40 262 40 Z" ; - 360,90 420,90 K 2 ; t 12 44 "A" 17 ; t 12 84 "B" 17 ; t 12 154 "C" 17 ; t 200 50 "A AND B" 13 ; t 200 172 "NOT C" 13 ; t 430 94 "P" 17 | Write on each wire what it carries

Label each wire **as you go**. Then the last wire is simply the answer.

::: The expression
= P = (A AND B) OR (NOT C)
:::

::: By hand
? Sketch: P = NOT (A OR B) AND C
= First an OR with A and B, behind it a NOT, and this together with C into an AND. The bracket is always the gate furthest to the left
:::

## Which one stands first when there are no brackets?

**NOT, then AND, then OR.** As in maths: minus sign, times, plus.

::: Work out for A = 1, B = 0, C = 0
? a) A OR B AND C b) (A OR B) AND C
a) first the AND: B AND C gives 0; then A OR 0 gives 1
b) first the bracket: it gives 1; then 1 AND C gives 0
= a) 1 b) 0. One bracket, two answers
:::

## Truth table: count upwards, then column by column

P = NOT (A AND B) AND C

| A | B | C | A AND B | NOT (…) | P |
| 0 | 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 |

::: Shortcut
? How could you have filled in half of the last column at one glance?
= Everything with C = 0 gives 0, as it says "AND C"
:::

## Truth table → expression

An exam favourite: a table in which something is missing, and you say which gate it is.

::: Which gate?
? In the order 00, 01, 10, 11 the output is a) 0 0 0 1 b) 0 1 1 1 c) 1 1 1 0 d) 1 0 0 0
= a) AND b) OR c) NOT (A AND B) d) NOT (A OR B)
:::

And if only a few rows are 1: write down each of these rows as an AND, and join them with OR.

::: The output is 1 only for 01 and 10
= (NOT A AND B) OR (A AND NOT B)
:::

## Out of life

> *A tumble dryer may run (R) when the door is closed (D) and the start button has been pressed (S). It must stop if it is too hot (H).*

::: Expression
= R = D AND S AND NOT H
:::

> *A museum’s alarm (Q) goes off if it is switched on (E) and movement (M) or breaking glass (G) is detected.*

::: Careful with the bracket
= Q = E AND (M OR G). Without it, E AND M OR G, breaking glass would set it off even by day, when the alarm is switched off
:::

::: In a program
? Entry to a ride: at least 1.20 m, or at least 1.00 m with an adult. Write the condition.
= `if height >= 1.2 OR (height >= 1.0 AND adult == True) then`
:::

## Three slips that cost marks

1. *NOT A AND B* is **(NOT A) AND B**. Only A is turned round.
2. "Neither … nor" is NOT (A **OR** B).
3. `if x == 1 OR 2`: that isn’t what you mean. Write out both: `x == 1 OR x == 2`.
