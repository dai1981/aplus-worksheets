## Un déplacement devient un objet
Une flèche a une direction, un sens, une longueur. On l’appelle un **vecteur**. Deux flèches dessinées à des endroits différents représentent le même vecteur si ces trois éléments sont égaux.

!draw 290 185 ; - 20,20 20,170 #dddddd 1 ; - 50,20 50,170 #dddddd 1 ; - 80,20 80,170 #dddddd 1 ; - 110,20 110,170 #dddddd 1 ; - 140,20 140,170 #dddddd 1 ; - 170,20 170,170 #dddddd 1 ; - 200,20 200,170 #dddddd 1 ; - 230,20 230,170 #dddddd 1 ; - 260,20 260,170 #dddddd 1 ; - 20,170 260,170 #dddddd 1 ; - 20,140 260,140 #dddddd 1 ; - 20,110 260,110 #dddddd 1 ; - 20,80 260,80 #dddddd 1 ; - 20,50 260,50 #dddddd 1 ; - 20,20 260,20 #dddddd 1 ; - 20,20 20,170 D 2 ; - 20,170 260,170 D 2 ; > 50,110 140,50 G ; > 140,140 230,80 R ; t 38 116 "A" 16 G ; t 150 42 "B" 16 G ; t 126 154 "C" 16 R ; t 244 76 "D" 16 R ; t 50 182 "1" 11 D ; t 10 144 "1" 11 D | De A à B : 3 à droite, 2 vers le haut. De C à D : le même déplacement. Les deux vecteurs sont égaux.

## Coordonnées
::: A(−4 ; 3) et B(1 ; −2)
? Coordonnées du vecteur §AB ?
En abscisse : 1 − (−4) = 5
En ordonnée : −2 − 3 = −5
= (5 ; −5)
:::

« Arrivée moins départ », comme pour une évolution de température. Le vecteur §BA a les coordonnées **opposées** : (−5 ; 5).

## Vecteurs égaux et parallélogramme
> Dire que le vecteur §AB est égal au vecteur §CD, c’est dire que **ABDC** est un parallélogramme.

L’ordre surprend : A, B, D, C. Suis la première flèche, saute à l’arrivée de la seconde, remonte. Un tracé rapide évite de se tromper.

::: A(1 ; 2), B(4 ; 4), C(7 ; 3)
? Trouve D pour que ABCD soit un parallélogramme.
Il faut que le vecteur §AD soit égal au vecteur §BC
BC : (3 ; −1)
D : (1 + 3 ; 2 − 1)
= D(4 ; 1)
:::

## Additionner : la relation de Chasles
Aller de A à B, puis de B à C, c’est aller de A à C. L’arrivée du premier est le départ du second.

| Somme | Résultat |
| de A à B, puis de B à C | de A à C |
| de M à K, puis de K à M | vecteur nul |
| de R à S, puis de S à T | de R à T |

Les longueurs, elles, ne s’ajoutent **pas** : AB = 3 et BC = 4 peuvent donner AC = 5, ou 1, ou 7.

En coordonnées, on ajoute : (5 ; −7) et (0 ; 3) donnent (5 ; −4).

## Milieu
I est le milieu de [AB] quand le vecteur §AI est égal au vecteur §IB. Ses coordonnées sont les moyennes de celles de A et de B. Pour A(2 ; 5) et B(8 ; −1) : I(5 ; 2).

## Longueur d’un déplacement
Un vecteur (3 ; 4) a pour longueur √(3² + 4²) = 5, dans un repère où les unités sont égales et les axes perpendiculaires. Pythagore, encore.

## Prouver avec des vecteurs
Pour montrer qu’un quadrilatère est un parallélogramme, une seule égalité de vecteurs suffit : elle contient à la fois « parallèles » **et** « de même longueur ». Avec les longueurs, il en fallait deux.

## Un bateau et un courant
Un bateau avance de (6 ; 0) en une heure, le courant le pousse de (0 ; −2,5). Déplacement réel : (6 ; −2,5), soit √(36 + 6,25) = 6,5 km. En physique, les forces et les vitesses se composent de la même manière.

## Course au trésor
Écris un message pour un camarade : « Pars du portail. (0 ; 12), puis (−5 ; 3), puis (8 ; −4). » Unité : le pas. Avant de creuser, il peut additionner : (3 ; 11). Le trésor est à 3 pas à droite et 11 devant ! Change l’ordre des vecteurs : on arrive au même endroit. Tu peux donc cacher un trajet court dans un message très long, et seul un connaisseur de Chasles ira droit au but.
