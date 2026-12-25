## Four darts, four stories

Throw four darts at a board. Where they land tells you two different things: how close they are **to the middle**, and how close they are **to each other**.

!draw 460 250 ; o 70 80 50 W+K ; o 70 80 26 F+K ; o 70 80 7 R ; o 66 76 5 B ; o 76 78 5 B ; o 72 86 5 B ; o 62 84 5 B ; o 185 80 50 W+K ; o 185 80 26 F+K ; o 185 80 7 R ; o 216 52 5 B ; o 222 58 5 B ; o 212 60 5 B ; o 218 46 5 B ; o 300 80 50 W+K ; o 300 80 26 F+K ; o 300 80 7 R ; o 278 64 5 B ; o 322 68 5 B ; o 306 108 5 B ; o 286 98 5 B ; o 410 80 45 W+K ; o 410 80 24 F+K ; o 410 80 7 R ; o 440 60 5 B ; o 432 108 5 B ; o 444 88 5 B ; o 414 118 5 B ; t 70 156 "accurate" 14 ; t 70 176 "precise" 14 ; t 185 156 "not accurate" 14 ; t 185 176 "precise" 14 ; t 300 156 "accurate (mean)" 14 ; t 300 176 "not precise" 14 ; t 410 156 "neither" 14 | The red dot is the true value. The blue dots are your results.

- **Accurate**: close to the true value.
- **Precise**: close together.

The second one is the sneaky one. Everything looks so tidy, and it is all wrong.

::: Judge it
? A bag of rice weighs exactly 500 g. Kiri measures 512, 511, 512, 513 g. What do you say?
Close together: yes, within 2 g
Close to 500: no, all about 12 g too high
= Precise, but not accurate
:::

## Two kinds of error

| | Random error | Systematic error |
| What happens | sometimes too high, sometimes too low | always the same way |
| Looks like | scattered points | all points shifted |
| Causes | reaction time, wind, reading a wobbling needle | scale not at zero, thermometer 2 °C off |
| **Repeat and take the mean?** | helps | **does not help at all** |
| What helps | more repeats, a better method | check the zero, use another tool |

Kiri's scale: perhaps the bowl was still on it. A thousand repeats would not save her. Pressing *tare* would.

::: Correct the lot
? A thermometer reads 2 °C in melting ice. It then reads 37 °C in warm water. What is the true temperature?
Melting ice is 0 °C, so it reads 2 too high
37 − 2 = 35
= 35 °C
:::

*Not an error at all:* a mistake such as writing 71 instead of 17. Just do it again.

## Valid: did you test what you wanted to test?

A Whangārei class asks, "Does salt water rust nails faster than fresh water?"

Group 1 uses *new* nails in the fresh water and *used* nails in the salt water. They measure perfectly. But the test is not **valid**. Two things changed.

- **Valid** = it answers the question (only one independent variable).
- **Reliable** = do it again and you get much the same.

## The control: "What if I do nothing?"

You give a plant "magic growth powder" and it grows 6 cm. Wow? Only if a plant *without* powder grows less. That second plant is the **control**. No control, no conclusion.

## Dangers have pictures

Before you open any bottle, read its label. The red diamonds mean the same in New Zealand, Japan and Brazil.

| Picture | Means | So I … |
| flame | catches fire easily | keep it away from burners |
| flame over a circle | helps other things to burn | keep it away from fuel |
| liquid eating a hand | corrosive | wear gloves and goggles |
| skull | poisonous, even a little | leave it to the teacher |
| exclamation mark | irritant or harmful | wear goggles, wash hands |

In a plan you write three things: *what could go wrong, how bad, what I do about it.*

## Plot it, then look with your eyes half shut

A toy car runs down a ramp.

!trend 0 50 250 10cm:52 20cm:101 30cm:148 40cm:96 50cm:243 | Ramp height and distance rolled (cm). One point does not belong.

Everybody sees it: at 40 cm something went wrong. About 195 would fit. What now?

1. Look in the notes. Did the car hit something?
2. Do that height *again*.
3. If the new result fits, leave the odd one out of the mean and say so.

Never rub it out. Sometimes the odd point is the discovery! In 1928 Alexander Fleming could have thrown away a mouldy dish. He looked closer, and found penicillin.

## How many decimal places?

A calculator says the mean is 4.366 666 7 s. You timed with a thumb on a stopwatch. Nobody's thumb is that good. Give the mean with the same number of decimal places as your readings, here 4.4 s.

More digits do not make a result better. They only pretend.

## A small investigation, from start to end

**Question.** How does the length of a pendulum change the time for ten swings?

| Length (cm) | Try 1 (s) | Try 2 (s) | Try 3 (s) | Mean (s) |
| 25 | 10.1 | 9.9 | 10.0 | 10.0 |
| 50 | 14.3 | 14.1 | 14.2 | 14.2 |
| 100 | 20.0 | 20.2 | 20.1 | 20.1 |

**Pattern.** Longer means slower. *But* twice as long is not twice the time. Four times as long is (10.0 → 20.1).

**Why ten swings and not one?** A reaction error of 0.2 s is shared by ten swings. That is only 0.02 s for each.

**Evaluate.** The three tries agree within 0.2 s, so it is reliable. Only three lengths, so the shape of the curve is not certain. Next time: 10, 25, 50, 75, 100, 150 cm.

## Who checks the scientists?

Other scientists do. Before a paper is published, people who had nothing to do with it look for holes: **peer review**. Then others try to repeat it. When you read a claim online, ask the same things: Who measured? How many? Compared with what? Who paid?

## Easy to mix up

- **Accurate / precise**: *a*ccurate = *a*t the target.
- **"We repeated it, so it is right."** Not if the scale was off.
- **"The prediction was wrong, so the experiment failed."** No. It told you something.

## For families

Compare three clocks, two scales or two thermometers at home. Which is right? How could you find out without a better one? (Ideas: 1 litre of water has a mass of 1 kg. Melting ice is at 0 °C.) That is exactly how tools in labs are checked.
