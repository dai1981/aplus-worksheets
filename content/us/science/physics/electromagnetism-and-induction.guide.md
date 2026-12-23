## The needle that moved by accident

In the spring of 1820 Hans Christian Ørsted gave a lecture in Copenhagen. When he switched on a current, the needle of a compass nearby twitched. Until then everybody had thought that electricity and magnetism had nothing to do with each other. Eleven years later Michael Faraday asked the opposite question: *If a current makes magnetism, can magnetism make a current?* The answer now runs every power plant in the world.

## Half 1: current → magnetic field

The field runs in **circles** around the wire. Rule: thumb of the right hand in the direction of the current (+ to −), and the curled fingers show the field.

!draw 360 210 ; - 88,10 88,180 O 7 ; > 88,60 88,24 O "" 7 ; e 88 96 62 20 none+B ; e 88 96 40 12 none+B ; > 80,116 98,116 B "" 3 ; t 40 34 "current" 13 O ; t 88 202 "straight wire: circles" 13 ; e 222 96 9 34 none+O ; e 240 96 9 34 none+O ; e 258 96 9 34 none+O ; e 276 96 9 34 none+O ; e 294 96 9 34 none+O ; c B 2.5 "M322 92C360 60 350 26 262 26S164 60 202 92" ; c B 2.5 "M322 104C360 130 350 164 262 164S164 130 202 104" ; t 338 102 "N" 18 R ; t 184 102 "S" 18 B ; t 262 202 "coil: like a bar magnet" 13 | One turn helps the next. The fields add up inside the coil.

**Electromagnet:** coil + iron core. Three knobs:

| Change | Effect |
| current × 2 | about × 2 |
| turns × 2 (same length) | about × 2 |
| iron core instead of air | often 100 times and more |

::: Predict
? A nail with 30 turns at 1.0 A lifts 9 paper clips. How many with 60 turns at 1.5 A?
× 2 × 1.5 = 3 times
= About 27, as long as the iron is not "full" (saturated)
:::

The advantage over a permanent magnet: you can switch it off. Scrapyard cranes, door locks, loudspeakers, MRI machines.

## A current in a field feels a force: the motor

If a current makes a field, it must react to other magnets. A loop between two magnets is pushed up on one side and down on the other. It turns. A *commutator* reverses the current every half turn so that it keeps going.

## Half 2: changing field → current

Faraday put a magnet into a coil. Nothing. He was disappointed, until he noticed that the needle jumped **while** he moved it.

| What you do | Meter |
| magnet at rest outside | 0 |
| push it in | swings to the right |
| magnet at rest *inside* | **0** |
| pull it out | swings to the left |
| pull it out faster | swings farther to the left |
| magnet still, coil moves | swings, too |

::: State the rule
? What do all the rows with a current have in common?
= The magnetic field *through the coil* is changing. Strength alone is not enough.
:::

The induced voltage grows with (1) the speed of the change, (2) the strength of the magnet, (3) the number of turns.

::: Lenz's rule
? A magnet falls through a copper tube. Copper is not magnetic. Still it falls very slowly. Why?
The falling magnet induces currents in the tube. These make their own field.
= This field always acts *against* the cause, so it brakes the fall. If it helped, the magnet would get faster and faster, and energy would come from nothing.
:::

## Motor and generator: one machine, two directions

!flow motion ; generator ; current | Turn the coil, and you get current.

!flow current ; motor ; motion | Send a current through it, and the coil turns.

An electric car uses the same machine for both: motor when driving, generator when braking.

::: No free energy
? A generator with a lamp is harder to turn than without one. Why?
= The current in the coil is pushed back by the magnet. This is where your muscle energy goes into the lamp.
:::

## Transformers

Two coils on one iron ring, not connected. An *alternating* current in the first one makes a field that changes all the time, and this induces a voltage in the second.

V₂ ÷ V₁ = N₂ ÷ N₁

::: Phone charger
? 120 V, 1,200 turns on the first coil. How many turns are needed for 5 V?
1,200 × 5 ÷ 120
= 50
:::

::: With a battery?
? You connect a transformer to a 9 V battery. What do you get on the other side?
= Only a short pulse when you switch it on or off. A constant current makes a constant field.
:::

That is the reason why the grid uses alternating current: it can be raised to 400,000 V for the long way (little loss) and lowered for your home.

## Plan and conduct the investigation

The standard asks for evidence for **both** halves.

**Part A: Does a current produce a field?** Compass under a wire, 1.5 V battery, switch.

| | Needle turns by |
| no current | 0° |
| current north | 35° to the west |
| current south (battery reversed) | 35° to the east |
| two batteries | 55° to the west |

::: Why row 3 and row 4?
? What do they add as evidence?
= They show that the effect depends on the direction and the size of the current. So it is not just the metal of the wire or a coincidence.
:::

**Part B: Does a changing field produce a current?** Coil, bar magnet, sensitive meter. Change *only one* thing at a time.

| Variable | Kept the same | Result (peak, mV) |
| turns: 100, 200, 400 | magnet, speed | 4, 8, 15 |
| speed: slow, fast | magnet, 200 turns | 3, 9 |

::: Improve the method
? Pushing by hand is never equally fast. How can you make the speed the same each time?
= Let the magnet fall through the coil from a fixed height, for example 30 cm, in a plastic tube
:::

::: Conclude
? Write one sentence with a claim and evidence for part B.
= A changing magnetic field induces a voltage that grows with the number of turns: when the turns were raised from 100 to 400 with the same magnet and drop height, the peak went from 4 to 15 mV.
:::

**Safety:** A battery with only a short wire gets hot. Connect it for a few seconds only. Keep strong magnets away from cards, phones, and heart pacemakers.
