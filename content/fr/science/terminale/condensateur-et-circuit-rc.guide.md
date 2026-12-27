## L’écran qui te sent
Pose le doigt sur ton téléphone : il réagit. Pose un crayon en bois : rien. L’écran contient un quadrillage de minuscules **condensateurs**. Ton doigt, conducteur, modifie leur capacité. Le processeur mesure… une durée.

## Un réservoir de charges
Deux **armatures** conductrices séparées par un isolant. L’une porte +q, l’autre −q.

- **q = C × u** ; C, la **capacité**, en farads (F).
- L’intensité est le débit de charge : i = dq ÷ dt, donc **i = C × du ÷ dt**.

La capacité augmente quand la surface grandit ou quand l’écart diminue : c’est le principe des **capteurs** d’humidité, de niveau, d’accélération.

| Préfixe | Valeur |
| µF | 10⁻⁶ F |
| nF | 10⁻⁹ F |
| pF | 10⁻¹² F |

::: Un défibrillateur
? C = 100 µF chargé sous 2 000 V. Charge ? Si elle passe en 4,0 ms, quelle intensité moyenne ?
q = 100 × 10⁻⁶ × 2 000 = 0,20 C
0,20 ÷ 0,0040 = 50
= 50 A : très bref, mais assez pour relancer un cœur
:::

## Le circuit RC série
!draw 360 180 ; - 60,36 300,36 K 3 ; - 60,36 60,150 K 3 ; - 60,150 300,150 K 3 ; - 300,36 300,84 K 3 ; - 300,98 300,150 K 3 ; o 60 93 20 W+K ; t 60 93 "E" 16 K ; r 140 24 70 24 W+K 2 ; t 175 37 "R" 15 K ; - 278,84 322,84 K 5 ; - 278,98 322,98 K 5 ; t 254 92 "C" 16 K ; > 344,118 344,64 B ; t 334 138 "u" 16 B ; > 88,62 128,62 R ; t 108 80 "i" 15 R | Loi des mailles : E = R × i + u.

En remplaçant i par C du ÷ dt : **R C × du ÷ dt + u = E**.

**Charge** (u(0) = 0) : u = E × (1 − e^(−t ÷ τ)).
**Décharge** (u(0) = E) : u = E × e^(−t ÷ τ).
Avec **τ = R × C**.

## Vérifier une solution
On te donne la forme u = A + B e^(−t ÷ τ). Méthode :
1. Dériver : du ÷ dt = −(B ÷ τ) e^(−t ÷ τ).
2. Remplacer : le terme en exponentielle disparaît si τ = RC, il reste A = E.
3. Condition initiale : u(0) = 0 donne B = −E.

C’est la démarche demandée au bac. Un résultat récité sans elle rapporte peu.

## Lire τ sur la courbe
!fn 0 10 0 6 2 1 5*(1-exp(-x/2)) 2.5*x@0:2 5+0*x .A,2,3.16 | Charge sous E = 5 V, τ = 2 ms. La tangente à l’origine coupe l’asymptote à t = τ. Au point A : 63 % de E.

| t | Charge |
| τ | 63 % |
| 3τ | 95 % |
| 5τ | 99 % |

::: Un minuteur
? Une lampe s’éteint quand u descend à 2,0 V. Décharge depuis 12 V, R = 220 kΩ, C = 470 µF. Durée ?
τ = 220 × 10³ × 470 × 10⁻⁶ ≈ 103 s
12 e^(−t ÷ τ) = 2,0, donc t = τ × ln 6
103 × 1,79 ≈ 185
= environ 3 min
:::

::: Le doigt sur l’écran
? R = 1,0 MΩ. C passe de 10 pF à 12 pF. De combien varie τ ?
10⁶ × 10 × 10⁻¹² = 10 µs
10⁶ × 12 × 10⁻¹² = 12 µs
= +2 µs : facile à mesurer pour un microcontrôleur
:::

## Simuler sans exponentielle
La méthode d’Euler avance pas à pas avec du = (E − u) ÷ τ × dt.

```py
E = 5.0
tau = 2.0
dt = 0.01
u = 0.0
t = 0.0
while t < tau:
    u = u + (E - u) / tau * dt
    t = t + dt
print("u(tau) =", round(u, 1), "V")
print("soit", round(100 * u / E), "%")
---
u(tau) = 3.2 V
soit 63 %
```

## Ce qui varie, ce qui ne varie pas
- u est **continue** : elle ne saute jamais. i peut sauter.
- En régime permanent, i = 0 : le condensateur se comporte comme un interrupteur ouvert.
- E ne change pas τ, seulement la valeur finale.
- Vérification d’unité : Ω × F = s.

**Sécurité** : un condensateur de flash ou de four garde sa charge débranché. On n’ouvre pas ces appareils.

## Questions de compréhension
Que devient la courbe de charge si on double R ? si on double C ? si on double E ? Dessine les trois à main levée sur le même graphique que l’originale. Puis vérifie avec un tableur ou le programme ci-dessus.
