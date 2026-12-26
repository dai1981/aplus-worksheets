## Une droite définie par une perpendiculaire
Un point et une direction **perpendiculaire** suffisent pour fixer une droite. Un vecteur §n non nul orthogonal à la droite s’appelle un vecteur **normal**.

!draw 340 180 ; - 20,150 320,50 B 3 ; > 170,100 140,10 R ; - 182,96 178,84 166,88 D 1.6 ; o 170 100 5 D ; o 260 70 5 D ; t 178 122 "A" 17 D ; t 266 94 "M" 17 D ; t 120 24 "n" 18 R ; t 306 40 "d" 18 B | M est sur d exactement quand §AM · §n = 0.

## D’où vient ax + by + c = 0 ?
::: Droite passant par A(1 ; 2), de vecteur normal §n(3 ; −1)
? Écris §AM · §n = 0.
§AM(x − 1 ; y − 2)
3(x − 1) − 1(y − 2) = 0
= 3x − y − 1 = 0
:::

Les coefficients de x et y **sont** les coordonnées du vecteur normal. À l’inverse, 2x + 5y − 7 = 0 a pour normal (2 ; 5), sans calcul.

| Pour ax + by + c = 0 | |
| vecteur normal | (a ; b) |
| vecteur directeur | (−b ; a) |
| produit scalaire des deux | −ab + ab = 0 |

## Méthode rapide
Normal (3 ; −1) : l’équation est 3x − y + c = 0. On remplace par A(1 ; 2) : 3 − 2 + c = 0, c = −1. Une ligne au lieu de trois.

## Médiatrice et hauteur
::: A(−1 ; 2) et B(5 ; 4)
? Médiatrice de [AB] ?
Milieu I(2 ; 3)
§AB(6 ; 2) est normal à la médiatrice
6x + 2y + c = 0, avec I : 12 + 6 + c = 0
6x + 2y − 18 = 0
= 3x + y − 9 = 0
:::

Pour la **hauteur** issue de C : même normal §AB, mais elle passe par C. Une seule différence, le point.

## Parallèles et perpendiculaires
d : 2x + 5y − 7 = 0.

- Parallèle à d par A : même normal, 2x + 5y + c = 0.
- Perpendiculaire à d par A : normal (−5 ; 2), −5x + 2y + c = 0.

Pour les équations réduites, deux droites sont perpendiculaires quand m × m′ = −1. Preuve : les vecteurs directeurs (1 ; m) et (1 ; m′) ont pour produit scalaire 1 + mm′.

## Projeté orthogonal
> Trouve le projeté H de C(4 ; 6) sur d : x + 2y − 6 = 0.

1. Perpendiculaire à d par C : vecteur directeur (1 ; 2), donc équation 2x − y + c = 0. Avec C : 8 − 6 + c = 0, c = −2.
2. Intersection : x + 2y = 6 et 2x − y = 2. De la seconde, y = 2x − 2 ; x + 4x − 4 = 6, x = 2, y = 2.
3. H(2 ; 2).

La distance de C à d est CH = √(4 + 16) = 2√5. Le projeté orthogonal est l’un des ajouts renforcés du programme 2026.

Vérifie : H est sur d (2 + 4 − 6 = 0) et §CH(−2 ; −4) est bien colinéaire à §n(1 ; 2).

## Trois hauteurs, un point
Calcule deux hauteurs d’un triangle, leur intersection, puis vérifie la troisième. Avec A(0 ; 0), B(6 ; 0), C(2 ; 4) : hauteur issue de C, x = 2 ; hauteur issue de A, normale à §BC(−4 ; 4), −x + y = 0. Point (2 ; 2). La hauteur issue de B a pour normal §AC(2 ; 4) : 2x + 4y − 12 = 0, et 4 + 8 − 12 = 0. Oui !

## Confusions
- Prendre (a ; b) pour vecteur **directeur**.
- Faire passer la médiatrice par A.
- Oublier que −6x − 6y + 42 = 0 et x + y − 7 = 0 sont la même droite.

## De quel côté ?
Pour d : 3x + y − 9 = 0, calcule 3x + y − 9 pour plusieurs points. Positif d’un côté, négatif de l’autre, nul sur la droite. Un jeu vidéo décide ainsi si une balle a franchi une ligne. Dessine un triangle, écris les équations de ses trois côtés, et invente un test qui dit si un point est **dedans**. Fais-le en Python : trois signes à comparer, et tu as programmé la brique de base des images de synthèse.
