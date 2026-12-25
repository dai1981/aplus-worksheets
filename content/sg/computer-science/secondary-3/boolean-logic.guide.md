## Three rules that run a lift

A lift in a block at Clementi will not move unless the doors are closed **and** somebody has pressed a button. The fan starts if it is hot **or** the lift is crowded. The "please wait" light is on when the lift is **not** ready. With these three words you can build the logic of any machine.

!gate AND OR NOT | Learn the shapes: a straight back for AND, a curved back for OR, a small circle for NOT.

The circle always means *flip*. You will see it again on NAND and NOR.

## Walk through a circuit

Never try to see the whole diagram at once. Write a 0 or a 1 on **every** line, from left to right.

::: Q = (A OR B) AND NOT C
? A = 0, B = 1, C = 1
A OR B: 0 OR 1 = 1
C is 1, so NOT C is 0
1 AND 0 = 0
= Q = 0
:::

The 1 from the OR gate was not enough, since AND needs both. A quick thought helps: *one* 0 decides an AND, *one* 1 decides an OR. If you see it, you can skip the other input.

## A truth table without missing rows

With 3 inputs there are 2 × 2 × 2 = 8 rows. Do not invent them one by one. **Count in binary**: 000, 001, 010, up to 111. Or fill the columns: A changes after 4 rows, B after 2, C every row.

Then add one column for each part of the expression. The columns in the middle earn method marks.

| A B C | A OR B , NOT C | Q |
| 0 0 0 | 0 , 1 | 0 |
| 0 0 1 | 0 , 0 | 0 |
| 0 1 0 | 1 , 1 | 1 |
| 0 1 1 | 1 , 0 | 0 |
| 1 0 0 | 1 , 1 | 1 |
| 1 0 1 | 1 , 0 | 0 |
| 1 1 0 | 1 , 1 | 1 |
| 1 1 1 | 1 , 0 | 0 |

Q is 1 in three rows. All of them have C = 0. Does that fit the expression? Yes: NOT C must be 1.

## From a sentence to a circuit

::: The alarm of a shop
? The alarm A rings if the system is on (S) and the door (D) or the window (W) is open.
"door or window": D OR W
"and the system is on": S AND (…)
= A = S AND (D OR W)
:::

The brackets matter. Without them AND goes first, and S AND D OR W would ring for an open window even when the system is off. Test your expression with that one case: S = 0, D = 0, W = 1.

The order without brackets is **NOT, then AND, then OR**. If you are not sure, write brackets. They are never wrong.

## The same logic in Python

```py
age = 15
has_card = True
print(age >= 13 and age <= 18)
print(age < 13 or not has_card)

for a in (0, 1):
  for b in (0, 1):
    print(a, b, int(a or b), int(a and b))
---
True
False
0 0 0 0
0 1 1 0
1 0 1 0
1 1 1 1
```

People say "between 13 and 18" with one *and*. Python can write it as `13 <= age <= 18` too.

A classic slip is `if day == "Sat" or "Sun":`. Python reads this as (day == "Sat") or ("Sun"), and a piece of text counts as true. The condition is *always* true. Write `day == "Sat" or day == "Sun"`.

## In everyday words, or means less

"Tea or coffee?" In a restaurant you choose one. The OR gate is more generous: both is fine as well. If only one is allowed, the gate is called XOR, and it has its own unit.

## Mistakes to look out for

- NOT (A AND B) is not the same as NOT A AND NOT B. Try A = 1, B = 0: the first is 1, the second is 0.
- An output drawn but not labelled.
- 6 or 7 rows instead of 8.

## At home

Describe the light in your fridge, the child lock of a washing machine and the bell of a bus with AND, OR and NOT. Which of them needs only one gate?
