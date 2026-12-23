## From words to a triangle

These questions are hardly ever hard to *calculate*. They are hard to *draw*. So nine tenths of your care should go into the sketch.

1. A dot for each place. A north line at **every** dot.
2. Write each distance on its line, and each angle at the right dot.
3. Look for a right angle. No right angle? Then you need the sine or the cosine rule.

## Two legs of a journey

::: A right angle in disguise
? A helicopter flies 24 km on a bearing of 050° from A to B, and then 18 km on 140° to C. How far is C from A, and on what bearing?
At B: the way back to A is 230°. 230 − 140 = 90°. A right angle!
AC = √(24² + 18²) = 30
Angle at A: tan⁻¹(18 ÷ 24) = 36.9°
050 + 36.9
= 30 km, on 087°
:::

Without the north line at B you wouldn’t have seen the 90°. Then you would have had to guess.

!draw 430 210 ; ~ 60,170 60,60 S 1.5 ; ~ 220,36 220,8 S 1.5 ; - 60,170 220,36 G 3 ; - 220,36 320,155 G 3 ; - 60,170 320,155 O 3 ; o 60 170 5 K ; o 220 36 5 K ; o 320 155 5 K ; t 44 188 "A" 17 ; t 240 34 "B" 17 ; t 338 162 "C" 17 ; t 60 52 "N" 14 ; t 118 92 "24 km" 15 ; t 298 92 "18 km" 15 ; t 190 184 "?" 18 O ; - 208,46 218,58 K 2 ; - 218,58 230,48 K 2 | Not to scale, but with everything you know in it.

::: East and north
? A walker goes 7 km on a bearing of 200°. How far south and how far west has she come?
200° is 20° past south.
South: 7 × cos 20° = 6.58. West: 7 × sin 20° = 2.39.
= 6.6 km south and 2.4 km west
:::

**A hint:** measure your angle from the *nearest* line north–south. Then cos always gives you north or south, and sin gives east or west.

## Not a right angle

::: Two ships
? Two ships leave a harbour. One goes 15 km on 035°, the other 11 km on 110°. How far apart are they?
Angle between them: 110 − 35 = 75°
Two sides and the angle between: the cosine rule.
d² = 225 + 121 − 2 × 15 × 11 × cos 75°
d² = 260.6
= 16.1 km
:::

## Angles of elevation

Measured from the **horizontal**, up. For depression, down. If someone looks down at you with 25°, you look up at them with 25°. (Parallel lines, alternate angles.)

::: Two looks at a tower
? From a point on the ground, the angle of elevation of the top of a tower is 40°. If you go 30 m closer, it is 65°. How high is the tower?
In the thin triangle: 40° at the back, 180 − 65 = 115° in the middle, so 25° at the top.
Sloping side from the near point: {30 × sin 40°//sin 25°} = 45.63
Height: 45.63 × sin 65°
= 41.4 m
:::

You never went to the foot of the tower. That’s the trick for a tower on an island or a peak behind a river.

You can also do it with two equations: h = x tan 65° and h = (x + 30) tan 40°. It gives the same.

## Eye height

::: Don’t forget yourself
? Jo’s eyes are 1.6 m above the ground. From 25 m away she sees the top of a chimney at 48°. How high is it?
25 × tan 48° = 27.8
27.8 + 1.6
= 29.4 m
:::

## Three-figure traps

- "The bearing of A **from** B": stand at B.
- 87° is written 087°.
- An answer over 360°? Take off 360.
- Your calculator says −36.9°? A bearing can’t be negative. Look at the sketch, and decide where the angle lies.

## Two radio masts

Before GPS, the coastguard found ships in trouble like this. Two stations listened to the call for help and turned an aerial until the signal was strongest. Each had a bearing. Two lines on the chart, and where they crossed there was the ship.

::: How far from the coast?
? Station Q is 20 km due east of station P. A ship is on 050° from P and 330° from Q. How far is it from the coast line PQ?
Angles in the triangle: at P 90 − 50 = 40°, at Q 330 − 270 = 60°, at the ship 80°.
Distance from P: {20 × sin 60°//sin 80°} = 17.59
17.59 × sin 40°
= 11.3 km
:::

## Sketch first, always

Try it: read a question to a friend, *without* showing it. They draw. Does their picture look like yours? If not, find the sentence where you went different ways. It’s nearly always the word "from".
