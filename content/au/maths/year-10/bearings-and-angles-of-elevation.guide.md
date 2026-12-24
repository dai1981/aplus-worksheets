## Out in the bush with map and compass

In 1976 a small group in Melbourne invented a new sport: **rogaining**. Teams have up to 24 hours to find as many checkpoints in the bush as they can, day and night, without GPS. All they've got is a map and a compass. What they need in order not to get lost is on this page.

## True bearings

Start at **north** and turn **clockwise**. The angle always gets three figures: 007°, 095°, 270°. Three figures, so nobody can mix up 95 with 9 and 5 over a crackling radio.

!compass

| Direction | Bearing |
| north-east | 045° |
| south-east | 135° |
| south-west | 225° |
| north-west | 315° |

There's another way of writing it, the **compass bearing**: N 40° E means "start facing north, then turn 40° towards the east". S 25° W is 180 + 25 = 205°. It never goes beyond 90°.

At every point where you *measure* a bearing, draw a small north arrow. All north arrows are parallel. That gives you alternate and co-interior angles for free.

::: The way back
? You walked to the hut on a bearing of 072°. Which bearing takes you home?
You turn round completely: 72 + 180
= 252°
:::

Is it more than 180° already? Then subtract: 300° becomes 120°. Take "*of* B *from* A" carefully. You're standing at the place after the word *from*.

## Splitting up a leg

Every leg is the hypotenuse of a right-angled triangle. For a bearing θ and a distance d:

- how far **east**: d × sin θ
- how far **north**: d × cos θ

::: One leg
? A team walks 6 km on a bearing of 070°. How far east and north is that?
East: 6 × sin 70° = 5.638…
North: 6 × cos 70° = 2.052…
= about 5.64 km east and 2.05 km north
:::

It's sin for *east*, although you may be used to it being "up". That's because the angle's measured from north. It's best to draw it.

And now the best part. This works for *every* bearing, and the signs come out right by themselves. Bearing 140°: cos 140° is negative, so you're walking south.

::: Two legs
? Now the same team walks 8 km on a bearing of 140°. How far are they from the start, and on which bearing?
Second leg east: 8 × sin 140° = 5.142…, north: 8 × cos 140° = −6.128…
Altogether 10.780 east and −4.076 north
Distance: √(10.780^2 + 4.076^2) = 11.52…
Angle below east: tan^(−1)(4.076 ÷ 10.780) = 20.7…°
Bearing: 90 + 20.7
= about 11.5 km on a bearing of 111°
:::

Compare that with a drawing on a scale of 1 cm to 1 km. If your drawing and your calculation agree to within a few millimetres, you can be sure.

## Up and down

**Elevation**: from the horizontal up. **Depression**: from the horizontal down. If I look down at you at 18°, you look up at me at 18°, because the two horizontals are parallel.

Watch out for the height of your eyes. If you measure from standing height, the triangle starts at about 1.6 m, and you add that at the end.

## You can't get to the foot

How high is a hill if there's a river in between? Measure the angle twice.

!geo A=0,0 B=5,0 F=13.65,0 T=13.65,7.26 [AFT] AB:50_m BF:x FT:h AT BT <TAF:28° <TBF:40° <TFA: | Two angles from two places, 50 m apart

::: Two angles
? From A the top is at 28°. 50 m closer, at B, it's 40°. How high is the hill?
h = x × tan 40° and h = (x + 50) × tan 28°
0.8391x = 0.5317x + 26.585…
0.3074x = 26.585, so x = 86.48…
h = 86.48 × tan 40° = 72.5…
= about 73 m
:::

Two unknowns, two equations. In the 1800s surveyors measured whole countries in this way, triangle by triangle.

## In three dimensions

::: From the lookout
? A lookout is 90 m above the plain. To the north you see a farm at an angle of depression of 12°, and to the east a dam at 20°. How far apart are the farm and the dam?
Farm: 90 ÷ tan 12° = 423.4…
Dam: 90 ÷ tan 20° = 247.2…
Right angle between north and east: √(423.4^2 + 247.2^2) = 490.2…
= about 490 m
:::

The secret is to look for *flat* right-angled triangles, one after another: two standing upright, and one lying on the ground. Draw each one separately.

## Magnetic north

A compass needle doesn't point exactly to true north. In Sydney it's about 12 to 13 degrees too far east, and in Perth about 2 degrees too far west. The difference is printed on every topographic map. If you ignore 12° over 5 km, you'll be about a kilometre off: 5 × sin 12° = 1.03…

## Pirate map

In the schoolyard or a park, hide something and write three legs for it: "18 steps on a bearing of 050°, 25 steps on 160°, 12 steps on 270°." A phone compass will do. Before the others set off, let them work out *one* direct leg from the start to the treasure. Who gets there first, the walkers or the calculators? And how far apart are the two spots?

## For parents and carers

On your next walk, open the compass on your phone and ask for a bearing now and then: "Which way's the car park? And what's the bearing back to here?" Adding or taking away 180 in your head while you're standing on a real path sticks much better than ten exercises on paper.
