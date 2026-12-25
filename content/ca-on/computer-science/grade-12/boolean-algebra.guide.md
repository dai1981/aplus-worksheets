## Make the sentence shorter without changing it

A sign at a pool in Kitchener: “You may not swim if you don’t have a wristband or if you haven’t showered.” Somebody wants to turn it into a positive sentence: “You may swim if you have a wristband **and** have showered.” Is that the same? Yes. Notice what happened to the *or*.

Boolean algebra lets you do this with certainty rather than with a feeling. In a chip it saves gates. In a program it saves the next reader.

## Five signs

| Sign | Read | Python |
| ∧ | AND | and |
| ∨ | OR | or |
| ¬ | NOT | not |
| ⊻ | XOR: exactly one of them | != with two Booleans |
| ≡ | always has the same value | |

∧ looks a little like an A for *and*. The other one is OR.

## The laws, with a reason for each

| Law | Say it in words |
| A ∧ 1 ≡ A | “and it’s true” adds nothing |
| A ∨ 1 ≡ 1 | one is true already |
| A ∧ 0 ≡ 0 | one is false already |
| A ∨ ¬A ≡ 1 | it’s raining or it isn’t |
| A ∧ ¬A ≡ 0 | never both at once |
| ¬¬A ≡ A | not not hungry |
| A ∧ (B ∨ C) ≡ (A ∧ B) ∨ (A ∧ C) | like multiplying out in math |
| A ∨ (A ∧ B) ≡ A | absorption |

Absorption looks strange. An example: “I’m coming if it’s Saturday, or if it’s Saturday and sunny.” The sun doesn’t matter. Saturday is enough.

## De Morgan: break the bar, change the sign

- ¬(A ∧ B) ≡ ¬A ∨ ¬B
- ¬(A ∨ B) ≡ ¬A ∧ ¬B

Check the first one with a table. Every row has to agree, not just most of them.

| A | B | ¬(A ∧ B) | ¬A ∨ ¬B |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

The usual mistake is to write ¬A ∧ ¬B for the first. The second row shows the difference: with A = 0 and B = 1 that would be 0, not 1.

## Simplify step by step

::: Which law, and when?
? ¬(¬A ∧ B) ∧ (A ∨ B)
De Morgan: (¬¬A ∨ ¬B) ∧ (A ∨ B)
Double negation: (A ∨ ¬B) ∧ (A ∨ B)
Distribution, backwards: A ∨ (¬B ∧ B)
¬B ∧ B is always 0: A ∨ 0
= A
:::

B has vanished completely! A circuit with several gates turns out to be a single wire. Write the name of the law next to each line. If you make a mistake, you’ll find it that way, and so will your teacher.

## Let the computer check you

```py
def same(f, g):
    for a in (False, True):
        for b in (False, True):
            if f(a, b) != g(a, b):
                return (a, b)
    return "equivalent"

print(same(lambda a, b: not (not a and b) and (a or b), lambda a, b: a))
print(same(lambda a, b: not (a and b), lambda a, b: not a and not b))
---
equivalent
(False, True)
```

The second line gives a **counterexample**. One is enough to prove that two expressions are not the same. To prove that they *are*, you need all rows, or the laws.

## In a program you’d meet this

`if not (temp < 0 or wind > 60):`

De Morgan: `if temp >= 0 and wind <= 60:`

The second is easier to read. Watch the signs: the opposite of < is **>=**, not >. Half of all mistakes in this chapter are about that one little line.

## Karnaugh maps: see the simplification

Arrange the rows so that neighbours differ in only one variable: 00, 01, 11, 10. Mark the fields with a 1 and circle neighbours in groups of 1, 2, 4 or 8. A variable that changes inside a circle drops out.

| A B, then C | 0 | 1 |
| 00 | 0 | 0 |
| 01 | 0 | 1 |
| 11 | **1** | **1** |
| 10 | **1** | **1** |

The four fields at the bottom give A. The 1 at the right in row 01 goes with the one below it: B ∧ C. Together: A ∨ (B ∧ C).

## Half adder: two gates that can add

!gate XOR AND | XOR gives the digit of the sum, AND gives the carry.

1 + 1: XOR says 0, AND says 1. That’s binary 10, which is two. Everything your computer calculates begins with this pair.

## Rewrite a rule

Find a sign or a school rule with *not*, *unless* or *except*. Give the parts letters, write it with symbols, simplify it and turn it back into a sentence. Is it shorter? Is it kinder? And above all: is it **the same**? Prove it with a table.
