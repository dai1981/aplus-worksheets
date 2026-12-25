## The first chapter is a tool box

Many students race through Chapter 1 to reach “real” physics. A mistake. These ideas return in *every* numerical of Classes 11 and 12, in the practical exam, and in JEE and NEET. Together with kinematics and the laws of motion, this chapter shares the 23 marks of Units I to III.

## How many digits do you really know?

If you write 2.50 m, you claim to know the centimetre. If you write 2.5 m, you do not. **Significant figures** are an honest statement about your instrument.

| Written as | Significant figures | Reason |
| 0.00305 | 3 | zeros in front only place the point |
| 5000 | 1 (unclear) | better write 5.0 × 10³ |
| 5000.0 | 5 | the last zero was measured |

Two rules, never to be mixed: in *multiplying and dividing* count significant figures; in *adding and subtracting* count decimal places.

::: Same numbers, two rules
? A plate is 12.6 cm long and 3.1 cm wide. Give its area and its half perimeter properly.
12.6 × 3.1 = 39.06, two figures allowed
12.6 + 3.1 = 15.7, one decimal place allowed
= 39 cm² and 15.7 cm. The calculator does not know which rule applies. You must.
:::

NCERT’s rule for a dropped 5: make the digit before it *even*. 2.745 → 2.74, but 2.735 → 2.74.

## Errors that add up

For a sum, absolute errors add. For a product or quotient, *relative* errors add. For a power, the relative error is multiplied by the power. Even when a quantity stands in the denominator, its error is *added*. Errors never save each other.

::: Which reading deserves your care?
? g is found from a pendulum with g = 4π²L ÷ T². L = 100.0 cm ± 0.1 cm. 50 swings take 100 s, measured with ± 1 s. Find the percentage error of g.
L: 0.1 ÷ 100 × 100 = 0.1%
T: 1 ÷ 100 × 100 = 1%, and squared 2 × 1 = 2%
0.1 + 2 = 2.1
= 2.1%. Almost all of it comes from the time. A better ruler would be a waste. Count 100 swings instead.
:::

## Dimensions: a lie detector

Write each quantity in M, L and T. Both sides must agree, and so must every single term of a sum.

::: Test a formula
? Someone remembers v² = u² + 2at. Can it be right?
v² has [L² T⁻²]
at has [L T⁻²] × [T] = [L T⁻¹]
= No. Two terms do not match. With 2as it works: [L T⁻²] × [L] = [L² T⁻²].
:::

The method also *builds* formulas.

::: Guess the pendulum
? Suppose T depends on the length l, the mass m and g. Find the form.
T = k lᵃ mᵇ gᶜ
M: b = 0. L: a + c = 0. T: −2c = 1, so c = −1/2 and a = 1/2.
= T = k √(l/g). The mass drops out by itself. But that k is 2π no dimension will tell you.
:::

Limits you should be able to list: no constants; no sums such as ut + ½at²; no sin, log or exponential; more than three unknown quantities cannot be solved. And a formula that passes may *still* be wrong. Work and torque even share [M L² T⁻²].

## Converting with dimensions

::: Newton into dyne
? 1 N = 1 kg m s⁻². Express it in g cm s⁻².
1 kg = 1000 g, 1 m = 100 cm
1000 × 100 = 100000
= 10⁵ dyne.
:::

## At the bench

The first experiments of the year are the vernier callipers (least count 0.1 mm), the screw gauge (0.01 mm), the spherometer and the beam balance. Least count of the screw gauge = pitch ÷ number of divisions on the circular scale.

!flow Zero error ; main scale ; circular scale ; subtract | The order in which to read a screw gauge. A positive zero error is subtracted, a negative one added.

Typical viva: “Why do you turn the screw only in one direction before reading?” Because of the *backlash*: a little play in the thread.

**Write it yourself:** estimate, without looking up, the number of drops in a bucket, the mass of the air in your classroom, and the number of breaths in your life. Give each as a power of ten. Then compute with measured values. If you are within one power of ten, you are thinking like a physicist.
