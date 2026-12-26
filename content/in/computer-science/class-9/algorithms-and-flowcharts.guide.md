## The recipe your grandmother never measured

Ask an elder at home how to make sambar and you may hear “put enough tamarind” or “cook till it is done”. A person can work with that. A computer cannot. It needs to know how much, how long and what to test. An **algorithm** is a method written so exactly that somebody who has never done the job, or a machine that understands nothing, gets the right result.

A method deserves the name only if it passes five tests.

| Test | Question to ask | It fails when |
| Input | What must be given? | the recipe never says for how many people |
| Output | What comes out? | nothing is shown at the end |
| Definite | Is each step clear? | a step says “add enough salt” |
| Finite | Does it stop? | “stir until you feel like it” |
| Effective | Can each step really be done? | “find the largest number there is” |

## Four shapes and an arrow

A flowchart is the same method as a drawing. An oval starts and ends it. A parallelogram takes something in or shows something. A rectangle works something out or stores it. A diamond asks a question, and it is the only shape with two ways out.

!chart Start ; /Input_km ; fare_=_30 ; ?km_>_2 => fare_=_30_+_(km_-_2)_*_15 => fare_stays_30 ; /Output_fare ; End | An auto-rickshaw fare: ₹30 covers the first 2 km, and each further km costs ₹15. The figures are examples; every city fixes its own.

Take a ride of 6 km. The box sets the fare to 30. The diamond asks whether 6 is more than 2. Yes, so the fare becomes 30 + 4 × 15 = 90. Now take 2 km. The answer is No, the fare stays as it was and the output is 30.

The value 2 is the interesting one, because it sits exactly on the edge. Whenever you see a diamond, test one number below the edge, one above it and the edge itself.

## Dry run: be the computer, on paper

A **dry run** means that you carry out the steps with a pencil and write every change in a table. Nothing is guessed and nothing is done “in the head”.

Here is a method for adding the digits of a number. MOD means the remainder after division.

1. Input n. Set total to 0.
2. While n is more than 0: add n MOD 10 to total, then drop the last digit of n.
3. Output total.

| n at the start of the round | n MOD 10 | total after the round |
| 472 | 2 | 2 |
| 47 | 7 | 9 |
| 4 | 4 | 13 |
| 0 | the loop ends | 13 |

::: Which numbers pass through the diamond?
? In the digit method above, how many times is the question “Is n more than 0?” asked for the input 472?
It is asked for 472, for 47 and for 4, and each time the answer is Yes.
It is asked once more for 0, and that answer is No.
= 4 times, one more than the number of rounds
:::

That last question is easy to forget. A loop with three rounds has four tests, because somebody must notice that it is time to stop.

## Three building blocks are enough

| Block | In life | In a flowchart |
| Sequence | wash the rice, then soak it | boxes one under another |
| Selection | if the train is late, take the bus | a diamond with two different paths |
| Iteration | roll rotis until the dough is finished | an arrow that goes back up |

A question with a diamond does not always show selection. Follow the arrows. If one of them returns to an earlier point, the diamond is guarding a loop.

## Where marks are lost

- **The process box is skipped.** The chart says “x = x × 4”, but the reader takes the input itself to the diamond. Change the value first, then ask.
- **The edge is misread.** “x > 26” is false for 26. “x ≥ 26” is true for 26. One small line under the sign changes the answer.
- **The chart has a dead end.** Every path from a diamond has to reach End.
- **The output comes too early.** A total printed inside the loop appears once in every round.

::: Two charts, one job
? Chart P asks “mark ≥ 33?” and shows “pass” for Yes. Chart Q asks “mark < 33?”. What must Q show for Yes so that both give the same result?
Yes in Q means that the mark is below 33.
P sends such a mark along its No path, which shows “not yet”.
= “not yet”: the question is turned round, so the two outputs change places
:::

## How this helps in school

The Class IX paper in Computer Applications (165) asks about computers, cyber safety and office tools, so drawing flowcharts is extra work here. It pays off later: the Class XI Computer Science syllabus (083) begins its programming unit with exactly this, namely analysing a problem, writing the algorithm, drawing the flowchart and testing by hand.

## Try it at the kitchen counter

Write the steps for making one glass of lemon water, on slips of paper. Give the slips to somebody at home and ask them to do only what is written. If the lemon goes in uncut, or the glass is never fetched, you have found your first bug. Repair the slip, not the person.
