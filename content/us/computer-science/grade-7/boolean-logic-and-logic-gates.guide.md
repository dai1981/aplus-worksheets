## Two switches and a lamp

A processor is made of billions of tiny switches. Each one knows only *on* (1) and *off* (0). How can something like that make decisions? Put two switches into the wire.

- **One after the other:** the lamp is on only if switch A *and* switch B are closed. → **AND**
- **Side by side:** one closed switch is enough. → **OR**
- And a part that turns everything around. → **NOT**

!gate AND OR NOT | The three gates with their truth tables.

*Remember:* AND is strict. It has only **one** 1 in its table. OR is generous. It has only **one** 0.

::: In everyday life
? You may borrow a book if you have a card **and** no fines. The lamp in a car goes on if the left **or** the right door is open. Which gates?
"No fines" is NOT fines.
= card AND (NOT fines); left OR right
:::

**OR in logic is not "either – or."** If both doors are open, the lamp is on as well: 1 OR 1 = 1. ("Soup or salad?" in a restaurant is a different kind of *or*. That one is called XOR, *exclusive or*.)<!--wrong-->

## Work out an expression

The order is **( ), then NOT, then AND, then OR**. AND is like times, and OR is like plus.

::: One input
? A = 1, B = 0, C = 1. What is NOT (A AND B) OR NOT C?
A AND B = 0<!--wrong-->
NOT 0 = 1<!--wrong-->
NOT C = 0<!--wrong-->
1 OR 0 = 1<!--wrong-->
= 1
:::

::: Brackets make a difference
? A = 1, B = 1, C = 0. Compare A OR B AND C with (A OR B) AND C.
First: B AND C = 0, then 1 OR 0 = 1.<!--wrong-->
Second: 1 AND 0 = 0.<!--wrong-->
= 1 and 0
:::

## The whole table

With 2 inputs there are 4 rows, with 3 inputs 8, with n inputs 2^n. Count up in binary, and you will forget no row: 000, 001, 010, 011, 100, 101, 110, 111.

Add **helper columns**. Then every step is easy. For Q = (A OR B) AND NOT C:

| A | B | C | A OR B | NOT C | Q |
| 0 | 0 | 0 | 0 | 1 | **0** |
| 0 | 0 | 1 | 0 | 0 | **0** |
| 0 | 1 | 0 | 1 | 1 | **1** |
| 0 | 1 | 1 | 1 | 0 | **0** |
| 1 | 0 | 0 | 1 | 1 | **1** |
| 1 | 0 | 1 | 1 | 0 | **0** |
| 1 | 1 | 0 | 1 | 1 | **1** |
| 1 | 1 | 1 | 1 | 0 | **0** |

::: How many ones?
? For how many of the 8 rows is A AND B AND C equal to 1? And A OR B OR C?
= 1 row (all three are 1), and 7 rows (all except 000)
:::

## A circuit for a real task

*An alarm should ring if the system is switched on and the door or the window is open.*

1. Name the inputs: S (switched on), D (door open), W (window open).
2. Write the sentence with the logic words: S AND (D OR W).
3. Test the dangerous cases.

| S | D | W | Alarm | Is this what we want? |
| 0 | 1 | 1 | 0 | switched off: silence |
| 1 | 0 | 0 | 0 | all closed: silence |
| 1 | 0 | 1 | 1 | window open: it rings |

Without the brackets, S AND D OR W, the open window would ring even if the system is *off*.

## The same thing in Python

```py
on, door, window = True, False, True
print(on and (door or window))
print(on and not window)
---
True
False
```

::: "Not … or" is a trap
? "I do not like peas or carrots." Which one is right: (NOT p) OR (NOT c), or NOT (p OR c)?
The person likes neither of the two.
= NOT (p OR c). It is the same as (NOT p) AND (NOT c).
:::

This little rule was found by the mathematician Augustus De Morgan in the 1800s: when NOT goes into the brackets, **AND and OR change places**.

## From gates to adding

Remember binary addition: 1 + 1 = 10. The *carry* is 1 only if both are 1. That is an AND gate! The *sum digit* is 1 if exactly one of the two is 1. That is an XOR.<!--wrong-->

| A | B | Carry (AND) | Sum (XOR) |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

So two gates can already add. Put some more together, and you have the calculator inside your phone.

**Build one from people:** three friends stand in a row. The first two raise a hand for 1. The third one plays a gate and raises her hand by the rule. Can the others find out which gate she is? How many tries do they need?
