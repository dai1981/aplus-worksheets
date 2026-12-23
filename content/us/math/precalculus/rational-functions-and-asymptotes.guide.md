## A party with a fixed price

You rent a room for $240 and buy a pizza for $6 per guest. What does one guest cost? With 1 guest, $246. With 10 guests, $30. With 1,000 guests, $6.24.

C(x) = {240 + 6x//x}

Two things happen here, and they are the whole chapter. When x gets close to 0, the cost shoots up. When x gets very large, the cost comes closer and closer to $6 but never reaches it, because the room must still be paid.

The first one is a **vertical asymptote**, x = 0. The second is a **horizontal asymptote**, y = 6.

## Near a forbidden number

Take f(x) = {1//x − 3}. For x = 3 there is no value. But what happens right next to it?

| x | 2.9 | 2.99 | 3.01 | 3.1 |
| f(x) | −10 | −100 | 100 | 10 |

Dividing by a tiny number gives a huge one. On the left of 3 it is negative, on the right positive. So the graph falls into the floor on one side and comes back through the ceiling on the other side.

## Wall or hole?

Factor first. Then look at the numbers that make the denominator zero.

- The factor **stays**: there is a wall, a vertical asymptote.
- The factor **cancels**: only a single point is missing, a hole.

::: One of each
? What happens in f(x) = {x^2 − x − 2//x^2 − 5x + 6}?
{(x − 2)(x + 1)//(x − 2)(x − 3)}, so x − 2 cancels.
Wall at x = 3.
Hole at x = 2. Its height comes from the short form: {2 + 1//2 − 3} = −3.
= vertical asymptote x = 3, hole at (2, −3)
:::

!fn -6 10 -8 10 2 2 (x+1)/(x-3) x=3 ~1 o,2,-3 | The wall at 3, the ceiling line at 1, and the hole at (2, −3).

## Far away: only the strongest terms count

For x = 1,000,000, who cares about a "+ 6"? Keep only the highest power on the top and on the bottom.

| Function | Keep | Far away |
| {5x + 7//x^2 + 1} | {5x//x^2} = {5/x} | y = 0 |
| {6x^2 − 1//2x^2 + 9x} | {6x^2//2x^2} = 3 | y = 3 |
| {x^3//x^2 + 4} | {x^3//x^2} = x | no horizontal line |

You do not have to learn three rules. Cancel the strongest terms, and see what is left.

## When the graph follows a slanted line

If the top is exactly one degree higher, divide.

::: Divide it out
? Find the slant asymptote of f(x) = {x^2 + 3x − 2//x + 1}.
Synthetic division with −1: 1, 2, remainder −4.
f(x) = x + 2 − {4//x + 1}.
Far away, the last fraction is almost nothing.
= y = x + 2
:::

!fn -9 9 -10 12 2 2 (x^2+3*x-2)/(x+1) x=-1 ~x+2 | The remainder decides how the curve leaves the dashed line in the middle.

The remainder is not part of the asymptote. Leave it out.

## A sketch in five steps

::: From formula to picture
? Sketch f(x) = {2x − 4//x + 1}.
Factor: 2(x − 2) on top. Nothing cancels.
Zero of the top: crosses the x-axis at 2.
Zero of the bottom: wall at −1.
x = 0: crosses the y-axis at −4.
Far away: {2x//x} = 2.
= Draw the two lines, the two points, and then the two pieces.
:::

Where is the left piece? Test one number: f(−2) = {−8//−1} = 8. So the left piece is above, and it comes down to the line y = 2.

A **numerator** that is zero gives an intercept. A **denominator** that is zero gives a wall. These two are often confused. Remember: 0 divided by something is 0, but something divided by 0 is trouble.

## May a graph cross its asymptote?

A vertical one, never. There is no value at that x at all.

A horizontal one, yes! It only says what happens **far away**. In the middle, the graph may do what it wants. {x//x^2 + 1} has the asymptote y = 0, and yet it goes straight through (0, 0). If your sketch crosses the horizontal line, that alone is no mistake.

## Back to reality

A medicine in the blood: C(t) = {20t//t^2 + 4} mg per liter after t hours. At t = 0 it is 0. Then it rises, and after 2 hours it is {40/8} = 5. After 8 hours it is {160/68}, about 2.4. Far away it goes to 0, since the bottom is stronger. The asymptote says something that every patient knows: the medicine fades, but not at one exact moment.
