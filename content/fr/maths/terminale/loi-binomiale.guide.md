## Compter les succès
On répète n fois, de façon **indépendante**, la même épreuve à deux issues : succès (p) ou échec (1 − p). X compte les succès. Alors X suit la loi binomiale ℬ(n ; p).

Justifier au bac demande **quatre** éléments : une épreuve à deux issues, répétée n fois, identique et indépendante, X égale au nombre de succès. Il manque souvent le dernier.

## D’où vient la formule ?
::: P(X = k)
? Raisonne sur l’arbre.
Un chemin avec k succès et n − k échecs a pour probabilité pᵏ(1 − p)^(n−k)
Combien de tels chemins ? Autant que de façons de placer k succès parmi n
= P(X = k) = (k parmi n) × pᵏ × (1 − p)^(n−k)
:::

Le coefficient binomial compte des **chemins**. Voilà le lien avec le dénombrement.

::: ℬ(6 ; 0,3), P(X = 2)
? Calcule.
(2 parmi 6) = 15
15 × 0,09 × 0,2401
= Environ 0,324
:::

## Reconnaître les questions
| Phrase | Calcul |
| exactement 4 | P(X = 4) |
| au plus 4 | P(X ≤ 4) |
| au moins 4 | 1 − P(X ≤ 3) |
| moins de 4 | P(X ≤ 3) |
| entre 4 et 9 | P(X ≤ 9) − P(X ≤ 3) |

Ta calculatrice donne P(X = k) et P(X ≤ k). Le passage de 4 à **3** est la source de presque toutes les erreurs.

## Au moins un succès
1 − (1 − p)ⁿ. Combien de lancers pour avoir au moins un six avec une probabilité supérieure à 0,99 ? 1 − ({5/6})ⁿ > 0,99, soit n ln({5/6}) < ln 0,01, n > 25,3 : **26** lancers. Le logarithme revient, avec son changement de sens.

## Espérance, variance
E(X) = np, V(X) = np(1 − p), σ(X) = √(np(1 − p)). Preuve élégante : X est la somme de n variables de Bernoulli indépendantes, chacune d’espérance p et de variance p(1 − p). On additionne.

!graph 5 25 0:3 1:12 2:23 3:27 4:20 5:10 6:4 7:1 | ℬ(10 ; 0,3), probabilités en %. Le sommet est en 3 = np, et la forme n’est pas tout à fait symétrique.

## Surréservation
> Un avion de 100 places. Chaque passager se présente avec la probabilité 0,92. La compagnie vend 105 billets. Quel risque ?

X, nombre de présents, suit ℬ(105 ; 0,92). On cherche P(X > 100) = 1 − P(X ≤ 100).

```py n
from math import comb

def binom(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)

for vendus in range(101, 109):
    risque = sum(binom(vendus, 0.92, k) for k in range(101, vendus + 1))
    if risque > 0.05:
        print(vendus, round(risque, 3))
        break
---
105 0.071
```

Avec un risque limité à 5 %, elle ne devrait pas dépasser 104 billets. Et si des familles voyagent ensemble, l’indépendance est douteuse : le modèle devient trop optimiste.

## Tirage sans remise
Interroger 100 personnes différentes n’est pas exactement une répétition indépendante. Si la population est très grande devant l’échantillon, on **assimile** le tirage à un tirage avec remise. Écris cette phrase : elle est attendue.

## Fautes courantes
- Oublier (k parmi n).
- Prendre p pour la probabilité de l’échec.
- P(X ≥ 4) = 1 − P(X ≤ 4).

## La planche de Galton
Plante des clous en quinconce sur une planche inclinée, 6 rangées, 7 cases en bas. Lâche 64 billes. À chaque clou, une chance sur deux d’aller à droite : la case est une loi ℬ(6 ; 0,5). Effectifs attendus : 1, 6, 15, 20, 15, 6, 1. Une ligne de Pascal ! Sans planche, lance six pièces 64 fois et compte les piles. Superpose tes effectifs et les attendus : les écarts eux-mêmes racontent le hasard, thème du dernier chapitre.
