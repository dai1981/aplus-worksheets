## In 1820, a compass needle twitched

Hans Christian Ørsted was giving a lecture in Copenhagen. Each time he switched on a current, a compass on the table moved. Two things that everybody took for separate, lightning and lodestones, turned out to be one. Every motor, generator, speaker and credit card since then rests on that.

## Three quantities, one picture

| | Means | Formula | Think of |
| **current** I | charge per second | I = Q ÷ t | cars passing a point |
| **potential difference** V | energy per charge | V = E ÷ Q | the height they roll down |
| **resistance** R | hard to get through | R = V ÷ I | a narrow road |

::: Charge a phone
? A charger gives 2.0 A for 1.5 h at 5.0 V. How much charge and energy is that?
Q = 2.0 × 5400 s = 10 800 C
E = 5.0 × 10 800
= 10 800 C and 54 000 J, or 0.015 kWh. That costs a fraction of a cent.
:::

**Conventional current** goes from + to −. The electrons really go the other way. Benjamin Franklin guessed, and guessed wrong, and we’ve kept it. Use conventional current with the right-hand rules.

## What makes a wire resist?

- longer: more
- thicker: less
- hotter: more (metals)
- material: silver and copper little, nichrome much

That’s why the cord of a space heater must be short and thick. A thin extension cord under a rug gets hot, and fires start that way every winter.

## Kirchhoff’s two laws are two kinds of bookkeeping

- **Current:** what flows into a junction flows out. (No charge is lost.)
- **Voltage:** once around any loop, gains = drops. (No energy is lost.)

::: A mixed circuit
? A 24 V battery feeds R₁ = 4.0 Ω, followed by R₂ = 12 Ω and R₃ = 6.0 Ω in parallel. Find everything.
R₂ ∥ R₃: 1/12 + 1/6 = 3/12, so 4.0 Ω
total: 4.0 + 4.0 = 8.0 Ω
I = 24 ÷ 8.0 = 3.0 A, all of it through R₁
V₁ = 3.0 × 4.0 = 12 V, so 12 V are left for the pair
I₂ = 12 ÷ 12 = 1.0 A; I₃ = 12 ÷ 6.0 = 2.0 A
= Check: 1.0 + 2.0 = 3.0 A ✓
:::

Shrink the circuit step by step to one resistor, find the total current, then **unfold** it again.

::: Which bulb goes brighter?
? Three equal bulbs: A in series with the pair B ∥ C. B is unscrewed. What do A and C do?
The total resistance goes from 1.5 R to 2 R: less total current.
A gets less: dimmer.
C had half of the larger current; now it has all of the smaller one: V/2R instead of V/3R.
= A dims, C gets brighter
:::

**Ammeter** in series (it counts what goes through). **Voltmeter** in parallel (it compares two points).

## Power

P = VI = I²R = V² ÷ R

::: Why high-voltage lines?
? 1.0 MW is sent through a line of 5.0 Ω, at (a) 10 kV and (b) 500 kV. How much is lost?
(a) I = 1 000 000 ÷ 10 000 = 100 A; loss 100² × 5.0 = 50 000 W, or 5%
(b) I = 2.0 A; loss 2.0² × 5.0 = 20 W
= 50 times the voltage, 2500 times less loss. That’s why Hydro One’s lines from Lake Huron run at 500 kV.
:::

## Magnetic fields: use your right hand

| Situation | Thumb | Fingers |
| **straight wire** | current | curl = field |
| **coil** (solenoid) | north end | curl = current |
| **motor principle** | current | point = field; **palm** = force |

Field lines go from N to S outside the magnet. **×** means *into* the page (the feathers of an arrow), **•** means *out* (its tip).

!draw 360 150 ; t 90 24 "current out of the page" 12 K ; o 90 85 42 #ffffff+B ; o 90 85 24 #ffffff+B ; o 90 85 10 #ffffff+K ; o 90 85 4 K ; > 95,43 85,43 B ; > 85,127 95,127 B ; > 48,82 48,92 B ; > 132,90 132,80 B ; t 270 24 "a coil is a bar magnet" 12 K ; r 215 64 110 42 #e6ecef+K ; - 230,64 238,106 O 4 ; - 250,64 258,106 O 4 ; - 270,64 278,106 O 4 ; - 290,64 298,106 O 4 ; - 310,64 318,106 O 4 ; t 202 90 "S" 16 B ; t 340 90 "N" 16 R ; t 266 134 "turns, current, iron core" 12 K | Left: the field circles around the wire. Right: three ways to make an electromagnet stronger.

::: Which way is it pushed?
? The field points into the page, the current goes to the right. Where does the wire move?
fingers into the page, thumb to the right
the palm faces up
= Upwards, towards the top of the page
:::

## Motor and generator: one machine, two directions

- **Motor:** current in a field → force → motion.
- **Generator:** motion in a field → current.

A **commutator** in a DC motor swaps the current every half turn, or the coil would just rock back and forth. A hybrid city bus and the newer streetcars use the motor *as a generator* when they brake, and get energy back.

## Induction: only *change* counts

A magnet resting in a coil makes no current at all. **Faraday:** a *changing* field induces a voltage. Faster, stronger, more turns → more.

**Lenz:** the induced current always works *against* the change.

::: The slow magnet
? A strong magnet falls slowly through a copper pipe, though copper isn’t magnetic. Why?
The moving magnet changes the field in the copper.
That induces currents, and by Lenz they fight the motion.
= It floats down. If they helped instead, you’d get energy for free, and that’s impossible.
:::

Some roller coasters and trains brake like this. No contact, nothing to wear out.

## Transformers

**V_s ÷ V_p = N_s ÷ N_p**, and with an ideal one, V_p I_p = V_s I_s.

::: From the pole to your house
? The transformer on a street has 7200 V on the primary and 240 V on the secondary. There are 60 turns on the secondary. How many on the primary? If your home draws 100 A, what flows in the primary?
7200 ÷ 240 = 30; 30 × 60 = 1800 turns
100 ÷ 30
= 1800 turns; about 3.3 A
:::

Transformers need **AC**, since DC doesn’t change. That decided a fight. Edison wanted DC, Tesla and Westinghouse AC. In 1896, AC from Niagara Falls lit Buffalo, 40 km away, and AC had won. In 1910, Sir Adam Beck’s public company brought Niagara’s power to Berlin, Ontario (now Kitchener): electricity owned by the people, and that was new.

Today DC is back for very long lines, and underwater. A cable of that kind under Lake Erie, from Ontario to Pennsylvania, was planned for years and then shelved in 2022. The price was too high.

## For the course

Two habits save the most marks. First, a **V–I–R–P table** for each circuit. Second, for hand rules, *write down* which way your thumb, fingers and palm point, like in the example. And check that you’re using the **right** hand: right-handed people hold the pencil in it, and quietly use the left one.
