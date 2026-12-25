## The fairy lights that all went out

It is December and the old Christmas lights are dead, all fifty of them. Your aunt pulls out one little lamp, puts in a new one, and all fifty shine again. How can one lamp switch off forty-nine others?

By the end of this page you will be able to explain it to her.

## The loop rule

Electricity must be able to go **from one end of the cell, all the way round, and back to the other end**. Any gap and nothing moves, anywhere.

Think of a bicycle chain. It moves all together or not at all. A chain with a missing link does not work a little; it does not work.

::: One wire is not enough
? Toby joins the top of a cell to the lamp with one wire. The lamp stays dark. What is missing?
The path goes out but does not come back.
= A second wire from the lamp to the other end of the cell
:::

## A switch is a gap you control

| Switch | Circuit | Lamp |
| **closed** | complete | on |
| **open** | has a gap | off |

Those words are the opposite of a door! An *open* door lets you through. An *open* switch lets nothing through. Think of a drawbridge: closed means the bridge is down.

## Speak the language of symbols

You could draw a real battery with its label. But an electrician in Invercargill and one in Oslo both need to read your plan. So everyone uses the same signs.

!draw 460 170 ; - 20,50 46,50 K 3 ; - 46,30 46,70 K 3 ; - 58,40 58,60 K 6 ; - 58,50 84,50 K 3 ; t 52 104 "cell" 15 ; - 114,50 136,50 K 3 ; o 152 50 16 W+K ; - 141,39 163,61 K 2 ; - 163,39 141,61 K 2 ; - 168,50 190,50 K 3 ; t 152 104 "lamp" 15 ; - 220,50 240,50 K 3 ; o 243 50 4 K ; - 246,48 272,30 K 3 ; o 276 50 4 K ; - 280,50 300,50 K 3 ; t 260 104 "open switch" 15 ; - 330,50 356,50 K 3 ; o 374 50 18 W+K ; t 374 57 "M" 18 ; - 392,50 420,50 K 3 ; t 374 104 "motor" 15 ; t 60 134 "long line is +" 13 | Wires are drawn as straight lines with square corners.

*Drawing tips:* use a ruler, start at the cell, go round in one direction, and leave no gaps at the corners. A gap in the drawing means a gap in the circuit!

## One road or two?

### Series: one road

!draw 440 190 ; - 60,40 380,40 K 3 ; - 380,40 380,150 K 3 ; - 380,150 236,150 K 3 ; - 224,150 60,150 K 3 ; - 60,150 60,40 K 3 ; - 224,130 224,170 K 3 ; - 236,140 236,160 K 6 ; o 150 40 18 Y+K ; - 137,27 163,53 K 2 ; - 163,27 137,53 K 2 ; o 290 40 18 Y+K ; - 277,27 303,53 K 2 ; - 303,27 277,53 K 2 | One loop. The current goes through both lamps.

### Parallel: a road for each

!draw 440 230 ; - 100,36 340,36 K 3 ; - 100,106 340,106 K 3 ; - 100,36 100,190 K 3 ; - 340,36 340,190 K 3 ; - 340,190 226,190 K 3 ; - 214,190 100,190 K 3 ; - 214,170 214,210 K 3 ; - 226,180 226,200 K 6 ; o 220 36 18 Y+K ; - 207,23 233,49 K 2 ; - 233,23 207,49 K 2 ; o 220 106 18 Y+K ; - 207,93 233,119 K 2 ; - 233,93 207,119 K 2 ; o 100 106 5 K ; o 340 106 5 K | Two branches. Each lamp has its own path to the cell.

| | Series | Parallel |
| one lamp breaks | all go out | the others stay on |
| add another lamp | all get dimmer | all stay as bright |
| the cell | lasts longer | runs down faster |
| used in | old fairy lights, a torch with two cells | your house, car headlights |

Now the fairy lights make sense: fifty lamps, one road. One broken lamp is one gap.

::: How many are lit?
? Three lamps in parallel. Lamp 2 is unscrewed. How many still shine?
Lamp 1 and lamp 3 each have a complete loop.
= 2
:::

*And why is your home wired in parallel?* Otherwise you would have to switch on the oven to watch TV.

## Brighter and dimmer

- **More cells** in a row push harder. The lamp gets brighter, until one cell too many burns it out.
- **More lamps in series** share the push. Each one is dimmer.
- **A longer, thinner wire** makes it harder. The lamp gets a little dimmer.

Mind the direction. Two cells must be joined + to −. If one is turned round they push against each other and nothing happens.

## Detective work: it does not light!

Do not shake it. Check one thing at a time.

1. Is the switch closed?
2. Does every wire touch metal, not plastic?
3. Does the lamp work in another circuit?
4. Is the cell flat? Swap it.
5. Are the cells the right way round?

If you change two things at once and it works, you will never know what was wrong.

## Beware the short cut

If a wire runs straight from + to − with no lamp or motor in between, a huge current flows. The wire and the cell get hot fast. This is a **short circuit**. Take it apart at once.

And never experiment with the sockets at home. School cells push with 1.5 V. A socket pushes with 230 V, more than 150 times as hard.

## Not quite!

- **"The lamp uses up the current."** The same current that goes in comes out. The lamp uses *energy*.
- **"The first lamp gets most."** In a series loop with equal lamps, all are equally bright, wherever they are.

## For families

A torch is a perfect circuit to take apart: find the spring, the strip of metal, the switch. Trace the loop with a finger. Which part is the "return wire"? Often it is the metal case itself.
