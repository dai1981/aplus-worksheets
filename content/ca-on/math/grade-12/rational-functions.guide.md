## A line the graph never touches

f(x) = {1//x − 2}. Go closer and closer to 2 from the right: 2.1 gives 10, 2.01 gives 100, 2.001 gives 1000. From the left: −10, −100, −1000. At 2 itself there's nothing. The vertical line x = 2 is an **asymptote**.

!fn -4 8 -6 6 1 1 1/(x-2) .,3,1 .,1,-1 | y = 1/(x − 2). On the right side of 2 it shoots up, on the left it dives down.

## Hole or wall?

First factor. Then:

- A factor that *cancels* leaves a **hole**.
- What's left in the denominator makes a **vertical asymptote**.

::: One of each
? f(x) = {x² − x − 6//x² − 9}
{(x − 3)(x + 2)//(x − 3)(x + 3)} = {x + 2//x + 3}, x ≠ 3
= wall at x = −3, hole at x = 3, height {5/6}
:::

If you only look at the original, you'd draw two walls. The hole's height comes from the *simplified* form.

## Far out

What happens for x = 1 000 000? Compare the degrees.

| Degree on top | Example | Horizontal asymptote |
| smaller | {3x//x² + 1} | y = 0 |
| equal | {6x − 1//2x + 5} | y = 3 (6 ÷ 2) |
| one larger | {x² + 1//x − 1} | none, but a slant line: y = x + 1 |

Why? For huge x, −1 and + 5 are nothing. What's left is {6x//2x} = 3. For the slant one, divide: x² + 1 = (x − 1)(x + 1) + 2. The rest {2//x − 1} disappears far out.

A graph may *cross* its horizontal asymptote in the middle. It says something only about the ends. A vertical one is never crossed.

## A sketch in five steps

::: f(x) = {2x − 4//x + 1}
? Wall: x = −1. Horizontal: y = 2.
x-intercept: 2x − 4 = 0, x = 2. y-intercept: −4.
Left of −1, test x = −2: {−8//−1} = 8, up there
= two branches: upper left and lower right of the crossing (−1, 2)
:::

1. Factor, holes. 2. Walls. 3. Ends. 4. Intercepts (top = 0, and x = 0). 5. Test one number in each region.

## Equations and inequalities

{x//x − 2} = {3//x}: multiply by both denominators: x² = 3x − 6. x² − 3x + 6 = 0, D = −15, no solution. Always check whether your answer is *forbidden*.

::: Don't multiply an inequality
? {5//x − 3} < 1
Bring over: {5 − (x − 3)//x − 3} < 0 → {8 − x//x − 3} < 0
Borders: 3 and 8. Test 0: −, test 5: +, test 9: −
= x < 3 or x > 8
:::

If you'd multiplied by x − 3, you'd have needed to know if it's negative. You don't. So put everything on one side and use the number line.

## Average cost

A printing shop asks $5000 for the set-up and $3 a book. Per book: A(n) = {5000 + 3n//n}. 100 books: $53 each. 1000: $8. 10 000: $3.50. The asymptote is y = 3. However many you order, it never goes below $3. Big companies live on that.

Try it with your school: What does a yearbook cost at 50, 200, 800 copies? Ask a real printing company for the two numbers. Where does it stop being worthwhile to order more?

## For the course

MHF4U looks mainly at {1//ax + b}, {1//quadratic} and {ax + b//cx + d}. Oblique asymptotes aren't on every teacher's list, but they fall out of the division for free. "Rates of change" is a strand of its own there: how quickly does A(n) fall between 100 and 200? ($53 → $28, so −25 ¢ for each extra book.)
