## Can you stop in time?

You drive at 60 mph (27 m/s). Forty meters ahead a deer jumps onto the road. You need 1 second to react, and then your brakes slow you down by 7 m/s in each second. Will you stop? Kinematics answers questions like this. It does not ask *why* something moves (that is the next page) but *how*: where, how fast, and how the speed changes. By the end of this page you will have calculated the answer.

## Five quantities

| Symbol | Meaning | Unit |
| d | displacement (how far from the start, and in which direction) | m |
| t | time | s |
| u | velocity at the start | m/s |
| v | velocity at the end | m/s |
| a | acceleration: change of velocity per second | m/s² |

**With direction or without?** Distance and speed have no direction. Displacement and velocity do. A runner who finishes one lap of 400 m in 80 s has an average *speed* of 5 m/s, but her average *velocity* is 0: she is back where she started.

**What does m/s² mean?** Read it as "m/s, per second". a = 3 m/s² means: every second 3 m/s are added.

::: Feel the acceleration
? A car starts at 5 m/s with a = 3 m/s². List its velocity for the first 4 seconds.
5, 8, 11, 14, 17
= 17 m/s after 4 s
:::

## Graphs tell the story

!draw 360 200 ; - 34,14 34,140 K 2.5 ; - 34,140 164,140 K 2.5 ; - 214,14 214,140 K 2.5 ; - 214,140 346,140 K 2.5 ; c B 4 "M36 138Q90 134 114 92T156 26" ; - 214,138 340,34 R 4 ; f #f7c9a0 "M216 139L340 37V139Z" ; - 214,138 340,34 R 4 ; t 24 20 "d" 15 ; t 204 20 "v" 15 ; t 160 158 "t" 15 ; t 342 158 "t" 15 ; t 96 40 "slope =" 13 B ; t 96 56 "velocity" 13 B ; t 262 40 "slope =" 13 R ; t 262 56 "acceleration" 13 R ; t 296 114 "area =" 13 ; t 296 130 "distance" 13 ; t 180 188 "the same motion in two graphs" 14 | Speeding up evenly: a curve in d–t, a straight line in v–t.

::: Read a v–t graph
? The velocity rises evenly from 0 to 12 m/s in 4 s, and then stays at 12 m/s for 6 s. How far did it go?
Triangle: {1/2} × 4 × 12 = 24. Rectangle: 6 × 12 = 72
= 96 m
:::

::: What does a flat line mean?
? In a d–t graph and in a v–t graph?
= In d–t: it stands still. In v–t: it moves at a steady velocity (or stands still, if the line is at 0).
:::

## The equations, and where they come from

If the acceleration is constant:

1. **v = u + at** (this is just the definition of a)
2. The average velocity is (u + v) ÷ 2. So **d = (u + v) ÷ 2 × t**
3. Put 1 into 2: (u + u + at) ÷ 2 × t = **ut + ½at²**
4. If you do not know t: replace it by (v − u) ÷ a in 2. (v + u)(v − u) ÷ (2a) = d, so **v² = u² + 2ad**

How to choose: write down what you know and what you want. Take the equation that contains exactly those.

::: Which one?
? A plane needs 80 m/s to take off. Its acceleration is 2.5 m/s². How long must the runway be?
Known: u = 0, v = 80, a = 2.5. Wanted: d. No t → equation 4.
d = 80² ÷ (2 × 2.5) = 1,280
= 1,280 m
:::

::: Free fall
? How long does a wrench fall from a 78.4 m high crane, and how fast is it at the bottom?
78.4 = 4.9 × t², t² = 16
v = 9.8 × 4 = 39.2
= 4 s, 39.2 m/s (without air resistance)
:::

::: Throw it up
? A ball is thrown up at 14.7 m/s. When is it at the highest point? How high is it then?
At the top v = 0: 14.7 ÷ 9.8 = 1.5 s. d = 14.7² ÷ (2 × 9.8) = 11.025
= After 1.5 s, at about 11 m
:::

At the top the velocity is 0, but the acceleration is still 9.8 m/s² downward. If it were 0, the ball would hang in the air.

## Fall in slow motion

!graph 5 25 1_s:4.9 2_s:14.7 3_s:24.5 | Meters fallen in the 1st, 2nd, and 3rd second.

4.9 : 14.7 : 24.5 is 1 : 3 : 5. Galileo found this pattern of odd numbers with a rolling ball and a water clock.

## Back to the deer

::: Stop in time?
? 27 m/s, reaction 1 s, braking at 7 m/s². Total distance?
Reaction: 27 × 1 = 27. Braking: 27² ÷ (2 × 7) ≈ 52
= About 79 m. No, 40 m are not enough.
:::

::: Half the speed
? And at 13.5 m/s (30 mph)?
13.5 + 13.5² ÷ 14 ≈ 13.5 + 13.0
= About 26.5 m. Now you stop in time. The braking distance is only a *quarter*, because v is squared.
:::

## Analyze data for Newton's second law

The standard asks you to analyze data. A motion sensor measured a cart:

| t (s) | 0 | 0.5 | 1.0 | 1.5 | 2.0 |
| v (m/s) | 0.10 | 0.52 | 0.89 | 1.31 | 1.70 |

::: Is the acceleration constant?
? Find the change for each half second, then a.
0.42, 0.37, 0.42, 0.39: nearly equal, on average 0.40 per 0.5 s
= Yes, a ≈ 0.80 m/s². So a constant net force must be acting on it. How large it is, you will calculate on the next page.
:::

**With your phone:** Film a ball that falls beside a tape measure, 30 pictures per second. Step through the pictures and note the position. After 6 pictures (0.2 s) it should be 4.9 × 0.04 ≈ 0.20 m. Is it?

## Three traps

- d = vt only works at constant velocity. While speeding up, use the *average* velocity.
- Units first: 72 km/h ÷ 3.6 = 20 m/s.
- On a curve the direction changes, so there is an acceleration even if the speedometer does not move.
