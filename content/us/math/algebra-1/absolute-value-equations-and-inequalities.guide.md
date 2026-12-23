## Everything is a question about distance

Forget "make it positive" for a moment. Read the bars as a distance, and the whole topic becomes a picture.

- |x| is the distance from x to 0.
- |x − 5| is the distance from x to **5**.
- |x + 2| is the distance from x to **−2**, because x + 2 = x − (−2).

::: Solve it without algebra
? |x − 5| = 3
Which numbers are exactly 3 steps away from 5?
Three steps to the left: 2. Three steps to the right: 8.
= x = 2 or x = 8
:::

!line 0 10 1 2 5 8 | The center is 5. Both solutions are 3 away.

Now the three signs mean three places on this line.

| Sentence | In words | Solution |
| \|x − 5\| = 3 | exactly 3 away | the two points 2 and 8 |
| \|x − 5\| < 3 | closer than 3 | between: 2 < x < 8 |
| \|x − 5\| > 3 | farther than 3 | outside: x < 2 or x > 8 |

You never have to memorize which one is "and" and which one is "or". Close to the center is one piece. Far from the center is two pieces.

## The picture as a graph

The graph of y = |x − 5| is a V with its lowest point at 5. The question "= 3" asks where the V meets the height 3.

!fn 0 10 0 6 1 1 abs(x-5) ~3 2,3 8,3 | Below the dashed line, the V is between 2 and 8. Above it, the V is outside.

Lift the dashed line, and the solutions move apart. Lower it to 0, and they meet in one point: |x − 5| = 0 has the single solution 5. Lower it below 0, and the V never reaches it. So |x − 5| = −2 has **no** solution.

## Bars alone first

The distance idea only works when the bars stand alone on one side. Treat |…| like one unknown block and free it.

::: Free the bars, then split
? 5 − 2|x + 1| = −9
Subtract 5: −2|x + 1| = −14.
Divide by −2: |x + 1| = 7.
Now split: x + 1 = 7 or x + 1 = −7.
= x = 6 or x = −8
:::

Two typical accidents on the way:

- 5 − 2|x + 1| is **not** 3|x + 1|. The 2 belongs to the bars, so 5 − 2 is not allowed.
- 2|x + 1| is |2x + 2|, but −2|x + 1| is **not** |−2x − 2|. A distance cannot absorb a minus sign.

## When the inside has 2x

::: Split and solve twice
? |2x − 7| ≥ 5
Outside: 2x − 7 ≤ −5 or 2x − 7 ≥ 5.
First: 2x ≤ 2, so x ≤ 1. Second: 2x ≥ 12, so x ≥ 6.
= x ≤ 1 or x ≥ 6
:::

Check with the center. The inside is 0 at x = 3.5, and 1 and 6 are both 2.5 away from it. If your two borders are not the same distance from the center, there is a mistake in one of the halves.

And one more look at the sign: in "2x − 7 ≤ −5" both things changed, the number **and** the direction. A frequent wrong line is 2x − 7 ≥ −5.

## Watch out for impossible ones

After you have freed the bars, look at the number on the other side before you calculate.

| Freed form | Answer | Why |
| \|A\| = −4 | no solution | a distance is never negative |
| \|A\| < −4 | no solution | even less possible |
| \|A\| > −4 | all real numbers | every distance is greater than −4 |

The last row surprises many people. There is nothing to split here. Zero steps away, 100 steps away, it is always more than −4.

## Tolerance: where this is used

A factory cuts rods of 20 cm. A rod is fine if it is off by no more than 0.3 cm. "Off by" is a distance, so one short line says it all:

\|x − 20\| ≤ 0.3

This is the same as 19.7 ≤ x ≤ 20.3. You can also go backward, from the range to the bars.

::: From a range to one inequality
? A pool is safe from 78 to 84 degrees. Write it with bars.
The center is the middle of 78 and 84: 162 ÷ 2 = 81.
From the center to one end: 84 − 81 = 3.
= |x − 81| ≤ 3
:::

The center goes inside the bars, and the half-width goes on the right. Try one yourself: which inequality describes everything from −4 to 10? The center is 3 and the half-width is 7, so |x − 3| ≤ 7.
