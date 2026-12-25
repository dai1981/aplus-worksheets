## Thinking before the keyboard

Computational thinking is the first thing named in the Leaving Certificate specification, and it needs no computer. It is a way of taking an unclear wish and making it so clear that a machine could do it.

Take a wish from any school: *“Could an app organise lifts to the away matches?”* How do you get from this sentence to a program?

## Four tools

**Decomposition.** Cut it up until each part looks easy.

!draw 440 150 ; r 160 8 120 34 H+G 6 ; t 220 30 "Lifts app" 15 K ; - 220,42 55,84 K 2 ; - 220,42 165,84 K 2 ; - 220,42 275,84 K 2 ; - 220,42 385,84 K 2 ; r 8 84 94 52 H+G 6 ; t 55 106 "Who needs" 13 K ; t 55 124 "a lift?" 13 K ; r 118 84 94 52 H+G 6 ; t 165 106 "Who has" 13 K ; t 165 124 "seats?" 13 K ; r 228 84 94 52 H+G 6 ; t 275 106 "Match" 13 K ; t 275 124 "them" 13 K ; r 338 84 94 52 H+G 6 ; t 385 106 "Tell" 13 K ; t 385 124 "everybody" 13 K | Four small jobs, and each can be given to a different person.

**Abstraction.** What may you leave out? The colour of the car does not matter. The number of free seats does. So does where people live. Do their surnames matter? For the *matching*, no.

**Pattern recognition.** Have you seen something like it? Putting people into cars is like putting parcels into vans, or luggage into a plane. For that there are known methods.

**Algorithmic thinking.** Put the steps in an exact order.

People mix up the first two. *Decomposition* breaks into parts and keeps them all. *Abstraction* throws away what does not matter. The map of the DART and Luas is the standard example of the second: it shows the order of the stops and the places to change, and it does not care about bends or true distances. That is why you can read it in three seconds.

## Input, process, output

::: Three examples
? Fill in the three words for each.
A thermostat: it reads the temperature, compares it with 19, switches the boiler.
Input: the temperature. Process: the comparison. Output: the switch signal.
A till: codes and prices go in, a total is made, a receipt comes out.
A step counter: the shaking of the phone goes in, peaks are counted, a number is shown.
= The process is what happens *between*. A calculated value belongs to the process, showing it belongs to the output.
:::

## An algorithm for the lifts

```text
FOR each driver
    WHILE the driver has free seats AND someone is still waiting
        take the person who lives nearest to the driver
        put them in the car
IF someone is still waiting
    PRINT "not enough seats"
```

Is this the *best* solution? No. The first driver takes the nearest, and the last one may have to drive across half the county. To be sure of the best plan, you would have to try all of them. With 12 passengers and four cars there are millions.

So we are satisfied with a rule that is quick and usually good. That is a **heuristic**. Satnavs, chess programs and timetables use them. The price: you cannot promise that nothing better exists.

An algorithm must be *clear* (no “take a suitable car”), it must *come to an end*, and it must give the *right* result for every permitted input. Two different algorithms can both be right. Then we compare speed, memory and how easily they can be understood.

## Is there something no computer can do?

In 1936, before electronic computers existed, Alan Turing imagined the simplest possible machine: a long tape with signs, and a head that can read one square, write, and move one step to the left or right. Everything a modern computer can calculate, this **Turing machine** can calculate too, only slower.

And he proved something surprising. There can be no program that looks at *any* other program and always says correctly whether it will ever stop. This is the *halting problem*. It is not about speed. No future machine will manage it either.

Try a tiny one. The rule: *read a square; if it is 1, write 0 and go right; if it is 0, write 1 and go right; if it is empty, stop.*

!cells noidx before: 1 0 1 1 _ / after: 0* 1* 0* 0* _ | The machine has turned every bit round. You know this operation as NOT.

## Design with people in mind

The specification also asks *who* will use what you build. A grandmother who drives to every match has an old phone. One player is colour-blind, another uses a screen reader. **Universal design** means planning for all of them from the beginning, and not adding a ramp afterwards. Large buttons help everybody, in the rain too.

Ask real users early, show them a drawing on paper, and *watch* without helping. Where they hesitate, your design is wrong, not the user.

## Four words that are not the same

- **Efficient:** needs little time or memory.
- **Correct:** gives the right result.
- **Heuristic:** quick, usually good, no guarantee.
- **Program:** an algorithm written in a language. The algorithm itself is the idea.

## Check yourself

1. A knitting pattern uses a small diagram for each kind of stitch. Which tool of computational thinking is that?
2. A program reads a length in miles, turns it into kilometres and shows it. What is the process?
3. Why does the lifts algorithm need the line “AND someone is still waiting”?

*Answers: 1. Abstraction. 2. The conversion. 3. Otherwise it would look for a person when there is nobody left, and it would not come to an end.*
