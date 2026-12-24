## One lamp, one cell, one wire

Can you light a small lamp with *one* cell and *one* piece of wire? Try to draw it before you read on. Most people join the wire to the cell and to the lamp and wonder why it stays dark. The trick is that electricity has to get **back** to the cell. It needs a **complete loop**: a *circuit*.

!draw 360 200 ; c K 4 "M120 150H60V44H156" ; c K 4 "M204 44H300V150H240" ; r 120 132 120 36 Y 6 ; r 240 142 8 16 S ; t 180 156 "cell" 16 ; t 134 156 "−" 18 ; t 226 156 "+" 18 ; o 180 44 24 F ; - 164,28 196,60 K 3 ; - 196,28 164,60 K 3 ; > 60,84 60,110 O ; > 204,10 156,10 O ; > 300,110 300,84 O ; t 180 90 "no gap anywhere: the lamp is on" 13 | The arrows show the current: out at the +, around, and back in at the −. (This is how people all over the world draw it. The electrons themselves move the other way.)

A lamp has two contacts: the tip at the bottom and the metal at the side. Both have to be part of the loop.

## What moves in there?

The wire is not empty. It is full of tiny charges, *electrons*, like a bike chain full of links. The cell pushes, and **all of them move at once**. That is why the lamp comes on immediately, although each electron crawls along more slowly than a snail.

| Bike | Circuit |
| your legs | the cell: it gives the push |
| the chain | the moving charge, the *current* |
| the back wheel | the lamp: here the energy is used |
| the chain comes off | the circuit is open |

The chain model also shows something else: **current is not used up.** The chain arrives back at the front complete. What the lamp takes out is *energy*.

::: Which lamp is brighter?
? Two equal lamps are in one loop, one after the other. Leo says, "The first one gets more, the second one gets the rest."
The current is the same everywhere in one loop.
= Both are equally bright
:::

## Symbols: a language without words

Drawing every battery nicely takes too long. So people all over the world use the same signs.

| Part | Symbol in words | Job |
| cell | a long thin line (+) and a short thick line (−) | pushes |
| battery | two or more cells in a row | pushes more |
| lamp | a circle with a cross | gives light |
| switch | two dots with a line that is open or closed | makes or closes a gap |
| motor | a circle with an M | turns |
| buzzer | a half circle with two legs | makes a sound |

Draw wires as **straight lines with square corners**, even if the real ones are tangled.

And note this, because in everyday speech it is the other way round: a **closed** switch means that the lamp is *on*. An **open** switch is like an open drawbridge: nobody gets across.

## Series or parallel?

!draw 360 210 ; t 88 18 "series" 16 ; c K 3 "M70 166H24V54H152V166H104" ; r 70 154 34 24 Y 4 ; o 62 54 15 F ; - 52,44 72,64 K 2 ; - 72,44 52,64 K 2 ; o 114 54 15 F ; - 104,44 124,64 K 2 ; - 124,44 104,64 K 2 ; t 270 18 "parallel" 16 ; c K 3 "M254 166H208V54H336V166H288" ; c K 3 "M208 110H336" ; r 254 154 34 24 Y 4 ; o 272 54 15 F ; - 262,44 282,64 K 2 ; - 282,44 262,64 K 2 ; o 272 110 15 F ; - 262,100 282,120 K 2 ; - 282,100 262,120 K 2 ; t 88 202 "one way" 14 ; t 270 202 "two ways" 14 | Put your finger on the cell and follow the wire back to it.

| | **Series** | **Parallel** |
| paths | one | each lamp has its own |
| add a second lamp | both get dimmer | both stay bright |
| one lamp breaks | all go out | the other stays on |
| cell | lasts longer | runs down faster |
| where? | torch with several cells | houses, car lights |

::: The fairy lights
? One lamp of an old chain of lights breaks, and all of them go dark. How were they joined? What was changed in modern ones?
One gap stops the whole loop.
= In series. In newer chains the lamps are in groups or parallel branches, and so only a few go out
:::

## Brighter, dimmer

- More **cells** in a row: more push, brighter lamp. *But too many will burn the lamp out.*
- More **lamps** in a row: it is harder to get through, all get dimmer.

::: Rank them
? A: 1 cell, 1 lamp. B: 2 cells, 1 lamp. C: 1 cell, 2 lamps in series. Which lamps are brightest, which dimmest?
Push per lamp: A 1, B 2, C one half.
= B, A, C
:::

A cell also has to be put in the right way round. Two cells that face each other (+ to +) push against each other, and nothing happens. That is a common reason why a torch does not work!

## The fault finder

The lamp does not light up. Do not take everything apart. **Check one thing at a time:**

1. Is the switch closed?
2. Is there a gap? Go along the loop with your finger.
3. Do both contacts of the lamp touch metal?
4. Are the cells the right way round?
5. Swap the lamp for one that surely works.
6. Swap the cell.

If you swap lamp *and* cell together and it works, you do not know which of them was broken.

## Never without this rule

Cells of 1.5 V are safe for experiments. **The power points in the wall have 230 V and can kill.** Never put anything into them. Never join + and − of a cell with just a wire, without a lamp: this is a *short circuit*, and it gets so hot that you can burn yourself. And stay at least 8 metres away from a power line on the ground after a storm. Call 000.

## Build a quiz board

Write three questions on the left side of a card and three answers on the right, in mixed order. Put a paper fastener next to each. On the back, join each question to its right answer with a strip of foil and cover it with tape. Now make a circuit with a cell, a lamp and two loose ends. Touch a question and an answer. If the lamp lights up, it is right. Can you explain to someone *why* it stays dark with a wrong answer?
