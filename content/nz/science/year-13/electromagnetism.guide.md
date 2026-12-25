## Tick, tick, tick along the fence

Whoever has touched one never forgets it. In the 1930s the Waikato farmer Bill Gallagher rigged up a circuit because his horse Joe kept scratching itself on his car. The electric fence that grew out of it now stands all over the world. Every second it gives a pulse of several *thousand* volts from a 12 V battery. How do you get from 12 to 8000? With two coils and a field that *changes*.

## Two kinds of fields

| | Electric field | Magnetic field |
| acts on | every charge | only **moving** charges |
| direction | along the field | **across** field *and* motion |
| does work? | yes | **no**: only turns, never speeds up |
| formula | F = qE, E = V ÷ d | F = qvB, F = BIL |

::: Between plates
? 600 V across 3.0 cm. Force on an electron (1.60 × 10⁻¹⁹ C)?
E = 600 ÷ 0.030 = 20 000 V/m
1.60 × 10⁻¹⁹ × 20 000
= 3.2 × 10⁻¹⁵ N
:::

**Hand rule** for the force: right hand flat. *Thumb* = current (or a positive charge), *fingers* = field B, the *palm* pushes in the direction of F. For an electron: the other way round.

A charge that flies straight across a field moves in a **circle**: qvB = {mv² // r}, so

> r = {mv // qB}

::: Radius
? Proton (1.67 × 10⁻²⁷ kg), 2.0 × 10⁶ m/s, 0.10 T
1.67 × 10⁻²⁷ × 2.0 × 10⁶ ÷ (1.60 × 10⁻¹⁹ × 0.10)
= About 0.21 m
:::

This is how the **aurora australis** over Southland works. Charged particles from the Sun wind round the Earth's field lines, come down near the poles, and excite oxygen: green low down, red high up. From Aotearoa we mostly see the upper, red part, over the horizon.

## Motor

Current in a coil in a field: up on one side, down on the other, so it turns. The commutator swaps the current each half turn; otherwise it would swing to and fro and stop.

More turning force: more current, more turns, stronger field, bigger area.

## Induction: the field must change

**Flux** Φ = BA (the part straight through the loop).

> ε = −{ΔΦ // Δt} (for each turn)

A magnet *lying* in a coil gives nothing. Push it in: volts. Faster: more volts. Pull out: volts the other way.

::: Coil
? 200 turns, 0.010 m², 0.40 T, taken out of the field in 0.010 s.
ΔΦ = 0.40 × 0.010 = 0.0040 Wb
200 × 0.0040 ÷ 0.010
= 80 V
:::

**A moving rod:** ε = BvL.

### Lenz: nature is stubborn

*The induced current always works against its cause.* If you push a north pole towards the coil, the coil makes a north pole and pushes back. It *must* be so. If it helped, the magnet would fly in by itself and you would have energy for nothing.

Drop a strong magnet down a copper pipe. It floats down like a feather. Copper is not magnetic! But the falling magnet makes *eddy currents* in the wall, and these brake it.

::: Which end?
? A magnet falls, south pole first, into a ring. What pole does the top of the ring get?
It must repel the south pole.
= A south pole. Once the magnet has passed through, it is reversed: the ring then tries to hold it back
:::

## Transformer

!draw 460 200 ; r 130 40 200 120 S+K 8 ; r 164 72 132 56 W+K ; - 120,58 172,58 O 4 ; - 120,74 172,74 O 4 ; - 120,90 172,90 O 4 ; - 120,106 172,106 O 4 ; - 120,122 172,122 O 4 ; - 120,138 172,138 O 4 ; - 288,82 340,82 B 4 ; - 288,98 340,98 B 4 ; - 288,114 340,114 B 4 ; t 62 96 "primary" 14 O ; t 62 116 "many turns" 14 O ; t 398 96 "secondary" 14 B ; t 398 116 "few turns" 14 B ; t 230 28 "iron core carries the changing field" 14 | A step-down transformer. The wires never touch each other.

> {Vp // Vs} = {Np // Ns}, and nearly: VpIp = VsIs

::: The grey box in your street
? 11 000 V → 230 V. Secondary: 60 turns. Primary? A house draws 40 A at 230 V. What flows on the high side?
11 000 ÷ 230 × 60, about 2870 turns
230 × 40 = 9200 W; 9200 ÷ 11 000
= About 2870 turns; about 0.84 A
:::

**Only with AC.** DC makes a steady field, and a steady field induces nothing. The fence uses a battery, i.e. DC, but *switches it on and off*: that is the "tick".

An induction hob is a transformer whose secondary is your pot. An electric guitar has a magnet and a coil under each string; the steel string moves, the flux changes, and so there are volts for the amplifier. (A nylon string would be silent.)

## Capacitors and coils in circuits

For **AS 91526**:

- *Capacitor*: τ = RC. After one τ it is 63 % full, after 5τ practically full. E = ½CV².
- *Inductor*: τ = L ÷ R. It fights *changes* of current. E = ½LI². Switch off suddenly → a spark.
- At **resonance** X_L = X_C and Z = R: the current is greatest. This is how a radio picks out one station.

## Do not write

- "A magnet in a coil makes current."
- "The transformer raises the power."
- the minus sign explained as "negative volts". It stands for Lenz.

## For families

Do *not* test a fence with your hand! Take a long blade of grass if you must, and you will feel a soft tick. Safer: slide a fridge magnet down a sloping aluminium baking tray next to a coin of the same size. Who wins, and why?
