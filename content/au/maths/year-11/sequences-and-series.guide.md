## A tablet every eight hours

You take a tablet with 100 mg of a medicine. After 8 hours your body has got rid of 60% of it, so 40% is left. Then you take the next one. Does the amount in your body keep growing for ever?

After the 1st tablet: 100. After the 2nd: 100 + 40 = 140. After the 3rd: 100 + 56 = 156. Then 162.4, 164.96, … It gets closer and closer to a certain number, and never goes over it. Which number? You'll be able to calculate that further down.

## Two ways to describe a sequence

- **Recursive:** how do I get from one to the next? t_(n+1) = t_n + 4, t_1 = 7. Easy to continue, but tedious for the 100th term.
- **Explicit:** straight to the n-th term: t_n = 7 + 4(n − 1).

| | Arithmetic | Geometric |
| Next one | + d | × r |
| n-th term | a + (n − 1)d | ar^(n−1) |
| Test | same *difference* | same *ratio* |
| Graph | on a line | on an exponential curve |

Why n − 1? From the 1st to the n-th there are only n − 1 steps. Like fence posts and gaps.

::: From two terms
? An arithmetic sequence has t_4 = 17 and t_(10) = 53. Find t_1 and d.
6 steps make 36
d = 6
17 − 3 × 6 = −1
= t_1 = −1, d = 6
:::

::: Geometric
? t_2 = 6 and t_5 = 162. Find r and t_1.
3 steps: r^3 = 162 ÷ 6 = 27
= r = 3, t_1 = 2
:::

## Adding up: arithmetic

How many seats are there in a grandstand with 30 rows, 18 in the first row and 2 more in each row after that? Write the sum down twice, once forwards and once backwards:

18 + 20 + 22 + … + 76

76 + 74 + 72 + … + 18

Each pair makes 94, and there are 30 pairs. That's twice the sum, so 30 × 94 ÷ 2 = 1410 seats.

**S_n = {n//2}(first + last) = {n//2}(2a + (n − 1)d)**

You can also see it like this: number of terms × average of the first and the last.

::: How many terms?
? 5 + 8 + 11 + … + 302
Last term: 5 + 3(n − 1) = 302, so n = 100
{100/2} × (5 + 302)
= 15 350
:::

## Adding up: geometric

Here the pairs trick doesn't work. Another one does: multiply the whole sum by r and subtract.

S = a + ar + ar^2 + … + ar^(n−1)

rS = ar + ar^2 + … + ar^(n−1) + ar^n

Nearly everything's in both lines. Subtract: S − rS = a − ar^n, so

**S_n = {a(1 − r^n)//1 − r} = {a(r^n − 1)//r − 1}**

Take the first form if r < 1 and the second one if r > 1, and you won't have any minus signs.

::: Saving
? You put $100 into an account on the first of every month. It earns 0.4% a month. How much is there at the end of 5 years?
The last $100 grew for 1 month: 100 × 1.004. The first one for 60 months: 100 × 1.004^60
a = 100.4, r = 1.004, n = 60
100.4 × (1.004^60 − 1) ÷ 0.004 = 6793.08…
= about $6793. You paid in $6000.
:::

Draw a timeline first, and ask, "How long has *each* payment been there?" Then the sequence appears by itself.

## Infinitely many, and yet finite

If r is between −1 and 1, then r^n gets closer and closer to 0. What's left of the formula is

**S_(∞) = {a//1 − r}** (only for −1 < r < 1)

Now the tablets: right after a tablet there are 100 + 40 + 16 + 6.4 + … mg in the body, so a = 100 and r = 0.4. 100 ÷ 0.6 is about 166.7 mg. That's where it settles. That's how doctors choose the dose: enough to help, but below the level at which it does harm.

!draw 420 230 ; r 110 15 200 200 #ffffff+K ; r 110 15 100 200 #dbeee2+G ; r 210 15 100 100 #fbe7c8+O ; r 210 115 50 100 #dbeee2+G ; r 260 115 50 50 #fbe7c8+O ; r 260 165 25 50 #dbeee2+G ; t 160 120 "½" 22 G ; t 260 70 "¼" 20 O ; t 235 170 "⅛" 17 G ; t 285 145 "1/16" 12 O | ½ + ¼ + ⅛ + … fills the square, but never spills over.

::: Does it converge?
? a) 12 − 6 + 3 − 1.5 + … b) 5 + 5.5 + 6.05 + …
a) r = −0.5: 12 ÷ 1.5
b) r = 1.1 is larger than 1
= a) 8, b) no sum to infinity
:::

Don't use the formula for b). It'd give you −50, and that's plain nonsense.

## Mixed: times and plus

Real life often does both. A fish farm has 1000 fish. The number grows by 10% a month, and 50 are sold: t_(n+1) = 1.1t_n − 50.

1000, 1050, 1105, 1165.5, … That's neither arithmetic nor geometric. How many could they sell each month so that the number stays *the same*? 1.1 × 1000 − s = 1000, so s = 100. If they sell 120, what will happen? Try it in a spreadsheet: one cell for the beginning, one formula, and drag it down. This type is also used for loans: interest is added, and a repayment is taken off.

## Sigma

Σ is only a short way of writing "add up". Under it is where you start, and on top is where you stop. For example the sum of (2k + 1) from k = 1 to 5 is 3 + 5 + 7 + 9 + 11 = 35. If you don't know what to do, write out the first three terms. Then you'll recognise what sort of series it is. And count properly: from k = 3 to 8 there are **6** terms, not 5.

## Which is better?

Your grandmother makes you an offer for the 26 weeks until your birthday: (A) $10 in the first week, and $2 more each week. Or (B) 1 cent in the first week, and double each time. Guess first, then calculate both sums. In which week does B overtake A?

## For parents and carers

Superannuation is the largest geometric series most people will ever own. Look at a statement together: what you've paid in, and what's been added. Then have your child work out what $50 a month from the age of 18 would become by 67, compared with starting at 38. That's perhaps the most valuable exercise in this entire subject.
