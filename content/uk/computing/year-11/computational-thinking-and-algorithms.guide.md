## An examiner has a dream

He dreams of an answer that does not say: *"Abstraction means removing unnecessary detail."* Everybody writes that, and for that alone there is one mark. The others are for **your example from the question**.

::: Compare
? *A programmer is writing a game about driving a bus in London. Explain how she uses abstraction.*
a) "She removes unnecessary details."
b) "She leaves out details that don’t matter for driving, such as what the passengers are wearing or what is in the shop windows, and concentrates on road, traffic lights and stops, so the program becomes simpler to write."
= b. What has been *left out*, what has been *kept*, and what is the *good* of it
:::

## Input – process – output: a table for every task

> *A leisure centre charges £4.50 for swimming. Children pay half. With a membership card there is 20% off. The program shows the price.*

| Input | Process | Output |
| age or "child?" | halve the price if a child | the price |
| membership card? | take 20% off | |

::: Test your plan with a number
? A child with a card
4.50 ÷ 2 = 2.25
2.25 × 0.8 = 1.80
= £1.80. A plan that you can’t calculate with isn’t finished yet
:::

::: What is missing from the question?
= Does the discount also apply to children? What counts as a child? Good programmers ask. In the exam: write down your **assumption**
:::

## Structure diagram: from big to small

!tree Exam_app(Questions(Load,Show),Answers(Read,Check),Results(Total,Save)) | Each box is a task for one subprogram

::: What does a structure diagram *not* show?
= The order, or how often something is done. For that you have a flowchart or pseudocode
:::

::: Why take it apart at all? Three advantages
= Small parts are easier to write and to test. Several people can work at once. Parts can be used again, for instance *Read answer* in the next quiz
:::

## Flowcharts: do you know the shapes?

!chart Start ; /Input_speed ; ?speed_>_30 => Output_"Slow_down" => Output_"Thank_you" ; End | Rounded: start and end. Slanted: input. Diamond: a question. When you draw it, slant the two outputs as well.

- Rectangle: a calculation
- Rectangle with double sides: a subprogram
- From a **diamond** exactly two arrows go out, with *yes* and *no*

::: Find the slip
? In a loop the arrow leads back to the box "count = 0".
= Then it is set back to 0 every time, and never ends. The arrow must go to *after* it, to the question
:::

## Pseudocode or the exam language: what is allowed?

If it says "pseudocode or a flowchart", then nobody counts semicolons. It must be **clear** and **unambiguous**. If it says "OCR Exam Reference Language or a high-level programming language", then structure counts: no plain English sentences.

::: Too vague
? "Loop through the list and find the biggest." Make steps out of it.
```text
biggest = list[0]
for i = 1 to list.length - 1
    if list[i] > biggest then
        biggest = list[i]
    endif
next i
print(biggest)
```
= Every line now says *one* thing that could be done by somebody without thinking
:::

## Algorithmic thinking: hang it on what you know

| The question says … | You take … |
| "how many" | count = count + 1 |
| "total", "average" | total = total + x |
| "largest", "smallest" | best = the first; compare |
| "until valid" | while with a condition |
| "for each" | for |
| "is it in there?" | linear search with found = False |

::: Which two do you need?
? *"Read in 30 heights. Give the average and the tallest."*
= Total (then ÷ 30) and largest, both in the same loop
:::

::: Eight minutes, six marks
? *A vending machine takes coins until at least £1.20 is in, and then gives change.* Plan it.
= total = 0 → while total < 1.20: input coin, add → change = total − 1.20 → output change. Six things to be found: start value, loop, condition, input *within* it, adding, output
:::
