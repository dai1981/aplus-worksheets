## From counting to a formula

How many tiles are there on the bathroom wall? You could count every one. But the tiles are in rows, and all the rows have the same number.

!grid 0,0,7,4 | 4 rows of 7 squares: 4 × 7 = 28.

Rows × columns. That's all the formula says:

**Area of a rectangle = length × width**

The length tells you how many squares there are in a row, and the width tells you how many rows. That's why the result is in *square* metres or *square* centimetres: you've been counting squares.

It doesn't matter which side you call the length. If you turn the rectangle, you get 7 rows of 4. Still 28.

## And if the squares don't fit?

A rectangle is 3.5 cm by 2 cm. Each row has 3 whole squares and a half one. Two rows: 6 whole ones and 2 halves, so 7 in all. And 3.5 × 2 = 7. The formula works for decimals too, although you can't count them so nicely any more.

::: With decimals
? A desk is 1.4 m long and 0.6 m wide. What's its area?
1.4 × 0.6 = 0.84
Check: a bit less than 1 square metre. Yes, that's about right.
= 0.84 m^2
:::

## One unit, please

A strip of carpet is 3 m long and 80 cm wide. 3 × 80 = 240. But 240 *what*? Not square metres (that's a whole house) and not square centimetres (that's less than a sheet of paper). First turn both into the same unit.

- in metres: 3 × 0.8 = 2.4 m^2
- in centimetres: 300 × 80 = 24 000 cm^2

Both are right, and they're equally big. **1 m^2 isn't 100 cm^2.** Think of a square metre: 100 rows of 100 little squares. That's 10 000!

## Looking for a side

The area is given and a side is missing. Then you go back: divide.

::: The missing side
? A garden bed has an area of 18 m^2. It's 1.5 m wide. How long is it?
1.5 × ? = 18
18 ÷ 1.5 = 180 ÷ 15 = 12
= 12 m
:::

And a square with an area of 49 cm^2? You need a number that gives 49 when it's multiplied by itself: 7 cm. *Not* 49 ÷ 4. That would be for the perimeter.

## L, U and holes

Most rooms aren't rectangles. But nearly all of them are *made of* rectangles.

!draw 380 190 ; p H+G 40,20 340,20 340,90 160,90 160,170 40,170 ; - 160,20 160,90 K 2.5 ; t 190 14 "10 m" 15 K ; t 18 95 "5 m" 15 K ; t 100 186 "4 m" 15 K ; t 362 58 "2 m" 15 K ; t 100 100 "A" 20 K ; t 250 60 "B" 20 K | Cut along the short line inside. Then A is 4 m by 5 m.

**Way 1: cut and add.** A is 4 × 5 = 20. B is 2 m high, and its length isn't written down: 10 − 4 = 6. So B is 6 × 2 = 12. Together 32 m^2.

**Way 2: fill up and take away.** The big rectangle would be 10 × 5 = 50. The bit that's missing at the bottom right is 6 × 3 = 18. 50 − 18 = 32 m^2.

Two ways, one answer. If they don't match, you've most likely used a side that belongs to both pieces. The classic slip is to calculate 4 × 5 + 10 × 2: then the corner at the top left has been counted twice.

::: A path around the lawn
? A lawn is 8 m by 5 m. All around it there's a path 1 m wide. What's the area of the path?
Outside: 10 m by 7 m (1 m more on *both* sides), 70 m^2.
Lawn: 8 × 5 = 40 m^2
70 − 40 = 30
= 30 m^2
:::

## How much paint, how many tiles?

::: Painting
? A wall is 6 m by 2.5 m. There's a window in it, 2 m by 1.5 m. A litre of paint is enough for 12 m^2. Two coats are needed. How much paint is that?
Wall: 6 × 2.5 = 15. Window: 2 × 1.5 = 3.
15 − 3 = 12 m^2
Two coats: 24 m^2, and 24 ÷ 12 = 2
= 2 litres
:::

::: Tiles
? A floor is 3 m by 2.4 m. The tiles are 30 cm by 30 cm.
How many in a row: 300 ÷ 30 = 10
How many rows: 240 ÷ 30 = 8
= 80 tiles
:::

For tiles, "how many fit along each side" is safer than dividing areas. It tells you at once if you'll have to cut any.

## Same fence, more grass

You have 24 m of fence for a rabbit run. Which rectangle gives the rabbits the most room? Try them: 11 by 1, 10 by 2, 9 by 3 … Make a table with the area. What do you notice?

And now the farmer's trick: one side is the wall of the barn, so you only need fence for three sides. Is a square still the best? (Surprise: 12 by 6 gives 72 m^2.)

## For parents and carers

How big is your child's bedroom? First everyone guesses, then you measure and calculate. Compare it with a car space (about 13 m^2) or a tennis court (about 260 m^2). Real estate ads are fun too: they often give the length and width of each room in metres. The typical mistake at this age is confusing area and perimeter. "Would you need a mop or a skirting board for that?" usually sorts it out.
