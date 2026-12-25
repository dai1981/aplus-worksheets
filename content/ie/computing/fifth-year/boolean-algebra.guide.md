## A headache in five variables

A programmer finds this line in an old booking program:

```text
if (member and not late) or (member and late):
```

Whether you are late or not, only one thing counts: are you a member? The whole line can be `if member:`. She has just used Boolean algebra. It means *calculating with true and false until the expression is as short as possible*.

**Where this stands:** gates and truth tables belong to the Leaving Certificate. The laws on this page go further than the specification asks. They are worth learning if you enjoy logic, if you mean to study computer science, or if you want to tidy up your own if-statements.

## The signs

| Sign | Word | Python |
| A ∧ B | AND | and |
| A ∨ B | OR | or |
| ¬A | NOT | not |
| A ⊻ B | XOR | != |
| ≡ | always the same as | |

A little help: ∧ looks like the A of AND without its bar.

## The laws, each with a picture from life

| Law | | Because |
| identity | A ∧ 1 ≡ A, A ∨ 0 ≡ A | adding “and it is Tuesday” on a Tuesday changes nothing |
| null | A ∧ 0 ≡ 0, A ∨ 1 ≡ 1 | one impossible condition spoils all |
| the same twice | A ∧ A ≡ A, A ∨ A ≡ A | saying it twice does not make it truer |
| complement | A ∧ ¬A ≡ 0, A ∨ ¬A ≡ 1 | nobody is in and out at once |
| double negation | ¬¬A ≡ A | “not untrue” |
| absorption | A ∨ (A ∧ B) ≡ A | if A is enough, the rest does not matter |
| distribution | A ∧ (B ∨ C) ≡ (A ∧ B) ∨ (A ∧ C) | like multiplying out brackets |

Order and grouping do not matter as long as all signs are the same. These are the commutative and associative laws.

Distribution has a second form that would be wrong for numbers: A ∨ (B ∧ C) ≡ (A ∨ B) ∧ (A ∨ C).

## De Morgan: break the bar, change the sign

> ¬(A ∧ B) ≡ ¬A ∨ ¬B
> ¬(A ∨ B) ≡ ¬A ∧ ¬B

In words: *“It is not true that it was cold and wet”* means *it was not cold, or it was not wet*. *“Neither tea nor coffee”* means *no tea and no coffee*.

Why is it true? We check all cases. That is a full proof here, because there are only four.

| A | B | A ∧ B | ¬(A ∧ B) | ¬A | ¬B | ¬A ∨ ¬B |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 |

The fourth and the last column agree in every row. That settles it.

The usual mistake is to write ¬A ∧ ¬B for the first law. Take A = 1 and B = 0: the left side is 1, and ¬A ∧ ¬B is 0. One counter-example is enough to sink it.

## Simplify, one law per line

::: Make it short
? ¬(¬A ∧ B) ∨ (A ∧ C)
De Morgan: (¬¬A ∨ ¬B) ∨ (A ∧ C)
double negation: (A ∨ ¬B) ∨ (A ∧ C)
other order: A ∨ (A ∧ C) ∨ ¬B
absorption: A ∨ ¬B
= A ∨ ¬B. The C has gone.
:::

::: And a second one
? (A ∧ B) ∨ (A ∧ ¬B)
A stands in both brackets, so take it out: A ∧ (B ∨ ¬B)
complement: A ∧ 1
identity: A
= A. This is the member who is late or not late.
:::

Write the name of the law beside each step. In an exam that is where the marks are, and at home it is how you find your slip.

## Let the computer prove it

```py
def left(a, b, c):
  return (not (not a and b)) or (a and c)

def right(a, b, c):
  return a or not b

same = True
for a in (False, True):
  for b in (False, True):
    for c in (False, True):
      if left(a, b, c) != right(a, b, c):
        same = False
print(same)
---
True
```

Eight cases, all tried. For Boolean expressions this is a real proof and not just a good sign, because there are no other cases.

## What is it good for?

- **Hardware:** three gates instead of seven are cheaper, cooler and quicker, a thousand million times over on a chip.
- **Code:** `if not (age < 18 or age > 65)` reads more easily as `if age >= 18 and age <= 65`. That is De Morgan, and the comparisons have turned round with it.
- **Searching:** a library catalogue with AND, OR and NOT follows exactly these laws.

George Boole published them in 1854, while he was professor in Cork. At that time nobody had any use for them.

## Check yourself

1. Simplify A ∧ (A ∨ B).
2. Write without the bracket: ¬(A ∨ ¬B).
3. Rewrite `not (x > 5 and y == 2)` without the bracket.

*Answers: 1. A, by absorption. 2. ¬A ∧ B. 3. x <= 5 or y != 2.*
