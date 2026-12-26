## Les deux dernières dérivées usuelles
> sin′ = cos et cos′ = −sin

Lis-les sur les courbes : là où le sinus monte le plus vite, en 0, sa pente vaut cos 0 = 1. Là où il culmine, en {π//2}, cos {π//2} = 0. Et le cosinus **descend** juste après 0, d’où le signe moins.

!fn -3.2 6.4 -2 2 1 1 sin(x) ~cos(x) | Trait plein : sin. Pointillés : sa dérivée, cos.

Dériver quatre fois ramène au départ : sin, cos, −sin, −cos, sin.

## Avec une fonction à l’intérieur
::: f(x) = 3 cos(2x − {π//4})
? Dérive.
u = 2x − {π//4}, u′ = 2
f′(x) = 3 × (−2) sin(2x − {π//4})
= f′(x) = −6 sin(2x − {π//4})
:::

::: g(x) = sin²x
? Dérive.
g = u² avec u = sin x
= g′(x) = 2 sin x cos x
:::

## Étudier : réduire l’intervalle
1. **Période** : sin(ax + b) a pour période {2π//a}. On étudie sur une seule période.
2. **Parité** : on étudie la moitié.
3. Dérivée, signe, tableau.
4. On reconstruit par symétrie, puis par translation.

::: f(x) = cos x + {1/2} cos 2x sur [0 ; π]
? Variations ?
f′(x) = −sin x − sin 2x = −sin x(1 + 2 cos x), car sin 2x = 2 sin x cos x
Sur ]0 ; π[, sin x > 0
1 + 2 cos x s’annule quand cos x = −{1//2}, x = {2π//3}
= ↘ jusqu’à {2π//3}, puis ↗. Minimum −{3//4}
:::

## Équations et inéquations
| Équation | Solutions, à 2π près |
| cos x = cos a | a et −a |
| sin x = sin a | a et π − a |

Inéquation cos x ≥ {1/2} sur ]−π ; π] : trace la verticale d’abscisse {1/2}, garde l’arc **à droite** : [−{π//3} ; {π//3}]. Pour sin x < {√2//2}, garde l’arc sous l’horizontale.

Le cercle est plus sûr que toute formule. Dessine-le à chaque fois.

## Limites
Ni sin ni cos n’ont de limite en +∞ : ils oscillent. Mais {sin x//x} → 0 en +∞ (gendarmes), et {sin x//x} → **1** en 0, car c’est le taux de variation de sin en 0, donc cos 0.

Cette dernière limite n’a de sens qu’en radians. C’est la raison pour laquelle on a quitté les degrés.

::: {sin 3x//x} en 0
? Limite ?
{sin 3x//x} = 3 × {sin 3x//3x}
Quand x → 0, 3x → 0 et le quotient tend vers 1
= 3
:::

## Oscillations amorties
f(x) = e^(−x) cos x : encadrée par −e^(−x) et e^(−x), elle tend vers 0. f′(x) = −e^(−x)(cos x + sin x). Les ressorts et les cordes de guitare vivent sur cette courbe.

## Le lien avec la physique
Une grandeur de la forme A cos(ωt + φ) vérifie y″ = −ω²y. Un pendule léger, un circuit électrique, un bateau au mouillage : même équation. Vérifie en dérivant deux fois.

## Pièges
- (cos x)′ = **−**sin x.
- sin 2x n’est pas 2 sin x : essaie x = {π//2}.
- sin²x + cos²x = 1, mais sin(x²) n’a rien à voir.

## Le pendule de clés
Suspends un trousseau à un fil de 25 cm. Compte 20 balancements complets : environ 20 secondes. À 1 m, environ 40. Quatre fois plus long, deux fois plus lent. La théorie donne T = 2π√({L/g}). Trouve g à partir de tes mesures. À moins de 5 % de 9,8 m/s², bravo. Et si tu lances plus fort ? Presque rien ne change, tant que l’angle reste petit : c’est l’approximation sin x ≈ x qui rend les horloges possibles.
