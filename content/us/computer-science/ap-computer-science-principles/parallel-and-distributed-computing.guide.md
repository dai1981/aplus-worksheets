## Three kinds of computing

| | Who works? | Example |
| **sequential** | one, step by step | one cook makes five dishes |
| **parallel** | several processors in *one* computer at the same time | five cooks in one kitchen |
| **distributed** | several *computers* connected by a network | five kitchens in the city |

## Sequential time: just add

::: Five tasks
? 15, 25, 15, 30, 25 seconds, one after the other
= 110 seconds
:::

## Parallel time: whoever finishes last decides

::: Two processors, best distribution
? The same tasks. The goal: both as equal as possible, near 110 ÷ 2 = 55.
30 + 25 = 55, and 25 + 15 + 15 = 55
= 55 seconds. It cannot get any better.
:::

!cells P1: 30* 30* 30* 30* 30* 30* 25! 25! 25! 25! 25! / P2: 25* 25* 25* 25* 25* 15! 15! 15! 15~ 15~ 15~ noidx | Each square is 5 seconds.

**How to find the best distribution:** start with the *longest* task. Always give the next one to the processor that has less to do. Then check if swapping two tasks helps.

::: It does not always come out even
? 40, 40, 45, 60 on two processors
Sum 185, half of it 92.5
40 + 45 = 85 and 40 + 60 = 100; or 40 + 40 = 80 and 105
= 100 seconds. The best possible is not always half.
:::

**Two lower limits** that you can never go below:

1. the longest single task
2. the sum ÷ number of processors

## Speedup

**Speedup = sequential time ÷ parallel time**

::: Calculate it
? 110 s and 55 s; 185 s and 100 s
110 ÷ 55 = 2, 185 ÷ 100 = 1.85
= 2 and 1.85. It means "so many times as fast." If you get less than 1, you have divided the wrong way around.
:::

## If one task has to wait for another

::: Dependence
? A (20 s), B (30 s), C (25 s). C needs the result of A. Two processors.
P1: A, then C: 45 s. P2: B: 30 s.
= 45 seconds. A chain (A → C) can never be shared out. The longest chain is another lower limit.
:::

## Why 100 processors are not 100 times as fast

Nearly every program has a part that must run sequentially: reading the data, putting the results together.

::: More and more processors
? A program needs 10 s that cannot be shared, and 90 s that can. How long does it take with 1, 2, 10, 90 processors?
1: 100 s
2: 10 + 45 = 55 s
10: 10 + 9 = 19 s
90: 10 + 1 = 11 s
= Speedup about 1.8, 5.3, and 9.1. Even with a million processors the 10 seconds remain: more than 10 times is impossible.
:::

!graph 2 10 1:1 2:1.8 10:5.3 90:9.1 1000:9.9 | Number of processors and speedup. The curve gets flatter and flatter.

"With nine women you do not get a baby in one month." That is how programmers put it.

## Distributed computing

- **Solves problems that are too large** for a single computer (time *or* storage).
- A search engine shares each question among thousands of computers.
- In projects such as *Folding@home*, private people lend out the computing time that their PC does not need. Thus a "supercomputer" of living rooms comes into being.

| Advantage | Disadvantage |
| can be extended as needed | sending data takes time |
| goes on if one fails | some computers finish late, or never |
| uses cheap devices | it is harder to program and to test |

::: Parallel or distributed?
? (a) The graphics card calculates 2,000 pixels at the same time. (b) 500 universities examine telescope pictures, each one a part.
= (a) parallel, in one device. (b) distributed, over a network.
:::

## What is suitable?

::: Easy to share or not?
? (a) make 1,000 photos brighter (b) fold a paper airplane (c) count the votes of 300 polling places (d) baking: prepare the dough, let it rise, bake
= (a) and (c) very well: the parts have nothing to do with each other. (b) and (d) hardly: each step needs the one before.
:::

**Exam tip:** always draw the bars. A small drawing with two rows takes ten seconds and prevents the most common error: simply dividing the sum by 2.

**Experiment:** sort a shuffled deck of cards alone. Take the time. Then in a team of four: each one sorts a suit. What is your speedup? It will surely be under 4. Which part of the work could not be shared?
