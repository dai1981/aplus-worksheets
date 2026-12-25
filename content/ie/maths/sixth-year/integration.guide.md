## Add up something that never stands still

Water runs into a tank. If it came at a steady 3 litres a minute, five minutes would give 15 litres. But somebody is slowly turning the tap, and after t minutes the rate is 0.6t litres a minute. How much is there after five minutes?

Slice the time thin enough and the rate hardly changes in each slice. Add up all the slices. On a graph of the rate against time, that total is the **area under the line**: half of 5 × 3, or 7.5 litres.

For a straight line you need only a triangle. For a curve you need integration, and here is the wonderful thing: to add up a million slices you do not have to add at all. You have to run differentiation backwards.

## Backwards

What has the derivative x^2? Try x^3: its derivative is 3x^2, three times too much. So take {x^3//3}.

**Add one to the power, then divide by the new power.** Differentiate your answer to check. It takes a few seconds, and there is no better test in the whole course.

∫ x^n dx = {x^(n + 1)//n + 1} + c, as long as n is not −1

Why + c? x^3 + 5 and x^3 − 2 have the same derivative, since moving a curve up or down does not change its slope. If you know one point on the curve you can find c.

::: Find the curve
? A curve has slope 6x − 4 at every point and passes through (2, 7). Find its equation.
y = 3x^2 − 4x + c
At (2, 7): 12 − 8 + c = 7, so c = 3
= y = 3x^2 − 4x + 3
:::

## With limits, the c disappears

::: Area under a parabola
? Find the area between y = 4 − x^2 and the x-axis from 0 to 2.
Integrate: 4x − {x^3//3}
At 2: 8 − {8/3}. At 0: 0.
= {16/3} square units, about 5.33
:::

!fn -1 3 -1 5 1 1 4-x^2 A,0,4 B,2,0 | The area from 0 to 2 lies between the curve and the axis

Estimate first. The rectangle around it is 2 by 4, so 8. The curve fills about two thirds of that. Good.

The second bracket is **subtracted as a whole**. With a lower limit that is not 0, forgetting that bracket is where signs go wrong.

## Below the axis

Between 0 and 3 the curve y = x^2 − 3x lies below the axis. The integral is 9 − 13.5 = −4.5. Areas are not negative, so the area is 4.5.

If a curve crosses the axis between the limits, split the integral there. Otherwise the parts cancel. The integral of x^3 from −1 to 1 is 0, although there is clearly some area.

::: Between two curves
? Find the area enclosed by y = x and y = x^2.
They meet where x = x^2: at 0 and 1.
Upper minus lower: x − x^2
{1/2} − {1/3}
= {1/6} square unit
:::

## The average of a curve

What is the average temperature of a day? Not simply halfway between the highest and the lowest. Take the area under the curve and spread it out evenly over the time.

Average value = {1//b − a} × the integral from a to b

For y = 4 − x^2 from 0 to 2 it is {1/2} × {16/3}, or {8/3}. A rectangle of that height and width 2 has exactly the same area as the curve. Average value is on the Higher Level course and is a favourite in long questions with a story.

## If you cannot integrate it

Then there is the trapezoidal rule from Fifth Year. With {16/3} as the true value, test it: heights 4, 3.75, 3, 1.75 and 0 at steps of 0.5 give 0.25 × (4 + 0 + 2 × 8.5) = 5.25. Very near, and a little too small, because the curve bulges above the trapezia.

Integration belongs to Leaving Certificate Higher Level. At Ordinary Level you meet areas under curves through the trapezoidal rule only.

## Check yourself

1. Find ∫(6x^2 + 2x − 5) dx.
2. The velocity of a runner is v = 3t^2 m/s for the first two seconds. How far does she go?
3. Without calculating: what is the average value of y = x from 0 to 10?

*Answers: 1. 2x^3 + x^2 − 5x + c. 2. 8 m. 3. 5.*
