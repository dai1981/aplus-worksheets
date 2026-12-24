## Bug doctor's surgery

*Next patient, please!* A program comes in. "What's wrong with you?" "I'm supposed to go to the sandpit, but I always end up in the bushes." The bug doctor has a good recipe, and she always does it in the same order:

!cycle guess ; run ; compare ; fix | Guess what should happen. Run it. Is it the same? Fix one thing, and go round again.

## Patient 1

The robot is to go right, right, up, up. The program is → ← ↑ ↑.

| Step | Should be | Is | |
| 1 | → | → | well |
| 2 | → | ← | **here!** |
| 3 | ↑ | ↑ | well |

::: Give it medicine
= Change step 2 to →. Then run it again from the start
:::

## Patient 2

```blocks
repeat 3
  forward 1
turn right
| It should walk a square, but it goes in one straight line and turns once.
```

::: Diagnosis?
? Which block is in the wrong place? And is 3 right for a square?
= *turn right* has to go **inside** the repeat. And a square has 4 sides: *repeat 4*. **Two** bugs! Fix one, run, then fix the other
:::

## Patient 3 isn't ill at all

*"I want to buy bread and I'm always at the beach!"* The program goes to the beach perfectly well. It does what it's told, but it was **told the wrong thing**.

::: What needs changing?
= Not a step but the plan. First know exactly where you want to go
:::

## The first wrong step

If step 2 is wrong, steps 3, 4 and 5 look wrong as well. They aren't guilty! So always look for the **first** one.

::: Guilty or not?
? Planned: ↑ ↑ → →. Done: ↑ ← → →. The robot's in the wrong place after steps 2, 3 and 4.
= Only step 2 is guilty
:::

## What the doctor says to the children

- "Bugs aren't stupid. They're clues."
- "Read it aloud to somebody. You'll often hear it yourself."
- "Write down what you've changed."

## Open your own surgery

Each of you writes a short program for moving a counter on squared paper, and hides exactly **one** bug in it. Write on the ticket: *What should happen?* and *What does happen?* Then swap patients. A doctor who gets a program without a ticket has to send it back.
