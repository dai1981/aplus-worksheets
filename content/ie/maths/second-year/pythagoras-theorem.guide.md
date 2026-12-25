## How big is a 55-inch television?

The size of a screen is measured across the corners. 55 inches is about 140 cm. But will it fit between the window and the bookcase? You need the *width*. All you know is that new screens have sides in the ratio 16 : 9.

::: From the diagonal to the width
? Sides 16 and 9. The diagonal: √(256 + 81) = √337, about 18.36
So one part is 140 ÷ 18.36, about 7.63 cm
Width: 16 × 7.63. Height: 9 × 7.63
= about 122 cm by 69 cm
:::

The theorem that you need for that has been known for almost four thousand years. It is on clay tablets from Babylon, long before Pythagoras.

## What it says

**In a right-angled triangle, the square of the hypotenuse is equal to the sum of the squares of the other two sides.**

c² = a² + b²

The **hypotenuse** is the side across from the right angle. It is always the longest one.

!pyth 3 4 | 9 + 16 = 25. It is really about squares.

## Why it is true

Draw a square with sides of a + b. Put four copies of the triangle into the corners.

!draw 420 240 ; r 40 20 200 200 white+K ; p F+O 40,20 100,20 40,160 ; p F+O 100,20 240,20 240,80 ; p F+O 240,80 240,220 180,220 ; p F+O 180,220 40,220 40,160 ; t 70 12 "a" 15 ; t 170 12 "b" 15 ; t 140 122 "c²" 20 G ; t 334 80 "big square:" 15 ; t 334 104 "(a + b)²" 16 G ; t 334 140 "four triangles:" 15 ; t 334 164 "2ab" 16 O | What is left in the middle is a square with side c.

::: Two ways to say the same thing
? The big square: (a + b)^2 = a^2 + 2ab + b^2
? Its parts: c^2 and 4 × {1/2}ab. That is c^2 + 2ab
So a^2 + 2ab + b^2 = c^2 + 2ab
= a^2 + b^2 = c^2
:::

But is the shape in the middle really a square? Its sides are all c. And the angles? The two sharp angles of the triangle make 90° together. So on the straight line, 90° is left. Yes!

## Long side or short side?

::: The hypotenuse: add
? Short sides 6 and 3
36 + 9 = 45
√45
= 6.7
:::

::: A short side: take away
? Hypotenuse 25, short side 15
625 − 225 = 400
= 20
:::

Check at the end: is the hypotenuse the longest? If a short side comes out longer, you added where you should have taken away.

And √(36 + 9) is *not* 6 + 3. If it were, a detour would be as short as the straight path.

## The other way round

If the numbers fit, there **is** a right angle. This is the *converse*.

::: 9, 12, 14
? 81 + 144 = 225
14^2 = 196
= Not the same, so no right angle. (With 15 it would be one.)
:::

Builders use 3, 4 and 5 metres of tape to mark a right angle on the ground.

## Distance on a grid

::: Between two points
? (2, 1) and (8, 9)
6 across and 8 up. 36 + 64 = 100
= 10
:::

So the distance formula is nothing but Pythagoras: √((x₂ − x₁)^2 + (y₂ − y₁)^2).

## How far can you see at sea?

You stand on a beach. Your eyes are 1.8 m above the water. Where is the horizon? Your line of sight just touches the Earth, and there it makes a right angle with the radius (6,371 km).

::: Two sides are known
? Hypotenuse: 6,371 + 0.0018. Short side: 6,371
Distance: √(6,371.0018^2 − 6,371^2)
= about 4.8 km
? And from a cliff 100 m high?
= about 36 km
:::

That is why there used to be a sailor sitting at the top of the mast.

## Check yourself

1. Short sides 5 and 12 *13*
2. Hypotenuse 10, short side 7 *√51, about 7.1*
3. A ladder 5 m long stands 1.4 m from the wall. How high does it reach? *4.8 m*
4. Is a triangle with sides 7, 24, 25 right-angled? *49 + 576 = 625. Yes.*
5. The diagonal of a square with side 1 *√2. It cannot be written as a fraction.*
6. Will a stick 1.2 m long fit into a box of 80 cm by 60 cm by 70 cm? *The diagonal of the floor is 100. Then √(100² + 70²) is about 122 cm. Yes, just!*
