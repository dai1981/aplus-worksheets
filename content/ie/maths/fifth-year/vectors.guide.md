## Scratched on a bridge

On 16 October 1843 William Rowan Hamilton was walking with his wife along the Royal Canal in Dublin. For years he had tried to find a way to calculate with directions in space. Near Broom Bridge in Cabra the answer came to him, and he cut the formula into the stone with his penknife. The scratches have gone, but there is a plaque, and people walk there every October to remember it.

He was looking for a way to work with arrows as if they were numbers. It was Hamilton, too, who gave us the word **vector** in the sense in which we use it today. It is Latin for “carrier”.

## Two numbers, one move

The vector [[4; −3]] says: 4 to the right, 3 down. It does not say from where. Draw it ten times on a page in ten places, and it is still the same vector.

| | Scalar | Vector |
| what it has | size | size and direction |
| examples | time, mass, speed, temperature | force, velocity, displacement |

So a car driving round a bend at a steady 50 km/h has a constant **speed** and a changing **velocity**.

## Calculate row by row

- Add: [[4; −3]] + [[2; 5]] = [[6; 2]]
- Multiply by a number: 3 × [[4; −3]] = [[12; −9]]
- Turn round: −[[4; −3]] = [[−4; 3]]

The length, or **magnitude**, comes from Pythagoras: |a| = √(4^2 + (−3)^2) = 5.

Square the minus with the 3, in a bracket. A square is never negative, so if you have a minus under the root you have made a slip.

::: Length and direction
? Find the magnitude of [[5; 12]] and the angle it makes with the horizontal.
√(25 + 144) = √169 = 13
tan θ = {12/5}
= 13 units at about 67.4°
:::

## Across the river

::: Where does the kayak land?
? A river is 40 m wide and flows at 1.5 m/s. You paddle straight across at 2 m/s. Where do you land, and how fast are you really going?
Time to cross depends only on the 2 m/s: 40 ÷ 2 = 20 s
In that time you drift 1.5 × 20 = 30 m downstream.
Real speed: √(2^2 + 1.5^2) = √6.25
= 30 m further down, at 2.5 m/s
:::

!draw 330 210 ; r 20 30 290 140 L 0 ; > 90,170 90,60 G "2" ; > 90,60 165,60 B ; t 128 54 "1.5" 14 B ; - 90,170 165,60 O 4 ; o 90 170 5 K ; t 150 130 "2.5" 15 O ; t 250 110 "river" 13 S ; t 60 192 "start" 13 | Two velocities make one

Notice that the current does not make the crossing slower or faster. The two directions do not disturb each other. If you want to land exactly opposite, you have to point upstream so that the current is cancelled, and **then** it takes longer.

## Position vectors

From a fixed point O, the arrow OA tells you where A is. The numbers in it are simply the coordinates of A. For the vector from A to B, take finish minus start.

::: From A to B
? A is (−6, 2) and B is (3, −1). Write AB as a column vector.
Top: 3 − (−6) = 9
Bottom: −1 − 2 = −3
= [[9; −3]]
:::

Say it as a walk: from −6 to 3 is nine to the right, from 2 down to −1 is three down.

## Parallel or not?

Two vectors are parallel if one is a multiple of the other. Divide top by top and bottom by bottom. If the quotients agree, that is the multiplier.

[[9; −3]] and [[−6; 2]]: −6 ÷ 9 is −{2/3} and 2 ÷ (−3) is also −{2/3}. They are parallel, and point in opposite directions.

## Forces in balance

Three children pull on a ring with ropes. The pulls are [[30; 40]], [[−50; 0]] and a third one that nobody has measured. The ring does not move. What is the third pull? Everything must add up to [[0; 0]], so it is [[20; −40]]. Bridges, tents and the cables of a crane are all calculated with this one idea.

## Where you will use them

In Irish schools vectors are at home in **Applied Mathematics** and Physics. In Mathematics you will meet something very like them at Higher Level: complex numbers are added row by row too, and the modulus is found with the same Pythagoras. That is no accident. Hamilton began with complex numbers.

## Check yourself

1. a = [[2; −1]] and b = [[−3; 4]]. Find 2a − b.
2. Which is longer, [[7; 1]] or [[5; 5]]?
3. You cross the same river pointing straight across but paddle twice as fast. What happens to the drift?

*Answers: 1. [[7; −6]]. 2. They are the same: both are √50. 3. It halves to 15 m, since you need only 10 seconds.*
