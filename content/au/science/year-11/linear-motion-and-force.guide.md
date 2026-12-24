## The road train and the kangaroo

It is dusk on the Barkly Highway. A road train, 53 m long and weighing up to 130 t, is travelling at 100 km/h. A kangaroo hops onto the road. The driver does not swerve. He hardly brakes. Is he heartless? No: he knows his physics. With the equations of this unit you will be able to work out why.

## Scalars and vectors

| Scalar | Vector |
| distance | displacement |
| speed | velocity |
| mass, energy, time | acceleration, force, momentum |

*First* choose a positive direction and write it down: "to the right = +". Half of all sign errors disappear with this line.

## Reading graphs

| Graph | Gradient | Area |
| s–t | velocity | – |
| v–t | acceleration | **displacement** |
| a–t | – | change in velocity |
| F–t | – | **impulse** |
| F–s | – | work |

!draw 360 178 ; f F "M50 150V76L110 40H210L300 150H50Z" ; - 50,150 330,150 K 3 ; - 50,150 50,14 K 3 ; c R 4 "M50 76L110 40H210L300 150" ; t 74 48 "A" 16 R ; t 160 32 "B" 16 R ; t 272 88 "C" 16 R ; t 164 104 "area = displacement" 13 ; t 190 172 "time" 13 ; t 82 14 "velocity" 13 | A: speeding up. B: constant. C: slowing down to a stop.

A line *under* the axis means backwards. The area there counts as negative for the displacement, but positive for the distance.

## The equations for constant acceleration

| Equation | Without |
| v = u + at | s |
| s = ut + ½at² | v |
| v² = u² + 2as | t |
| s = ½(u + v)t | a |

*Method:* write down s, u, v, a, t. Three known, one wanted, one that *nobody mentions*. Choose the equation in which this last one is missing.

::: Stopping a road train
? u = 100 km/h, reaction time 1.5 s, deceleration of the loaded road train 3.0 m/s². A car manages 7.5. Total stopping distances?
u = 100 ÷ 3.6 = 27.8 m/s. Reaction: 27.8 × 1.5 = 41.7 m
Braking: s = u² ÷ 2a: 772.8 ÷ 6.0 = 128.8 m; car: 772.8 ÷ 15, about 51.5 m
= About 170 m against 93 m. His headlights reach perhaps 150 m
:::

::: 60 or 65?
? A child runs out 45 m ahead of a car. Reaction 1.5 s, a = −7.0 m/s². One car drives at 60 km/h, the other at 65. How fast is the second one when the first one has just stopped?
60 km/h is 16.7 m/s: 25.0 + 19.8 = 44.8 m → stops just in time.
65 km/h is 18.1 m/s: reaction 27.1 m. For braking there remain 44.8 − 27.1 = 17.7 m.
v² = 18.1² − 2 × 7.0 × 17.7 = about 80
= v is about 8.9 m/s: still 32 km/h. Researchers in Adelaide found exactly this: the risk of a crash with injuries doubles with every 5 km/h above 60
:::

::: Thrown upwards
? A cricket ball leaves the hand at 14 m/s upwards. (g = 9.8) Maximum height? Time until it is back? Velocity and acceleration *at the top*?
0 = 14² − 2 × 9.8 × s → s = 10 m
t up = 14 ÷ 9.8 = about 1.43 s; × 2 = 2.86 s
= At the top v = 0, but **a = 9.8 m/s² downwards** all the time
:::

## Newton's three sentences

1. **No net force → no change** in velocity.
2. **ΣF = ma.** Always the *sum* of the forces.
3. **A pushes B, B pushes A**: equally strong, opposite, of the same kind, on *two different* objects.

::: Free-body diagram: the lift
? A 60 kg person stands on scales in a lift at the Q1 tower on the Gold Coast. What do the scales show (in N) a) at rest, b) accelerating upwards at 1.5 m/s², c) at constant speed up?
N − mg = ma → N = m(g + a)
a) 588 N b) 60 × 11.3 = 678 N c) 588 N
= Constant speed feels like standing still. Only *acceleration* can be felt
:::

::: Connected bodies
? A ute (2000 kg) pulls a trailer (500 kg). Driving force 6000 N, friction 400 N on the ute and 100 N on the trailer. Acceleration? Force in the tow bar?
Whole system: 6000 − 500 = 5500 = 2500a → a = 2.2 m/s²
Trailer alone: T − 100 = 500 × 2.2
= T = 1200 N. First the whole, then one part
:::

*Is the weight of a book and the support force of the table an action–reaction pair?* **No!** Both act on the *book*, and they are of different kinds. The partner of the weight is the force with which the book pulls the *Earth*.

## Momentum

> **p = mv**, conserved if no outside force acts. **Impulse: FΔt = Δp**

::: The driver's decision
? The road train (130 t, 27.8 m/s) hits a kangaroo (70 kg, at rest) that is carried along. By how much does the train slow down?
130 000 × 27.8 = 130 070 × v
= v is about 27.785 m/s: less than 0.06 km/h. A sudden swerve, however, could tip the trailers over. For an 800 kg small car, though, the same crash is highly dangerous
:::

::: Rebound
? A 0.16 kg cricket ball arrives at 30 m/s and leaves the bat at 40 m/s in the opposite direction. Contact: 1.2 ms. Average force?
Δp = 0.16 × (40 − (−30)) = 11.2 kg m/s
11.2 ÷ 0.0012
= About 9300 N. *Watch the sign!* With 40 − 30 you'd get only a seventh of it
:::

Seat belt, airbag, crumple zone, bending your knees when you land: Δp is fixed, so **make Δt long** → F gets small. Victoria was the first place in the world to make seat belts compulsory, in 1970.

**Elastic:** kinetic energy is conserved as well. **Inelastic:** it is not. *Momentum* is conserved in both.

## Work, energy, power

> W = Fs cos θ; Eₖ = ½mv²; ΔE_p = mgh; P = W ÷ t = Fv; efficiency = useful ÷ supplied

::: Snowy 2.0
? Water drops about 680 m from Tantangara to Talbingo. What mass must fall per second for 2.2 GW, with an efficiency of 90%?
Per kg: 9.8 × 680 = 6664 J; useful 5998 J
2.2 × 10⁹ ÷ 5998
= About 3.7 × 10⁵ kg: 370 m³ per second. At midday, with much solar power, the water is pumped up again
:::

## A machine for throwing: the woomera

A spear thrower lengthens the arm. The hand pushes with about the *same force*, but along a *longer path*: W = Fs grows, and with it ½mv². At the same time the end of the lever moves faster than the hand. Spears left the woomera at more than 100 km/h. In exam language: "The larger displacement increases the work done and therefore the kinetic energy of the spear."

## What examiners read again and again

- "There is a force in the direction of motion that keeps it moving." No. *Changing* needs force, moving doesn't.
- "At terminal velocity there are no forces." They balance.
- g with the wrong sign after the direction was chosen.
- Kinetic energy treated as a vector.

## Investigate

Film a ball rolling down a ramp at 60 frames per second beside a metre ruler. Read off the position every tenth frame, plot s against t², and find *a* from the gradient (= ½a). Compare with g sin θ. Your value will be about 5/7 of this. It isn't a mistake in measurement: where does the missing energy go?
