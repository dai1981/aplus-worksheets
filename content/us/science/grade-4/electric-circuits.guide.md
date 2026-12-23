## Around and back again

Take a battery, a small bulb, and one wire. Connect the battery and the bulb. Nothing! Take a second wire and connect the other side, too. Now it shines. Why does it need two?

Because an electric current must be able to go **all the way around**: out of the battery, through the bulb, and back to the battery. This complete loop is called a **circuit**.

!draw 360 200 ; c K 3 "M140 160H60V40H150M210 40H300V160H220" ; r 140 144 70 32 #f6c431+K 4 ; r 210 152 10 16 #888888+K ; t 160 167 "−" 20 ; t 196 167 "+" 18 ; o 180 40 28 #fff2a8+K ; c O 3 "M168 50V38Q174 28 180 38Q186 28 192 38V50" ; > 330,120 330,72 B "" 4 ; > 30,72 30,120 B "" 4 ; t 180 98 "the current goes around" 14 B ; t 180 194 "battery" 14 | A complete circuit. There is no gap, so the bulb shines.

## The parts and their jobs

| Part | Job |
| battery | pushes the current, gives the energy |
| wires | the road for the current |
| bulb, buzzer, motor | turns the electric energy into light, sound, or motion |
| switch | opens and closes the road |

## Open or closed? Think of a train track

A train runs in a circle. If one piece of the track is missing, the train cannot go around. It is the same here.

- **Closed** circuit: no gap. The current flows. The bulb is **on**.
- **Open** circuit: there is a gap somewhere. No current. The bulb is **off**.

These words confuse many people, because an *open* door lets you through. But an *open* switch does **not** let the current through! Think of a bridge: when a drawbridge is open (up), no car can cross.

::: One small gap
? A circuit has a full battery, a good bulb, and three wires. One wire is not touching the bulb. The gap is as thin as a hair. Does the bulb shine?
The loop must be complete.
= No
:::

## Finger check

To test a drawing, put your finger on the + side of the battery. Follow the wire. Can you get back to the − side **without lifting your finger**? And do you go **through** the bulb on your way? Then it works.

A bulb has two points to connect: the metal side and the small tip at the bottom. If both wires touch the tip, the current does not go through the bulb.

## What can close a gap?

| Conductors: current flows | Insulators: no current |
| copper wire | plastic straw |
| steel paper clip | rubber band |
| aluminum foil | wood |
| a coin | glass |
| graphite (pencil lead) | paper |

Nearly all **metals** are conductors. Do not mix this up with magnets: aluminum and copper are not pulled by a magnet, but they are great conductors.

Why are wires covered with plastic? The metal inside carries the current. The plastic outside keeps it in, so you can touch the wire safely.

::: Predict
? A bulb is off because there is a gap. You put a key made of brass into the gap. Then you put an eraser into it. What happens each time?
Brass is a metal. An eraser is rubber.
= Key: the bulb lights up. Eraser: it stays off.
:::

## Two ways to connect two bulbs

!draw 360 200 ; c K 2.6 "M66 170H20V50H46M74 50H102M130 50H156V170H110" ; r 66 158 44 24 #f6c431+K 3 ; o 60 50 14 #fff2a8+K ; o 116 50 14 #fff2a8+K ; t 88 24 "one loop" 14 O ; c K 2.6 "M250 170H206V50H256M284 50H338V170H294M206 104H256M284 104H338" ; r 250 158 44 24 #f6c431+K 3 ; o 270 50 14 #fff2a8+K ; o 270 104 14 #fff2a8+K ; t 270 24 "two loops" 14 G | Left: one after the other. Right: each bulb has its own loop.

- **One loop** (series): take out one bulb, and the other one goes dark, too. There is a gap for both.
- **Two loops** (parallel): take out one bulb. The other one still shines, because its loop is still complete.

::: Your home
? You turn off the lamp in your room. The light in the kitchen stays on. Are they in one loop or in separate loops?
= Separate loops
:::

## Fix it like an electrician

The bulb does not shine. What now? Do not change everything at once. Check one thing after another.

1. Is the switch closed?
2. Does every wire touch metal on both ends?
3. Is the battery empty? Try another one.
4. Is the bulb broken? Try it in a circuit that works.

::: Find the problem
? The motor does not turn. With a new battery it still does not turn. The same motor works in Mia's circuit. What could be wrong?
The battery is OK. The motor is OK.
= A wire is loose or broken, or the switch is open
:::

## Where is the energy?

The battery stores energy. The current brings it to the bulb. The bulb gives off light and heat. So energy was **transferred** by an electric current. The current is not used up in the bulb: it goes back to the battery. The **energy** is what leaves the circuit.

When the battery has no more energy to give, we say it is dead.

## Stay safe

Use only small batteries, like AA. Never use a wall outlet for tests. Never connect the two ends of a battery with only a wire: it gets very hot. And keep water away from everything electric.

**Build a tester:** battery, bulb, three wires, and a gap. Test ten things from the kitchen drawer. Guess first, then test. How many did you get right?
