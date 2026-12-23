## Random, and yet exact

Nobody can say *when* a nucleus will decay. But in 1 g there are 10²¹, and then chance becomes a law.

::: Derive the law
? In each second the same *fraction* λ decays: ΔN ÷ Δt = −λN. What function has a gradient in proportion to itself?
= The exponential: N = N₀e^(−λt). Put N = ½N₀: ln 2 = λT½
:::

::: Units first
? 2.0 μg of iodine-131 (T½ = 8.02 days). Activity?
N = 2.0 × 10⁻⁶ ÷ 131 × 6.02 × 10²³ = 9.2 × 10¹⁵
λ = 0.693 ÷ (8.02 × 86400) = 1.00 × 10⁻⁶ s⁻¹
= 9.2 × 10⁹ Bq
:::

::: Straight line
? You plot ln A against t. What do gradient and intercept mean?
= −λ and ln A₀. Before that: subtract the background!
:::

## A calendar in bones

Living things have the same share of ¹⁴C as the air: 0.25 Bq in each gram of carbon. After death it only becomes less (T½ = 5,730 years).

::: Cheddar Man
? In 1903 a skeleton was found in Gough’s Cave in Somerset. Today 0.082 Bq per gram. How old?
ln(0.25 ÷ 0.082) = 1.115
1.115 ÷ 0.693 × 5730 is about 9219
= About 9,000 years. In 1997 his DNA was compared with that of people in the village. A history teacher, who lived half a mile away, had the same rare sequence on his mother’s side
:::

::: Why not for everything?
? A dinosaur bone, a photo from 1950, a stone axe?
= Bone: after 50,000 years hardly anything is left to measure. Photo: too little has decayed. Stone never lived; date the wood beside it
:::

## Inverse square law: with a zero error

| d (cm) | 10 | 20 | 30 | 40 |
| corrected count per s | 173.6 | 51.7 | 24.4 | 14.2 |
| 1 ÷ √C | 0.0759 | 0.139 | 0.202 | 0.265 |

!fn -5 45 0 0.3 5 0.05 0.00631*x+0.0127 10,0.0759 20,0.139 30,0.202 40,0.265 | Across: d in cm. Up: 1 ÷ √C.

::: Why does the line not go through 0?
? It cuts the axis at −2 cm. What does that mean?
= The source sits 2 cm deeper inside the holder than where you measured from. True distance = d + 2 cm. Plotting it like this makes an unknown error visible
:::

## How big is a nucleus?

1. **Closest approach** of an alpha: ½mv² = Q₁Q₂ ÷ (4πε₀r). Gives an upper limit.
2. **Electron diffraction**: better, since electrons do not feel the strong force.

::: Closest approach
? 5.0 MeV alpha to gold (Z = 79).
r = 8.99 × 10⁹ × 2 × 79 × (1.60 × 10⁻¹⁹)² ÷ (5.0 × 1.60 × 10⁻¹³)
= 4.5 × 10⁻¹⁴ m
:::

R = r₀A^(1/3), r₀ = 1.2 fm.

::: Show that all nuclei are equally dense
Volume = (4/3)πr₀³ × A, mass = A × u
A cancels.
= 2.3 × 10¹⁷ kg m⁻³, for hydrogen as for uranium. A teaspoon would weigh a thousand million tonnes: neutron stars are made of this
:::

## The curve that explains the stars

!draw 440 210 ; - 40,180 424,180 K 2 ; - 40,180 40,14 K 2 ; c B 4 "M42 178L48 146L50 160L54 62L66 74C80 48 100 34 122 30C200 30 300 46 410 62" ; o 54 62 5 R ; t 88 100 "helium-4" 13 R ; o 122 30 5 R ; t 130 18 "iron-56" 13 R ; o 410 62 5 R ; t 382 86 "uranium-238" 13 R ; > 60,130 104,130 O ; t 150 134 "fusion" 14 O ; > 380,120 330,120 G ; t 290 124 "fission" 14 G ; t 20 60 "MeV" 12 ; t 20 76 "per" 12 ; t 20 92 "nucleon" 9 ; t 236 200 "nucleon number A" 13 | Upwards means more tightly bound. Both ways to iron give out energy.

::: Binding energy of helium-4
? 2 × 1.00728 + 2 × 1.00867 − 4.00151 (u).
2.01456 + 2.01734 = 4.0319
4.0319 − 4.00151 = 0.03039
0.03039 × 931.5 is about 28.3
28.3 ÷ 4 = 7.075
= 28.3 MeV, 7.1 for each nucleon
:::

::: Fission from the curve alone
? U-235 (7.6 MeV per nucleon) splits into two of about 8.5.
8.5 − 7.6 = 0.9
0.9 × 235 = 211.5
= About 200 MeV. Burning one atom of carbon gives 4 eV
:::

::: Fusion: why so hot?
= The nuclei repel each other, and must come within 10⁻¹⁵ m, for only there does the strong force act
:::

At Culham near Oxford the **JET** machine heated hydrogen to 150 million °C, ten times as hot as the middle of the Sun. In its last run in 2023 it gave 69 MJ in 5 seconds, the record: enough to boil about 200 litres of water.

## A reactor in five words

| Part | Job | e.g. |
| fuel rods | thin, so that neutrons get out | uranium |
| **moderator** | *slows* neutrons, so that they are captured | water, graphite |
| **control rods** | absorb neutrons | boron |
| coolant | carries heat away | water, CO₂ |
| shielding | concrete, stops neutrons and γ | |

::: Moderator or control rod?
? Students mix them up. What happens to the reaction if you take each out?
= Without a moderator it stops (neutrons are too fast). Without control rods it runs away
:::

Calder Hall in Cumbria was opened in 1956, the first nuclear power station in the world to feed a public grid on a large scale.

::: Waste
? Why do used rods first lie under water for years?
= The products are very active and hot. After that: turned into glass, in steel, and deep down in stable rock
:::
