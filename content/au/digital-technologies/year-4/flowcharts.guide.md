## What to do when you find a snake

On the wall of the school hall in the country there's a chart. Nobody reads a long text when there's a snake lying on the path. But everybody can follow **arrows**.

!chart Start ; See_a_snake ; ?Is_anyone_bitten? => Call_000,_keep_still => Stand_still,_step_back ; Tell_a_teacher ; End | One question, two ways, and they come together again.

::: Follow it
? You see a snake. Nobody's been bitten.
= Stand still, step back · tell a teacher · end
:::

## Each shape has a meaning

| Shape | Means | Snake chart |
| oval | start, end | Start |
| slanted box | something comes in or goes out | (in a computer: *Input age*) |
| rectangle | do something | Tell a teacher |
| diamond | question with yes and no | Is anyone bitten? |

::: Which shape?
? a) *Add 5 to the total* b) *Is the total > 50?* c) *Print the total*
= a) rectangle b) diamond c) slanted box
:::

## Exactly two arrows

Out of a diamond come **two** arrows, and on them it says *Yes* and *No*. One arrow too few, and somebody will be stuck. Out of a rectangle comes only **one**.

::: What's wrong?
? A diamond says *What colour is the snake?*
= That isn't a yes/no question. Better: *Is it brown?* (In fact: don't get close enough to find out!)
:::

## An arrow that goes back

!chart Start ; count_=_0 ; loop count_<_3 => Throw,_then_count_+_1 ; End | As long as the answer is yes, go round again.

::: How many balls?
? count: 0, 1, 2, and at 3 the answer's no.
= 3 balls
:::

::: And if *count + 1* was missing?
= count would stay 0 for ever, and you'd throw until you dropped
:::

## Follow with numbers

*Input n → n × 2 → is it > 10? → Yes: print "big" / No: print "small"*

::: Three tests
? n = 4, 5, 6
8, 10, 12
= small, small (10 isn't **more** than 10), big. First do the sum, then ask
:::

## From a story to a chart

1. Write the steps on sticky notes. 2. Turn every note with *if* into a diamond (turn the paper round by a corner!). 3. Lay them out, and only then draw arrows. 4. Walk through it twice: once with every *yes*, once with every *no*.

## A chart for the wall

Make one for something people really need at your school: a lost jumper, a nosebleed, *what to do on a wet-weather day*. At least one diamond. Then the test: give it to a Year 1 child or a visitor. If they come back with a question, there's an arrow or a word missing.
