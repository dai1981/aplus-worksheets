## The longest detour of a kettle

You press the switch. In that instant, in the Latrobe Valley or at a wind farm in Tasmania, a magnet feels that it has become a little harder to turn. Nothing touches it. Between the two lie 300 km of wire, five transformers and not a single moving mechanical link. What connects them is this chapter: *moving charge makes a field, a changing field moves charge*.

## Three forces, three rules

| Force on | Formula | Direction |
| charge in an electric field | F = qE; between plates E = V/d | along the field |
| charge in a magnetic field | **F = qvB sin θ** | at right angles to v *and* B |
| wire in a magnetic field | **F = BIL sin θ** | at right angles to I *and* B |

**Right-hand slap:** thumb = current (or *positive* charge), fingers = B, palm pushes in the direction of F. For electrons: back of the hand.

*A magnetic force never does work.* It only bends the path. Hence circles:

> qvB = mv²/r → **r = mv/(qB)**, and T = 2πm/(qB), *independent of the speed*

::: Cyclotron in Melbourne
? Protons (1.67 × 10⁻²⁷ kg) circle in 1.2 T. With what frequency must the voltage alternate? What speed do they reach at r = 0.40 m?
f = qB ÷ (2πm) = 1.60 × 10⁻¹⁹ × 1.2 ÷ (2π × 1.67 × 10⁻²⁷)
v = qBr ÷ m = 1.60 × 10⁻¹⁹ × 1.2 × 0.40 ÷ (1.67 × 10⁻²⁷)
= 1.8 × 10⁷ Hz; 4.6 × 10⁷ m/s. Hospitals use it to make ¹⁸F for PET scans, half-life 110 minutes. That is why the machine stands *in* the city
:::

**Aurora australis:** particles from the Sun spiral along the Earth's field lines to the poles. From Tasmania and the south coast of Victoria they can be seen as a red glow. Nations of southern Australia linked it with fire and with the dead, and often saw it as a serious sign.

## Flux and induction

> **Φ = BA cos θ** (θ between B and the *normal*), **ε = −N ΔΦ/Δt**

*Not the flux induces, but its change.* A magnet that lies still in a coil gives nothing, however strong it is.

**Lenz in two steps:** 1. Is the flux growing or shrinking? 2. The induced current *resists this change*: growing → its field points against; shrinking → its field helps.

::: The falling magnet
? A strong magnet falls through a copper pipe of 1 m length in 6 s instead of 0.45 s. Copper isn't magnetic. Explain. Would it stop completely?
The changing flux drives ring currents (*eddy currents*). They oppose the change: repulsion below, attraction above.
= It falls at a constant speed. It can't stop: without motion no change of flux, no current, no braking force. If Lenz were the other way round, it would become faster and faster: energy from nothing
:::

*Used in:* roller-coaster brakes, induction cooktops, metal detectors at airports and on the goldfields (the ground of the Golden Triangle in Victoria is itself weakly magnetic: detectors built in Australia learned to ignore it).

::: Reading a graph
? Φ(t): 0–2 s linear from 0 to 0.06 Wb; 2–5 s constant; 5–6 s linear back to 0. N = 200. Draw ε(t).
0–2: 200 × 0.03 = 6 V. 2–5: 0. 5–6: 200 × 0.06 = 12 V, *opposite sign*.
= −6 V; 0; +12 V. ε is the **gradient** of Φ, not its height
:::

## Motor and generator: the same machine

| | DC motor | AC generator |
| In → out | electrical → movement | movement → electrical |
| Contact | **split ring** (commutator): reverses every half turn | **slip rings** |
| Most important when the coil lies | parallel to B: greatest torque | parallel to B: greatest ε |

> Torque **τ = nBIA cos α**; generator **ε_max = 2πf NBA**; RMS = maximum ÷ √2

*When the plane of the coil is parallel to B, the flux is zero but its change is greatest.* This sentence surprises everybody once.

**Back emf:** a turning motor is at the same time a generator and works against its supply. That is why it draws a huge current when it is blocked: a jammed drill smells after seconds.

::: How strong is the starting current?
? 240 V, coil resistance 4.0 Ω, back emf in operation 220 V. Current when starting and when running?
240 ÷ 4.0; (240 − 220) ÷ 4.0
= 60 A and 5.0 A. This is why the light flickers when the fridge starts
:::

## Transformers and the long line

> **Vp/Vs = Np/Ns**; ideal: VpIp = VsIs. *Works only with changing current.*

!draw 360 146 ; r 6 40 60 40 G 6 ; t 36 64 "22 kV" 13 W ; > 68,60 92,60 K ; r 94 40 66 40 R 6 ; t 127 64 "500 kV" 13 W ; - 160,60 224,60 K 4 ; t 192 50 "km" 13 ; r 224 40 60 40 O 6 ; t 254 64 "22 kV" 13 ; > 286,60 304,60 K ; r 306 40 50 40 Y 6 ; t 331 64 "230 V" 13 ; t 36 100 "generator" 13 ; t 127 100 "step up" 13 ; t 192 124 "small current, small loss" 13 ; t 254 100 "suburb" 13 ; t 331 100 "street" 13 ; t 180 20 "same power all the way" 13 D | High voltage doesn't mean more energy. It means *less current for the same energy*.

::: Why 500 kV?
? 200 MW are transmitted through a line of 5.0 Ω: at 100 kV and at 500 kV. Losses in per cent?
I = 2000 A → I²R = 20 MW. I = 400 A → 0.80 MW
= 10% and 0.4%. Five times the voltage: **25** times less loss
:::

::: The mistake with V²/R
? A student calculates the loss as V²/R = (500 000)² ÷ 5.0 = 50 GW. What's wrong?
= 500 kV lies between the line and *earth*, not along the line. Along it only IR = 400 × 5.0 = 2000 V drops. Always use I²R
:::

**Basslink**, 290 km under the sea to Tasmania, uses *direct* current at 400 kV: a cable in sea water behaves like a capacitor, and AC would lose itself in charging and discharging it.

## Slips with a price

- θ measured from the plane instead of from the normal.
- cm² → m²: ÷ 10 000.
- "The current is opposed." The *change of flux* is opposed.
- Split ring and slip rings mixed up.
- "Transformers create power."
- Electrons treated as positive with the hand rule.

## Your own motor

AA cell, two safety pins, a coil of enamelled wire, a magnet. Scrape the enamel off *one side only* of one end: this is the commutator. Turn the coil by hand first. Count the revolutions with slow-motion video. Then: two magnets? Twice the turns? Predict with τ = nBIA before you try. Why does "twice the turns" *not* turn twice as fast?
