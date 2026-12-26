## Trois développements qui reviennent sans cesse
!mul a b / a b / a^2 ab ab b^2 | (a + b)² : un carré, un carré, et **deux** rectangles ab.

- (a + b)² = a² + 2ab + b²
- (a − b)² = a² − 2ab + b²
- (a + b)(a − b) = a² − b²

Tu peux toujours les retrouver avec la double distributivité. Les connaître fait gagner du temps, surtout **à l’envers**, pour factoriser.

## Le double produit, éternel oublié
(x + 4)² n’est pas x² + 16. Avec x = 1 : 25 contre 17. Le terme manquant est 2 × x × 4 = 8x.

::: (3x − 5)²
? Développe.
a = 3x et b = 5
a² = (3x)² = 9x²
2ab = 2 × 3x × 5 = 30x
b² = 25
= 9x² − 30x + 25
:::

(3x)² = 9x², pas 3x². Les parenthèses emportent le 3.

## Reconnaître pour factoriser
| Je vois | J’essaie |
| deux carrés séparés par un − | a² − b² |
| trois termes, premier et dernier carrés | (a ± b)² |

::: 25x² − 49
? Factorise.
(5x)² − 7²
= (5x + 7)(5x − 7)
:::

::: 4x² + 12x + 9
? Factorise.
(2x)² et 3²
Contrôle du double produit : 2 × 2x × 3 = 12x
= (2x + 3)²
:::

Sans contrôle, danger : 4x² + 10x + 9 ressemble, mais 10x n’est pas 12x. Il ne se factorise pas ainsi.

## a² + b² ne se factorise pas
x² + 9 n’est ni (x + 3)², ni (x + 3)(x − 3). Au collège, on le laisse tel quel.

## Avec des parenthèses à la place de a
::: (x + 5)² − 16
? Factorise.
a = x + 5 et b = 4
(x + 5 + 4)(x + 5 − 4)
= (x + 9)(x + 1)
:::

Et (x + 5)² − (x − 5)² = (2x)(10) = 20x. En développant, tu trouves la même chose, plus lentement.

## Calcul mental de champion
- 999² = (1 000 − 1)² = 1 000 000 − 2 000 + 1 = 998 001.
- 103 × 97 = 100² − 3² = 9 991.
- 51² = 2 500 + 100 + 1 = 2 601.
- 35² : 3 × 4 = 12, on écrit 25 derrière, 1 225. Pourquoi ? (10n + 5)² = 100n(n + 1) + 25.

## Une preuve en image
!draw 330 180 ; r 40 20 140 140 H ; r 130 110 50 50 Y ; t 110 14 "a" 17 G ; t 28 94 "a" 17 G ; t 155 142 "b²" 16 D ; t 196 140 "b" 17 O ; ~ 40,110 130,110 R 2.4 ; t 90 72 "a² − b²" 17 G ; t 258 80 "On coupe," 14 D ; t 258 100 "on recolle :" 14 D ; t 258 122 "(a + b)(a − b)" 14 R | On enlève un carré de côté b dans un carré de côté a. En déplaçant la bande du bas, on obtient un rectangle.

## Le nombre mystère du dé
Choisis un nombre n entre 1 et 9. Calcule (n + 10)² − (n − 10)². Divise par n. Résultat : 40, toujours. Démontre-le avec la troisième identité. Invente ensuite un tour où le résultat est ton année de naissance : quel nombre faut-il mettre à la place de 10 ? Si c’est c, le résultat est 4c. Une identité, un spectacle.
