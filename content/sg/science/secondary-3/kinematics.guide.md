## One train ride, told by a graph

A train leaves Bishan, speeds up, cruises, and brakes into the next station. Here is its velocity.

!fn 0 100 0 25 20 5 x@0:20 20@20:80 100-x@80:100 | Velocity (m/s) against time (s): speeding up, cruising at 20 m/s, braking

Read it like a story, one straight piece at a time.

| Piece | Gradient | What the passengers notice |
| 0 to 20 s | 20 ÷ 20 = 1 m/s² | they are pressed towards the back |
| 20 to 80 s | 0 | nothing, the ride feels still |
| 80 to 100 s | −20 ÷ 20 = −1 m/s² | they lean forwards |

And how far is it to the next station? Use the area under the line: a triangle, a rectangle and a triangle.

::: The distance between the stations
? Find the total area.
½ × 20 × 20 = 200
60 × 20 = 1200
½ × 20 × 20 = 200
200 + 1200 + 200 = 1600
= 1600 m
:::

Why does area give distance? In the middle piece the train covers 20 m in each second for 60 seconds, which is height times width of a rectangle. A sloping piece can be cut into very thin strips, and each strip is again “velocity times a little time”.

## Which graph am I looking at?

Most lost marks in this topic come from reading a velocity–time graph as if it were a displacement–time graph. Put your finger on the vertical axis **first**.

| The line is … | Displacement–time graph | Velocity–time graph |
| flat, above zero | standing still | moving at a steady velocity |
| straight and rising | steady velocity | steady acceleration |
| curving upwards | going faster and faster | acceleration itself is growing |
| on the time axis | back at the start point | not moving |

Say what the gradient *is* before you calculate it: metres per second on the first graph, metres per second per second on the second.

## Speed and velocity, distance and displacement

You run once round a 400 m track in 80 s. Your average speed is 400 ÷ 80 = 5 m/s. Your displacement is zero, because you are back where you began, so your average velocity is zero as well. Both statements are true.

An object can even accelerate at constant speed. A bus going round a roundabout at a steady 30 km/h changes direction, so its velocity changes.

**Average speed is not the average of the speeds.** Walk 600 m to the bus stop at 1 m/s and run the same way back at 3 m/s. The walk takes 600 s and the run 200 s. That is 1200 m in 800 s, or 1.5 m/s, not 2 m/s. You spent more time being slow.

## Free fall: ten more every second

Near the ground every object falls with the same acceleration, about 10 m/s², as long as air resistance can be ignored. After one second it moves at 10 m/s, after two at 20 m/s. The mass does not appear anywhere.

A ball thrown straight up at 20 m/s loses 10 m/s each second:

| Time (s) | 0 | 1 | 2 | 3 | 4 |
| Velocity, up is positive (m/s) | 20 | 10 | 0 | −10 | −20 |

!fn 0 4 -24 24 1 10 20-10*x | Velocity of the ball: one straight line, from going up to coming down

At the top the velocity is zero for an instant, but the line does not go flat there. **The acceleration is still 10 m/s² downwards.** If it were zero as well, the ball would hang in the air.

How high does it go? Area of the triangle from 0 to 2 s: ½ × 2 × 20 = 20 m.

## Non-uniform acceleration

A dropped sheet of paper, a car in traffic, a skydiver: here the velocity–time graph is a curve and the gradient changes. You are expected to describe it in words (“the acceleration gets smaller until the velocity is constant”), and to read values. You are not asked to calculate the area under a curve by formula.

## Writing the solution

1. Copy the numbers with units and turn km/h into m/s by dividing by 3.6.
2. Decide the positive direction and keep it.
3. Write a = (v − u) ÷ t with the *final* velocity first.
4. Keep the minus sign. For a braking car it is the information.

::: Braking from 72 km/h
? A car stops from 72 km/h in 4.0 s. Find the acceleration.
72 ÷ 3.6 = 20
(0 − 20) ÷ 4 = −5
= −5 m/s², a deceleration of 5 m/s²
:::

## Check yourself

1. A velocity–time graph is a horizontal line at 12 m/s for 30 s. How far does the object go?
2. Two graphs both go down in a straight line to zero. One is displacement–time, the other velocity–time. Describe the motions.
3. A coin falls from rest for 3 s without air resistance. How far?

*Answers: 1. 360 m. 2. The first returns to its starting point at a steady velocity; the second slows down steadily and stops. 3. Speed 30 m/s, area ½ × 3 × 30 = 45 m.*
