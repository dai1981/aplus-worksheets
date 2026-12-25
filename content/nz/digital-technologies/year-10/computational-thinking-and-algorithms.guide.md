## Where do the buses go after the slip?

A slip has closed the road over the hill. Eleven schools, nineteen buses, one detour. By four o'clock somebody has to have a plan. Nobody begins by writing code. They begin by asking: what is this problem **really**?

## Abstraction: a map that has forgotten nearly everything

A photo from the air shows trees, cows, letterboxes. For the plan you need only: places, roads between them, minutes.

!net School=50,100 A=150,40 B=150,160 C=270,40 D=270,160 Beach=370,100 School-A:9 School-B:6 A-C:7 B-D:12 C-Beach:8 D-Beach:5 B-C:10 420x200 | Dots, lines and minutes. No cows

::: Which way is quicker?
? From School to Beach. Try all ways.
= A, C: 9 + 7 + 8 = 24. B, D: 6 + 12 + 5 = 23. B, C: 6 + 10 + 8 = 24. So by B and D
? The driver says, "On B–D there is a ford." What does that tell you about your abstraction?
= You left something out that matters. An abstraction is not true or false. It is good or bad **for a purpose**
:::

## Decomposition: a structure diagram

!tree Bus_plan(Read_in(roads,pupils),Work_out(ways,buses),Give_out(lists,texts))

Every box is small enough for one person and can be tested alone. "Buses" (filling them) does not need to know how the ways were found.

## Input, process, output

| Part | Input | Process | Output |
| quickest way | roads, minutes, start, finish | add up, compare | a list of places |
| fill buses | pupils per stop, seats | share out | a list for each bus |

::: Trap
? A program asks for a distance in miles, works out kilometres and shows them. What is the output?
= The kilometres **on the screen**. Multiplying is the process, the miles are the input
:::

## Algorithm: write it so that it can be argued with

```text
FOR each stop, the furthest first
    WHILE there are pupils at this stop
        IF the bus is full THEN take the next bus
        put one pupil on the bus
NEXT stop
```

::: Think like a tester
? Bus with 40 seats, stops with 25, 20 and 10. What happens?
= Bus 1: 25 and 15 from the second stop, full. Bus 2: 5 and 10. Two buses, but the second stop is torn apart, with brothers and sisters in different buses
? Is that a bug?
= The program does what was written. The **rule** was not good enough. Ask the people who will ride the bus
:::

## Is it good? Three questions

1. **Correct**: does it give the right answer for every sensible input, also for none at all?
2. **Efficient**: what happens with ten times as many?
3. **Understandable**: could somebody else change it on Monday?

::: Ten times as many
? Plan A looks at each pupil once. Plan B compares each pupil with every other. How many steps for 100 and for 1000 pupils?
= A: 100 and 1000. B: about 100 × 100 = 10 000 and 1 000 000. Ten times the pupils, a hundred times the work
:::

## Who is left out?

A plan is made for people. Is the wheelchair in the table? The boy who lives in two houses? The family without a mobile phone? In the new technology learning area you are expected to think about this from the start and not at the end. An algorithm that forgets somebody does it every single day.

## At home

Is there something at your marae, club or church that needs a plan every time: tables for a hui, a roster for the kitchen, who fetches whom? Draw the structure diagram for it, and ask the person who has always done it from memory what is missing.

## Try it yourself

Choose one of the small boxes above and write it out so exactly that a classmate can do it with pencil and paper. Then give them a case that you did not think of.
