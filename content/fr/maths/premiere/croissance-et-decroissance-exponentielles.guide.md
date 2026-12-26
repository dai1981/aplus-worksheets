## Le même modèle, partout
Bactéries, médicament dans le sang, intérêts continus, radioactivité : une grandeur varie **proportionnellement à elle-même**. Le modèle est f(t) = A × e^(kt).

| Élément | Signification |
| A | valeur au départ, f(0) |
| k > 0 | croissance |
| k < 0 | décroissance |
| e^k | facteur par unité de temps |

!fn 0 10 0 10 2 2 2.718281828^(0.25*x) ~9*2.718281828^(-0.3*x) .A,0,1 .B,0,9 | Trait plein : k = 0,25, départ 1. Pointillés : k = −0,3, départ 9. Aucune des deux ne touche l’axe.

## De k au pourcentage
Avec k = 0,05, la hausse par unité de temps n’est pas 5 %, mais e^(0,05) − 1 ≈ 5,13 %. Pour k petit, les deux sont proches, car e^k ≈ 1 + k : c’est l’approximation affine en 0.

::: f(t) = 500e^(−0,2t), t en heures
? Quelle baisse par heure ?
e^(−0,2) ≈ 0,819
0,819 − 1 = −0,181
= Environ 18 % de baisse chaque heure
:::

## L’équation cachée : f′ = k f
f′(t) = A × k × e^(kt) = k × f(t). La vitesse de variation est proportionnelle à la quantité présente. Quand il reste deux fois moins de médicament, il s’élimine deux fois moins vite.

Une pente se lit donc tout de suite : pour f(t) = 20e^(−0,5t), f′(0) = −10.

## Discret ou continu ?
u_n = 1 000 × 1,04ⁿ compte les années entières. f(t) = 1 000e^(kt), avec e^k = 1,04, donne une valeur à **tout** instant, même après 2,5 ans. Aux instants entiers, les deux coïncident. On passe de l’une à l’autre en cherchant k tel que e^k = q : à la calculatrice, k ≈ 0,0392.

## Demi-vie et temps de doublement
Le temps nécessaire pour diviser par 2 est **toujours le même**, quel que soit le départ. Demi-vie de 6 h : 80 mg, 40 mg à 6 h, 20 mg à 12 h, 10 mg à 18 h. Après n demi-vies, il reste A × 0,5ⁿ.

> Le carbone 14 a une demi-vie d’environ 5 700 ans. Un os contient le quart du carbone 14 initial : quel âge ?

Un quart, c’est deux demi-vies : environ 11 400 ans.

## Chercher un seuil par balayage
```py n
from math import exp
t = 0
while 500 * exp(-0.2 * t) >= 50:
    t = t + 0.1
print(round(t, 1))
---
11.6
```

Au bout de 11,6 h, il reste moins de 50 mg, un dixième. En terminale, le logarithme donnera la valeur exacte.

## Choisir entre deux modèles
| t | 0 | 1 | 2 | 3 |
| P | 40 | 48 | 57,6 | 69,1 |

Différences : 8, 9,6, 11,5. Quotients : 1,2, 1,2, 1,2. Les quotients sont constants : modèle **exponentiel**. Si les différences l’étaient, il serait affine.

## Un modèle n’est pas éternel
Des bactéries qui doublent toutes les 20 minutes rempliraient une pièce en deux jours. Elles s’arrêtent avant, faute de nourriture. Tout exercice honnête précise l’intervalle de temps où le modèle est valable.

## Lire l’énoncé
- « f décroît de 18 % par heure » : facteur 0,82, pas k = 0,18.
- « à l’instant initial » : t = 0.
- L’unité de t est dans l’énoncé : heures ou minutes changent k.

## La mousse qui retombe
Verse un soda bien pétillant dans un verre haut. Note la hauteur de la mousse toutes les 10 secondes. Calcule les quotients successifs. Sont-ils à peu près constants ? Alors la mousse suit une loi exponentielle. Trouve son temps de demi-vie sur ton graphique, puis change de boisson et recommence. Un article scientifique a réellement comparé des boissons ainsi. Ta courbe peut désigner la mousse la plus tenace de la maison.
