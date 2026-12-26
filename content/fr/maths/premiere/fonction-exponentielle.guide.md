## Une fonction égale à sa propre pente
On cherche une fonction dérivable telle que **f′ = f** et f(0) = 1. On admet qu’il en existe une, et une seule : l’exponentielle, notée exp. À chaque instant, elle grandit à une vitesse égale à sa taille.

!fn -3 3 -1 9 1 1 2.718281828^x ~x+1 .A,0,1 .B,1,2.72 | La courbe passe par (0 ; 1) avec une pente 1, et par (1 ; e). Pointillés : la tangente y = x + 1.

e = exp(1) ≈ 2,718. Comme π, ce nombre ne s’écrit ni en fraction ni avec un nombre fini de décimales.

## La construire par petits pas : Euler
Si f′ = f, alors f(x + h) ≈ f(x) + h × f(x) = (1 + h)f(x). On avance pas à pas.

```py n
def euler(n):
    y = 1
    for k in range(n):
        y = y * (1 + 1 / n)
    return y

for n in [1, 10, 100, 1000]:
    print(n, round(euler(n), 4))
---
1 2.0
10 2.5937
100 2.7048
1000 2.7169
```

On obtient aussi (1 + {1/n})ⁿ, une suite qui approche e.

## Les règles des puissances
| Règle | Exemple |
| e^(a+b) = e^a × e^b | e³ × e² = e⁵ |
| e^(a−b) = e^a ÷ e^b | e⁵ ÷ e² = e³ |
| e^(−a) = 1 ÷ e^a | e^(−1) ≈ 0,37 |
| (e^a)ⁿ = e^(na) | (e²)³ = e⁶ |

::: {e^(3x)//(e^x)²} × e^(1−x)
? Simplifie.
Exposant : 3x − 2x + 1 − x = 1
= e
:::

e² + e³ ne se simplifie pas. On peut seulement factoriser : e²(1 + e).

## Toujours positive, toujours croissante
eˣ = (e^(x/2))², donc eˣ ≥ 0 ; et eˣ × e^(−x) = 1, donc eˣ ≠ 0. Ainsi **eˣ > 0** pour tout x, même négatif. Sa dérivée est elle-même, donc positive : la fonction est strictement croissante.

## Équations
Comme exp est strictement croissante : e^a = e^b ⇔ a = b, et e^a < e^b ⇔ a < b.

::: e^(2x−1) ≤ e^(x+4)
? Résous.
2x − 1 ≤ x + 4
= S = ]−∞ ; 5]
:::

- eˣ = 1 : écris 1 = e⁰, x = 0.
- eˣ = −3 : impossible.
- e^(2x) − 4eˣ + 3 = 0 : pose X = eˣ > 0, X = 1 ou X = 3. La seconde demande le logarithme, en terminale.

## Dériver
(e^(ax+b))′ = a × e^(ax+b).

::: f(x) = (3 − x)eˣ
? Variations.
f′(x) = −eˣ + (3 − x)eˣ = (2 − x)eˣ
eˣ > 0, donc le signe est celui de 2 − x
f(2) = e² ≈ 7,39
= ↗ jusqu’à 2, puis ↘. Maximum e²
:::

Réflexe : **factoriser par eˣ**, puis l’oublier, puisqu’elle est positive.

## Lien avec les suites
u_n = e^(na) est géométrique de raison e^a. L’exponentielle relie les points d’une suite géométrique par une courbe continue.

## Erreurs coûteuses
- (e^(3x))′ = 3e^(3x), pas 3xe^(3x−1) : ce n’est pas une puissance de x.
- e⁰ = 1, pas 0.
- e^(x²) n’est pas (eˣ)².

## La chaînette
Tiens une chaîne ou un collier par ses deux bouts, contre une feuille. La courbe ressemble à une parabole, mais n’en est pas une : son équation, à l’échelle près, est y = {eˣ + e^(−x)//2}. Calque-la, renverse le dessin : tu obtiens la forme d’arche la plus stable. Gaudí suspendait de vraies chaînes pour dessiner ses voûtes. Calcule quelques points avec la calculatrice et superpose. Quel est le minimum de cette fonction ? Dérive : tout se joue en x = 0.
