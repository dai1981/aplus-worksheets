## Can the outdoor rink open tonight?

In many Ontario towns, volunteers flood a park to make a rink. Every winter evening they have to decide: open or closed? That small decision is a good place to practise the three habits of computational thinking.

| Habit | The question it asks | At the rink |
| Abstraction | What can I ignore? | Ignore the colour of the boards. Keep ice thickness, temperature and light. |
| Decomposition | What are the smaller jobs? | Check the ice. Check the weather. Tell people. |
| Algorithmic thinking | What are the exact steps? | “If the ice is under 10 cm, stay closed.” |

People often say *simplify* for all three. Abstraction **leaves things out**. Decomposition **keeps everything** but cuts it into parts. That is the difference to look for in a quiz.

## Take the job apart

!tree Open?(Ice(Depth,Cracks),Sky(Cold,Dark),News(Sign,Web)) | Each box is small enough to give to one person or to one function in a program.

Stop splitting when a part can be done without asking another question. “Check the sky” is still vague. “Read the temperature” isn’t.

::: Input, process or output?
? The program asks for the ice thickness, compares it with 10 and shows OPEN or CLOSED.
Input: the thickness goes **in**
Process: the comparison happens **inside**
Output: the word on the sign comes **out**
= One of each
:::

A number is not an input or an output by nature. The wind chill is an *output* of a weather program and an *input* for the rink program.

## Draw it before you code it

!chart Start ; /Input_ice_in_cm ; ?ice_≥_10 => Print_OPEN => Print_CLOSED ; End | A diamond asks a yes or no question. A slanted box takes something in or shows something.

| Shape | Meaning |
| rounded box | start or end |
| slanted box | input or output |
| rectangle | do something |
| diamond | a decision with two ways out |

The same plan in Python:

```py
# input: 12
ice = float(input("Ice in cm: "))
if ice >= 10:
    print("OPEN")
else:
    print("CLOSED")
---
OPEN
```

What about exactly 10 cm? The flowchart says ≥, so the rink opens. If you write > by mistake, it stays closed. Always try the value **on** the line.

## Three plans that look fine and aren’t

- **A step nobody can follow.** “Wait until the ice is good.” Good for whom? Replace it with a number.
- **A missing way out.** A diamond with only a *yes* arrow leaves the program stuck when the answer is no.
- **The right steps in the wrong order.** If you flood the ice and then clear the snow, you freeze the snow into it.

## Whose problem is it?

ICD2O asks you to think about the people who will use a program, not only about the code. For the rink there are at least three groups:

| Who | What they need |
| a family with small children | a clear answer before they put on six pairs of skates |
| a volunteer with cold hands | large buttons and few of them |
| someone who is blind | the word OPEN, not only a green light |

Ask one of them to try your plan on paper. If they stop to ask a question, that step isn’t finished.

## Try it: ten minutes, no computer

1. Write instructions for tying a skate. Swap with a partner.
2. Follow your partner’s steps **exactly**, like a machine. No guessing.
3. Mark each place where you had to guess. Those are the bugs.
4. Rewrite only those lines and test again.

That is what programmers do all day: plan, test, find the unclear step, repair it.
