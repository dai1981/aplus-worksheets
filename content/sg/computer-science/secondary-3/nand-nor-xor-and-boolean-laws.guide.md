## Three gates that say no

Take AND, put a small circle at the tip, and you have **NAND**. Do the same with OR and you have **NOR**. The circle flips the result, so you only need to flip the column you already know.

| A B | AND , NAND | OR , NOR |
| 0 0 | 0 , 1 | 0 , 1 |
| 0 1 | 0 , 1 | 1 , 0 |
| 1 0 | 0 , 1 | 1 , 0 |
| 1 1 | 1 , 0 | 1 , 0 |

NAND has a single 0, at 1 1. NOR has a single 1, at 0 0. If a question shows a table with only one 0 or only one 1, you can name the gate from its place.

**XOR** answers a different question: *are the two different?* Its column is 0, 1, 1, 0. Think of the light on a staircase with a switch on each floor. Press either one and the light changes.

!gate NAND NOR XOR | The circle means NOT. The double curved line at the back belongs to XOR.

::: Work through it
? A = 1, B = 0, C = 1. Find (A XOR B) NAND C.
A XOR B: 1 and 0 are different, so 1
C is 1 as well, so the AND part is 1
NAND flips it
= 0
:::

## Laws: shorter means cheaper

Every gate costs space and power. A law lets you swap an expression for a shorter one that behaves the same in *all* cases.

| Name | With AND | With OR |
| identity | A AND 1 = A | A OR 0 = A |
| null | A AND 0 = 0 | A OR 1 = 1 |
| idempotent | A AND A = A | A OR A = A |
| inverse | A AND NOT A = 0 | A OR NOT A = 1 |
| absorption | A AND (A OR B) = A | A OR (A AND B) = A |

And NOT NOT A = A. You may also change the order (commutative), the grouping (associative) and multiply out brackets (distributive), as in algebra:

A AND (B OR C) = (A AND B) OR (A AND C)

**Absorption in words:** "I go if it is dry, or if it is dry and warm." The second part adds nothing. You go if it is dry.

## Why De Morgan is true

*It is not true that Ali and Ben are both here.* So Ali is missing **or** Ben is missing. This is the whole theorem:

- NOT (A AND B) = (NOT A) OR (NOT B)
- NOT (A OR B) = (NOT A) AND (NOT B)

Break the bar, change the sign. Do both. If you only break the bar, you get a different gate. A proof by truth table takes four rows:

| A B | NOT (A AND B) | (NOT A) OR (NOT B) |
| 0 0 | 1 | 1 OR 1 → 1 |
| 0 1 | 1 | 1 OR 0 → 1 |
| 1 0 | 1 | 0 OR 1 → 1 |
| 1 1 | 0 | 0 OR 0 → 0 |

The two last columns agree in every row, therefore the expressions are equal. One row that differs would be enough to show that they are not.

## Simplify step by step

::: Make it short
? NOT (NOT A AND B) OR A
De Morgan: (NOT NOT A OR NOT B) OR A
double negation: (A OR NOT B) OR A
change the order: (A OR A) OR NOT B
idempotent: A OR NOT B
= A OR NOT B
:::

Write one law per line and its name beside it. Then a small slip does not cost the whole answer.

Let Python check all rows for you:

```py
same = True
for A in (False, True):
  for B in (False, True):
    long = not (not A and B) or A
    short = A or not B
    if long != short:
      same = False
print(same)
---
True
```

## One gate to build them all

Join both inputs of a NAND together. A NAND A = NOT (A AND A) = NOT A. So NAND can be a NOT. Put this NOT behind another NAND, and you have AND. With De Morgan you get OR from three NANDs. Factories like this: one kind of gate, made a billion times.

## Check yourself

1. Which gate gives 1 only when both inputs are 0? (NOR)
2. Simplify B OR (B AND C). (B)
3. Write NOT (S OR T) without the bracket. (NOT S AND NOT T)
4. A XOR A is always the same. What is it? (0)
