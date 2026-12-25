## Read the label

Turn over any appliance at home and look for its rating plate. An electric kettle may say **230 V, 2200 W**. In one line you know that it needs the mains, that it transfers 2200 J every second, and, after one division, that it draws 2200 ÷ 230 ≈ 9.6 A.

## The bill

The joule is far too small for a household, so the bill uses the **kilowatt-hour**: one kilowatt for one hour.

1 kWh = 1000 W × 3600 s = 3 600 000 J

::: A hot week
? An air-conditioner of 900 W runs for 8 hours a day, 7 days. One kWh costs 30 cents. What does the week cost?
0.900 × 8 × 7 = 50.4
50.4 × 0.30 = 15.12
= $15.12
:::

Use *kilowatts* and *hours* here. Whoever puts in 900 gets a bill of $15 120. Tariffs change every three months, so take the price from the question.

Which things are expensive? Those that heat or cool, for a long time: air-conditioner, water heater, fridge. An LED lamp of 9 W has to shine for over 100 hours to use a single kWh.

## Three wires, three jobs

| Wire | Colour | Job |
| live (L) | brown | at high voltage, brings the energy |
| neutral (N) | blue | completes the circuit, near 0 V |
| earth (E) | green and yellow | no current in normal use; safety |

In the three-pin plug, seen from the *inside* with the earth pin on top: **br**own goes to the bottom **r**ight, **bl**ue to the bottom **l**eft. The second letters help you remember.

!draw 380 220 ; r 100 10 180 195 I 26 ; r 176 26 28 44 S ; r 126 130 44 26 S ; r 212 130 44 26 S ; r 218 84 32 30 W ; t 234 99 "fuse" 12 ; ~ 190,70 190,200 G 5 ; - 148,156 180,200 B 5 ; - 234,156 200,200 N 5 ; t 338 48 "earth" 15 G ; > 312,48 210,48 G ; t 44 143 "neutral" 15 B ; > 74,143 122,143 B ; t 336 143 "live" 15 N ; > 314,143 262,143 N | Inside a plug: the fuse sits next to the live pin

## Safety devices, each with its reason

**Fuse.** A thin wire in the *live* side melts when the current is too large. Choose the rating **just above** the normal current. For the kettle at 9.6 A take 13 A. A 3 A fuse would blow every morning. For a lamp of 0.3 A a 13 A fuse would be too large and would protect nothing.

**Circuit breaker.** A switch with an electromagnet that opens when the current is too large. It is faster than a fuse, and you only push it back.

**Earth wire.** It is needed for metal cases. If the live wire comes loose and touches the case:

1. a very large current flows through the earth wire, because its resistance is low;
2. the fuse blows or the breaker opens;
3. the case is cut off from the live wire before anyone is hurt.

The earth wire and the fuse work as a *team*. Neither is enough alone.

**Double insulation.** A hair dryer with a plastic case has no metal that you could touch. It needs no earth wire and carries the sign of a square inside a square.

**Why must the switch be in the live wire?** If it were in the neutral, the appliance would stop when switched off, but its inside would still be at 230 V. A person who opens it could get a shock.

## What can go wrong

| Danger | Why |
| damaged insulation | you touch the live wire, or live touches neutral and a fire starts |
| too many plugs on one adaptor | the currents add up and the cable overheats |
| wet hands | water lowers the resistance of the skin, and more current flows through the body |

A fault that joins live to neutral is a *short circuit*. The resistance is almost zero, so the current is huge.

## Which formula for power?

All three say the same. P = VI is the start. Put in V = IR and get P = I²R, good when you know the *current*, as in cables. Put in I = V/R and get P = V²/R, good for things on the mains, where V is the same for all.

So at 230 V a heater with a **smaller** resistance is the *more* powerful one.

## Check yourself

1. A 60 W fan runs for 10 hours. How many kWh?
2. A heater of 46 Ω is connected to 230 V. Find its power.
3. An iron draws 5.2 A. Which fuse: 3 A, 5 A or 13 A?

*Answers: 1. 0.60. 2. 230 × 230 ÷ 46 = 1150 W. 3. 13 A.*
