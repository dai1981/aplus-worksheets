## A schoolmaster from Lincoln

**George Boole** was the son of a shoemaker, and hardly had any schooling. He taught himself Latin, Greek and mathematics, and at 19 opened a school of his own in Lincoln. In 1854 he published a book in which he calculated not with numbers, but with **true** and **false**. "Nice, but useless," many thought. Some eighty years later someone noticed that electric switches behave exactly like that. Today every computer rests on his idea, and in every programming language there is a *Boolean*.

## Three gates, three situations

- **AND**: two switches one after the other. The microwave runs only if the door is shut **and** *Start* has been pressed.
- **OR**: two switches side by side. The bus stops if somebody presses the bell downstairs **or** upstairs, or both.
- **NOT**: a fridge light. Door switch pressed: light off. Not pressed: on.

!gate AND OR NOT | Learn the shapes: AND is flat at the back, OR is curved like a shield, NOT is a triangle with a small circle.

::: Which gate?
? a) A cash machine wants card and PIN. b) An alarm: window open, door open. c) A lamp that goes on when it is *not* light.
= a) AND b) OR c) NOT
:::

## The truth table: leave nothing out

With two inputs there are 4 rows, with three there are 8. So that you don’t forget any, simply count in **binary**: 000, 001, 010 …

**Q = (A AND B) OR (NOT C)**

| A | B | C | A AND B | NOT C | Q |
| 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 1 |

**One extra column for each part.** Then you only ever have to look at two values at once.

::: Read off
? For how many of the eight cases is Q = 1? When is it 0?
= 5 cases. It is 0 whenever C is 1 and A, B are not both 1
:::

::: How many rows with 5 inputs?
2 × 2 × 2 × 2 × 2 = 32
= 32
:::

## From words to logic

> *A greenhouse window should open if it is hot and the wind is not strong. In any case it should open when the gardener presses the button.*

H = hot, W = strong wind, B = button

::: Write it down
= Q = (H AND NOT W) OR B
:::

::: Test
? a) H = 1, W = 1, B = 0 b) H = 0, W = 1, B = 1
a) 1 AND 0 = 0, 0 OR 0 = 0
b) 0 AND 0 = 0, 0 OR 1 = 1
= a) stays shut b) opens, even in a storm. Is that what the gardener wants? Logic also shows you what you have *not* thought of
:::

## The mystery of the two NOTs

::: Same or not the same?
? *NOT (A OR B)* and *(NOT A) AND (NOT B)*. Go through all four cases.
A B: 0 0 → 1 and 1; 0 1 → 0 and 0; 1 0 → 0 and 0; 1 1 → 0 and 0
= The same in all four. "Neither A nor B" is "not A, and not B either"
:::

You use that every day. *"It isn’t raining or snowing"* means: no rain **and** no snow. An Englishman, Augustus De Morgan, wrote it down as a law.

## Gates that can add

How does a computer add two bits?

| A | B | Sum | Carry |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

::: Which gate makes the carry column?
= AND. And the sum column is "one or the other, but not both": **XOR**
:::

::: Build XOR out of AND, OR and NOT
? Say it in words first.
= At least one, but not both: (A OR B) AND NOT (A AND B)
:::

So a little logic turns into arithmetic. On a chip as big as a fingernail there are billions of these switches.
