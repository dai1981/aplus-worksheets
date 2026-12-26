## Décrire en deux nombres
Une position **et** une dispersion. L’un sans l’autre trompe. On utilise deux couples : (moyenne ; écart type) et (médiane ; écart interquartile).

## Moyenne : linéarité et sous-groupes
Ajouter 3 à toutes les valeurs ajoute 3 à la moyenne ; multiplier par 1,1 la multiplie par 1,1. En résumé : la moyenne de ax + b est am + b.

::: Groupe A : 12 élèves, moyenne 11. Groupe B : 18 élèves, moyenne 14
? Moyenne de la classe ?
12 × 11 + 18 × 14 = 132 + 252 = 384
384 ÷ 30
= 12,8
:::

Pas 12,5 : le groupe B, plus nombreux, tire la moyenne vers lui.

## L’écart type, pas à pas
L’écart type s mesure l’éloignement **habituel** par rapport à la moyenne.

| Valeur | Écart à 10 | Carré |
| 6 | −4 | 16 |
| 9 | −1 | 1 |
| 11 | 1 | 1 |
| 14 | 4 | 16 |

Moyenne des carrés : 34 ÷ 4 = 8,5. s = √8,5 ≈ 2,9.

Pourquoi des carrés ? Sans eux, la somme des écarts vaut toujours 0. La racine finale redonne l’unité de départ.

Ajouter 3 à tout ne change pas s ; multiplier par 1,1 multiplie s par 1,1.

## L’intervalle [m − 2s ; m + 2s]
Pour beaucoup de séries, il contient la grande majorité des valeurs, souvent autour de 95 %. Une valeur en dehors mérite un regard : erreur de saisie ou cas exceptionnel ?

## Boîtes à moustaches
!box 0 40 10 Lyon:5,10,16,23,30 Brest:9,12,15,18,22 | Températures maximales mensuelles (valeurs arrondies, à titre d’exemple).

Médianes proches, dispersions différentes. Les boîtes servent à **comparer des distributions**, compétence explicitement demandée en seconde.

## Données en classes
| Durée (min) | [0 ; 10[ | [10 ; 20[ | [20 ; 40[ |
| Effectif | 8 | 14 | 10 |
| Centre | 5 | 15 | 30 |

Moyenne **approchée** : (8 × 5 + 14 × 15 + 10 × 30) ÷ 32 = 550 ÷ 32 ≈ 17,2 min. On a remplacé chaque valeur par le centre de sa classe.

Dans un **histogramme**, c’est l’aire du rectangle qui est proportionnelle à l’effectif. Une classe deux fois plus large, pour le même effectif, doit être deux fois moins haute.

## Croiser deux variables
| | Bus | Vélo | Total |
| Seconde | 60 | 20 | 80 |
| Première | 45 | 55 | 100 |
| Total | 105 | 75 | 180 |

Parmi les secondes, 25 % viennent à vélo (20 sur 80). Parmi les cyclistes, 27 % sont en seconde (20 sur 75). Deux questions, deux dénominateurs : regarde toujours le mot après « parmi ».

## Avec Python
```py n
from math import sqrt

def moyenne(L):
    return sum(L) / len(L)

def ecart_type(L):
    m = moyenne(L)
    return sqrt(moyenne([(x - m) ** 2 for x in L]))

print(moyenne([6, 9, 11, 14]), round(ecart_type([6, 9, 11, 14]), 2))
---
10.0 2.92
```

## Le pain quotidien
Pèse dix pains au chocolat, ou dix biscuits d’un même paquet, avec une balance de cuisine. Calcule moyenne et écart type. Le poids annoncé est-il dans [m − 2s ; m + 2s] ? Recommence avec dix pommes : la moyenne est plus grande, et la dispersion ? Divise s par m : ce rapport sans unité permet de comparer des objets différents. Une machine est régulière, un pommier beaucoup moins.
