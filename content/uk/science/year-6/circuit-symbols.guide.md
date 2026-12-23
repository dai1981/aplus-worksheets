## A language without words

A pupil in Japan and a pupil in Wales cannot read each other’s letters. But they can read each other’s **circuit diagrams**. The symbols are the same everywhere. They are the notes of electricity.

Why not simply draw the things as they are? Because a lamp can look a hundred different ways, and nobody has the time to draw a crocodile clip nicely. In a diagram only one thing counts: **what is connected to what**.

## The six you need

!draw 440 210 ; - 20,40 60,40 K 3 ; - 60,20 60,60 K 2 ; - 72,30 72,50 K 7 ; - 72,40 112,40 K 3 ; t 66 88 "cell" 14 ; - 160,40 200,40 K 3 ; - 200,20 200,60 K 2 ; - 210,30 210,50 K 7 ; - 210,40 222,40 K 3 ; - 222,20 222,60 K 2 ; - 232,30 232,50 K 7 ; - 232,40 272,40 K 3 ; t 216 88 "battery" 14 ; - 320,40 350,40 K 3 ; o 370 40 20 W+K ; - 356,26 384,54 K 2 ; - 384,26 356,54 K 2 ; - 390,40 420,40 K 3 ; t 370 88 "lamp" 14 ; - 20,150 48,150 K 3 ; o 51 150 3 K- ; - 51,150 80,132 K 3 ; o 84 150 3 K- ; - 84,150 112,150 K 3 ; t 66 194 "open switch" 14 ; - 160,150 196,150 K 3 ; o 216 150 20 W+K ; t 216 157 "M" 18 ; - 236,150 272,150 K 3 ; t 216 194 "motor" 14 ; - 320,160 356,160 K 3 ; f W+K "M350 142A20 20 0 0 0 390 142Z" ; - 358,157 358,160 K 3 ; - 382,157 382,160 K 3 ; - 382,160 420,160 K 3 ; t 370 194 "buzzer" 14 | A *closed* switch is drawn with the line lying flat across the gap.

Little helpers for your memory:

- **Cell**: the *long* line is the *plus* side. You need more ink for a plus than for a minus.
- **Lamp**: a cross in a circle, like the filament in an old bulb.
- **Motor**: M, of course.

::: Cell or battery?
? In everyday life we say "battery" for a single AA. What does a scientist say?
= One is a **cell**. Two or more joined together are a **battery**, like a *battery* of cannons
:::

## Draw like a professional

1. A sharp pencil, a **ruler**.
2. Begin with a rectangle. The wires are straight and have square corners, even if the real ones are lying on the table like spaghetti.
3. Put the symbols *on the sides*, not in the corners.
4. No gaps, except at an open switch.
5. Go round with your finger at the end. Do you come back to the start?

::: From words to a diagram
? "A battery of two cells, a switch, and two lamps, one after the other. The lamps are off." Which symbols do you need, and what must you be careful about?
= Two cells pointing the same way, an **open** switch, two circles with a cross
:::

## Find the mistakes

Ollie has drawn a circuit and written: "The lamp is on."

!draw 440 190 ; - 60,30 180,30 K 3 ; - 180,14 180,46 K 2 ; - 192,22 192,38 K 7 ; - 192,30 380,30 K 3 ; - 380,30 380,76 K 3 ; o 380 96 20 W+K ; - 366,82 394,110 K 2 ; - 394,82 366,110 K 2 ; - 380,116 380,160 K 3 ; - 380,160 262,160 K 3 ; o 258 160 3 K- ; - 258,160 222,138 K 3 ; o 214 160 3 K- ; - 214,160 60,160 K 3 ; - 60,160 60,112 K 3 ; - 60,84 60,30 K 3 | There are two reasons why it cannot work.

::: Check it with your finger
? Start at the cell, and go round.
= The switch is open, and there is a gap in the wire on the left
:::

## Same or different?

Two diagrams can look different and still be the same circuit. In one the lamp is at the top, in the other at the side. What counts is the order: cell, switch, lamp, back to the cell.

::: Does it matter where the switch is?
? One group puts it *before* the lamp, one *behind* it. Who can switch the lamp off?
What is the current doing in the rest of the loop, when there is a gap somewhere?
= Both. A gap anywhere stops it everywhere
:::

## Reading a real one

A torch: two cells, a switch, a lamp. A hand fan: one cell, a switch, a motor. A doorbell: cell, push switch, buzzer.

::: Guess the machine
? a) Battery, switch, motor and lamp in one loop. b) Battery, *two* switches, a buzzer.
= a) A toy car with a headlight, for example. b) An alarm that needs both switches closed, such as one that sounds if the car door is open *and* the key is in
:::

## How it began

Early inventors drew little pictures: a glass jar for a cell, a coil for a magnet. In 1837 **William Cooke** and **Charles Wheatstone** built the first telegraph line that railways used, from Euston to Camden Town in London: needles that pointed to letters. Later there were thousands of lines, and engineers in many countries had to understand each other’s plans. Pictures took too long. So they became simpler and simpler, until there were only a few strokes left. Today the chip in a phone has billions of parts. Computers draw the plans, but they still begin with symbols.

::: Invent one
? A lamp that changes colour has no symbol in your book. Design one with at most four strokes. Then show it to a friend. Does she guess it?
= If not, make it simpler. That is exactly how the others came about
:::

Another old diagram of this kind is the **London Underground** map. In 1931 **Harry Beck** drew it, and he was an *electrical draughtsman*! He did not care about the real bends of the tunnels, only about which station is connected to which. Just like a circuit.
