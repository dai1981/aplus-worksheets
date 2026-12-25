## Two wires that like each other

If you let the same current run through two parallel wires in the same direction, they pull each other together. No charge on them, no magnet near. This little force was for seventy years the *definition* of the ampere, and in every short circuit at a power station it bends thick copper bars.

## The force

> F = qv × B = qvB sin θ, on a wire BIl sin θ

Always at right angles to v *and* to B. So it does **no work**: speed stays, only direction turns.

| Angle between v and B | Path |
| 0° or 180° | straight line |
| 90° | circle |
| anything else | helix |

> r = mv ÷ (qB), T = 2πm ÷ (qB)

T does not contain v! The faster one runs a larger circle in the *same* time.

::: Proton, deuteron, alpha
? All three have the same kinetic energy and enter at right angles. Compare the radii. (m = 1, 2, 4; q = 1, 1, 2)
r ∝ √m ÷ q
√1 ÷ 1 = 1, √2 ÷ 1 = 1.41, √4 ÷ 2 = 1
= 1 : √2 : 1. With the same *momentum* it would be 1 : 1 : ½, with the same *speed* 1 : 2 : 2. Read which one is the same!
:::

**Velocity selector:** qE = qvB, v = E/B goes straight on.

## The field of a current

> Biot–Savart: dB = (µ₀/4π) I dl sin θ/r²

| Shape | B |
| long wire | µ₀I ÷ (2πr) |
| loop, in the centre | µ₀I ÷ (2R) |
| on the axis | µ₀IR² ÷ 2(R² + x²)^(3/2) |
| long solenoid | µ₀nI |

µ₀/4π = 10⁻⁷. So B in the centre of a loop is 2π × 10⁻⁷ × I/R, and near a wire 2 × 10⁻⁷ × I/r. These two save time.

::: Under the power line
? A line 20 m above carries 500 A. What field is on the ground? Compare with the Earth’s field, 4 × 10⁻⁵ T.
2 × 10⁻⁷ × 500 ÷ 20 = 5 × 10⁻⁶ T
4 ÷ 0.5 = 8
= 5 µT, an eighth of the Earth’s.
:::

::: Half and whole
? A wire is bent into a semicircle of 10 cm radius with two straight ends that point to the centre. I = 5 A. B in the centre?
The straight parts point to the centre: sin θ = 0, nothing.
Half of µ₀I/2R: 3.14 × 10⁻⁷ × 5 ÷ 0.1 = 1.57 × 10⁻⁵ T
= 1.57 × 10⁻⁵ T. An arc of angle φ gives the part φ/2π of the full loop.
:::

**Ampère:** ∮B·dl = µ₀I (enclosed). Named in the list: straight wire with derivation. For the *solenoid only qualitative*.

## Two wires

> F/l = µ₀I₁I₂ ÷ (2πd). Same direction: attract.

Unlike charges, where like repels like! Third law fulfilled.

## The coil in the field

> τ = NIAB sin θ, m = NIA

θ is between **B and the normal** of the coil. If the *plane* is parallel to B: θ = 90°, greatest torque. Most common slip of the chapter.

**Moving coil galvanometer:** radial field (torque the same in each position), soft iron core, φ = (NAB/k) I. Current sensitivity NAB/k, voltage sensitivity NAB/(kR). Doubling the turns doubles the first and leaves the *second* unchanged (since R doubles too). A question with a long beard.

::: One galvanometer, two instruments
? G = 50 Ω, full deflection at 2 mA. Turn it into (a) 0–5 A, (b) 0–10 V.
(a) S = 0.002 × 50 ÷ (5 − 0.002) is about 0.02
(b) R = 10 ÷ 0.002 − 50 = 4950
= (a) 0.02 Ω in *parallel*, (b) 4,950 Ω in *series*. An ammeter should have hardly any resistance, a voltmeter as much as possible.
:::

This conversion is also a set experiment of the practicals.

## Checklist

- Direction with the right hand for *positive* charges, for electrons reversed.
- Current out of the page ⊙, into it ⊗: draw the sign.
- “Magnetic force changes the kinetic energy”: never.

Units III and IV (magnetism, induction, AC) together: **17 marks**.

**On graph paper:** B near a straight wire with 10 A for r = 1, 2, 3, 5, 10 cm. Plot B against r and B against 1/r. Which one is a straight line? Its slope is µ₀I/2π: what do you get for µ₀? Then hold a mobile with a magnetometer app near the wire of a car starter or an iron box *(insulated!)*: what does it show, and why nothing steady for AC?
