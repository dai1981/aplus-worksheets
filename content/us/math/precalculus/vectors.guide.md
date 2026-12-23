## A number with a direction

"The wind is 30 mph." That is not enough for a pilot. From where? Speed alone is a plain number. Speed **with a direction** is a vector.

Temperature, price, and mass have no direction. Force, velocity, and a way that you walk do.

An arrow shows both at once: its length is the magnitude, and it points where it should. It does not matter where the arrow begins. Two arrows of the same length and the same direction are the **same vector**, even if one lies here and the other one there. ⟨3, 1⟩ just means "3 to the right and 1 up", from wherever you are.

## From here to there

::: End minus start
? Find the vector from P(5, −2) to Q(1, 6).
Right-left: 1 − 5 = −4. Up-down: 6 − (−2) = 8.
= ⟨−4, 8⟩
:::

Check it by walking: start at (5, −2), go 4 to the left and 8 up. You are at (1, 6). If you subtract the wrong way around, you get ⟨4, −8⟩. This is the way **back**.

The other question is also asked: where does ⟨−4, 8⟩ end if it starts at (10, 3)? Add: (6, 11).

## Point or vector?

(3, 4) is a place. ⟨3, 4⟩ is a movement. The angle brackets are there so that nobody mixes them up. A house number is not the same as a walk of that many steps.

## How long, and which way?

!geo O=0,0 -X=5.4,0 -A=4,0 -P=4,3 OP>>:5 OA:4 AP:3 <AOP:37° <OAP OX | The vector ⟨4, 3⟩ is 5 units long and points 37° upward.

The length is Pythagoras: ‖v‖ = √(16 + 9) = 5. For the direction, use the tangent, and look at the signs first.

::: Direction angle
? Find the direction angle of ⟨−7, −4⟩.
Both negative: left and below.
Reference angle: tan^(−1)({4/7}) = 29.7°.
180° + 29.7°.
= 209.7°
:::

| Signs | Quadrant | Direction angle |
| ⟨+, +⟩ | I | reference angle |
| ⟨−, +⟩ | II | 180° − reference angle |
| ⟨−, −⟩ | III | 180° + reference angle |
| ⟨+, −⟩ | IV | 360° − reference angle |

Do not learn the table. Make a tiny sketch, and you see it.

## From an angle to components

Now the other way around. This is what you need in practice, because people say "20 pounds at 35 degrees" and not "⟨16.4, 11.5⟩".

v = ⟨r cos θ, r sin θ⟩

::: Pulling a sled
? You pull a sled with 60 N. The rope makes an angle of 25° with the ground. How much of it pulls forward?
Forward is horizontal: 60 cos 25° = 54.4.
Upward: 60 sin 25° = 25.4.
= 54.4 N
:::

What happens if you hold the rope steeper, at 60°? Then only 60 × 0.5 = 30 N pull forward, and the rest lifts the sled. So a long rope makes it easier.

Notice that 54.4 + 25.4 is not 60. The components are the legs of a triangle, and two legs are always longer than the hypotenuse. Only their squares add up: 54.4^2 + 25.4^2 is about 3,600.

## Careful with compass directions

In mathematics, 0° points to the east and you turn **counterclockwise**. A compass starts in the north and turns **clockwise**. "30° north of west" means: look to the west, and turn 30° toward the north. In mathematical language, this is 180° − 30° = 150°.

::: A hiker
? A hiker walks 5 km in the direction 20° south of east. How far east and how far south is she?
Direction angle: −20° (or 340°).
5 cos 20° = 4.70, and 5 sin 20° = 1.71.
= 4.7 km east and 1.7 km south
:::

If you make a sketch, you see at once that the larger number must belong to the east.

## Across the river

::: Drifting away
? You swim straight across a river at 1.2 m per second. The current is 0.9 m per second. The river is 60 m wide. What happens?
The two directions are perpendicular: ⟨0.9, 1.2⟩, length √(0.81 + 1.44) = 1.5.
Time: 60 ÷ 1.2 = 50 seconds. The current does not change that!
In this time you drift 0.9 × 50 = 45 m.
= You land 45 m downstream, after 50 seconds.
:::

That surprises most people. The current makes you faster over the ground, but it does not bring you across any sooner or later, because it only pushes sideways. Each component does its own work, and does not notice the other one. This single idea explains thrown balls, landing planes, and why you should aim upstream if you want to land exactly opposite.
