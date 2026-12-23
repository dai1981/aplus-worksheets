## Where does the half come from?

::: Derive E = ½QV
? You bring charge on to a capacitor bit by bit. The first bit costs nothing, the last bit the full V. Look at V against Q: a straight line through 0.
Work = area under the line: a triangle.
= ½ × Q × V. With Q = CV this becomes ½CV² and ½Q² ÷ C
:::

::: The other half
? The battery gives QV, the capacitor stores ½QV. Where has the rest gone?
= Into heat in the resistance of the wires, however small that is
:::

**Capacitance** is charge *per volt*: C = Q ÷ V. For two plates C = ε₀ε_r A ÷ d.

::: Your touchscreen
? A finger comes near. What does it change?
= The finger is a conductor, and changes the capacitance at this spot. The chip measures it a hundred times a second. With woollen gloves nothing happens
:::

## Discharge: three straight ways to RC

!fn 0 25 0 12 5 2 12*exp(-x/7) 0,12 7,4.41 14,1.62 21,0.6 | R = 100 kΩ, C = 70 μF. Across: s. Up: V.

| Time | Left |
| 1 RC | 37% |
| 2 RC | 14% |
| 3 RC | 5% |
| 5 RC | under 1% |

::: Which three ways?
= 1) Time to fall to 37%. 2) The tangent at the start cuts the time axis at RC. 3) ln V against t is a straight line with the gradient −1 ÷ RC. The third one uses all the points, so it is the best
:::

::: From a table
? V = 9.0 V at 0 s, 5.5 V at 20 s. R = 47 kΩ. Find C.
ln(9.0 ÷ 5.5) = 0.4925
20 ÷ 0.4925 is about 40.6
40.6 ÷ 47,000 is about 8.6 × 10⁻⁴
= 860 μF
:::

**Charging:** Q and V rise as (1 − e^(−t/RC)), but the *current* falls as e^(−t/RC).

::: Half-life of a capacitor
? Show that T½ = 0.69 RC.
½ = e^(−T/RC), so ln 2 = T ÷ RC
= T = RC × ln 2
:::

A defibrillator at a railway station: 150 μF, 1,800 V. ½ × 150 × 10⁻⁶ × 1800² = 243 J in a few milliseconds. The first *portable* one was put into an ambulance in Belfast by **Frank Pantridge** in 1965, fed by car batteries, 70 kg in weight. Until then patients had to get to the hospital first, and many did not get there.

## Moving charges in a field

F = BQv, always at right angles to v. So: **no work, same speed, a circle.**

BQv = mv² ÷ r, therefore r = mv ÷ BQ.

::: Cyclotron: why does the clock not have to change?
? T = 2πr ÷ v. Put r in.
2π × mv ÷ (BQ × v)
= T = 2πm ÷ BQ. The speed cancels. Fast protons run in larger circles, but take just as long for one. So a voltage of *constant* frequency can push them each time
:::

At the Christie in Manchester such protons at 60% of the speed of light are aimed at tumours. They stop inside, and spare what lies behind.

## Induction: the change counts

**Faraday:** ε = rate of change of flux *linkage*, NΔΦ ÷ Δt. **Lenz:** in such a direction as to *oppose* the change.

::: A magnet falls through a copper pipe
? It takes 6 s instead of 0.5 s, though copper is not magnetic. Explain.
= The changing flux induces currents in the copper (**eddy currents**). Their field opposes the movement. If they helped it, you would get energy from nothing
:::

::: Magnet through a coil, on the oscilloscope
? Two peaks: one up, one down. Why is the second taller and narrower? Why is the *area* the same?
= The magnet has become faster: greater rate of change, shorter time. Area = ε × Δt = NΔΦ: in and out the same change of flux
:::

### A rotating coil

Flux linkage: BAN cos ωt. E.m.f.: BANω sin ωt.

::: When is it biggest?
? When does the coil have the greatest flux through it, and when the greatest e.m.f.?
= Not at the same moment! Greatest flux: coil at right angles to the field, e.m.f. = 0. A quarter turn later it is the other way round
:::

::: Peak
? N = 200, A = 0.012 m², B = 0.080 T, 50 Hz.
200 × 0.012 × 0.080 = 0.192
0.192 × 2π × 50 is about 60.3
= 60 V. r.m.s.: 60.3 ÷ √2 is about 43 V
:::

## Transformers

::: Three losses, three cures
= Eddy currents in the core: **laminated** iron. Magnetising to and fro: **soft** iron. Resistance: thick copper wire
:::

::: Why 400,000 V?
? 800 MW are to be sent through a line of 4.0 Ω. Loss at 400 kV and at 25 kV?
800000 ÷ 400 = 2000 A
2000 × 2000 × 4.0 = 16000000
800000 ÷ 25 = 32000 A
= 16 MW (2%). At 25 kV with 32,000 A it would be over 4,000 MW: more than is sent. It would not work at all
:::
