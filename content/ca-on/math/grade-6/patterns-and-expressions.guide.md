## Two questions for each pattern

7, 11, 15, 19, ...

**How do I get the next one?** Add 4. That's the *recursive* rule. It's easy to see, but slow. For term 100 you'd have to walk the whole way.

**How do I get any one?** That's the *general* rule, with n for the term number. It jumps directly.

## Find the rule

::: 7, 11, 15, 19, ...
? The jump is 4, so think of the 4 times table: 4, 8, 12, 16.
Each term is 3 more.
Rule: 4n + 3
Test term 1: 4 + 3 = 7. Term 4: 16 + 3 = 19.
= 4n + 3
:::

The jump goes *in front of* n. What's added at the end is what term 0 would be: one step back from 7 is 3. So 7, 11, 15 isn't "7n + 4" and also not "4n + 7."

Term 100 is 4 × 100 + 3 = 403. No walking.

## See it in a picture

!strip 3:3 4:4 / 3:3 4:4 4:4 / 3:3 4:4 4:4 4:4 | The 3 is there from the start. Each new term brings 4 more.

## See it on a graph

!fn 0 6 0 24 1 4 ~4*x+3 A,1,7 B,2,11 C,3,15 D,4,19 E,5,23 | From dot to dot: 1 to the right, 4 up. The dots lie on a straight line, so the pattern is *linear*.

Leave the line dotted. There's no term number 2{1/2}.

## Letters stand for numbers

3n means 3 × n. If n is 5, 3n is 15, and not 35!

::: Evaluate 2a + 0.5b for a = 3.4 and b = 6
? 2 × 3.4 = 6.8
0.5 × 6 = 3
= 9.8
:::

Multiply before you add. And put in the *right* number for each letter.

## Going down

A 5 kg bag of rice loses 0.4 kg every day. After n days: 5 − 0.4n. After 5 days 3 kg are left. When is it empty? 0.4 × 12 = 4.8, so during day 13. A shrinking pattern has a minus in its rule.

## Two offers

::: The skating rink
? A: $5 for skates plus $3 an hour. B: $4 an hour, skates included. When is A cheaper?
A: 5 + 3h. B: 4h.
4 h: 17 and 16. 5 h: 20 and 20. 6 h: 23 and 24.
= After more than 5 hours
:::

An expression lets you compare plans before you spend the money.

## Toothpick houses

A house is a square with a roof: 4 toothpicks for the square, 2 for the roof, 6 together. The next house stands right beside it and shares one wall, so it needs only 5 more. How many toothpicks for 1, 2, 3 houses? Write the rule, predict 10 houses, then build and check. (5n + 1, so 51.)

## For grown-ups in Ontario

Grade 6 calls these *linear growing* patterns (C1.1) and expects the rule as an algebraic expression (C1.2). "Add 4 each time" is correct, but it's only half of the answer. Ask, "And what would number 50 be?" That question leads to the general rule all by itself.
