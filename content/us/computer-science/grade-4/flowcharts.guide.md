## A map of a program

A long text is hard to follow. A map is easier. A **flowchart** is a map of an algorithm: each step is a shape, and arrows show the way.

| Shape | Meaning | Remember |
| **oval** | start or end | round like a finish line banner |
| **rectangle** | do something | a plain box for plain work |
| **parallelogram** | input or output | leans, as if something is sliding in or out |
| **diamond** | a yes/no question | two corners, two ways out |

From an oval "Start" one arrow goes out. From a **diamond there are always two**, and each one has a word on it: Yes or No.

## Follow a chart with your finger

!chart Start ; /Input_number ; ?Is_number_>_10? => Double_it => Add_5 ; /Output_number ; End | Try it with 12 and with 4.

::: Two walks
? What comes out for 12? And for 4?
12: is 12 > 10? Yes. Double it: 24.
4: is 4 > 10? No. Add 5: 9.<!--wrong-->
= 24 and 9
:::

::: The edge
? And for 10?
10 is not greater than 10. So No.
= 15
:::

Notice that the two ways **meet again**. After that everybody goes the same way to the end.

## Watch the order of the boxes

Is there a box *before* the diamond? Then the number has changed before the question is asked!

!chart Start ; /Input_n ; n_=_n_+_3 ; ?Is_n_>_10? => Say_"big" => Say_"small" ; End | First add 3, then ask.

::: Input 8
? What does the program say?
Many say, "8 is not over 10, so small." But the box comes first: 8 + 3 = 11.
11 > 10 is true.
= big
:::

## An arrow that goes back

If an arrow leads back to an earlier place, you have a **loop**.

!chart Start ; Pick_up_a_toy ; loop Toys_left? => Pick_up_the_next_one ; Close_the_box ; End | As long as the answer is Yes, you go around again.

You leave the loop when the answer changes to No. If it can never change, you go around forever. Which question do you ask when you comb your hair? "Any knots left?"

## Draw one yourself

Take "crossing the street":

1. Write the steps in words: *stop, look left and right, a car is coming? wait and look again; no car? walk.*
2. Mark the **questions**. They become diamonds.
3. Mark **do** steps. They become rectangles.
4. Draw from top to bottom. Label Yes and No.
5. Test with two cases: one with a car and one without.

::: What is wrong with this one?
? A diamond contains the words "Brush your teeth."
Can you answer that with yes or no?
= No. It is something to do, so it needs a rectangle. A question would be "Are your teeth clean?"
:::

## Two charts, one job

There is often more than one good way. To find the largest of three numbers you can *compare each with each*, or *keep the best one so far* and compare it with the next one. With 3 numbers both are fine. With 1,000 numbers the second one is much shorter!

::: The best one so far
? Numbers: 7, 12, 9, 15, 3. Which ones does the "best so far" box hold, one after the other?
Start with 7. 12 is better. 9 is not. 15 is better. 3 is not.
= 7, 12, 15. After four comparisons you know that it is 15.
:::

## Checklist

- Exactly one *Start*, at least one *End*?
- Two arrows out of each diamond, with words on them?
- Can I get from every box to the end?
- Did I test **both** ways of each diamond?

Make a chart for "What shall I wear?" with two diamonds: *Is it raining?* and *Is it cold?* How many different ways to the end are there? *(Four.)*
