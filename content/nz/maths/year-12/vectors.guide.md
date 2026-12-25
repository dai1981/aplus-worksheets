## Set the kite

If you fly a kite in the wind, there are three pulls on it: the wind pushes it back and up, its weight pulls it down, the string pulls towards you. And it stands still in the air! So all three together must be **nothing**. An arrow for each, one after the other, and you come back to the beginning: a triangle.

A *vector* is a number with a direction: 5 m/s to the north-east, 20 N down. A *scalar* is just a number: 20 °C, 5 kg.

## Three ways of writing the same arrow

- column: [[4; −3]]: 4 to the right, 3 down
- **4i − 3j**
- length and direction: 5 units, 36.9° below the horizontal

From column to length: Pythagoras. To the angle: tan⁻¹. Back again: (r cos θ, r sin θ). Draw a small sketch with it. The calculator doesn't know which way you're facing: tan⁻¹(−3 ÷ 4) and tan⁻¹(3 ÷ −4) give the same answer, although the arrows are opposite.

## The hoe and the current

You want to paddle straight across a river, 60 m wide. Your waka ama does 2.5 m/s, the current 1.5 m/s.

*Point straight across*: the river carries you off. Real speed √(2.5² + 1.5²) = 2.92 m/s, 24 seconds, and you land 36 m downstream.

*Land exactly opposite*: point upstream. sin θ = 1.5 ÷ 2.5 = 0.6 → **36.9° upstream**. Then you've got √(2.5² − 1.5²) = 2 m/s across. 30 seconds.

!draw 340 170 ; r 0 20 340 120 #d7ebf5 ; - 0,20 340,20 #1b7f4b 4 ; - 0,140 340,140 #1b7f4b 4 ; > 60,140 60,24 #1b7f4b ; > 60,24 128,24 #1f5fa8 ; > 60,140 126,26 #b36b00 ; > 250,140 182,24 #1b7f4b ; > 182,24 248,24 #1f5fa8 ; > 250,140 250,28 #b36b00 ; t 90 160 straight 13 ; t 250 160 upstream 13 | Green: where you point. Blue: the current. Orange: where you really go

Shorter in *time*: straight across. Shorter in *distance*: upstream. Which one's better depends on what's waiting on the other side.

## From A to B

**AB = b − a**: end minus start. A(2, 5), B(7, 3): [[5; −2]]. BA is the same arrow turned round: [[−5; 2]].

The midpoint: {1/2}(a + b). And a point P that divides AB in the ratio 2 : 1: p = a + {2/3}(b − a) = {1/3}a + {2/3}b. The nearer to B, the more of b is in it.

## Parallel

v = k × u. [[6; −9]] = −{3/2} × [[−4; 6]] → parallel, in opposite directions. Test: 6 × 6 = (−9) × (−4) = 36 ✓.

::: Do A(1, 2), B(4, 8), C(6, 12) lie on one line?
? AB = [[3; 6]], BC = [[2; 4]]
AB = 1.5 × BC, and B is in both
= yes
:::

## Proof without coordinates

*Join the midpoints of the sides of **any** quadrilateral. It's always a parallelogram!*

Midpoints P, Q, R, S of AB, BC, CD, DA. PQ = {1/2}AB + {1/2}BC = {1/2}AC. SR = {1/2}AD + {1/2}DC = {1/2}AC. So PQ = SR: equally long *and* parallel ∎.

Two lines. Without vectors it takes half a page. Try it with a really ugly quadrilateral.

## A unit vector

Divide by its own length: {1/5}[[4; −3]] = [[0.8; −0.6]]. Length 1, only the direction is left. You need 12 N in this direction? 12 × [[0.8; −0.6]] = [[9.6; −7.2]]. It's like a recipe for one person.

## How much do they agree?

The *dot product*: [[2; 3]] · [[4; 1]] = 8 + 3 = 11 = |a||b| cos θ. → cos θ = 11 ÷ (√13 × √17) → 42.3°. If it's 0, they're at right angles. Positive: roughly the same direction. Negative: against each other. Music apps compare your taste with other people's like that, only with hundreds of components.

## Try these

1. |[[−8; 15]]|
2. 3[[2; −1]] − 2[[1; 4]]
3. For which k is [[k; 6]] parallel to [[2; 3]]?
4. A plane heads north at 200 km/h, the wind's blowing east at 50 km/h. Speed and direction over the ground?

*Answers: 17. (4, −11), written as a column. 4. 206 km/h on a bearing of 014°.*

## For families

Do an experiment on the travelator or on a swimming pool's lazy river: try to walk (swim) straight across to a point on the other side. Where do you have to aim? Everyone gets it right by feeling. Then the drawing with the arrows explains what your legs already know.
