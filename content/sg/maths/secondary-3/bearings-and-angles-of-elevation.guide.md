## The language of ships

Hundreds of ships lie off Singapore at any time. "Steer a bit to the right" would end in a disaster. So the whole world uses the same language: start at north, turn **clockwise**, write **three** digits. 045° is north-east, 270° is west.

!draw 340 190 ; > 90,150 90,20 ; - 90,150 250,80 K 3 ; > 250,140 250,16 ; ~ 250,80 90,80 K 1.5 ; t 90 14 "N" 15 ; t 250 12 "N" 15 ; o 90 150 5 K ; o 250 80 5 K ; t 76 168 "A" 16 ; t 268 86 "B" 16 ; c R 2.5 "M90,110 A40,40 0 0 1 126,134" ; t 124 112 "066°" 14 R | The bearing of B **from** A is 066°.

Whose north arrow do you use? That of the point after the word **from**. "Bearing of B from A": stand in A, look to the north, turn right until you see B.

## There and back

North lines are parallel. So interior angles make 180°, and the way back differs by exactly half a turn.

::: Back bearing
? The bearing of B from A is 066°. Find the bearing of A from B.
066° + 180°
= 246°
:::

If the first bearing is greater than 180°, subtract 180° instead. 308° gives 128°.

## Angles in the triangle

Most work is finding the angle **inside** the triangle from two bearings. Draw a north arrow at **every** point, and look for alternate and interior angles.

::: Two legs
? A ship sails 12 km from P on 050° to Q, then 9 km on 140° to R. How far is it from P, and on which bearing?
At Q: back to P is 230°, on to R is 140°. ∠PQR = 90°
PR = √(144 + 81) = 15 km
tan ∠QPR = {9/12}, 36.9°
050° + 36.9°
= 15 km, bearing 086.9°
:::

::: Not a right angle
? From P 8 km on 035° to Q, then 11 km on 100° to R. Find PR.
At Q: back to P is 215°. 215° − 100° = 115°
PR^2 = 64 + 121 − 176 cos 115° = 259.4
= 16.1 km (3 s.f.)
:::

A bearing may have a decimal place, 086.9°, but it always has three digits before the point.

## How far north, how far east?

A distance d on the bearing θ is d cos θ to the north and d sin θ to the east. For bearings beyond 90° the signs do the rest: cos 140° is negative, so the ship goes south.

::: Components
? A plane flies 200 km on 160°. How far south and how far east is it?
200 cos 160° = −187.9 and 200 sin 160° = 68.4
= 188 km south, 68.4 km east (3 s.f.)
:::

## Looking up, looking down

The **angle of elevation** is measured from the horizontal up to your line of sight. The **angle of depression** from the horizontal down. Never from the vertical wall!

From the roof to the car and from the car to the roof it is the same line. The two horizontals are parallel, so the angles are equal (alternate angles).

::: Two angles, one height
? From a point 60 m away, the elevation of the roof of a block is 42°, and of the top of its flagpole 47°. How long is the pole?
60 tan 47° − 60 tan 42°
64.34 − 54.02
= 10.3 m (3 s.f.)
:::

::: Without the distance
? The elevation of a tower is 25°. If you walk 50 m towards it, it is 40°. How high is it?
Triangle with the angles 25° and 140°, the third one is 15°.
Sine rule: line of sight = {50 sin 25°//sin 15°} = 81.64
h = 81.64 sin 40°
= 52.5 m (3 s.f.)
:::

## Greatest elevation on a walk

You walk along a straight road past a tower that stands beside it. From where is the angle of elevation greatest? tan = {height//distance}. The height is fixed, so the angle is greatest where the distance is **least**: at the foot of the perpendicular from the tower to the road. In the exam: find the shortest distance with the area trick, then use tan.

## Your eyes are not on the ground

If you measure an elevation from eye level, 1.6 m, add these 1.6 m at the end. In questions it says "ignoring the height of the observer", or it gives the height. Read for it.

## Common mistakes

1. Turning anticlockwise
2. 66° instead of 066°
3. The angle of depression drawn between the building and the line of sight
4. "From" overlooked, so that the answer is off by 180°

## Check yourself

1. Write south-west as a bearing.
2. The bearing of X from Y is 205°. Find the bearing of Y from X.
3. A and B are 10 km apart, B due east of A. C is on 060° from A and 330° from B. Find AC.
4. From a cliff of 80 m, a boat has an angle of depression of 18°. How far is it from the foot?

*(1: 225°. 2: 025°. 3: angles 30°, 60°, 90°; 10 cos 30° = 8.66 km. 4: 80 ÷ tan 18° = 246 m)*
