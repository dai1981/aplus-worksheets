## How does a calculator know sin 0.3?

It cannot measure triangles. It can only add and multiply. So one needs a **polynomial** that behaves like sin x. The idea: near x = 0 the polynomial should have the same value, the same gradient, the same curvature… as the function. The more derivatives agree, the better the fit.

!fn -5 5 -3 3 1 1 sin(x) x-x^3/6 x-x^3/6+x^5/120 | sin x with the polynomials of degree 3 and 5. Close to 0 they cannot be told apart.

## Where the factorials come from

::: Derivation
? f(x) = a₀ + a₁x + a₂x^2 + a₃x^3 + … Find the coefficients.
x = 0: a₀ = f(0)
Differentiate once, x = 0: a₁ = f′(0)
Twice: f″(0) = 2a₂
Three times: f‴(0) = 3 × 2 × 1 × a₃
In general f^(n)(0) = n! a_n
= f(x) = f(0) + f′(0)x + {f″(0)//2!}x^2 + {f‴(0)//3!}x^3 + …
:::

So n! is not decoration. It is what differentiating x^n n times leaves behind.

For e^x all derivatives at 0 are 1, and you get 1 + x + {x^2//2!} + {x^3//3!} + … Put x = 1: 1 + 1 + 0.5 + 0.1667 + 0.0417 + 0.0083 = 2.7167, almost e after only six terms.

## The standard series (MF27)

| Function | Series | Valid for |
| e^x | 1 + x + {x^2//2!} + {x^3//3!} + … | all x |
| sin x | x − {x^3//3!} + {x^5//5!} − … | all x |
| cos x | 1 − {x^2//2!} + {x^4//4!} − … | all x |
| ln(1 + x) | x − {x^2//2} + {x^3//3} − … | −1 < x ≤ 1 |
| (1 + x)^n | 1 + nx + {n(n − 1)//2!}x^2 + … | −1 < x < 1 |

sin is an odd function: only odd powers. cos is even: only even powers. ln x itself has no Maclaurin series, because ln 0 does not exist.

## Method 1: put together what is known

::: Composite
? Expand ln(2 + x) up to x^2.
ln 2(1 + {x//2}) = ln 2 + ln(1 + {x//2})
= ln 2 + {x//2} − {x^2//8}, for −2 < x ≤ 2
:::

::: Quotient becomes product
? Expand {cos 2x//√(1 + x)} up to x^2.
cos 2x = 1 − 2x^2 + …
(1 + x)^(−1/2) = 1 − {x//2} + {3/8}x^2 + …
Product: 1 − {x//2} + ({3/8} − 2)x^2
= 1 − {x//2} − {13/8}x^2
:::

Stop at the power asked for. Every x^3 along the way goes straight into the bin.

## Method 2: repeated implicit differentiation

If no standard series fits, find a relation **without** fractions and roots and differentiate it.

::: y = e^(sin x)
? Find the series up to x^2 (and one more for the brave).
y′ = y cos x
y″ = y′ cos x − y sin x
At 0: y = 1, y′ = 1, y″ = 1
y‴ = y″ cos x − 2y′ sin x − y cos x, at 0: 1 − 0 − 1 = 0
= 1 + x + {x^2//2} + 0x^3 + …
:::

::: tan⁻¹
? y = tan⁻¹ x. Find the series up to x^3.
(1 + x^2)y′ = 1
(1 + x^2)y″ + 2xy′ = 0
(1 + x^2)y‴ + 4xy″ + 2y′ = 0
At 0: y = 0, y′ = 1, y″ = 0, y‴ = −2
= x − {x^3//3}
:::

Do not forget to divide by 3! = 6 at the end: −2 ÷ 6.

**Check** a result with the GC: draw both graphs. Near 0 they must lie on top of each other.

## Small angles

If x is so small that x^3 can be neglected (in radians!): sin x ≈ x, cos x ≈ 1 − {x^2//2}, tan x ≈ x.

::: Triangle with a tiny angle
? In △ABC, AB = 1, AC = 2 and ∠A = θ is small. Show that BC ≈ 1 + θ^2.
BC^2 = 1 + 4 − 4 cos θ ≈ 5 − 4(1 − {θ^2//2}) = 1 + 2θ^2
BC ≈ (1 + 2θ^2)^(1/2)
= 1 + θ^2
:::

A pendulum clock works only because sin θ ≈ θ. Its period then does not depend on how far it swings.

## How good is it?

The approximation for ln 1.1 with three terms: 0.1 − 0.005 + 0.000333 ≈ 0.09533. True: 0.09531. For x = 0.9 the same three terms give 0.738 instead of 0.642. The farther from 0, the worse.

## Common mistakes

1. Factorial forgotten, or used in the ln series where there is none
2. e^(2x): the x^2 term is {(2x)^2//2}, not {2x^2//2}
3. Range of validity not adapted to the inner function

## Check yourself

1. Expand e^(−3x) up to x^3.
2. Expand (1 + 2x) ln(1 − x) up to x^3.
3. For which x is the series of (1 − 4x)^(1/2) valid?
4. For small x approximate {sin 3x//1 + cos x}.

*(1: 1 − 3x + 4.5x^2 − 4.5x^3. 2: −x − {5/2}x^2 − {4/3}x^3. 3: |x| < {1/4}. 4: {3x//2})*
