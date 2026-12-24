## The Bureau of a small town

The council asks Year 6: *"Can you invent something so that nobody forgets to put the right bin out?"* Red every week, yellow and green every other week, different in every street, and on public holidays a day later. Where do you start?

## 1 Whose problem is it? User stories

Before you solve anything, write down what people need, in **one** sentence each:

> As a **grandma without a smartphone** I want to **see which bin it is** so that **I don't have to ring anyone**.

> As a **bin truck driver** I want to **have all the bins on the right side** so that **I don't have to get out**.

::: Write one
? For a family that's often away
= For example: As a family on holiday we want to be reminded the evening before so that the neighbour can do it
:::

From these you get **design criteria**: big writing, works without the internet, right on public holidays. At the end you'll check your solution against them.

## 2 Break it up

Decomposition: *Which street? → Which day? → Which week, odd or even? → Public holiday? → Show the colour.* Five small problems, and each one can be solved by somebody else.

::: Which part can be done without any of the others?
= For example *Public holiday?* A list of dates is enough
:::

## 3 Leave things out

Abstraction: the **colour of the house**, the **name of the family**, what's **in** the bin: not needed. The **street** and the **date** are.

::: Needed or not?
? a) weekday b) weather c) number of people d) week number
= a) yes b) no c) no d) yes
:::

A map of the train lines does the same: the bends are gone, the order of the stations has stayed.

## 4 Where have I seen that before?

Pattern recognition: *every other week* is *odd or even*. You know that already: divide by 2, look at the remainder.

::: Week 27: yellow or green?
? Even weeks: green. Odd weeks: yellow.
27 is 2 × 13 and 1 left over
= odd, so yellow
:::

## 5 Write down the steps

!chart Start ; /Input_week ; Show_red ; ?Week_even? => Add_green => Add_yellow ; End | Red is always shown, then one of the two.

::: Test it with week 52
= red and green
:::

## 6 Is it any good?

Back to the criteria. *Can Grandma read it? Does it work without the internet? What about Christmas?* An app with a perfect algorithm that Grandma can't open has failed.

## Which tool was it?

::: Name them
? a) A recipe book uses *basic dough* for ten cakes. b) A stick figure stands for a person on a crossing sign. c) Four groups each build one part of a cubby house.
= a) pattern b) abstraction c) decomposition
:::

## Your commission

Find something at your school that annoys everybody (the queue at the tap, balls on the roof, noise in the corridor). Ask **three** different people, write three user stories and three criteria. Only then start on ideas. Which of your criteria contradict each other?
