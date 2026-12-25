## A lucky mistake

Somebody once simplified 16 over 64 by crossing out the two sixes. What was left was 1 over 4, and that is right! It works for 19 over 95 as well. It is still nonsense: try the same trick with 13 over 34 and you get 1 over 4, which is badly wrong.

Algebraic fractions tempt you into the same trick with letters. Look at this one:

{x + 6//6}

Many people strike out the sixes and write x. Test it with x = 6. The true value is 12 over 6, or 2. Their answer says 6. **A number test takes five seconds and catches almost every bad cancel.**

## Terms are glued, factors are loose

Things joined by + or − are **terms**. They are glued together and must move as one block. Things joined by multiplication are **factors**, and a factor on top may be paired off with the same factor below, because anything divided by itself is 1.

| Fraction | Is there a common factor? | Result |
| {6x//9} | yes, 3 | {2x//3} |
| {x + 4//4} | no, the 4 is only a term | cannot be simplified |
| {4x + 12//4} | yes, since the top is 4(x + 3) | x + 3 |
| {x^2 − 9//x − 3} | yes, since the top is (x + 3)(x − 3) | x + 3 |

The last row shows why factorising comes first. It is not an extra chore: it is how you turn glued terms into loose factors.

::: Simplify by factorising
? Simplify {x^2 + 2x − 15//x^2 − 9}.
Top: two numbers that multiply to −15 and add to 2 are 5 and −3, so (x + 5)(x − 3).
Bottom: difference of two squares, (x + 3)(x − 3).
The factor (x − 3) is on both levels, so pair it off.
Test with x = 4: top 9, bottom 7. The answer below also gives nine sevenths.
= {x + 5//x + 3}
:::

## The bracket you forgot to draw

Adding and subtracting is where marks are lost at Junior Cycle, and nearly always for one reason. The line in a fraction works like an invisible bracket around the whole top. When you subtract, that bracket has to be written down.

::: Subtract with care
? Write {x + 1//2} − {x − 4//3} as a single fraction.
The lowest common denominator is 6.
First top is multiplied by 3, second top by 2: 3(x + 1) − 2(x − 4)
Multiply out: 3x + 3 − 2x + 8. Notice the + 8.
= {x + 11//6}
:::

If you wrote − 8 at the end instead of + 8, you are in good company. Minus two times minus four is plus eight. Try x = 4 in the question: two and a half take away nothing is 2.5, and 15 over 6 agrees.

## Letters below the line

When the denominators are different brackets, the common denominator is simply their product.

::: Two paddles on the Shannon
? A canoeist paddles at x km/h in still water. The river flows at 1 km/h. She goes 6 km downstream and 6 km back. Write the total time as one fraction.
Downstream her speed is x + 1 and upstream it is x − 1.
Time is distance over speed: {6//x + 1} + {6//x − 1}
Common denominator (x + 1)(x − 1). Top: 6(x − 1) + 6(x + 1) = 12x
= {12x//x^2 − 1} hours
:::

Put x = 5 and the trip takes 60 over 24, which is 2.5 hours. In a lake, with no flow, the same 12 km would take 2.4 hours. So the current never cancels out: what you gain going down is less than what you lose coming back. The algebra shows it for every x at once, because dividing 12x by x^2 − 1 always gives more than dividing 12x by x^2.

Leave the bottom factorised or as a neat product. Nobody is asking you to expand it, and a factorised bottom shows at once which x values are forbidden. Here x cannot be 1: at that speed she would paddle upstream for ever and stay where she was.

## Order of work

!flow Factorise every top and bottom ; Cancel matching factors ; Make one bottom, then add or subtract ; Test with a number

## Check yourself

1. Simplify {x^2 + 5x//x^2 − 25}.
2. Write {x − 1//4} − {x − 3//6} as one fraction.
3. Ronan says {x + 10//x + 5} is 2. Find one value of x where he is right and one where he is wrong.

*Answers: 1. x over (x − 5). 2. (x + 3) over 12. 3. Only x = 0 gives 2; for example x = 5 gives one and a half.*
