## A torch without batteries

You shake it for a minute, and it shines for five. Inside: a tube, a magnet, a coil, a small capacitor. Nothing else. In the same way, only bigger, every power station from Koeberg to Medupi works. Two discoveries are behind it: **Ørsted 1820**, a current makes a magnetic field; **Faraday 1831**, a changing magnetic field makes a current.

## Field round a current

**Straight wire:** hold it with your right hand, thumb in the direction of the conventional current. Your fingers show the field: circles.

**Loop and solenoid:** fingers curl with the current, the thumb points to the **north pole**.

| Symbol | Means |
| ⊙ dot | current out of the page (tip of the arrow) |
| ⊗ cross | current into the page (feathers) |

The field gets stronger with more current, more turns and an iron core.

::: Which end is north?
? In a solenoid the current goes *up* on the side that faces you. The coil lies from left to right.
Right hand: fingers go up at the front and over the top to the back.
= The thumb points to the left, so the left end is north.
:::

**Power lines and people.** Overhead cables have fields too. Under a 400 kV line they are weaker than next to a hairdryer. Studies have found no clear proof of illness so far. The real danger is to birds: blue cranes and vultures fly into lines. The plastic discs that you see hanging on them are there to be seen.

## Flux

**Φ = BA cos θ**, in weber (Wb). θ is the angle between B and the **normal** to the loop, *not* the plane of the loop!

!draw 360 140 ; > 10,30 110,30 B ; > 10,60 110,60 B ; > 10,90 110,90 B ; - 70,14 70,106 O 6 ; t 60 130 "θ = 0°, most flux" 13 ; > 140,30 230,30 B ; > 140,60 230,60 B ; > 140,90 230,90 B ; - 156,100 214,20 O 6 ; t 184 130 "in between" 13 ; > 262,30 352,30 B ; > 262,60 352,60 B ; > 262,90 352,90 B ; - 276,75 338,75 O 6 ; t 306 130 "θ = 90°, no flux" 13 | The loop is seen from the edge (orange), the field is blue.

## Faraday’s law

*The magnitude of the induced emf across the ends of a conductor is directly proportional to the rate of change in the magnetic flux linkage with the conductor.*

**ε = −N ΔΦ ÷ Δt**

What counts is **change**. A strong magnet that lies still inside a coil gives nothing.

::: Field that rises
? 200 turns, area 0,03 m², at right angles to B. The field rises from 0,1 T to 0,5 T in 0,4 s.
ΔΦ = (0,5 − 0,1) × 0,03 × cos 0° = 0,012 Wb
ε = −200 × 0,012 ÷ 0,4 = −6
= 6 V. The minus only reminds you of the direction.
:::

::: Coil that turns
? The same coil in a constant field of 0,5 T turns from 0° to 90° in 0,05 s.
ΔΦ = 0,5 × 0,03 × (cos 90° − cos 0°) = −0,015 Wb
ε = −200 × (−0,015) ÷ 0,05
= 60 V. Fast turning gives high voltage: the idea of the generator.
:::

**Three ways to change the flux:** change B, change A, change θ. Three ways to get more emf: more turns, stronger magnet, faster.

## Which way does the current go?

The induced current makes a field that **opposes the change**. North pole comes *closer* → the near end of the coil becomes *north* (pushes back). North pole *leaves* → near end becomes *south* (holds on).

::: The slow magnet
? A magnet falls through a copper pipe and takes 5 seconds for one metre. Copper is not magnetic. What happens?
The falling magnet changes the flux in each ring of the pipe.
Currents arise whose fields push against the fall.
= They brake it. If the current helped instead, we would get energy for nothing. That is why the minus must be there.
:::

## Around you

Transformers in the green box in the street, induction hobs, the detector loop under the tar in front of the robot, guitar pickups, the card reader in the shop, the dynamo of a bicycle. For each of them ask: *what changes the flux?*

## Demonstrate it for R0

A phone has a magnetic sensor (try a free “magnetometer” app). Put it next to a wire that carries 1 A from a battery: reading at 1 cm, 2 cm, 4 cm. Turn the current round. What do you see? Then hold it to a loudspeaker, a fridge door, the wall with cables. Make a map of the field in your kitchen.

Forces on moving charges (F = qvB) and radii of paths in the quiz are not part of CAPS. Motors and generators come in Grade 12.
