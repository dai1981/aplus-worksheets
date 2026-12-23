## Failures are normal

Among a million cables, routers, and power supplies, something is always broken at this moment. The internet does not try to prevent every failure. It is built so that a failure *does not matter*. That is **fault tolerance**, and it is reached by **redundancy**: more ways than necessary.

## Method: how many connections must fail?

Do not count all of them. Look for the **smallest** set of lines that separates the two devices completely.

!net A=35,75 B=120,25 C=120,125 D=215,25 E=215,125 F=300,75 A-B A-C B-D C-E D-E B-C D-F E-F 340x150 | Between A and F there are eight lines.

::: Cut A from F
? At least how many lines must fail so that A and F can no longer talk to each other?
A has only two lines: A–B and A–C. If both fail, A is alone.
Is one line enough? No: there are the separate ways A–B–D–F and A–C–E–F.
= 2
:::

**Two steps to the answer:**

1. Count the lines at each of the two devices. The answer is never larger than the smaller number.
2. Look for ways that share no line. The answer is never smaller than their number.

If both numbers are the same, you are done. Beware: there may also be a bottleneck in the *middle*.

!net A=35,30 B=35,120 C=110,75 D=230,75 E=305,30 F=305,120 A-B A-C B-C C-D D-E D-F E-F 340x150 | A and E have two lines each. Still a single one is enough to separate them.

::: Where is the bottleneck?
? Which line must fail so that A cannot reach E any more?
= C–D. It is the only bridge: a **single point of failure**. That is where redundancy is missing. A second line, for example B–F, would remove the weak spot.
:::

## Counting paths without forgetting any

::: From A to F in the first picture
? No device twice. Go through it in alphabetical order.
A-B-C-E-D-F, A-B-C-E-F, A-B-D-E-F, A-B-D-F
A-C-B-D-E-F, A-C-B-D-F, A-C-E-D-F, A-C-E-F
= 8 paths
:::

At each device, take the letters in the order of the alphabet, and go back one step when all are used up. That is slow but sure. (It is also an algorithm: *depth-first search*.)

## A device fails

If a *device* is out, all its lines are out at once.

::: C fails
? First picture: C is broken. Can A still reach F? Which paths are left?
Cross out every path with a C.
= Yes: A-B-D-E-F and A-B-D-F. But now A–B and B–D are single points of failure.
:::

## Routing is the brain

Redundant lines would be of no use if the packets did not take them. Routers constantly tell each other which ways work. If a line fails, the *next* packets go another way. If a packet was just on the broken line, TCP asks for it again. Mostly you do not notice anything.

This is called **dynamic routing**: the way is not fixed in advance.

## Redundancy costs something

| Advantage | Disadvantage |
| keeps working after failures | more cables and devices: more expensive |
| other ways when it is crowded: scales better | more to manage |

::: Worth it?
? (a) the network of a hospital (b) the Wi-Fi in your room (c) the lines between two continents
= (a) and (c) certainly: a failure would endanger lives or millions of people. (b) no: one hour without Wi-Fi is annoying, not dangerous.
:::

## You find the principle everywhere

- two pilots, three computers in an airplane that vote with each other
- a spare tire
- backups in another building
- hospitals with emergency generators

But caution: two lines in the *same* ditch are cut by the same excavator. Redundancy only helps if the parts can fail **independently** of each other.

## Typical wrong answers

- "All connections must fail": no, only the smallest set that separates them.
- "More redundancy means less security against failures": the opposite.
- "If one path fails, the message must be sent by another program": no, the routing changes by itself.
- "Fault-tolerant means that errors never happen": no, they happen, but the system goes on.

**Puzzle:** draw six devices with as *few* lines as possible, so that no single broken line can separate two of them. How many do you need? *(Six: a ring.)* And so that no **two** broken lines can? *(Nine. Try it: each device then has three lines.)*
