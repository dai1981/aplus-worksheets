## Penser en déplacements
Un vecteur n’a pas d’endroit fixe. Le vecteur « 3 à droite, 1 en haut » est le même partout. Le représenter depuis A ou depuis B est un **choix**.

Le collège t’a donné la translation et la somme. La seconde ajoute le produit par un nombre, puis la **colinéarité**.

## Chasles, dans les deux sens
La relation dit : de A à B, puis de B à C, donne de A à C. La lettre commune disparaît.

::: §AB + §CA + §BC
? Simplifie.
Je réordonne : §CA + §AB + §BC
§CB + §BC
= Le vecteur nul
:::

**À l’envers**, on introduit un point : §AB = §AM + §MB pour n’importe quel M. C’est le geste qui débloque la plupart des démonstrations.

Et une soustraction : §AB − §AC = §AB + §CA = §CB.

## Multiplier par un nombre k
!draw 320 170 ; > 30,40 90,20 G ; > 130,60 250,20 B ; > 90,120 30,140 R ; > 130,150 160,140 O ; t 60 18 "u" 17 G ; t 186 26 "2u" 17 B ; t 60 146 "−u" 17 R ; t 178 152 "0,5 u" 16 O | Même direction pour les quatre flèches. Le signe donne le sens, la valeur absolue donne la longueur.

| k | Sens | Longueur |
| 3 | même | triplée |
| −2 | contraire | doublée |
| 0,5 | même | moitié |

On calcule comme en algèbre : −2(§u + 3§v) + 5§u = 3§u − 6§v.

## Colinéaires
Deux vecteurs §u et §v sont colinéaires s’il existe un nombre k tel que §v = k§u (ou §u = k§v). Le vecteur nul est colinéaire à tous. Trois traductions capitales :

- (AB) et (CD) **parallèles** ⇔ §AB et §CD colinéaires ;
- A, B, C **alignés** ⇔ §AB et §AC colinéaires ;
- I **milieu** de [AB] ⇔ §AI = §IB, ou §AI = {1/2}§AB.

::: §AM = {1/3}§AB et §AN = {1/3}§AC
? Montre que (MN) // (BC).
§MN = §MA + §AN (Chasles)
§MN = −{1/3}§AB + {1/3}§AC = {1/3}(§BA + §AC)
§MN = {1/3}§BC
= §MN et §BC sont colinéaires, donc (MN) // (BC)
:::

Tu viens de retrouver Thalès, longueur comprise : MN = BC ÷ 3.

## Parallélogramme
§AB = §DC ⇔ ABCD est un parallélogramme. Vérifie l’ordre : on lit A→B et D→C, deux côtés parcourus dans le **même** sens. §AB = §CD donnerait ABDC.

Règle du parallélogramme : §AB + §AD = §AC, la diagonale issue de A.

## Longueurs et vecteurs
La norme de §u + §v n’est pas la somme des normes, sauf si §u et §v ont le même sens. Deux forces de 9 N et 5 N : résultante entre 4 N et 14 N selon l’angle.

## Méthode pour démontrer
1. Traduire l’hypothèse en égalités de vecteurs.
2. Écrire le vecteur cherché avec Chasles, en passant par un point connu.
3. Réduire.
4. Traduire le résultat en français.

## Attention aux flèches
Sur ta copie, AB sans flèche est une **longueur**. §AB est un vecteur. « AB = 2 » a un sens, « §AB = 2 » n’en a pas : un vecteur n’est pas un nombre.

## Le centre de gravité, sans calcul
Dans un triangle ABC, cherche le point G tel que §GA + §GB + §GC = §0. Introduis A : §GA + §GA + §AB + §GA + §AC = §0, donc §AG = {1/3}(§AB + §AC). Place-le : il est sur la médiane issue de A, aux deux tiers. Le même calcul depuis B donne le même G. Les trois médianes se croisent donc en un point ! Une ligne de vecteurs remplace une page de géométrie du collège.
