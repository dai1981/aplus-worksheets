## A section isn't a rectangle

On a survey plan in New Zealand hardly any piece of land is a neat rectangle. There's a corner missing, a road cuts across, a stream runs along the edge. Surveyors don't have a formula for such shapes. They have a **plan**: cut it into pieces they do have formulas for.

The toolbox is small:

| Shape | Area |
| rectangle | l × w |
| triangle | {1/2}bh |
| parallelogram | bh |
| trapezium | {1/2}(a + b)h |
| kite, rhombus | {1/2} × diagonal × diagonal |

## Where does the trapezium formula come from?

Take two equal trapeziums and turn one by half a turn. Together they make a parallelogram.

!draw 360 110 ; p #dbeee0 20,80 160,80 120,20 50,20 ; p #f6d8a8 160,80 230,80 270,20 120,20 ; - 20,80 230,80 270,20 50,20 20,80 #2b2b2b 2 ; - 160,80 120,20 #2b2b2b 2 ; t 90 98 b 15 ; t 195 98 a 15 ; t 85 14 a 15 ; t 195 14 b 15 | Two equal trapeziums, one of them turned: a parallelogram with the base a + b

Its base is a + b, and its height is h. So two trapeziums have the area (a + b)h, and one has half of it. The formula contains a story: *the mean of the two parallel sides, times the height*. For the sides 6 and 10 it's as if you had a rectangle 8 wide.

And the kite? Draw a rectangle around it whose sides are as long as the two diagonals. The kite covers exactly half.

## One shape, three ways

A section: 30 m by 20 m, but a corner has been cut off, a triangle of 12 m by 8 m.

::: Subtract
? 30 × 20 = 600
Corner: 12 × 8 ÷ 2 = 48
= 552 m²
:::

::: Or cut
? Strip at the bottom: 30 × 12 = 360
Trapezium at the top: parallel sides 30 and 18, height 8: (30 + 18) ÷ 2 × 8 = 192
= 552 m²
:::

If two ways give the same, you can be pretty sure. That's the best check there is, much better than doing the same sum twice.

## Perimeter: walk, don't add up formulas

For the perimeter the cuts don't count. Put a finger on one corner and go around the *outside*. At the cut-off corner you need the slanting side: 12 and 8 are the legs of a right-angled triangle, so √(144 + 64) = √208, about 14.4 m.

Walk: 30 + 20 + 18 + 14.4 + 12 = 94.4 m.

The perimeter got smaller, too. If you bite an *L* out of a corner instead of cutting it off straight, then the perimeter stays the same. Try it: 30 + 20 + 18 + 8 + 12 + 12 = 100, just like the whole rectangle.

## The missing lengths

At an L-shape two sides usually have no number. The two short horizontal ones together are as long as the long horizontal one. The same goes for up and down. Write in all six lengths before you start. Most mistakes come from calculating with a side that belongs to something else.

## Quarter circles and paths

A deck: a square of 4 m with a quarter circle of radius 4 m attached.

Area: 16 + {1/4} × π × 16 = 16 + 12.57 = 28.57 m². Edge: three sides of the square? No! One side is stuck to the quarter circle. So 4 + 4 + 4 + 4 + 6.28 = 22.28 m, where the fourth 4 is the straight edge of the quarter circle.

Only *half* and *quarter* circles? Then you need the straight edges as well. Everybody forgets them once.

## How precise can you be?

You've measured the lengths with a tape to the nearest 10 cm. Then "28.5663 m²" is nonsense. A result can't be more precise than the measurements it's made of. 28.6 or simply 29 m² is honest.

## What's it good for?

- Fertiliser and grass seed are spread per hectare. So you need the area before you order.
- Concrete paths: outer rectangle minus inner rectangle.
- Fabric for a kite: half the product of the diagonals. A traditional manu tukutuku was covered with raupō or aute bark, and the maker had to know how much of it to gather.

## Try these

1. Trapezium with 9 cm, 5 cm and height 6 cm
2. Kite with diagonals 40 cm and 70 cm
3. A square of 10 cm with a semicircle on top (diameter 10 cm): area?
4. The perimeter of the same shape?

*Answers: 42 cm². 1400 cm². 100 + 39.27 = 139.27 cm². 30 + 15.71 = 45.71 cm.*

## For families

Your council's website has a map on which you can see your own section with its measurements. Print it, cut it into triangles and rectangles with a pencil and work out the area. Compare it with what's written on the title. If you're out by a few per cent, that's a good result.
