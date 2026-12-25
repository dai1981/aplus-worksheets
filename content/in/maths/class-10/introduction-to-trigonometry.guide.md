## A word that went round the world

Aryabhata needed half the string of a bow, that is, half a chord of a circle. He called it *ardha-jya*, or simply **jya**. The Arabs took over the sound as *jiba*, and wrote it without vowels: *jb*. Translators in Spain read it as *jaib*, a fold or a bay, and put the Latin word for that: **sinus**. So “sine” is a mistake in translation, about an Indian bowstring.

Aryabhata’s table of the year 499 gives the half-chord for every 3{3/4} degrees. You need only five angles.

## Why the triangle may be of any size

Draw a right triangle with an angle of 30° in your notebook, and let the teacher draw one on the board. The two are **similar** (AA: 30° and 90°). So opposite side to hypotenuse is the same ratio in both, namely {1/2}. That is the only reason why you may write sin 30° without saying how large the triangle is. A ratio belongs to the **angle**, not to the triangle.

!geo A=0,0 B=6,0 C=6,3.5 [ABC] AB BC CA <BAC:θ

Seen from the angle θ at A: BC is opposite, AB is adjacent, CA is the hypotenuse. If you go to the angle at C, opposite and adjacent change places. **Stand in the angle** and look across: what you see is the opposite side.

## One ratio gives all the others

::: tan A = 5/12
? Find sin A, cos A and sec A
Take opposite 5k and adjacent 12k
Hypotenuse: √(25k² + 144k²) = 13k
sin A = 5/13 and cos A = 12/13
= sec A = 13/12
:::

Write the k. Without it you claim that the sides *are* 5 and 12, and you do not know that.

Can sin A be {4/3}? No. The hypotenuse is the longest side, so sin and cos of an acute angle never exceed 1. But tan A may be as large as you like, and sec A is never smaller than 1.

## Two triangles instead of a table

You can forget the table if you can draw these.

- **45°**: a square with the side 1, cut along the diagonal. Sides 1, 1 and √2.
- **30° and 60°**: an equilateral triangle with the side 2, cut down the middle. Sides 1, √3 and 2.

| Angle | sin | cos |
| 0° | 0 | 1 |
| 30° | {1/2} | √3 ÷ 2 |
| 45° | 1 ÷ √2 | 1 ÷ √2 |
| 60° | √3 ÷ 2 | {1/2} |
| 90° | 1 | 0 |

The cos column is the sin column read from below. For tan divide sin by cos. At 90° you would have to divide by 0, so tan 90° is **not defined**. When the angle becomes smaller and smaller, the opposite side shrinks to nothing. That is how you can picture sin 0° = 0.

::: Put in the values
? 2 tan² 45° + cos² 30° − sin² 60°
2 × 1 + 3/4 − 3/4
= 2
:::

And the classic trap: sin(30° + 60°) is sin 90° = 1. But sin 30° + sin 60° is about 1.37. **sin is not a number** that you can multiply into a bracket.

## The identity, proved

In a right triangle with the legs a and b and the hypotenuse c, a² + b² = c². Divide everything by c²:

- (a/c)² + (b/c)² = 1, and that is **sin² A + cos² A = 1**

It is the theorem of Baudhayana in new clothes. If you divide by b² instead, you get tan² A + 1 = sec² A. If you divide by a², you get 1 + cot² A = cosec² A. One proof, three identities.

They are often needed in another form: 1 − cos² A = sin² A, or sec² A − tan² A = 1.

## Proving “left side equals right side”

::: Show that sin A/(1 + cos A) + (1 + cos A)/sin A = 2 cosec A
? Begin with the more complicated side
Common denominator: sin A (1 + cos A)
Above: sin² A + (1 + cos A)² = sin² A + 1 + 2 cos A + cos² A
Use sin² A + cos² A = 1: 2 + 2 cos A = 2(1 + cos A)
Cancel 1 + cos A: 2/sin A
= 2 cosec A
:::

| If you see | Try |
| a sum of fractions | a common denominator |
| 1 + cos A or 1 − sin A below | multiply by its partner, 1 − cos A or 1 + sin A |
| tan, cot, sec, cosec mixed | write all in sin and cos |
| a square root | make the inside a square |

Do not move terms from one side to the other. You are asked to *show* the equality, so you may not use it. Work down one side until the other appears.

## A pocket check

Set the calculator to degrees, take any angle, for instance 37°, and put it into both sides. If the results differ, there is a mistake in the printed question or in your copy. If they agree, that is no proof, but you know that the search is worth it. Try it with 1 + tan² 37° and sec² 37°.
