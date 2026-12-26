## Dériver à l’envers
F est une primitive de f sur I si F′ = f. La question change de sens : non plus « quelle est la pente ? », mais « quelle fonction a cette pente ? ».

Une primitive n’est jamais seule : x², x² + 5, x² − 100 ont la même dérivée, 2x.

::: Deux primitives diffèrent d’une constante
? Démontre-le.
F′ = f et G′ = f sur un intervalle
(F − G)′ = 0
Une fonction de dérivée nulle sur un intervalle est constante
= F − G = k
:::

## Le formulaire, lu de droite à gauche
| f | Une primitive F |
| xⁿ | {x^(n+1)//n + 1} |
| {1/x}, x > 0 | ln x |
| {1//√x} | 2√x |
| eˣ | eˣ |
| cos x | sin x |
| sin x | −cos x |

Et avec une composée : u′e^u donne e^u ; {u′//u} donne ln u (u > 0) ; u′uⁿ donne {u^(n+1)//n + 1}.

## Faire apparaître u′
::: f(x) = xe^(x²)
? Une primitive ?
u = x², u′ = 2x : il manque un facteur 2
f(x) = {1/2} × 2x e^(x²)
= F(x) = {1/2}e^(x²)
:::

On peut ajuster une **constante**, jamais une fonction de x. Pour e^(x²) seul, aucune formule n’existe.

Vérifie toujours en **dérivant** : c’est immédiat, et infaillible.

## Condition initiale
f(x) = 6x² − 4x + 1 et F(1) = 3. F(x) = 2x³ − 2x² + x + k. F(1) = 1 + k = 3, k = 2. Une seule primitive passe par un point donné.

## y′ = ay
Solutions : y = Ce^(ax), avec C réel.

::: Pourquoi n’y en a-t-il pas d’autres ?
? Soit y une solution. Pose z(x) = y(x)e^(−ax).
z′ = y′e^(−ax) − aye^(−ax) = (y′ − ay)e^(−ax) = 0
z est constante, égale à C
= y = Ce^(ax)
:::

Cette démonstration est exigible. Elle retrouve, sans l’admettre, l’unicité de l’exponentielle.

## y′ = ay + b
Cherche d’abord la solution **constante** : 0 = ay + b, y = −{b/a}. Puis ajoute Ce^(ax).

::: y′ = −0,5y + 10, y(0) = 80
? Résous.
Constante : y = 20
y = Ce^(−0,5t) + 20
80 = C + 20, C = 60
= y(t) = 60e^(−0,5t) + 20
:::

!fn 0 10 0 80 2 20 60*2.718281828^(-0.5*x)+20 ~20 .A,0,80 | Un objet à 80 °C se refroidit vers la température de la pièce, 20 °C.

La limite, 20, est l’**équilibre**. Refroidissement, vitesse d’un parachutiste, charge d’un condensateur : la même courbe.

## Avec un second membre
Pour y′ = 2y + x, l’énoncé propose une solution particulière g ; tu vérifies que g′ = 2g + x, puis tu montres que y − g vérifie y′ = 2y. Solutions : Ce^(2x) + g(x).

## Euler, pas à pas
```py n
y, t, h = 80, 0, 0.01
while t < 2 - 1e-9:
    y = y + h * (-0.5 * y + 10)
    t = t + h
print(round(y, 1))
---
42.0
```

Valeur exacte : 60e^(−1) + 20 ≈ 42,1. L’algorithme n’a pas eu besoin de la formule ; il marche aussi pour les équations que personne ne sait résoudre.

## Confusions
- Primitive de e^(3x) : {1/3}e^(3x), et non 3e^(3x).
- Primitive de {1//x²} : −{1/x}, pas ln(x²).
- La constante C se détermine à la fin, sur la solution **complète**.

## L’heure du café froid
Fais bouillir de l’eau, note la température toutes les 3 minutes pendant une demi-heure. Mesure aussi la pièce. Avec deux relevés, trouve C et a dans T(t) = Ce^(at) + P, où P est la température de la pièce. Prévois la température à 45 minutes. Des enquêteurs utilisent ce raisonnement, avec beaucoup de précautions, pour estimer l’heure d’un événement. Ton prédicteur se trompe-t-il de moins de 2 degrés ? Recommence avec un couvercle : c’est a qui change, pas l’équation.
