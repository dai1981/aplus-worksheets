## A robot does not know what you mean

Tell your little brother: *“Lay the table.”* He knows what you mean. A robot would ask: which table? What is laying? With how many plates? It does **exactly** what is written, no more and no less. A list of steps that is so exact that nothing has to be guessed is an **algorithm**.

::: Exact enough?
? “Drive a little forward and then turn off.”
How far is a little? Left or right, by how much?
= Better: *Drive 30 cm forward. Turn right by 90 degrees.*
:::

## Four shapes, one language

A **flowchart** draws the algorithm. Anybody can read it, whether they speak isiXhosa, Afrikaans or Portuguese.

| Shape | Job | Example |
| oval | start, end | START |
| parallelogram | something comes in or goes out | read the distance |
| rectangle | something is done | motors on |
| diamond | a question with yes or no | wall closer than 20 cm? |

!chart Start ; /read_distance ; ?closer_than_20_cm? => stop => drive_on ; End | The brain of a robot that does not bump into things

In a real robot an arrow runs from the bottom back to the top. It asks the same question many times a second.

## Following the arrows

Put your finger on START. Do *only* what is written in the shape, then go along the arrow. At a diamond answer the question with the number you have. Do not jump ahead, even if you can guess the end.

::: With your finger
? A flowchart: read *t*; is t > 30? yes: “fan on”; no: is t < 10? yes: “heater on”; no: “do nothing”. What comes out for t = 30?
Is 30 more than 30? No, it is equal. Is it less than 10? No.
= “do nothing”
:::

The border value is the best test of all. That is where most mistakes hide.

## The order can cost you your breakfast

Pour the milk, take out the bowl: too bad. In an algorithm the **sequence** counts. In the questions with the four steps look for the pair that *must* follow each other: you can only cover the seed with soil when it is in the hole.

::: Which step must be first?
? switch on – screw in the bulb – switch off the power – take out the old bulb
= switch off the power
:::

## Boxes with numbers

Many questions work with **variables**: *total ← total + n*. Read it from the right: take the old total, add n, put it back into the same box. Keep a small table beside you with a column for each box and cross out the old number.

::: What is in the box?
? x ← 3; x ← x × 2; x ← x + 1
3, then 6, then 7
= 7
:::

## From paper to blocks and on to text

In Grade 7 you move from coloured blocks (as in Scratch) to typed lines. The flowchart stays the same. Whoever has a clean drawing makes fewer typing mistakes, because he already knows *what* he wants to say.

```blocks
when green flag clicked
forever
  if <(distance) < (20)>
    stop motors
  else
    move forward
```

## When it goes wrong

It *will* go wrong. The word for it is **debugging**. Do not say “It does not work”. Say: *What should have happened? What did happen? At which shape did they part?*

## The human robot

One of you is the robot, blindfolded, another the programmer. Lay out a course in the classroom with two chairs. The programmer writes the whole program **first**: *F3, R, F2, L …* Only then does the robot start walking, and the programmer must keep quiet. Did it hit a chair? Correct *one* line, start again from the beginning. Count how many attempts you need. A team of real engineers would be glad of three.
