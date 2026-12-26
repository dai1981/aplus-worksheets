## Une liste numérotée qui ne finit pas
Une suite associe un nombre à chaque entier naturel : u₀, u₁, u₂… C’est une fonction dont la variable avance par pas de 1. Elle modélise tout ce qui se mesure à intervalles réguliers : une population chaque année, un compte chaque mois.

| Écriture | Signifie |
| (u_n) | la suite entière |
| u_n | le terme d’indice n |
| u_(n+1) | le terme suivant |
| u_n + 1 | le terme, augmenté de 1 |

Les deux dernières lignes se ressemblent dangereusement.

## Deux façons de définir
::: u_n = n² − 4n (explicite)
? Calcule u₅ et u_(n+1).
u₅ = 25 − 20 = 5
u_(n+1) = (n + 1)² − 4(n + 1)
n² + 2n + 1 − 4n − 4
= u_(n+1) = n² − 2n − 3
:::

::: v₀ = 1 et v_(n+1) = 3v_n − 1 (récurrence)
? Calcule v₃.
v₁ = 3 − 1 = 2
v₂ = 6 − 1 = 5
= v₃ = 15 − 1 = 14
:::

La forme explicite saute directement à l’indice 100. La récurrence oblige à passer par tous les termes : un travail pour Python.

## Voir une récurrence : l’escalier
!fn -1 9 -1 9 2 2 0.5*x+3 ~x .A,6,6 | Pour u_(n+1) = 0,5u_n + 3, on monte à la courbe, on revient à la droite y = x (pointillés), et on recommence. Tout converge vers A.

Avec u₀ = 0 : 0, 3, 4,5, 5,25… Les termes se rapprochent de 6, qui vérifie 6 = 0,5 × 6 + 3.

## Croissante ou décroissante ?
Trois méthodes, au choix :

1. signe de **u_(n+1) − u_n** ;
2. si u_n = f(n), variations de f sur [0 ; +∞[ ;
3. si tous les termes sont strictement positifs, comparer **u_(n+1) ÷ u_n** à 1.

::: u_n = {n//n + 1}
? Sens de variation ?
u_(n+1) − u_n = {n + 1//n + 2} − {n//n + 1}
Même dénominateur : {(n + 1)² − n(n + 2)//(n + 1)(n + 2)}
Le numérateur vaut 1
= La différence est positive : la suite est croissante
:::

Comparer u₀, u₁ et u₂ permet de **conjecturer**, pas de conclure. Une suite peut aussi n’être ni croissante ni décroissante : (−1)ⁿ.

## Compter les indices
De u₃ à u₁₀, il y a 10 − 3 + 1 = 8 termes. Si la suite commence à u₀, le dixième terme est u₉.

## Des motifs qui grandissent
Des carrés d’allumettes en ligne : 4, 7, 10, 13… Au rang n (à partir de 1), 3n + 1. Pour une grille carrée de côté n : 2n(n + 1) allumettes. Dessine n = 2 et vérifie : 12.

## Le programme qui trouve un seuil
```py n
u, n = 1, 0
while u <= 1000:
    u = 3 * u - 1
    n = n + 1
print(n, u)
---
7 1094
```

La boucle s’arrête au **premier** rang où u dépasse 1 000. Vérifie ensuite que le terme précédent était bien en dessous.

## Une suite que personne ne comprend
Choisis un entier. S’il est pair, divise-le par 2. Sinon, multiplie-le par 3 et ajoute 1. Recommence. 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1. Essaie 27 avec Python : il faut 111 étapes, en passant par 9 232 ! Est-on sûr d’arriver toujours à 1 ? Personne ne l’a démontré. La suite de Syracuse, si simple à programmer, résiste depuis près d’un siècle.
