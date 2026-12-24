## A recipe with gaps

"Forty minutes per kilo, and twenty minutes extra." That's how long a chicken needs in the oven. It works for *every* chicken. In maths you write it like this:

**T = 40w + 20**

*w* is the mass in kilograms and *T* is the time in minutes. A **formula** is a recipe that has a gap in it. You put in your number and turn the handle.

A letter like *w* is called a **variable**. It doesn't stand for a *thing* (w isn't "weight" as an object), but for a **number**: how many kilograms.

## The shorthand

Algebra leaves things out so that it's quicker to read.

| You write | It means |
| 5a | 5 × a |
| ab | a × b |
| a^2 | a × a |
| 2a^2 | 2 × a × a (only the a is squared) |
| {a/3} | a ÷ 3 |
| 4(a + 1) | 4 × (a + 1) |
| a | 1 × a |

The number comes first: 5a, and not a5. And the × is dropped because it looks too much like an x.

## Putting numbers in

Write the brackets first and then put the number into them. That sounds fussy, but it prevents nearly every mistake.

::: With brackets
? Find 3a^2 − 2b when a = 4 and b = 5.
3 × (4)^2 − 2 × (5)
3 × 16 − 10
48 − 10 = 38
= 38
:::

What can go wrong?

- 3a with a = 4 becomes 34. (It's 12. There's an invisible × between them.)
- 3a^2 becomes 12^2 = 144. (First square, then times 3: 48.)
- 2(a + 5) becomes 2 × 4 + 5 = 13. (First the bracket: 2 × 9 = 18.)

## Is it true for all of them?

Are 2a and a^2 the same? For a = 2 both are 4. Looks good! But for a = 3 it's 6 and 9. **One example that fits doesn't prove anything. One that doesn't fit is enough to show it's wrong.**

::: Test it
? Is 2(n + 3) always the same as 2n + 6?
n = 1: 8 and 8. n = 10: 26 and 26. n = 0: 6 and 6.
It fits every time. And you can see why: two bags, each with n + 3 in it, are 2n and 6.
= Yes
:::

## Formulas you meet

| Formula | What for |
| P = 2l + 2w | perimeter of a rectangle |
| A = lw | area of a rectangle |
| d = st | distance = speed × time |
| C = 35 + 10g | phone bill with g GB extra |
| t = {n/2} | matches in a round with n teams |

In front of the formula there's always a sentence: what do the letters mean, and in which **units**? With d = st, if the speed is in km per *hour*, then the time has to be in hours too. 30 minutes is 0.5 and not 30.

::: Mind the unit
? A cyclist rides at 18 km/h for 40 minutes. How far does she get?
40 min = {40/60} = {2/3} h
18 × {2/3} = 12
= 12 km
:::

## Looking backwards

Sometimes you know the result and want to know what was put in. Put in what you know, and then undo it.

::: The plumber
? C = 60h + 45. The bill is $285. How many hours did he work?
285 = 60h + 45
Take away the $45 for coming: 240
240 ÷ 60 = 4
Check: 60 × 4 + 45 = 285
= 4 hours
:::

First remove what you only pay once. Then divide. The other way round, you'd be dividing the call-out fee by the hours as well.

::: One side is missing
? P = 2l + 2w, P = 46 and w = 8. Find l.
46 = 2l + 16
2l = 30
= 15
:::

## Writing your own

Ask yourself: what *changes*? That gets the letter. What's *fixed*? That stands alone.

::: A school camp
? The bus costs $900, however many go. Each student pays for food and a tent, $65 altogether. Write a formula for the total cost, and use it for 48 students.
n = number of students
C = 900 + 65n
900 + 65 × 48 = 900 + 3120 = 4020
= $4020
:::

What does each one have to pay? C ÷ n = 4020 ÷ 48 = $83.75. If only 30 come along, it's $95. Do you see why? The bus is shared by fewer people.

## Crickets as thermometers

Crickets chirp faster when it's warm. A rule of thumb that's often quoted says: count the chirps in 8 seconds and add 5, and you have the temperature in degrees Celsius. As a formula, that's **T = c + 5**. With 17 chirps it would be about 22 °C.

It isn't exact, and it depends on the kind of cricket. But that's true of many formulas. They're **models**: good enough within certain limits. The oven formula is one too. Put in w = 0, and it tells you to roast *no chicken* for 20 minutes.

So ask with each formula: for which numbers does it make sense?

## Build a spreadsheet

Open a spreadsheet. Write the number of students in A1. In B1 type =900+65*A1. Then change A1 and watch. A cell reference like A1 is nothing but a variable. Make a table for 20, 30, 40 … students, and find out from how many on it costs less than $80 each.

## For parents and carers

Letters scare some people off. They needn't. Your mobile plan, the taxi fare and the electricity bill are all formulas: something fixed plus something for every unit. Read one together, and let your child write it with letters. "What happens if we use 100 kWh less?" is algebra with a point to it.
