## Définir « monter »
f est croissante sur I si, **pour tous** a et b de I, a < b entraîne f(a) ≤ f(b). Le mot « tous » interdit de conclure avec deux points : f(1) < f(4) n’empêche pas une descente entre les deux.

## Lire et construire un tableau
!draw 340 150 ; r 10 10 320 130 #ffffff ; - 80,10 80,140 D 2 ; - 10,46 330,46 D 2 ; t 45 34 "x" 16 D ; t 100 34 "1" 16 D ; t 200 34 "4" 16 D ; t 306 34 "9" 16 D ; t 45 98 "f(x)" 16 D ; t 100 130 "2" 17 B ; t 200 66 "7" 17 R ; t 306 132 "−1" 17 B ; > 112,118 186,68 G ; > 214,68 288,120 O | Une fonction f sur [1 ; 9]. Les flèches décrivent le sens, les nombres du bas sont des **images**.

::: Une fonction sur [1 ; 9], croissante de 2 à 7 sur [1 ; 4], puis décroissante jusqu’à −1
? Que peut-on dire de f(2) et f(3) ? de f(5) et f(8) ? de f(2) et f(8) ?
2 et 3 sont dans [1 ; 4] : f(2) < f(3)
5 et 8 sont dans [4 ; 9] : f(5) > f(8)
2 et 8 : f(2) ≥ 2, mais f(8) est entre −1 et 7
= On ne peut pas comparer f(2) et f(8)
:::

« On ne peut pas savoir » est une réponse complète quand elle est justifiée.

## Maximum : une valeur, un lieu
Le maximum est **7**, atteint **en** 4. Deux nombres, deux rôles. Le minimum sur [1 ; 9] est −1, atteint en 9 : un extremum peut se trouver au bord.

## Démontrer un extremum
::: f(x) = x² − 4x + 9
? Montre que 5 est le minimum.
f(x) − 5 = x² − 4x + 4 = (x − 2)²
Un carré est positif : f(x) ≥ 5 pour tout x
Et f(2) = 5
= Le minimum est 5, atteint en 2
:::

Deux étapes : l’inégalité pour tout x, **puis** la valeur atteinte. Sans la seconde, on pourrait affirmer que −100 est le minimum de x².

## Nombre de solutions
Avec le tableau de l’exemple, combien de solutions a f(x) = 3 ? Sur [1 ; 4], f passe de 2 à 7 : une. Sur [4 ; 9], de 7 à −1 : une autre. Total : 2. Et f(x) = 0 ? Une seule, dans la descente. On compte les flèches qui **traversent** la valeur.

## Signe et variations : deux tableaux différents
| | Variations | Signe |
| question | monte ou descend ? | au-dessus ou au-dessous de 0 ? |
| symbole | ↗ ↘ | + − |

Une fonction peut être négative et croissante en même temps : la température d’une nuit polaire qui se radoucit.

## Optimiser
> Avec 40 m de clôture, quel enclos rectangulaire a la plus grande aire ?

Largeur x, longueur 20 − x, avec 0 < x < 20. A(x) = x(20 − x) = 100 − (x − 10)². Le maximum est 100 m², pour x = 10 : un carré. La forme « constante moins carré » donne la réponse sans aucun outil supplémentaire.

## Approcher un maximum par programme
```py n
def aire(x):
    return x * (20 - 2 * x)

x, meilleur = 0, 0
while x <= 10:
    if aire(x) > aire(meilleur):
        meilleur = x
    x = x + 0.1
print(round(meilleur, 1), round(aire(meilleur), 2))
---
5.0 50.0
```

Ici, l’enclos est adossé à un mur : trois côtés seulement à clôturer, avec 20 m. Le **balayage** suggère x = 5 ; à toi de le démontrer.

## La montagne russe
Dessine le profil d’une montagne russe : hauteur en fonction de la distance parcourue. Dresse son tableau de variations. Donne **seulement le tableau** à quelqu’un, qui redessine le parcours. Les deux profils auront les mêmes sommets et les mêmes creux, mais des formes différentes. Tu comprendras ce que le tableau garde, et ce qu’il oublie : la raideur. Cette information-là, c’est la dérivée, en première.
