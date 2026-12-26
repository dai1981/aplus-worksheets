## Un demi-tour, rien de plus
Plante un crayon au point O, fais tourner la feuille de 180°. Chaque point arrive de l’autre côté du crayon, **à la même distance**. C’est la symétrie centrale de centre O.

!draw 330 170 ; p H+G 40,40 110,30 90,90 ; p Y+O 290,140 220,150 240,90 ; ~ 40,40 290,140 S 1.8 ; ~ 110,30 220,150 S 1.8 ; ~ 90,90 240,90 S 1.8 ; o 165 90 5 R ; t 168 114 "O" 16 R ; t 30 34 "A" 16 G ; t 120 24 "B" 16 G ; t 84 112 "C" 16 G ; t 302 152 "A′" 16 O ; t 214 166 "B′" 16 O ; t 250 78 "C′" 16 O | O est le milieu de [AA′], de [BB′] et de [CC′].

**Définition** : A′ est le symétrique de A par rapport à O quand O est le **milieu** de [AA′].

## Construire au compas
1. Je trace la demi-droite [AO) en dépassant O.
2. Je pique le compas en O, j’ouvre jusqu’à A.
3. Je reporte de l’autre côté : j’obtiens A′.

Sur quadrillage, compte le déplacement de A à O, puis **répète-le** : 3 à droite et 2 vers le bas, encore 3 à droite et 2 vers le bas.

## Deux symétries à ne pas mélanger
| | Axiale | Centrale |
| Élément fixe | une droite | un point |
| Geste | je plie | je fais un demi-tour |
| Sens de lecture | inversé | conservé |
| Lettre qui résiste | A, M, T | N, S, Z |

H, I, O et X ont les deux.

## Avec des coordonnées
Par rapport à l’origine, on prend l’opposé des **deux** coordonnées : A(2 ; −3) donne A′(−2 ; 3).

::: Centre C(1 ; 2), point A(4 ; 3)
? Où est A′ ?
De A à C : −3 en abscisse, −1 en ordonnée
Je recommence depuis C : 1 − 3 = −2 et 2 − 1 = 1
= A′(−2 ; 1)
:::

## Ce qui est conservé
Longueurs, angles, aires, alignement, milieu : tout. L’image d’un cercle de rayon 3 cm est un cercle de rayon 3 cm.

Et une propriété **propre** à la symétrie centrale : l’image d’une droite est une droite qui lui est **parallèle**. Dans la symétrie axiale, ce n’est presque jamais le cas.

## Démontrer avec la symétrie
::: M est le milieu de [AB] et de [CD]
? Montre que (AC) // (BD).
M est le milieu de [AB] : B est le symétrique de A par rapport à M
M est le milieu de [CD] : D est le symétrique de C
L’image de la droite (AC) est donc (BD)
= Une droite et son image par symétrie centrale sont parallèles
:::

Tu viens d’expliquer pourquoi un quadrilatère dont les diagonales se coupent en leur milieu est un parallélogramme.

## Centre de symétrie d’une figure
Une figure a un centre de symétrie si un demi-tour la laisse **inchangée**. Le parallélogramme en a un. Le triangle équilatéral, jamais, malgré ses trois axes. L’hexagone régulier, oui ; le pentagone régulier, non.

## Frises, pavages, rosaces
Le programme invite à les repérer partout. Une frise de losanges a une infinité de centres de symétrie, tous alignés. Une rosace de cathédrale à 12 pétales en a un seul, au milieu.

## L’ambigramme
Écris le mot « pod » et tourne la feuille : tu lis encore « pod ». Essaie avec « SOS », « suns » ou « 96 », « 1961 ». Un **ambigramme** est un mot qui supporte le demi-tour. Cherche à dessiner ton prénom de cette manière, en déformant un peu les lettres. Les graphistes s’en servent pour des logos, et tu manipules une symétrie centrale sans équerre ni compas.
