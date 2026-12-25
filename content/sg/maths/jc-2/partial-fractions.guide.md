## Unmixing

In Secondary 2 you learned to add {2//x − 1} + {3//x + 2} to {5x + 1//(x − 1)(x + 2)}. Now somebody hands you the result and asks for the ingredients. Why would anyone want that? Because you can integrate the two small fractions in your sleep, but not the big one. And you can expand them as series, too.

Partial fractions are assumed knowledge from G3 Additional Mathematics. The formula list MF27 gives you the three **forms**. You must find the numbers.

| Denominator | Form |
| (ax + b)(cx + d) | {A//ax + b} + {B//cx + d} |
| (ax + b)(cx + d)^2 | {A//ax + b} + {B//cx + d} + {C//(cx + d)^2} |
| (ax + b)(x^2 + c^2) | {A//ax + b} + {Bx + C//x^2 + c^2} |

## Method: clever values

::: Two linear factors
? Split {7x − 1//(x + 1)(x − 3)}.
7x − 1 = A(x − 3) + B(x + 1)
x = 3: 20 = 4B, B = 5
x = −1: −8 = −4A, A = 2
= {2//x + 1} + {5//x − 3}
:::

May you put in x = 3, although the fraction does not exist there? Yes. The equation 7x − 1 = A(x − 3) + B(x + 1) has no denominators and holds for **all** x.

::: Repeated factor
? Split {x^2 + 11//(x + 1)(x − 2)^2}.
x^2 + 11 = A(x − 2)^2 + B(x + 1)(x − 2) + C(x + 1)
x = 2: 15 = 3C, C = 5. x = −1: 12 = 9A, A = {4/3}
Compare x^2: 1 = A + B, B = −{1/3}
= {4//3(x + 1)} − {1//3(x − 2)} + {5//(x − 2)^2}
:::

When you run out of clever values, compare coefficients, usually the highest power and the constant.

::: Quadratic factor
? Split {5x^2 − x + 6//(x + 1)(x^2 + 3)}.
5x^2 − x + 6 = A(x^2 + 3) + (Bx + C)(x + 1)
x = −1: 12 = 4A, A = 3
x^2: 5 = 3 + B, B = 2. Constant: 6 = 9 + C, C = −3
= {3//x + 1} + {2x − 3//x^2 + 3}
:::

Test with the coefficient of x: B + C = −1. Correct.

## Is it a proper fraction?

If the degree at the top is not smaller than at the bottom, **divide first**. Otherwise you search for A and B in vain.

::: Improper
? Split {x^2 + 3x + 5//x^2 − 1}.
Division: 1 + {3x + 6//(x − 1)(x + 1)}
x = 1: 9 = 2A, A = 4.5. x = −1: 3 = −2B, B = −1.5
= 1 + {9//2(x − 1)} − {3//2(x + 1)}
:::

## Simplify: factors, not terms

{x^2 + 5x//x^2} is not 5x, and not 1 + 5x. Only **factors** may be cancelled: {x(x + 5)//x^2} = {x + 5//x}. Before you add algebraic fractions, factorise every denominator, then take the LCM.

::: Double-decker
? Simplify (1 − {1//x^2}) ÷ (1 + {1//x}).
Top: {x^2 − 1//x^2}, bottom: {x + 1//x}
{(x − 1)(x + 1)//x^2} × {x//x + 1}
= {x − 1//x}
:::

## What it is good for

::: Integrate
? Find the integral of {7x − 1//(x + 1)(x − 3)}.
Use the first example.
= 2 ln |x + 1| + 5 ln |x − 3| + c
:::

::: Series
? Expand {1//(1 − x)(1 − 2x)} up to x^2.
= {2//1 − 2x} − {1//1 − x}
2(1 + 2x + 4x^2) − (1 + x + x^2)
= 1 + 3x + 7x^2, for |x| < {1/2}
:::

::: A sum that collapses
? Find the sum of {1//r(r + 1)} for r = 1 to n.
{1//r} − {1//r + 1}
(1 − {1/2}) + ({1/2} − {1/3}) + … + ({1//n} − {1//n + 1})
= 1 − {1//n + 1}
:::

Such telescoping sums are taken up in more depth in Further Mathematics and H3, but the idea is worth seeing.

## Check in ten seconds

Put a simple number into the original and the result, for example x = 0. For the first example: −1 ÷ (−3) = {1/3}, and 2 − {5/3} = {1/3}. The same. Or let the GC draw both graphs on top of each other.

## Common mistakes

1. {A//x − 2} forgotten next to {B//(x − 2)^2}
2. Constant instead of Bx + C above a quadratic
3. A and B swapped at the end

## Check yourself

1. Split {x + 13//(x − 2)(x + 3)}.
2. Split {4//x^2 − 4}.
3. Split {2x^2 + 1//x(x^2 + 1)}.
4. Find the integral of {4//x^2 − 4} from 3 to 4 exactly.

*(1: {3//x − 2} − {2//x + 3}. 2: {1//x − 2} − {1//x + 2}. 3: {1//x} + {x//x^2 + 1}. 4: ln {1/3} − ln {1/5} = ln {5/3})*
