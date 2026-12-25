## A torch without a battery

Some torches light up after you shake them. Inside, a strong magnet slides through a coil. No battery, no contact, only a field that keeps **changing** through the coil. This is the whole idea: *change* makes an e.m.f. A magnet resting inside the coil, however strong, does nothing.

| What you do | Galvanometer |
| push the N pole in | needle to one side |
| hold it still inside | zero |
| pull it out | needle to the other side |
| push it in twice as fast | same side, larger, for a shorter time |
| move the coil instead of the magnet | the same as moving the magnet |

**Three ways to a larger e.m.f.:** change it faster, use a stronger magnet, use more turns.

## The effect fights its cause

Which way does the current flow? Always so that it **opposes the change**. If a N pole comes near, the near end of the coil becomes N and pushes it back. If the N pole goes away, the near end becomes S and pulls at it.

This must be so. If the coil *helped* the magnet, it would speed up by itself and give out energy from nothing. The work you do against that push is what becomes electrical energy.

A nice test: drop a magnet down a copper pipe. Copper is not magnetic, yet the magnet floats down slowly, because the currents induced in the pipe hold it back.

## The a.c. generator

A coil is turned between two magnets, and two **slip rings** with brushes lead the current out. Each ring stays joined to its own end of the coil, so the output changes direction every half turn.

!fn 0 1 -12 12 0.25 6 10*sin(2*pi*x) | E.m.f. during one turn of the coil that starts upright

- Coil **flat** (its plane along the field): the sides cut the lines fastest. *Peak.*
- Coil **upright**: the sides move along the lines for an instant. *Zero.*

Turn it twice as fast and two things change: the peak doubles, *and* two full waves fit into the time of one. Draw both or lose a mark.

| | d.c. motor | a.c. generator |
| energy | electrical → movement | movement → electrical |
| contact | split ring | two slip rings |
| rule | left hand | the opposing current |

In a power station on Jurong Island, hot gas and steam turn the generators. A bicycle dynamo needs only your legs.

## The transformer

!pic sg-trans core,pri,sec,in,load

Follow the chain: alternating current in the primary → a magnetic field that keeps changing → the soft-iron core leads it through the secondary → an e.m.f. is induced there. With **d.c.** the field would be steady and the secondary would give nothing.

No current passes through the core. It carries the *field*.

::: The phone charger
? The mains is 230 V. The primary has 1150 turns, the secondary 25. Find the output voltage. The charger gives 2.0 A. What does it draw from the mains if nothing is lost?
230 × 25 ÷ 1150 = 5.0
5.0 × 2.0 = 10
10 ÷ 230 ≈ 0.043
= 5.0 V, and about 0.043 A from the mains
:::

More turns, more volts, **fewer** amperes. A transformer cannot multiply energy. Real ones waste a little by heating the wires and the core.

## Why the pylons carry such high voltage

Suppose 1.0 MW has to go through a cable of 5.0 Ω.

| Sent at | Current | Lost in the cable, I²R |
| 10 000 V | 100 A | 50 000 W |
| 100 000 V | 10 A | 500 W |

Ten times the voltage gives a tenth of the current and a **hundredth** of the loss. The cables can be thinner as well. Near your block a substation steps the voltage down again, because 100 000 V in a socket would be deadly. All this up and down needs transformers, and this is the main reason why the mains is a.c.

In Singapore most cables lie underground, some of them in deep tunnels.

## Check yourself

1. A magnet falls through a coil. Why does the needle swing first one way, then the other?
2. A transformer has 200 and 3000 turns and gets 12 V on the smaller coil. What comes out?
3. How can you raise the frequency of a generator?

*Answers: 1. First the N pole enters and then the S pole leaves; the change is reversed. 2. 180 V. 3. Turn the coil faster.*
