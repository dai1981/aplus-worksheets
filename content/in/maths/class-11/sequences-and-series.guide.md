## The inventor and the chessboard

An old story, told in many versions, says that the inventor of chaturanga asked his king for grain: 1 on the first square, 2 on the second, 4 on the third, doubling up to the 64th. The king laughed, until the storekeeper calculated. The total is 2^64 − 1, more than 1.8 × 10^19 grains. No kingdom has ever grown so much.

An A.P. walks; a G.P. leaps. In Class 10 you **added** the same number each time. Now you **multiply** by the same number r.

!fn 0 7 0 70 1 10 1,1 2,2 3,4 4,8 5,16 6,32 7,64 10*x-9@1:7 | Dots: 1, 2, 4, 8, … Line: an A.P. with difference 10, overtaken at the end

## The nth term counts steps, not terms

From the first term to the n-th there are n − 1 steps, so aₙ = a rⁿ⁻¹.

::: Which term is it?
? Which term of the G.P. 2, 8, 32, … is 131072?
a = 2, r = 4
2 × 4^(n − 1) = 131072
4^(n − 1) = 65536 = 4^8
n − 1 = 8
= The 9th term
:::

To find r from two terms, divide them: a₆ ÷ a₃ = r³. If the 3rd term is 24 and the 6th is 192, then r³ = 8 and r = 2. The first term cancels out by itself.

## Deriving the sum by shifting

::: One multiplication, one subtraction
? S = a + ar + ar² + … + arⁿ⁻¹
rS = ar + ar² + … + arⁿ⁻¹ + arⁿ
Subtract: everything in the middle disappears
rS − S = arⁿ − a
= S = a(rⁿ − 1)/(r − 1), for r ≠ 1
:::

If r = 1 you may not divide by r − 1. But then all terms equal a, and the sum is simply na.

::: How many terms?
? How many terms of 3, 3/2, 3/4, … have the sum 3069/512?
S = 3(1 − (1/2)^n)/(1 − 1/2) = 6(1 − (1/2)^n)
1 − (1/2)^n = 3069/3072
(1/2)^n = 3/3072 = 1/1024
= n = 10
:::

::: 7 + 77 + 777 + … to n terms
? This is not a G.P., but one is hiding inside
Take out 7 and write 9/9: (7/9)(9 + 99 + 999 + …)
(7/9)[(10 − 1) + (10² − 1) + (10³ − 1) + …]
The tens form a G.P. with sum 10(10ⁿ − 1)/9, the ones add up to n
= (7/9)[10(10ⁿ − 1)/9 − n]
:::

Control for n = 2: 10 × 99/9 is 110, less 2 makes 108, and 7/9 of 108 is 84. Directly, 7 + 77 = 84.

## Adding for ever

Walk half the way to the door, then half of what is left, and again half. You never pass the door, so 1/2 + 1/4 + 1/8 + … cannot exceed 1, and it comes as near to 1 as you like.

!fn 0 8 0 1.2 1 0.2 1,0.5 2,0.75 3,0.875 4,0.9375 5,0.96875 6,0.984 7,0.992 ~1 | The partial sums climb towards 1 and never cross it

When |r| < 1, rⁿ dies away, and Sₙ settles at **a/(1 − r)**. If |r| ≥ 1 there is no sum, and the formula would give nonsense. For 1 + 2 + 4 + … it would say 1/(1 − 2) = −1. Always write “|r| < 1” before you use it; it is worth a mark, and it is the reason why the formula holds.

A recurring decimal is a sum of this kind: 0.333… = 3/10 + 3/100 + … = 0.3/(1 − 0.1) = 1/3.

## A.M. and G.M.

The arithmetic mean A = (a + b)/2 stands in the middle by addition, the geometric mean G = √(ab) by multiplication. 4, G, 9 is a G.P. when G = 6, while A = 6.5.

::: Why A is never less than G
? a and b positive
A − G = (a + b)/2 − √(ab)
= (a + b − 2√(ab))/2
= (√a − √b)²/2 ≥ 0
:::

A square is never negative, and it is zero only for a = b. So A = G happens only when the numbers are equal. There is a picture in it: among all rectangles with the perimeter 40 m the square has the greatest area, as √(ab) ≤ 10.

::: Finding two numbers
? A.M. = 10 and G.M. = 8. Find the numbers.
a + b = 20 and ab = 64
They are the roots of x² − 20x + 64 = 0
(x − 4)(x − 16) = 0
= 4 and 16
:::

To insert three numbers between 1 and 256 so that all form a G.P., count the steps: 5 terms, 4 steps, r⁴ = 256, r = 4 (or −4). The numbers are 4, 16, 64.

## Which one do I have?

| Look at | A.P. | G.P. |
| test | aₙ₊₁ − aₙ is constant | aₙ₊₁ ÷ aₙ is constant |
| in the bank | simple interest | compound interest |
| at school | seats: 20, 22, 24 | a rumour: 1, 3, 9 |

₹10,000 at 8% compound interest grows as 10000 × 1.08ⁿ. After 5 years it is 10000 × 1.08⁵, about ₹14,693. The factor is 1.08 and not 0.08; the 1 is the money itself.

The curriculum for 2026–27 asks for G.P., G.M., the infinite sum and A.M.–G.M. in the summative paper. Formulas for Σk, Σk² and Σk³ are formative.

**Try it with paper.** Fold a sheet of 0.1 mm in half again and again. After 7 folds you have to give up. How thick would 30 folds be? Guess first: as high as a house, as Qutub Minar, or higher than Mount Everest? Then calculate 0.1 × 2³⁰ mm. It is more than 107 km.
