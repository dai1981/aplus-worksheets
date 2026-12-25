## An equation whose answer is a whole curve

Hot chai cools quickly at first, then slowly. Nobody tells you its temperature at every minute, but you know a law about its **speed** of cooling: it is proportional to how much hotter the chai is than the room. From this law you have to find the temperature itself. An equation that contains derivatives is a *differential equation*, and its solution is not a number but a function.

## Order and degree

The **order** is the highest derivative. The **degree** is the power of that highest derivative, after roots and fractions of derivatives have been cleared.

| Equation | Order | Degree |
| y″ + 5(y′)³ + y = 0 | 2 | 1 |
| (y″)² + cos x · y′ = 0 | 2 | 2 |
| y″ + sin(y′) = 0 | 2 | not defined |
| √(1 + (y′)²) = y″, squared | 2 | 2 |

In the first row the 3 sits on y′, not on the highest derivative, so it does not count. In the third, sin(y′) is no polynomial in the derivatives.

## General and particular

y = Ce^(2x) solves y′ = 2y for each C: a whole family. A general solution of order n has n free constants. One extra piece of information, such as “y = 3 when x = 0”, picks one curve, the **particular** solution, which has none.

To verify a solution, differentiate it and substitute. You do not need to know how it was found.

## Which type is it?

!flow can x and y be separated? ; if not: only y/x in it? ; if not: linear in y? ; if not: linear in x? | Ask in this order and stop at the first yes

## Type 1: separate

::: dy/dx = 2xy, with y = 3 at x = 0
? Bring all y to one side, all x to the other
dy/y = 2x dx
log|y| = x² + c, so y = Ce^(x²)
x = 0: 3 = C
= y = 3e^(x²)
:::

Write the constant **in the moment** you integrate. Added at the end, y = e^(x²) + C would be simply wrong.

::: The chai
? Room 30 °C, chai 90 °C. After 10 minutes it is 60 °C. When will it be 45 °C?
dT/dt = −k(T − 30), so T − 30 = Ce^(−kt), and C = 60
After 10 minutes the excess is 30: half of 60
Each further 10 minutes halve it again: 15 after 20 minutes
= 45 °C after 20 minutes
:::

!fn 0 50 0 100 10 20 30+60*exp(-0.0693*x) ~30 10,60 20,45 | The excess over the room halves every 10 minutes

Would the chai at that rate ever reach 30 °C exactly? By the formula, no.

## Type 2: homogeneous

If the right side depends only on y/x (every term has the same degree), put y = vx. Then dy/dx = v + x dv/dx; forgetting this product rule is the usual accident.

::: dy/dx = (x² + y²)/(2xy)
? y = vx: v + x dv/dx = (1 + v²)/(2v)
x dv/dx = (1 − v²)/(2v)
2v dv/(1 − v²) = dx/x
−log|1 − v²| = log|x| + c, so x(1 − v²) = C
Put v = y/x back
= x² − y² = Cx
:::

## Type 3: linear, and the magic factor

dy/dx + Py = Q, with P and Q free of y. The left side is *almost* the derivative of a product. Multiply by I.F. = e^(∫P dx) and it becomes exactly d/dx (y · I.F.).

Why this factor? We want (y·I)′ = I y′ + I′y to equal I y′ + I P y. So I′ = P I, and separating gives I = e^(∫P dx). Even the method is a small differential equation.

::: dy/dx + y/x = x², x > 0, with y = 1 at x = 1
? P = 1/x, I.F. = e^(log x) = x
d/dx (xy) = x³
xy = x⁴/4 + C
At x = 1: 1 = 1/4 + C, so C = 3/4
= y = x³/4 + 3/(4x)
:::

First make the coefficient of dy/dx equal to 1. In x dy/dx + 2y = x² the P is 2/x, not 2.

## The same, with the roles exchanged

::: dy/dx = 1/(x + y)
? In y it is hopeless. Turn it over: dx/dy = x + y
dx/dy − x = y, linear in x, I.F. = e^(−y)
x e^(−y) = ∫ y e^(−y) dy = −y e^(−y) − e^(−y) + C
= x + y + 1 = Ce^y
:::

If the equation is ugly in y but x stands alone, turn it over. The curriculum names this form, dx/dy + px = q, expressly, with p and q functions of y or constants.

## In the examination

Name the type in one line, write the substitution or the I.F., integrate, put the condition in at the end. Forming equations from families of curves is no longer in the list for 2026–27.

**Measure your own chai.** With a kitchen thermometer, take the temperature every 5 minutes for half an hour and subtract the room. Do equal times divide the excess by equal factors? (A lid changes k, not the law.)
