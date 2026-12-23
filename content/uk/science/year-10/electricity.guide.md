## Which formula? Look at the letters

| You have | and want | Take |
| I, t | charge Q | **Q = It** |
| I, R | p.d. V | **V = IR** |
| V, I | power P | **P = VI** |
| I, R | power P | **P = I²R** |
| P, t | energy E | **E = Pt** |
| Q, V | energy E | **E = QV** |

Time in *seconds*, current in *amperes* (mA ÷ 1,000), power in *watts* (kW × 1,000).

::: Step by step
? A phone charges at 5 V and 2 A for 1.5 hours. How much charge flows, how much energy?
1.5 × 3600 = 5400
2 × 5400 = 10800
10800 × 5 = 54000
= 10,800 C and 54,000 J (54 kJ)
:::

## I–V graphs: three faces

!draw 440 168 ; - 10,80 130,80 K 2 ; - 70,14 70,146 K 2 ; - 22,128 118,32 R 4 ; - 160,80 280,80 K 2 ; - 220,14 220,146 K 2 ; c O 4 "M168 122C186 120 208 112 220 80C232 48 254 40 272 38" ; - 310,80 430,80 K 2 ; - 370,14 370,146 K 2 ; - 314,80 382,80 G 4 ; c G 4 "M382 80C396 80 400 60 404 18" ; t 70 158 "resistor" 14 ; t 220 158 "lamp" 14 ; t 370 158 "diode" 14 ; t 86 24 "I" 14 ; t 126 96 "V" 14 | Across: p.d. Up: current.

- **Resistor** (constant temperature): straight through 0. R stays the same: it is *ohmic*.
- **Filament lamp**: gets flatter. The filament gets hot, its ions vibrate more, electrons collide more often: R rises.
- **Diode**: lets current through one way only.

::: From the graph
? Lamp: 0.10 A at 1.0 V, 0.30 A at 6.0 V. Work out R each time.
1.0 ÷ 0.10 = 10
6.0 ÷ 0.30 = 20
= 10 Ω and 20 Ω. (Do *not* take the slope: always V ÷ I at that point)
:::

**Two sensors:** thermistor: hotter → *less* resistance (oven, engine). LDR: brighter → *less* resistance (street lamps).

::: Night light
? LDR and a fixed resistor in series on 6 V. In the light the LDR has 200 Ω, the resistor 1,000 Ω. In the dark the LDR has 5,000 Ω. What is the p.d. across the LDR in each case?
6 × 200 ÷ 1200 = 1
6 × 5000 ÷ 6000 = 5
= 1 V and 5 V. The bigger resistance takes the bigger share. With 5 V the lamp is switched on
:::

## Series and parallel

::: Series
? 4 Ω and 8 Ω in a row on 6 V.
4 + 8 = 12
6 ÷ 12 = 0.5
0.5 × 4 = 2
0.5 × 8 = 4
= 0.5 A, 2 V and 4 V. Together they make 6 V again
:::

::: More tills
? Why does a second branch *lower* the resistance? It sounds wrong: more resistors, less resistance.
= One more till is opened at the supermarket. Each till is as slow as before, but more customers get through in a minute
:::

## Required practical: length of a wire

| Length (cm) | 20 | 40 | 60 | 80 | 100 |
| V (V) | 0.45 | 0.62 | 0.71 | 0.77 | 0.80 |
| I (A) | 0.45 | 0.31 | 0.24 | 0.19 | 0.16 |

::: Work out the first and the last
0.45 ÷ 0.45 = 1.0
0.80 ÷ 0.16 = 5.0
= 1.0 Ω and 5.0 Ω: five times as long, five times the resistance. A straight line through the origin
:::

::: Keep it cool
? Why do you switch the current off between two readings?
= The wire warms up, and its resistance rises. Temperature must be controlled
:::

## Out of the socket

Battery: **d.c.**, always the same way. Mains: **a.c.**, about 230 V, changes to and fro 50 times a second.

| Wire | Colour | Job |
| live | brown | brings the alternating p.d. (**dangerous even if the switch is off**) |
| neutral | blue | completes the circuit, near 0 V |
| earth | green and yellow | only carries current if there is a fault |

::: The toaster with a loose wire
? The live wire touches the metal case. Tell what happens, with and without the earth wire.
= With: a huge current flows to earth, the fuse melts, the toaster is dead and *you* are not. Without: the case is live, and the current goes through the first person who touches it
:::

::: Which fuse: 3 A, 5 A or 13 A?
? A hair dryer, 1,150 W.
1150 ÷ 230 = 5
= 5 A flows, so 13 A. (A 5 A fuse could blow at any moment)
:::

## The National Grid

In 1878 **Cragside** in Northumberland was the first house in the world to be lit with water power. The engineer William Armstrong had a wire to his lake. For the whole country one needs more: since 1935 power stations have been joined by a net of lines, now with up to 400,000 V.

::: Why so high?
? 1,000,000 W have to go through a line of 5 Ω. Compare 10,000 V and 100,000 V.
1000000 ÷ 10000 = 100
100 × 100 × 5 = 50000
1000000 ÷ 100000 = 10
10 × 10 × 5 = 500
= Loss 50,000 W against 500 W. Ten times the voltage, a *hundredth* of the loss, because I is squared
:::

!flow power_station ; step-up ; step-down ; your_home | **Step-up** transformers for the journey, **step-down** ones for safety.

On a pylon the birds sit quite happily on the wire. Why? Both feet are at the same potential. No difference, no current. But if you fly a kite there, you connect the line with the ground. Keep right away.
