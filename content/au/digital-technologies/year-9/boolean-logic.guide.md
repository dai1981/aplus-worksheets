## May the flying fox start?

On a treetop course in the Dandenongs nobody's allowed to jump off before the control box shows green. There are three switches: **H** harness clicked in, **L** landing free, **S** storm warning. Green means: **H AND L AND NOT S**. If only one's wrong, it stays red. For such things you don't want "actually", but logic.

!gate AND OR NOT | AND: both of them. OR: one is enough. NOT: turned round.

| A | B | AND | OR |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

NOT makes 1 out of 0, and 0 out of 1.

## How many rows?

With each switch the number doubles: 2, 4, 8, 16 ... So that you don't forget any, count up in binary: 000, 001, 010, 011, 100, 101, 110, 111.

::: The table for the flying fox (H, L, S)
? In how many of the 8 rows is it green?
H and L have to be 1, S has to be 0
= in just one: 1 1 0
:::

## Column by column

Nobody solves a long one in one go. For *P = NOT (A AND B) OR A* you make a column for every step.

| A | B | A AND B | NOT (A AND B) | P |
| 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 | 1 |

::: What do you notice?
= P is always 1. A lamp that's always on. You could leave out the whole circuit
:::

## The brackets decide

*P = NOT (A OR B)* and *Q = (NOT A) OR B* look nearly the same. In the first one the NOT gate comes **last**, behind the OR gate. In the second one it sits **in front**, on the wire of A only.

::: Work out both for A = 0, B = 1
first one: 0 OR 1 is 1, then NOT
second one: NOT 0 is 1, OR 1
= 0 and 1
:::

::: Say it in English
? *NOT (rain OR wind)*
= neither rain nor wind. That's the same as *(NOT rain) AND (NOT wind)*: when NOT goes into the bracket, OR becomes AND
:::

Check that with a table. It's called **De Morgan's law**, and beginners get it wrong again and again.

## From the sentence to the formula

::: Write it as logic
? a) *Under 5 or over 60: free entry* b) *Alarm if a window's open and the owner's not at home* c) *You may drive if you've got a licence and haven't been drinking*
= a) F = U OR O b) A = W AND NOT H c) D = L AND NOT B
:::

::: Whoever says "or" in everyday life
? *Do you want tea or coffee?* Is that the OR from logic?
= Mostly not: one of the two is meant, not both. In logic 1 OR 1 gives 1
:::

## In the program

```py
def go(harness, landing, storm):
    return harness and landing and not storm

print(go(True, True, False))
print(go(True, True, True))
print(not (True or False), (not True) or False)
---
True
False
False False
```

## How a gate is built

Two switches one after the other in a circuit: AND. Two side by side: OR. In the chip there are transistors instead of switches, some billions of them, each one smaller than a virus. But from outside, it's just tables like the ones above.

## Your safety circuit

Think up a machine that can hurt somebody: a saw, a hot oven, a boat motor. Choose three sensors. 1. The rule in one sentence. 2. The formula. 3. The table with 8 rows. 4. Now look at every row with "1" and ask: *Would I stand next to it?* If you hesitate, the rule isn't good yet.
