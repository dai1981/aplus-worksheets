## Five kilometres, but where to?

"We paddled 5 km." You could be anywhere on a circle. "5 km northeast" is one single point. A **vector** has a size (**magnitude**) *and* a direction. A **scalar** has only a size.

| Vector | Scalar |
| displacement: 5 km north | distance: 5 km |
| velocity: 80 km/h west | speed: 80 km/h |
| force: 20 N down | mass: 2 kg, temperature, time |

You draw an arrow. Its length is the magnitude, |v|. *Where* you draw it doesn't matter. Two arrows with the same length and direction are the same vector, even at opposite ends of the page.

## Two languages for direction

- **Bearing:** from north, clockwise, three digits. 060° is a bit north of east.
- **Quadrant bearing:** N60°E: start at north, turn 60° toward east. The same direction!
- In math class: the angle from the positive x-axis, *counterclockwise*. Here 30°.

Always make a small compass cross first. A bearing of 210° is S30°W, down to the left.

## Tip to tail

3 km east, then 4 km north. Where are you? Put the second arrow on the tip of the first. The **resultant** goes from the start to the end: 5 km, N36.9°E.

!draw 480 250 ; - 100,200 280,200 #006633 3.4 ; - 268,193 280,200 #006633 3.4 ; - 268,207 280,200 #006633 3.4 ; - 280,200 280,30 #006633 3.4 ; - 273,42 280,30 #006633 3.4 ; - 287,42 280,30 #006633 3.4 ; - 100,200 280,30 #d98a1f 3.4 ; - 268,34 280,30 #d98a1f 3.4 ; - 275,43 280,30 #d98a1f 3.4 ; t 190 226 "a" 20 #006633 ; t 304 120 "b" 20 #006633 ; t 164 104 "a + b" 20 #d98a1f | Tip to tail. The lengths don't simply add: 3 km and 4 km make 5 km here.

If they don't meet at a right angle, use the cosine law for the length and the sine law for the direction. Subtract? a − b = a + (−b): turn b around.

## In numbers

From P(1, 2) to Q(7, −6): *end minus start*. [6, −8]. Magnitude: √(36 + 64) = 10. (In Ontario you'll see [6, −8] or (6, −8), in the questions here ⟨6, −8⟩. It's the same.)

::: Into components
? A force of 50 N acts at 35° to the horizontal.
50 cos 35° and 50 sin 35°
= [41.0, 28.7]
:::

::: Back to an angle
? v = [−3, 4]
Magnitude 5. tan^(−1)({4/3}) = 53.1° is only the reference angle.
Left and up: quadrant 2
= 180° − 53.1° = 126.9°
:::

Don't trust tan^(−1) alone. It only knows quadrants 1 and 4. *Draw* it.

## The wind

::: The plane
? A small plane flies north at 200 km/h. The wind blows *from* the west at 50 km/h.
[0, 200] + [50, 0] = [50, 200]
√(2500 + 40 000), direction tan⁻¹(50 ÷ 200) from north
= about 206 km/h, N14.0°E
:::

"Wind from the west" blows toward the east. Read that twice. Where must the pilot point the nose to really go north? A little to the west: sin θ = {50/200}, 14.5°. Then only √(40 000 − 2500), about 194 km/h, is left.

## Force and equilibrium

A sign hangs on two ropes and doesn't move. So all the forces add up to the **zero vector**. The *equilibrant* is the opposite of the resultant: same size, exactly the other way. If you pull a wagon by its handle, only the horizontal part, F cos θ, moves it. The rest lifts a bit.

## Treasure hunt in vectors

Hide something in the park. Write instructions as five vectors: "20 paces, 045°." The finder uses a compass app. Then the question for clever ones: add up all five on paper, and walk only *one* vector from the start. Do both land on the same spot? And does it matter in which order you do the five? (No! a + b = b + a.)

## For the course

This is the "V" in MCV4U. "Represent a vector in two-space geometrically as a directed line segment, with *directions expressed in different ways* ... and algebraically." So you need all the kinds of bearings. At the end write magnitude, unit *and* direction. Half a vector is worth half the marks.
