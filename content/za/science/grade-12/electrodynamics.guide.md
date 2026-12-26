## One machine, used both ways

At Koeberg steam turns a coil, and electricity comes out. In your washing machine electricity goes in, and a drum turns. It is the *same* construction: coil, magnets, contacts. If you turn the shaft of a small motor by hand, a LED lights up. Remember this one picture, and half the chapter is there.

## Energy first

- **Generator:** mechanical → electrical. Principle: **electromagnetic induction**.
- **Motor:** electrical → mechanical. Principle: **the motor effect** (a conductor carrying current in a magnetic field experiences a force).

| | Slip rings | Split ring (commutator) |
| Generator | AC | DC |
| Motor | AC | DC |

So: **slip rings → AC, split ring → DC**, whichever way it runs.

**Brushes** (carbon) make contact with the turning rings.

## Which way does it turn?

**Generator:** right hand. **Motor:** left hand. (thuMb: Motion, First finger: Field, seCond finger: Current)

::: Left hand on paper
? A side of the coil of a motor lies between N (left) and S (right). Current flows into the page. Force?
Field: to the right. Current: into the page.
= Down. On the other side the current comes out of the page: up. So the coil turns.
:::

**Task of the split ring in a motor:** it reverses the current in the coil each half turn, so that the coil goes on turning in the *same* direction. This sentence is worth two marks.

## AC generator, position by position

!fn 0 2*pi -1.4 1.4 pi/2 1 sin(x) | emf during one turn, if the coil starts at right angles to the field.

| Plane of the coil | Flux | emf |
| ⟂ to the field | largest | **0** |
| ∥ to the field | 0 | **largest** |

It surprises everyone. What counts is the *rate of change* of the flux, not the flux.

::: Twice as fast
? The generator is turned at twice the speed. What does the new graph look like?
The flux changes twice as fast: maximum emf doubles. One turn takes half the time.
= Twice as high **and** twice as many waves in the same time. Forgetting the second part is common.
:::

**Larger emf:** more turns, stronger magnets, larger area, faster rotation.

A **DC generator** gives the same bumps, but all above the axis.

## rms: the honest average

*The rms value of AC is the direct current/voltage that dissipates the same amount of energy as the AC.*

**V_rms = V_max ÷ √2**, **I_rms = I_max ÷ √2**, **P_ave = V_rms I_rms**

::: The plug in your wall
? Eskom supplies 230 V (rms), 50 Hz. Peak value? Resistance and peak current of a 2 000 W kettle?
V_max = 230 × √2, about 325,27 V
I_rms = 2 000 ÷ 230, about 8,70 A; R = 230 ÷ 8,70, about 26,45 Ω
I_max = 8,70 × √2
= 325 V; 26,45 Ω; 12,30 A
:::

*A rule for all sums:* use only rms with rms, or only peak with peak. A meter always shows rms.

::: Same lamp, two sources
? A lamp is connected to 12 V DC, then to AC with a *peak* of 12 V. When is it brighter?
AC: 12 ÷ √2, about 8,49 V rms
8,49² ÷ 12² gives 0,5
= With DC. On AC it uses only half the power.
:::

## Why AC?

It can be **transformed**: up to 765 kV for the journey from Mpumalanga to the Cape, down to 230 V at your door. High voltage → small current → little loss, as P = I²R.

::: 1 400 km of cable
? 100 MW is sent at 400 kV, then at 40 kV. By what factor do the losses grow?
I becomes 10 times larger. I² becomes 100 times.
= 100 times. At 40 kV nearly everything would heat the cable.
:::

Turns and ratio of transformers appear in the quiz; the guideline only wants the *advantage of AC*. Reactance of capacitors is not asked at all.

## Everyday sorting

Motor: fan, drill, starter of a car, pump, electric gate. Generator: wind turbine at Jeffreys Bay, alternator of a car, dynamo on a bicycle, hand-cranked radio (a South African product of the 1990s!).

## Build the simplest motor in the world

A 1,5 V cell, a strong small round magnet, a screw, 15 cm of wire. Stick the magnet to the head of the screw, let its tip hang from the lower pole of the cell. Hold the wire to the top pole and touch the *side* of the magnet with the other end. The screw spins at hundreds of turns a minute. Turn the magnet over: which way now? Turn the cell round: which way now? Do both: what do you predict? Not longer than ten seconds at a time: the wire gets hot, since it is a short circuit.
