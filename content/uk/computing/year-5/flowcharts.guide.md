## Why Harry got wet

Harry’s mum leaves a note: *"If it looks like rain take your coat unless it’s the red one that’s in the wash then take the umbrella but not if it’s windy."* Harry reads it three times. Then he goes without anything.

A long sentence is a tangle. A flowchart is a path.

!chart Start ; ?Rain? => Take_your_coat => Leave_it_here ; Go_to_school ; End | One question at a time.

## Four shapes: why not just boxes?

Because then you see from afar what is going on, just as you recognise a stop sign by its eight corners, even when it is covered in snow.

| Shape | Think of | Job |
| oval | a racetrack: start and finish | start, end |
| parallelogram | a door pushed open: something comes in or goes out | input, output |
| rectangle | a brick: solid work | do something |
| diamond | a fork in the road | a question: yes or no |

::: Which shape?
? a) *Ask for the player’s name* b) *Is the score more than 50?* c) *Add 1 to lives* d) *Show "Game over"*
= a) parallelogram b) diamond c) rectangle d) parallelogram
:::

**Check:** from a rectangle there comes *one* arrow. From a diamond there come *two*, and both must have a label.

## Follow the arrows

!chart Start ; /Input_n ; ?n_<_10? => Double_it => Take_away_10 ; /Output_n ; End | Send some numbers through.

::: Three numbers go in
? 7, 10 and 25
7 < 10 yes: 7 × 2 = 14
10 < 10 no: 10 − 10 = 0 <!--wrong-->
25 < 10 no: 25 − 10 = 15 <!--wrong-->
= 14, 0 and 15
:::

::: Backwards!
? 6 comes out. What can have gone in?
double: 3 × 2 = 6, and 3 < 10 is right
take away 10: 16 − 10 = 6, and 16 is not less than 10
= 3 or 16. There are two answers
:::

## Arrows that go back: a loop

!chart Start ; Set_plates_to_30 ; loop plates_>_0? => Wash_one,_take_1_away ; Put_the_kettle_on ; End | As long as the answer is yes, it goes round.

::: What if …?
? a) … *take 1 away* is forgotten? b) … there are 0 plates at the start?
= a) It never ends: the number stays 30. b) The answer is no at once, and nothing is washed. That is right!
:::

## Draw your own: 4 steps

1. Write the steps as a **list**.
2. Underline everything that is a **question**.
3. Draw Start at the top, and go **downwards**.
4. Send three test cases through with your finger.

::: From list to chart
? *Crossing the road: Stop. Look and listen. Is something coming? Then look again. If not, cross.*
= Start → Stop → Look and listen → diamond *Something coming?* – Yes: back to *Look and listen* – No: Cross → End
:::

## Common hiccups

::: Find the mistake
? a) A diamond with the question *What colour is it?* b) A diamond with one arrow only. c) An arrow that ends in nothing.
= a) It cannot be answered with yes or no. Better: *Is it red?* b) What happens if the answer is no? c) Every path must lead to the end
:::

## Where grown-ups use them

A nurse on the phone line NHS 111, a helper at the ticket office, a pilot when a red light comes on: they all follow charts like these. When things get hectic, it is good if somebody did the thinking beforehand, in peace.
