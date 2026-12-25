## From the apple to Aryabhata’s satellite

In 1975 India’s first satellite, *Aryabhata*, went into orbit. One law governs its path and the fall of an apple. Your task in Class 11: derive everything from **F = GMm ÷ r²**. Four derivations, and the chapter is done.

## Kepler’s three sentences

1. The orbit is an ellipse, the Sun in *one focus*.
2. Equal areas in equal times: near the Sun faster. (Conservation of angular momentum.)
3. T² ∝ a³.

::: How long is a year on Mars?
? Mars is 1.52 times as far from the Sun as the Earth. How long is its year?
1.52³ is about 3.51
√3.51 is about 1.87
= About 1.87 Earth years. No mass, no G was needed: only the *ratio*.
:::

Derive the third law for circles: GMm/r² = mv²/r, and v = 2πr/T. That gives T² = 4π²r³/GM.

## How g changes

> surface: g = GM/R²
>
> height h: g(h) = g ÷ (1 + h/R)², for small h about g(1 − 2h/R)
>
> depth d: g(d) = g(1 − d/R)

Why *linear* in the ground? Only the inner ball of radius R − d pulls. The shell above cancels itself. At the centre g is zero: a shell pulls from all sides alike.

!fn 0 5 0 12 1 2 9.8*x 9.8/x^2 | g in m/s² against the distance from the centre in Earth radii. The two curves meet at the surface (1; 9.8). The true g is always the lower one: the straight line inside, the falling curve outside.

::: Up or down?
? At what depth is g as small as at a height of 32 km? (small distances)
2h/R = d/R
2 × 32 = 64
= At 64 km. Going *up* weakens g twice as fast as going down.
:::

::: The ISS is not “without gravity”
? The space station flies 400 km high. How large is g there? (R = 6400 km, g = 9.8)
1 + 400 ÷ 6400 = 1.0625
9.8 ÷ 1.0625² is about 8.68
= 8.7 m/s², almost 90%. The astronauts float because they *fall together with the station*.
:::

## Potential energy is negative

Far away it is zero. On coming closer you lose energy. So

> U = −GMm ÷ r (derive by ∫GMm/r² dr from r to infinity)

mgh is only the approximation close to the ground.

## Getting away

To escape, kinetic plus potential energy must be at least zero:

> ½mv² = GMm/R → **vₑ = √(2GM/R) = √(2gR)**, 11.2 km/s

It does *not* depend on the mass or the direction. The Moon with 2.4 km/s cannot keep an atmosphere: warm gas molecules are now and then faster.

## Staying up

> v₀ = √(GM/r), close to the Earth √(gR), 7.9 km/s, so vₑ = √2 v₀
>
> total energy E = −GMm/2r

::: A paradox
? A satellite is slowed by thin air. Does it get slower or faster?
E falls (becomes more negative), so r gets smaller.
v = √(GM/r) gets larger.
= Faster! The kinetic energy goes up by x, the potential goes down by 2x, and x turns into heat.
:::

::: Where is GSAT parked?
? For what height is T = 24 h? (g = 9.8, R = 6.4 × 10⁶ m)
r³ = gR²T² ÷ 4π²
r is about 4.22 × 10⁷ m = 42200 km
42200 − 6400 = 35800
= About 36,000 km, above the equator, turning with the Earth from west to east. INSAT and GSAT stand there for TV and weather.
:::

A **polar** satellite flies at only 500 to 900 km, about 14 times a day over the poles, while the Earth turns below: ideal for the Cartosat maps and for finding fields under water. In the current list the comparison is general knowledge more than exam matter, but it fits a case study.

## Do not mix up

- *G* is universal, *g* depends on place.
- Weight zero in orbit: *apparent* weight. The pull is there.
- r is measured from the **centre**. The height 400 km means r = 6800 km. The most frequent mistake of the whole chapter!

::: Between Earth and Moon
? The Earth has 81 times the mass of the Moon, distance 3,84,000 km. Where do their pulls balance?
81/x² = 1/(d − x)², so 9(d − x) = x
x = 0.9d, that is 0.9 × 384000 = 345600
= 3,45,600 km from the Earth’s centre. *Chandrayaan* had to pass this hill, and after it the Moon did the pulling.
:::

**Write it yourself:** plot T² against r³ for the four large moons of Jupiter (look up the data). A straight line through zero. From the slope 4π²/GM calculate the mass of Jupiter. You have weighed a planet with a pencil.
