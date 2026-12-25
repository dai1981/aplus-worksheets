## The box that brings a heart back

On the wall of the GAA club hangs a yellow or green box: a **defibrillator**. Its battery has a few volts. A heart needs a jolt of 150 J within a few thousandths of a second. No battery can do that. So it slowly fills a **capacitor** (you hear the rising whistle), and the capacitor lets it out all at once.

::: Inside the AED
? 100 μF, E = 150 J. To what voltage is it charged? How large is the mean current in 6 ms?
V² = 2 × 150 ÷ 1.0 × 10⁻⁴ = 3.0 × 10⁶, V is about 1,730 V
Q = CV, about 0.173 C; ÷ 0.006
= 1,730 V; about 29 A
:::

## C, and what it depends on

**C = Q ÷ V** (farad). Parallel plates: **C = ε₀εᵣA ÷ d**. Larger plates, smaller gap, a better insulator between: more. *Show it:* a charged plate on an electroscope. Bring an earthed plate near: the leaf falls (V down, Q the same → C up).

**W = ½CV².** Why ½? The first coulomb goes on for free, the last against the full V. On average V/2.

**In a.c.** a capacitor lets current through, in d.c. it does not.

## Discharge

!draw 360 180 ; - 44,12 44,156 K 2 ; - 44,156 350,156 K 2 ; c B 3 "M44 26 C80 82 110 102 150 122 C200 142 260 150 345 154" ; ~ 44,108 124,108 S 1.5 ; ~ 124,108 124,156 S 1.5 ; t 24 34 "Q₀" 15 ; t 20 112 "37%" 12 ; t 124 172 "RC" 14 ; t 336 172 "t" 14 ; t 24 18 "" 10 | After RC 37% are left, after 5RC less than 1%

**Q = Q₀ e^(−t/RC)**, half-life = 0.69 RC

::: A windscreen wiper on intermittent
? 47 μF through 100 kΩ. When is the voltage down to a half?
RC = 4.7 s; × 0.693
= About 3.3 s. Turn the knob, change R, and the pause changes.
:::

## Force on a wire

**F = BIl** (at right angles). **Fleming’s left hand:** thuMb Motion, First finger Field, seCond Current.

**Derive F = qvB.** In time t the charge q goes the length l = vt. I = q ÷ t. So F = B × (q/t) × vt = **qvB**. ∎

This force is always at right angles to the path. So it changes the direction, never the speed: a **circle**. qvB = mv² ÷ r → r = mv ÷ qB.

::: Northern Lights over Malin Head
? A proton at 1.0 × 10⁶ m/s, B = 5.0 × 10⁻⁵ T.
r = 1.67 × 10⁻²⁷ × 1.0 × 10⁶ ÷ (1.6 × 10⁻¹⁹ × 5.0 × 10⁻⁵)
= About 209 m. They spiral along the field lines towards the poles. In May 2024 they were seen from every county.
:::

**The ampere** was once defined by two wires 1 m apart that pull with 2 × 10⁻⁷ N on each metre. Currents in the same direction *attract*.

## Induction

**Faraday:** the e.m.f. is proportional to the *rate of change* of the flux. **Lenz:** its direction is such as to *oppose* the change.

**E = −N ΔΦ ÷ Δt**, Φ = BA

::: Pull the coil out
? 200 turns, 25 cm², B = 0.40 T; out in 0.10 s.
ΔΦ = 0.40 × 25 × 10⁻⁴ = 1.0 × 10⁻³ Wb
200 × 1.0 × 10⁻³ ÷ 0.10
= 2.0 V
:::

*Show Lenz:* a strong magnet falls through a **copper pipe** slowly, like through honey. A piece of iron falls fast. If it helped the change instead, the magnet would get faster and faster: energy for nothing.

## The man in Maynooth, with numbers

Callan’s **induction coil** (1836/37): few thick turns inside, many thin ones outside, iron in the middle. Break the current *suddenly*: Δt small → E huge. His great coil had about 50 km of secondary wire and made sparks 40 cm long. He had insulated the wire by hand, with beeswax and gutta-percha.

**Transformer:** V_s ÷ V_p = N_s ÷ N_p, **only with a.c.**

::: From Moneypoint
? 900 MW at 400 kV. What is the current? How much is lost in a line of 6 Ω? And at 100 kV?
I = 9.0 × 10⁸ ÷ 4.0 × 10⁵ = 2,250 A; I²R, about 30 MW: 3.4%
At a quarter of V: 4 × I, 16 × the loss
= At 100 kV it would be 486 MW: more than half!
:::

(In truth one uses three wires and several lines. The factor of 16 stays.)

**r.m.s.:** V_rms = V₀ ÷ √2. The 230 V from the socket peaks at 325 V.

## Test yourself

1. Two 6 μF capacitors in series: what is C?
2. A coil turns twice as fast. What happens to the e.m.f.?
3. Why does the lamp of a circuit with a coil light up a little late?

*Answers: 1. 3 μF. 2. it doubles, and so does the frequency. 3. self-induction: a back e.m.f. opposes the growing current.*
