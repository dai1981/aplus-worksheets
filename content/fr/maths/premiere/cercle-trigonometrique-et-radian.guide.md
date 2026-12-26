## Une nouvelle unité, bien plus naturelle
360 degrés, c’est un choix humain. Le **radian**, lui, mesure un angle par la longueur d’arc qu’il découpe sur un cercle de rayon 1. Tour complet : 2π. Demi-tour : π.

| Degrés | 30 | 45 | 60 | 90 | 180 |
| Radians | {π//6} | {π//4} | {π//3} | {π//2} | π |

Pour convertir, tout est proportionnel : 150° = 150 × {π//180} = {5π//6}. Dans l’autre sens, remplace π par 180° : {3π//4} = 135°.

## Longueur d’arc : enfin simple
Pour un cercle de rayon r et un angle α **en radians** : arc = r × α. Rayon 6 cm, angle {π//4} : {6π//4} = {3π//2} ≈ 4,7 cm. En degrés, il faudrait la formule avec 360.

## Enrouler la droite des réels
Imagine un fil infini, gradué, collé au cercle au point (1 ; 0). Les positifs s’enroulent dans le sens **contraire** des aiguilles d’une montre, les négatifs dans l’autre. Le réel x arrive en M(x).

!draw 320 230 ; - 20,120 300,120 #999999 1.6 ; - 160,10 160,222 #999999 1.6 ; o 160 120 90 L B ; - 160,120 214,48 G 2.8 ; ~ 214,48 214,120 R 2.4 ; ~ 214,48 160,48 O 2.4 ; - 160,120 214,120 O 4 ; - 160,120 160,48 R 4 ; c D 2 "M186,120 A26,26 0 0 0 176,99" ; o 214 48 5 D ; o 250 120 4 D ; t 230 42 "M" 17 D ; t 262 140 "1" 14 D ; t 172 24 "1" 14 D ; t 192 140 "cos x" 15 O ; t 136 88 "sin x" 15 R ; t 200 108 "x" 15 D ; t 150 138 "O" 14 D | Le point M a pour coordonnées (cos x ; sin x).

x et x + 2π arrivent au même point : un tour de plus ne change rien.

::: {17π//6}
? Où est-il ?
{17π//6} = {12π//6} + {5π//6} = 2π + {5π//6}
= Au même point que {5π//6}, sa mesure principale
:::

La mesure **principale** est celle de l’intervalle ]−π ; π].

## Valeurs à connaître, et à démontrer
| x | cos x | sin x |
| 0 | 1 | 0 |
| {π//6} | {√3//2} | {1/2} |
| {π//4} | {√2//2} | {√2//2} |
| {π//3} | {1/2} | {√3//2} |
| {π//2} | 0 | 1 |

::: Pourquoi cos {π//4} = {√2//2} ?
? Démonstration du programme.
En {π//4}, le point est sur la droite y = x : cos = sin
cos² + sin² = 1, donc 2cos² = 1
cos² = {1//2} et cos est positif
= cos {π//4} = {1//√2} = {√2//2}
:::

Pour {π//3}, le triangle formé par O, I(1 ; 0) et M est équilatéral : M est à l’aplomb du milieu de [OI], donc cos {π//3} = {1/2}.

## Les quatre quarts
Le signe vient de la position : cos est l’abscisse, sin l’ordonnée. En haut à gauche, entre {π//2} et π : cos négatif, sin positif.

Les autres valeurs s’obtiennent par **symétrie** : {2π//3} est le symétrique de {π//3} par rapport à l’axe vertical, donc cos = −{1/2} et sin = {√3//2}.

## Utiliser cos²x + sin²x = 1
::: sin x = 0,6 et x dans ]{π//2} ; π[
? cos x ?
cos²x = 1 − 0,36 = 0,64
Dans ce quart, cos est négatif
= cos x = −0,8
:::

L’intervalle n’est pas là pour décorer : il décide du signe.

## Approcher π comme Archimède
Des polygones inscrits de 6, 12, 24… côtés donnent des périmètres de plus en plus proches de 2π.

```py n
from math import sqrt
c, n = 1, 6
while n <= 96:
    print(n, round(n * c / 2, 4))
    c = sqrt(2 - sqrt(4 - c * c))
    n = 2 * n
---
6 3.0
12 3.1058
24 3.1326
48 3.1394
96 3.141
```

Archimède s’est arrêté à 96 côtés, vers 250 avant notre ère, sans ordinateur ni chiffres arabes.

## Pièges
- La calculatrice en mode degrés : cos(3,14) donnerait 0,998.
- sin²x = (sin x)², et non sin(x²).
- {7π//6} n’est pas dans ]−π ; π] : sa mesure principale est −{5π//6}.

## La ficelle et l’assiette
Prends une assiette, mesure son rayon avec une ficelle. Pose cette ficelle le long du **bord** : l’angle découpé vaut exactement 1 radian, environ 57°. Combien de rayons faut-il pour faire le tour ? Six, et un petit reste : 6,28… Recommence avec un couvercle, un seau. Le nombre ne change jamais. Tu tiens 2π dans une ficelle.
