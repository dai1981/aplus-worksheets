## A hundred times a second the lamp goes out

Your 50 Hz lamp gets no current a hundred times a second. You do not notice it, but film a cheap LED with a phone in slow motion and you see it flicker. Because voltage and current swing, they can be *out of step*. That is what the chapter is about.

> v = V₀ sin ωt, V_rms = V₀/√2 = 0.707 V₀

::: What does 230 V mean?
? What is the peak value? For which voltage must the insulation of a plug be made?
230 × 1.414 is about 325
= 325 V. Meters show rms: the DC value that would give the same *heat*. Average over a whole period: zero.
:::

## Who comes first?

| Part | Resists with | Current |
| R | R | in step |
| L | X_L = ωL | *lags* 90° |
| C | X_C = 1/(ωC) | *leads* 90° |

Memory aid: **CIVIL**: in C, I before V; V before I in L.

!fn 0 6.28 -1.2 1.2 1.57 0.5 sin(x) -cos(x) | Voltage (first curve) and current in a coil (second): a quarter period behind

For DC (ω = 0): a coil is just wire, a capacitor is a gap. At very high frequency it is the other way round. L and C use *no* power on average: they borrow and give back.

## Series LCR

The phasor picture (required *only* for this circuit): V_R to the right, V_L up, V_C down.

> Z = √(R² + (X_L − X_C)²), tan φ = (X_L − X_C)/R

::: Voltages that do not add up
? A voltmeter shows R: 80 V, L: 100 V, C: 40 V. What does the source have? Is it 220 V?
√(80² + (100 − 40)²) = 100
= 100 V. Voltages add like arrows and not like numbers. V_L alone is as large as the whole source.
:::

::: From start to finish
? R = 30 Ω, X_L = 70 Ω, X_C = 30 Ω, 200 V. Find Z, I, cos φ, P.
√(30² + 40²) = 50
200 ÷ 50 = 4
30 ÷ 50 = 0.6
200 × 4 × 0.6 = 480
= 50 Ω, 4 A, 0.6, 480 W. Check: I²R = 16 × 30 = 480. Only R uses power.
:::

## Resonance: tuning in

X_L = X_C: Z = R, smallest; I largest; cos φ = 1.

> ω₀ = 1/√(LC)

!fn 0.2 3 0 5 1 1 1/sqrt(0.04+(x-1/x)^2) 1/sqrt(0.36+(x-1/x)^2) | Current against ω/ω₀. Small R: high and sharp. Large R: low and broad.

::: Vividh Bharati on 103.7 MHz
? L = 0.1 µH. Which C must the receiver set?
C = 1 ÷ (4π²f²L) = 1 ÷ (39.5 × 1.0754 × 10¹⁶ × 10⁻⁷) F
39.5 × 1.0754 is about 42.5
= About 2.4 × 10⁻¹¹ F, that is 24 pF. The set swings with *one* station, though all of them arrive at the aerial.
:::

At resonance V_L and V_C can each be far larger than the source. They only cancel each other. Danger!

## Power factor

> P = V_rms I_rms cos φ

**Wattless current:** cos φ = 0. A factory with many motors has a low cos φ: more current for the same work, more loss in the lines. The power company charges a penalty; one connects *capacitors*. Our household meter counts true watts only.

## Transformer

> V_s/V_p = N_s/N_p = I_p/I_s (ideal)

::: Why not send 230 V?
? A village needs 100 kW through a line of 2 Ω. Loss at 230 V? At 11 kV?
100000 ÷ 230 is about 435 A; 435² × 2 is about 378000 W: more than what is sent. Impossible!
100000 ÷ 11000 is about 9.1 A; 9.1² × 2 is about 165 W
= At 11 kV only 165 W are lost. High voltage makes electricity able to travel.
:::

Four losses: copper (thick wire), eddy currents (laminations), hysteresis (soft core), flux leakage (wind one over the other). *Loss + remedy = 2 marks each.*

A transformer with DC: burns out, for only the small R of the coil is left.

## What is examined

Derivation of Z with the phasor, resonance curve, transformer. No derivation for Q or for LC oscillations (dropped). Practical: frequency of the mains with a **sonometer**.

**On graph paper:** R = 10 Ω, L = 0.1 H, C = 100 µF. Work out X_L, X_C and Z for f = 20, 30, 40, 50, 60, 80, 100 Hz. Plot all three. Where do X_L and X_C cross? Is Z lowest there? What would change if the capacitor were halved?
