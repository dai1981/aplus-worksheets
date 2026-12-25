## How large is a field without right angles?

Most fields in a village are crooked. The patwari, who keeps the land records, still has to write down an area. In the old way of measuring, a chain is stretched from one corner to the opposite one. Then he measures how far the other two corners lie from this line.

!draw 300 150 ; p H 30,90 130,20 270,80 160,140 ; - 30,90 270,80 R 2 ; - 130,20 133,86 B 2 ; - 160,140 157,85 B 2 ; t 210 76 "d" 15 R ; t 145 55 "h" 14 B ; t 172 116 "k" 14 B | One diagonal and two heights are enough

Two triangles on the same base: ½ × d × h + ½ × d × k. Take out what is common, and you have ½ × d × (h + k).

::: The crooked field
? The diagonal is 80 m, the heights are 25 m and 35 m
½ × 80 × 60
= 2,400 square metres
:::

Every shape with straight sides can be cut into triangles. So the area of a triangle is the **key to all the others**.

## Everything comes from the rectangle

1. **Parallelogram.** Cut off the triangle on one side, push it to the other, and you have a rectangle: base × height.
2. **Triangle.** Two equal ones make a parallelogram, so half: ½ × base × height.
3. **Trapezium.** Turn a copy upside down and put it beside the first. You get a parallelogram with the base a + b. So half: ½ × (a + b) × height.
4. **Rhombus and kite.** Draw a rectangle around it, as long and as wide as the diagonals. The figure fills exactly half: ½ × d × e.

If you forget a formula in an examination, draw the picture. It gives you the formula back.

::: A trapezium by hand
? Parallel sides 14 m and 9 m, height 6 m
The average width is 11.5 m
11.5 × 6
= 69 square metres
:::

See the trapezium like this: as a rectangle with the **average** width. For a = b it is a real rectangle, and for b = 0 it is a triangle. One formula holds all three.

## The slide between two rails

Draw two parallel lines. Keep the base of a triangle on the lower one, and let the top slide along the upper one.

!draw 300 130 ; - 15,25 285,25 S 2 ; - 15,105 285,105 S 2 ; p H 90,105 170,105 60,25 ; - 90,105 60,25 170,105 G 2 ; - 90,105 130,25 170,105 O 2 ; - 90,105 240,25 170,105 B 2 ; - 90,105 170,105 K 3 | Three triangles, one base, one height, one area

The triangle leans over more and more and becomes long and thin. Its **perimeter** grows without end, and its area does not change at all. Base and height stay as they were.

With this you can even make a triangle from a quadrilateral. Slide one corner parallel to a diagonal until it lies on the extended side. The area remains, but one corner is gone.

And a line from a corner to the **middle** of the opposite side halves every triangle. Both halves have equal bases and the same height, although they usually look quite different.

## The height is not the side

| Shape | Take | Leave |
| parallelogram | the distance between the parallel sides | the slanting side |
| triangle | the line that meets the base at 90° | the side next to it |
| trapezium | the distance between the parallel sides | both slanting sides |

In a triangle with an obtuse angle the height falls **outside**. Extend the base with a dotted line, and there it is.

::: Which height belongs to it?
? A parallelogram has sides of 12 cm and 8 cm. The height on the 12 cm side is 6 cm. How large is the other height?
Area: 12 × 6 = 72
72 ÷ 8
= 9 cm
:::

There are two ways to measure the area, and both must agree.

## Units get squared too

1 m is 100 cm, but 1 m² is 100 × 100 = 10,000 cm². Tiles of 25 cm by 25 cm: 16 of them make one square metre, not 4.

For land, 1 hectare is 10,000 m². An acre is about 4,047 m². The *bigha* is used in many states, but its size differs from place to place. A contract that says only “2 bighas” is asking for a quarrel.

## Twelve matchsticks

Lay a closed figure with 12 matchsticks. A rectangle of 5 by 1 has an area of 5 squares, 4 by 2 has 8, and 3 by 3 has 9. The outline is always 12. Which is the largest area you can find? And who finds one with exactly 5, 6, 7 or 3 squares, but without breaking a stick?

Afterwards measure your study table and a wall of your room. How many notebooks, laid side by side, would cover the table? Estimate first, then calculate, then try it with ten.
