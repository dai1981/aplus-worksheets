## Rules in one word

*“You may go to the party if your homework is done **and** your room is tidy.”* That is an AND gate, spoken by a mother. *“If you are ill **or** it is raining, you may stay in.”* An OR gate. *“You may **not** have the phone at the table.”* A NOT.

George Boole found out in the nineteenth century that you can calculate with such words. Every chip consists of nothing else.

!gate AND OR NOT | 1 means true, 0 means false

::: Which word?
? The minibus leaves when it is full. It also leaves when the driver has waited for an hour.
One of the two is enough.
= OR
:::

## The table that knows everything

With two inputs there are only four cases. If you write down all four, there can be no surprise.

| A | B | A AND B | A OR B |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

Remember: AND has **one** single 1, OR has **one** single 0. How many rows for three inputs? 2 × 2 × 2 = 8. Each sensor doubles the table.

::: How many rows?
? A robot with four touch sensors
2 × 2 × 2 × 2
= 16
:::

## Put together in steps

::: A = 1, B = 0, C = 1
? What is (A AND B) OR NOT C?
A AND B: 0. NOT C: 0. 0 OR 0.
= 0
:::

First the brackets, then NOT, then AND, then OR. In mathematics too the multiplication comes before the addition. If you are not sure, put brackets.

## The word “or” is a rogue

*“Tea or coffee?”* Here you may only have one. In logic **OR** also allows both. For *one or the other but not both* there is a gate of its own: **XOR**. You have it at home: a staircase light with a switch at the bottom and one at the top.

## NOT turns the whole sentence round

What is the opposite of *“It is hot **and** dry”*? Not *“cold and wet”*, but: *“It is not hot **or** not dry”*. Remember: when NOT goes into a bracket AND becomes OR. In a program:

```py
hot = True
dry = False
print(not (hot and dry))
print(not hot or not dry)
---
True
True
```

::: Rewrite it
? not (button or bumper)
= not button and not bumper: *neither of the two is pressed*
:::

## Logic saves lives

At a paper cutter in a print shop the blade only comes down if **both hands** are on the buttons: left AND right. So no finger can lie under it. The alarm of a clinic, on the other hand, must go off if *one* sensor reports smoke: OR. Just think what would happen if someone mixed up the two.

::: Which gate?
? A robot on a table should stop as soon as the left or the right front sensor sees “no more table”.
= OR. With AND half of it would already be hanging over the edge.
:::

## The house of rules

Collect ten rules from your surroundings: school rules, traffic signs, the notice at the swimming pool, the sports club. Write each one as a formula, for example *swim = adult_present AND NOT storm*. For the most complicated one draw the gates and make the complete truth table. In doing so you will almost certainly come across a case that nobody thought of when they made the rule. Take it to the person responsible, politely. That is logic, too.
