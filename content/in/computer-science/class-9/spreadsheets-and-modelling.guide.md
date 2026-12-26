## What if we sell only half?

Class IX-C wants a bhel puri stall at the school fair. The ingredients for 80 plates cost ₹960, the table and the banner ₹300. How much must a plate cost, and what if it rains and only 40 come? You could work it out anew for each “what if”. Or you build a **model** once: a sheet in which the numbers that may change stand in cells of their own, and everything else follows by formula.

| Cell | Label | Content |
| B1 | price of a plate | 25 |
| B2 | plates sold | 80 |
| B3 | cost of ingredients for one | 12 |
| B4 | table and banner | 300 |
| B5 | income | =B1*B2 |
| B6 | cost | =B3*B2+B4 |
| B7 | profit | =B5-B6 |

Income 2000, cost 960 + 300 = 1260, profit 740. Now type 40 into B2. Nothing else. Income 1000, cost 780, profit 220. The rain does not ruin the class.

(In this simple model, unsold plates cost nothing. If the food is bought before the fair, the 960 must stay in the sheet even when nobody comes. A model is only as good as its assumptions, so write them beside it.)

## Never bury a number in a formula

`=B1*80` gives the right result today. Tomorrow you type 40 into B2 and wonder why the income does not move. The 80 is hidden inside. Every value that could change deserves a cell and a label.

::: Find the buried number
? A sheet has the formula `=C2*18/100` in each of 30 rows to add a tax. Why is this bad, and how is it better?
If the rate changes, 30 formulas must be repaired, and one will be forgotten.
Put 18 into one cell, say F1, and use `=C2*$F$1/100`.
= one cell for the rate, and the $ signs hold it fast when you copy
:::

## Copying: what moves and what stays

Write `=B2*C2` in D2 and drag it down. In D3 it becomes `=B3*C3`. The sheet does not copy the letters; it copies the direction: “two to the left times one to the left”. This is a **relative reference**.

With `$F$1` the address is nailed down and is the same in every row: an **absolute reference**. The dollar sign has nothing to do with money.

| In row 2 | Copied to row 5 | Kind |
| =B2+C2 | =B5+C5 | relative |
| =$F$1 | =$F$1 | absolute |
| =B2*$F$1 | =B5*$F$1 | both together |

## Reading a table like a detective

Several questions above show a list, here an entry book of a cattle fair, and ask how many records match. Three words must be clear.

- A **record** is one row: one animal.
- A **field** is one column: name, animal, age or colour.
- A **value** is what stands in one cell.

The heading is not a record. A table with a heading and five rows below it has five records.

::: Two conditions with AND
? The list: Moti, goat, 1, brown. Kajri, cow, 7, black. Rani, cow, 1, brown. Nandi, bull, 9, brown. How many records match “Animal = cow AND Colour = brown”?
Take the first condition: Kajri and Rani are cows.
Keep only those that also meet the second: Rani is brown, Kajri is not.
= 1, namely Rani
:::

With OR you would keep every record that meets at least one: Moti, Kajri, Rani and Nandi, all four. AND makes the list shorter, OR makes it longer.

Take care with “Age > 5”. An animal of 5 years does not count. For “from 5 years on” you need >=.

## Sort, but take the whole herd

If you mark only the column with the ages and sort it, the ages wander away from the names, and Moti is suddenly nine years old. Mark the complete table first, then sort by age. If it has gone wrong, press Ctrl+Z at once.

## Four slips from the lab

- `=B2:B6` instead of `=SUM(B2:B6)`: a range alone is not a sum.
- `=SUM(B2,B6)` adds two cells, `=SUM(B2:B6)` adds five. Look at the comma and the colon.
- The total is included in its own range. In B7, `=SUM(B2:B7)` runs in a circle and the program complains.
- A number typed with a word, such as “12 kg”, becomes text. Put the unit into the heading.

::: Which cell, which value?
? Row 2: pencils 21. Row 3: notebooks 4. Row 4: sharpeners 29. What does `=B4-B2` show?
B4 is the number in row 4, that is 29. B2 is 21.
= 8
:::

## A model for your own family

Choose something that you really want to know: Is a monthly metro pass worth it? How long does a gas cylinder last if the cousins come to stay? What does a longer drive cost in petrol? Put the uncertain figures into cells on top, colour them, and calculate below. Then change one figure at a time and watch which of them moves the result most. This is what engineers, shopkeepers and the people behind the Union Budget do as well, only with more rows.
