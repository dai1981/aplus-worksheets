## Every gate costs money

Two circuits can do exactly the same, one with nine gates, the other with two. The second is cheaper, uses less power and is faster. Boolean algebra is the art of finding the second one, and Karnaugh maps are the picture of it.

## The laws, with the reason why

| Law | In symbols | Said in words |
| identity | A ∧ 1 ≡ A, A ∨ 0 ≡ A | it changes nothing |
| null | A ∧ 0 ≡ 0, A ∨ 1 ≡ 1 | it settles everything |
| idempotent | A ∧ A ≡ A, A ∨ A ≡ A | saying it twice doesn’t help |
| complement | A ∧ ¬A ≡ 0, A ∨ ¬A ≡ 1 | never both, always one |
| distribution | A ∧ (B ∨ C) ≡ (A ∧ B) ∨ (A ∧ C) | multiply out |
| … the other way | A ∨ (B ∧ C) ≡ (A ∨ B) ∧ (A ∨ C) | *not* like ordinary algebra! |
| absorption | A ∨ (A ∧ B) ≡ A | |
| | A ∧ (A ∨ B) ≡ A | |

### Prove absorption

::: A ∨ (A ∧ B) ≡ A
A ∨ (A ∧ B)
≡ (A ∧ 1) ∨ (A ∧ B)   [identity]
≡ A ∧ (1 ∨ B)   [distribution, backwards]
≡ A ∧ 1   [null]
= ≡ A
:::

::: And the useful cousin: A ∨ (¬A ∧ B) ≡ A ∨ B
A ∨ (¬A ∧ B) ≡ (A ∨ ¬A) ∧ (A ∨ B)
≡ 1 ∧ (A ∨ B)
= ≡ A ∨ B. If A isn’t true, only B can still save it, so there is no need to mention ¬A
:::

## De Morgan: proof by table

| A | B | A ∧ B | ¬(A ∧ B) | ¬A | ¬B | ¬A ∨ ¬B |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 |

Columns 4 and 7 agree in all cases, and there are no others. That is a complete proof.

**How to do it by hand:** *Break the bar, change the sign.* In that order, one bar at a time, from the outside in.

::: ¬(¬A ∧ (B ∨ C))
≡ ¬¬A ∨ ¬(B ∨ C)
≡ A ∨ (¬B ∧ ¬C)
= Two steps, and on each line only one law
:::

## Simplify, with reasons at the side

::: (A ∧ B ∧ C) ∨ (A ∧ B ∧ ¬C) ∨ (A ∧ ¬B)
≡ (A ∧ B ∧ (C ∨ ¬C)) ∨ (A ∧ ¬B)   [distribution]
≡ (A ∧ B) ∨ (A ∧ ¬B)   [complement, identity]
≡ A ∧ (B ∨ ¬B)
= ≡ A. Eight gates have turned into a wire
:::

::: Your turn
? ¬(A ∨ ¬B) ∨ (A ∧ B)
≡ (¬A ∧ B) ∨ (A ∧ B)
≡ B ∧ (¬A ∨ A)
= ≡ B
:::

## Karnaugh maps: see what belongs together

The columns are labelled 00, 01, **11**, 10. Why not in order? So that neighbours differ in *exactly one* variable. That one drops out.

!draw 440 250 ; r 110 50 70 46 W+K 0 ; r 180 50 70 46 H+K 0 ; r 250 50 70 46 H+K 0 ; r 320 50 70 46 W+K 0 ; r 110 96 70 46 W+K 0 ; r 180 96 70 46 H+K 0 ; r 250 96 70 46 H+K 0 ; r 320 96 70 46 W+K 0 ; r 110 142 70 46 W+K 0 ; r 180 142 70 46 W+K 0 ; r 250 142 70 46 W+K 0 ; r 320 142 70 46 W+K 0 ; r 110 188 70 46 Y+K 0 ; r 180 188 70 46 W+K 0 ; r 250 188 70 46 W+K 0 ; r 320 188 70 46 Y+K 0 ; t 60 40 "CD \ AB" 14 ; t 145 40 "00" 15 ; t 215 40 "01" 15 ; t 285 40 "11" 15 ; t 355 40 "10" 15 ; t 80 78 "00" 15 ; t 80 124 "01" 15 ; t 80 170 "11" 15 ; t 80 216 "10" 15 ; t 145 80 "0" 17 ; t 215 80 "1" 17 ; t 285 80 "1" 17 ; t 355 80 "0" 17 ; t 145 126 "0" 17 ; t 215 126 "1" 17 ; t 285 126 "1" 17 ; t 355 126 "0" 17 ; t 145 172 "0" 17 ; t 215 172 "0" 17 ; t 285 172 "0" 17 ; t 355 172 "0" 17 ; t 145 218 "1" 17 ; t 215 218 "0" 17 ; t 285 218 "0" 17 ; t 355 218 "1" 17 | Green: a block of four. Yellow: a pair over the edge, since the map is rolled up like a tube.

::: Read off
? Which variables are the *same* everywhere in the block?
Green: B is always 1, C always 0; A and D change → B ∧ ¬C
Yellow: B = 0, C = 1, D = 0; A changes → ¬B ∧ C ∧ ¬D
= (B ∧ ¬C) ∨ (¬B ∧ C ∧ ¬D)
:::

**Rules:** only 1, 2, 4, 8 or 16 cells; as large as possible; as few as possible; overlapping and going over the edge are allowed; no diagonals.

## Half adder, full adder

::: From the table to the expression
? Sum and carry of two bits
= S = A ⊻ B, C = A ∧ B
:::

For a column in the middle there is a third input, the carry that comes in:

S = (A ⊻ B) ⊻ C_in and C_out = (A ∧ B) ∨ (C_in ∧ (A ⊻ B))

::: Test it with 1, 1, 1
A ⊻ B is 0, so S is 0 ⊻ 1, that is 1; C_out is 1 ∨ 0, that is 1
= 11 in binary, so 3
:::

Eight full adders in a row add two bytes. The last one has to wait for all the carries before it: that is why a **ripple-carry** adder gets slow with 64 bits.

::: D-type flip-flop
? It has a data input D and a clock. When does the output Q change?
= Only on the *rising edge* of the clock. In between it keeps its value: it is **one bit of memory**. Registers and static RAM are built out of flip-flops
:::
