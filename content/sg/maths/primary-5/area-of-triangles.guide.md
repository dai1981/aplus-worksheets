## Cut a flag in two

Take a rectangle of paper, 12 cm by 8 cm. Cut it from corner to corner. Lay one triangle on the other: they match. So each triangle is **half** of the rectangle: half of 96 cm² is 48 cm².

That is the whole secret: a triangle is half of a rectangle with the same base and the same height.

## But what if it is not right-angled?

!draw 340 160 ; r 40 20 240 110 #ffffff 0 ; p #6fa8dc+ 40,130 130,20 280,130 ; - 40,20 280,20 K 2 ; - 40,20 40,130 K 2 ; - 280,20 280,130 K 2 ; ~ 130,20 130,130 R 2.5 ; t 164 90 "height" 14 K ; t 160 152 "base" 15 | The dashed line makes two smaller rectangles. Half of each one is blue.

The height cuts the big rectangle into two parts. In each part, exactly half is blue. So all the blue is half of everything. The formula holds for **every** triangle:

Area = {1/2} × base × height

## The height is the hard part

The height goes from the top corner to the base and meets it at a **right angle**. It is not a slanted side.

::: Choose the right numbers
? A triangle has sides of 10 cm, 13 cm and 13 cm. Its base is 10 cm, and the height on it is 12 cm. What is its area?
The two 13 cm sides are slanted. We do not need them.
{1/2} × 10 × 12 = 60
= 60 cm²
:::

Every side can be the base. Then each base has its own height. Turn the page until your base lies flat, and look for the line that stands straight on it.

::: A height outside
? In a triangle with one very wide angle, the height falls outside. Base 6 cm, height 7 cm. What is the area?
Make the base line longer, so that the height can meet it. But the base is still only 6 cm.
{1/2} × 6 × 7 = 21
= 21 cm²
:::

## Same base, same height, same area

Slide the top corner along a line that is parallel to the base. The triangle leans over more and more. Its shape changes, but its area does not! Base and height stayed the same.

!draw 360 100 ; p #a9d3f0+ 14,86 104,86 29,26 ; p #f6d48c+ 134,86 224,86 179,26 ; p #bfe3c6+ 254,86 344,86 344,26 ; ~ 14,26 350,26 K 1.5 | Three triangles, base 6 and height 4. Each has an area of 12 square units.

## Back to the base

::: Missing height
? A triangle has an area of 45 cm² and a base of 15 cm. How long is the height?
The rectangle would be twice as large: 90 cm²
90 ÷ 15 = 6
= 6 cm
:::

First double, then divide. If you forget the doubling, you get 3 cm, and the triangle would have only 22.5 cm².

## Figures made of parts

::: A house front
? A wall is 8 m wide and 5 m high. A triangular roof part of 3 m sits on it. What is the area of the whole front?
Wall: 8 × 5 = 40
Roof: {1/2} × 8 × 3 = 12
= 52 m²
:::

::: Shaded part
? In a square of 10 cm, a triangle is drawn from the bottom side to a point on the top side. How much of the square is outside the triangle?
Triangle: {1/2} × 10 × 10 = 50
100 − 50 = 50
= 50 cm², wherever the point is!
:::

## Surprise for your friends

Draw any rectangle. Put a dot anywhere inside. Join it to all four corners. The top triangle and the bottom triangle together are exactly half of the rectangle. Why? *(Both have the same base, and their two heights together make the full height.)*

## For parents

The {1/2} is forgotten often. Let your child draw the rectangle around the triangle with a thin pencil. Then the half is visible. The second trap is taking the slanted side as the height; a set square shows quickly which line stands upright.
