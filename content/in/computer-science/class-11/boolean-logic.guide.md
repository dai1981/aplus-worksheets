## A lift that refuses to move

The lift in a Noida block starts only if the door is shut **and** a button is pressed **and** the load is not above the limit. Write D, B and L (overloaded) for the three facts, each 1 or 0. The lift’s rule is a formula:

M = D · B · L̅

That is all Boolean algebra is: facts that are 0 or 1, joined by three words. In CBSE the dot stands for AND, the plus for OR and the bar for NOT. The plus is not addition: “1 or 1” is simply 1. If the watchman *or* his son opens the gate, or both do, the gate is open once.

## Six gates, three ideas

!gate AND OR NOT | The basic gates: everything else is built from them

| A B | AND OR | NAND NOR XOR |
| 0 0 | 0 0 | 1 1 0 |
| 0 1 | 0 1 | 1 0 1 |
| 1 0 | 0 1 | 1 0 1 |
| 1 1 | 1 1 | 0 0 0 |

Do not learn this table; learn three sentences.

- AND is a strict examiner: a single 0 spoils everything.
- OR is a generous one: a single 1 is enough.
- XOR likes a difference: 1 if the inputs are *unlike*.

NAND and NOR are the first two turned round. Two light switches on a staircase, one below and one above, behave like XOR: moving either of them changes the lamp.

## Truth tables without forgetting a row

With n inputs there are 2ⁿ rows. For three inputs these are 8. To forget none, write down the binary numbers from 000 to 111: the last column changes every row, the middle one every two, the first one every four.

::: From formula to table
? For how many of the 8 rows is Q = (A + B) · C̅ equal to 1?
C̅ is 1 only if C = 0. That leaves four rows: AB = 00, 01, 10, 11.
A + B must be 1 as well, so 00 drops out.
= 3 rows: 010, 100 and 110
:::

Give every gate a column of its own: A + B, C̅, and only then Q. In the board examination these steps bring marks even if the last column has a slip.

## De Morgan, told in a canteen

The cook says: “It is not true that there is dosa **and** vada today.” What follows? At least one of them is missing: no dosa **or** no vada. In the notebook you draw one long bar over the whole bracket; here we write NOT in front of it. The long bar is broken in the middle and the sign below it turns round.

| Law | In words |
| NOT (A · B) = A̅ + B̅ | not both means one of them is missing |
| NOT (A + B) = A̅ · B̅ | neither of the two |

::: Prove it as the examiner wants it
? Show with a truth table that NOT (A · B) = A̅ + B̅.
For AB = 00, 01, 10, 11 the product A · B is 0, 0, 0, 1; so the left side is 1, 1, 1, 0.
A̅ is 1, 1, 0, 0 and B̅ is 1, 0, 1, 0; so the right side is 1, 1, 1, 0.
= both columns agree in all four rows, and that is the proof
:::

The commonest error is A̅ · B̅ for the first law. Test it with A = 1 and B = 0: the left side is 1, the wrong one 0.

## Laws that shorten circuits

| Name | Law | Partner |
| identity | A + 0 = A | A · 1 = A |
| null | A + 1 = 1 | A · 0 = 0 |
| idempotent | A + A = A | A · A = A |
| complement | A + A̅ = 1 | A · A̅ = 0 |
| absorption | A + A · B = A | A · (A + B) = A |

Every law has a partner: exchange + and ·, exchange 0 and 1. This is called **duality**, and it cuts the learning in half.

Shorter formulas mean fewer gates, less heat and a cheaper chip. A · B + A · B̅ needs four gates. Take A out: A · (B + B̅) = A · 1 = A. A piece of wire is enough.

## Reading a circuit from the back

When a drawing with gates is in front of you, begin at the output and ask: which gate is the last? Its sign is the main sign of the formula. Then follow each of its inputs backwards and put what you find in brackets. If you begin in front, you easily lose the brackets.

::: Read backwards
? The last gate is an OR. One of its inputs comes from an AND with A and B, the other from a NOT behind C. What is Q?
Main sign: +.
First input: A · B. Second input: C̅.
= Q = A · B + C̅
:::

## Everything from NAND

Tie both inputs of a NAND together and you have a NOT, since NOT (A · A) = A̅. A NAND followed by this NOT is an AND. An OR can be made from three NANDs, by De Morgan. This is why NAND and NOR are called **universal gates**. A factory can produce a single kind of gate in large numbers and build a whole processor out of it.

## Where Python meets the same laws

`not (a and b)` and `(not a) or (not b)` always give the same result. If a condition in your program is so tangled that you have to read it three times, use De Morgan on it. Fewer `not`s are easier on the eye.

## Switches on a wooden board

If the physics lab allows it, build three circuits with a 1.5 V cell, two switches and a small bulb: switches in a row, switches side by side, and one switch across the bulb with a resistor in the line. Write a truth table for each and name the gate. Or do it with string and paper on the floor: friends are gates and pass on a 0 or a 1. Eight rounds, and you have checked a table.
