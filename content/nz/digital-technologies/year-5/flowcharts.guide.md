## Is this feijoa ready?

Koro never picks feijoas from the tree. "Wait," he says. "They tell you when they are ready. They fall." Then he presses them with his thumb. This is his algorithm, as a picture:

!chart Start ; Pick_it_up_from_the_grass ; ?Is_it_soft? => Eat_it => Leave_it_in_the_bowl ; End | Koro's rule

A flowchart shows at one glance what a long sentence hides: where there is a **choice**.

## Four shapes

| Shape | Job | Example |
| rounded | start and stop | Start |
| slanted | something goes in or out | read the thermometer |
| rectangle | do something | add 1 |
| diamond | ask something | is it over 20? |

::: Which shape?
? *Turn off the oven.* / *Is it brown?* / *Say "Kai's ready!"*
= Rectangle. Diamond. Slanted, because it is an output
:::

A diamond always has **two ways out**, and each of them has a name: Yes and No. A diamond with one way out has forgotten something.

## Follow it with your finger

::: Take 17 through
? *Start → input a number → is it more than 20? Yes: say "hot". No: is it more than 12? Yes: say "nice". No: say "brrr".* Put in 17.
= More than 20? No. More than 12? Yes: "nice"
? Now 20. And 12.
= 20 is not more than 20, so on to the second question: "nice". 12 is not more than 12: "brrr"
:::

Always try the numbers that stand **in** the diamonds. That is where flowcharts go wrong.

## The order of the questions

::: Swap them
? Somebody asks *more than 12?* first and *more than 20?* only on the No side. What does it say at 28 degrees?
= "Nice". 28 is more than 12, so it never gets as far as the question about hot. The word "hot" can never come out
:::

When you ask with *more than*, begin with the biggest number.

## An arrow that goes back

An arrow may run back up. Then you have a loop: *take a feijoa → is the bucket full? No: take a feijoa. Yes: carry it in.*

::: The trap
? What happens if there are not enough feijoas to fill the bucket?
= You go round for ever, looking on empty grass. It needs a second question: *are there any left?*
:::

## Draw one that somebody can use

Write a flowchart for lending a book from your shelf. Start with what the other person wants, not with what you have to do. Test it on somebody who does not know your room.

## For families

Ask a grown-up who knows something by heart: when the bread is done, when the tide is right for fishing, whether the washing can go out. Turn it into a flowchart together. They will be surprised by how many questions they ask without noticing.
