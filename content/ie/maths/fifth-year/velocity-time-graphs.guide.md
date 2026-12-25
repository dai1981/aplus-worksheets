## One minute on the tram

A tram leaves a stop. For 12 seconds it gets faster, evenly, until it is doing 12 m/s. It keeps that up for 40 seconds. Then it brakes evenly and stands still 8 seconds later at the next stop.

!draw 380 210 ; p H 50,170 110,60 310,60 350,170 ; - 50,170 110,60 310,60 350,170 G 4 ; - 50,170 370,170 K 2 ; - 50,170 50,25 K 2 ; ~ 110,60 110,170 S 2 ; ~ 310,60 310,170 S 2 ; t 32 65 "12" 13 ; t 110 188 "12" 13 ; t 310 188 "52" 13 ; t 350 188 "60" 13 ; t 210 204 "time in seconds" 12 ; t 92 16 "m/s" 12 ; t 90 145 "72" 14 O ; t 210 120 "480" 15 O ; t 324 145 "48" 14 O | The three areas are distances in metres

This picture knows two more things than it shows: how hard the tram pulls away, and how far apart the stops are.

## Slope is acceleration

Acceleration says by how many metres per second the speed changes in each second. That is rise over run on this graph.

- Pulling away: 12 ÷ 12 = 1 m/s²
- In the middle: a flat line, so 0. **Not standing still**, but steady speed.
- Braking: −12 ÷ 8 = −1.5 m/s²

A steep line means a big change in speed. It does not mean a high speed.

## Area is distance

Why? For the flat part it is plain: 12 metres every second for 40 seconds is 480 metres, and 12 × 40 is the area of the rectangle.

For the sloping parts, cut the time into very thin strips. In each strip the speed hardly changes, so the strip is almost a rectangle and its area is almost the distance. Add all the strips together and you have the triangle. This is exactly the idea behind integration, which you will meet in Sixth Year.

::: How far apart are the stops?
? Find the distance and the average speed.
Triangle: {1/2} × 12 × 12 = 72
Rectangle: 40 × 12 = 480
Triangle: {1/2} × 8 × 12 = 48
Total: 600 m in 60 seconds
= 600 m, at an average of 10 m/s, or 36 km/h
:::

The whole shape is a trapezium with parallel sides 60 and 40 and height 12. Half of 100 × 12 is 600 as well.

The average speed is **not** the average of 0 and 12. Always go back to total distance over total time.

## Two graphs that look alike

| | Distance–time | Velocity–time |
| flat line | standing still | steady speed |
| straight line going up | steady speed | steady acceleration |
| line back down to the axis | returning to the start | slowing down to a stop |
| slope | speed | acceleration |
| area under it | nothing useful | distance |

Before you read off anything, put your finger on the label of the vertical axis. More marks are lost by reading the wrong kind of graph than by wrong arithmetic.

If the velocity goes below the axis, the thing is moving backwards. For the distance travelled, count that area as positive. For how far you are from the start, subtract it.

## When the line is a curve

Real cars do not speed up in straight lines. If you have readings at equal times, use trapezia.

::: Readings from a phone
? A cyclist’s speeds at 0, 5, 10, 15 and 20 s are 0, 6, 9, 10 and 8 m/s. Estimate the distance.
Trapezoidal rule: {h/2} × (first + last + twice the rest), with h = 5
2.5 × (0 + 8 + 2 × (6 + 9 + 10))
2.5 × 58
= about 145 m
:::

The trapezoidal rule is on the Leaving Certificate course and in the *Formulae and Tables* booklet. Is the estimate too big or too small? If the curve bulges upwards, the straight tops of the trapezia lie below it, so it is a little too small. For the acceleration at one moment, draw a tangent and find its slope.

## Working backwards

::: The top speed is missing
? A lift speeds up evenly for 3 s, runs steadily for 4 s and slows down evenly for 3 s. It rises 21 m. What is its top speed?
Trapezium with parallel sides 10 and 4: {1/2} × 14 × v = 21
7v = 21
= 3 m/s
:::

Sketch the graph even if nobody asks you to. The sketch **is** the solution here.

Velocity–time graphs are used every day in Physics and Applied Mathematics. In Mathematics they are the best picture there is of what a derivative and an integral mean.

## Check yourself

1. A train slows from 30 m/s to 10 m/s in 40 s. Find the acceleration and the distance.
2. Could a velocity–time graph have a vertical line? What would it mean?
3. Two runners start together. Their velocity graphs cross after 8 seconds. Have they met?

*Answers: 1. −0.5 m/s² and 800 m. 2. No, it would be a change of speed in no time at all. 3. No. At that moment they are equally fast. They have met when the areas are equal.*
