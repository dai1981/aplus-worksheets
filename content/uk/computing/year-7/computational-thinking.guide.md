## How do you get 180 children to the seaside?

Year 7 is going to Scarborough. If you try to think of everything at once your head begins to spin. Let us use it to try out the four tools.

!tree Trip(Coaches,Food(Diet,Water),Safety(Groups,Nurse)) | **Decomposition**: a big problem becomes many small ones.

Now four people can work at the same time. And "How many coaches?" is a question you can answer!

::: One small piece
? 180 children, 18 adults, 53 seats in a coach.
180 + 18 = 198
198 ÷ 53 is about 3.7
= 4 coaches
:::

## Abstraction: what does not matter?

For the coach question you don’t need to know what the children are called, how tall they are, or whether they like ketchup. For the *food* question you need the allergies, but not the number of seats.

Abstraction does not mean "leave out as much as you can". It means: **leave out what does not matter for THIS question.**

::: What do you keep?
? A map of your school. a) for visitors b) for the person who cleans the windows c) for the fire brigade
= a) entrance, office, toilets b) every window and its height c) exits, stairs, gas and water taps. Three maps of one building!
:::

::: An abstraction that goes too far
? An app says: "Leeds to York: 25 miles, that’s 25 minutes at 60 miles an hour." What was left out that did matter?
= Traffic, bends, speed limits, traffic lights
:::

## Pattern recognition: haven’t we met before?

::: Three problems, one skeleton
? a) Which of these phones is the cheapest? b) Who ran fastest? c) On which day was it coldest?
= All three look for the **smallest** in a list. If you can solve one, you can solve them all
:::

::: Find the rule
? A row of tables in the canteen: 1 table seats 6. Two tables pushed together seat 10, three seat 14. How many seat 12 tables?
each further table brings 4
6 + 11 × 4 = 50
= 50. In short: 4 × tables + 2
:::

You didn’t have to draw 12 tables. That is what patterns are for.

## Algorithmic thinking: so that a stranger can do it

> 1 Sort the list of names by form. /
> 2 Fill coach 1 with 7A and 7B. If there are seats left, go on with 7C. /
> 3 For every coach: count when getting on, count again before setting off. /
> 4 If the two numbers are not the same, do not set off.

Steps 2 and 3 have a loop in them, 4 has a condition. You see: this is almost a program, though nobody has touched a computer.

## Which tool is it?

::: Decide
? a) In a weather game rain is just a number from 0 to 3. b) A firm of removers makes a list for each room. c) "That’s just like last week’s exercise with the triangles!" d) A recipe with numbered steps.
= a) abstraction b) decomposition c) pattern recognition d) algorithmic thinking
:::

::: One that is often mixed up
? "I split the game into menu, level and score, and ignore the sound for now." Which two?
= Splitting: decomposition. Ignoring the sound: abstraction
:::

## A model is a machine for "What if?"

A computer model of a queue at the canteen needs only three numbers: how many pupils come per minute, how many are served per minute, and how many are already waiting.

::: Run the model
? 12 come per minute, 9 are served. The queue begins empty. How long is it after 10 minutes? And with a second till, 18 per minute?
(12 − 9) × 10 = 30
= 30 pupils. With two tills no queue builds up at all
:::

::: Test the model
? What does this model get wrong?
= They don’t come evenly: when the bell rings, all of them come at once. Every model is wrong somewhere. The question is whether it is good enough for what you want to find out
:::
