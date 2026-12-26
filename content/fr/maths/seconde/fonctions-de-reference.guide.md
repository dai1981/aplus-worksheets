## Six amies pour toute l’année
| Fonction | Définie sur | Variation |
| x ↦ x² | ℝ | ↘ puis ↗, minimum 0 |
| x ↦ x³ | ℝ | ↗ |
| x ↦ {1/x} | ℝ privé de 0 | ↘ sur chaque morceau |
| x ↦ √x | [0 ; +∞[ | ↗ |
| x ↦ \|x\| | ℝ | ↘ puis ↗ |
| x ↦ mx + p | ℝ | selon m |

Apprends leur **silhouette** : elle répond à la plupart des questions avant tout calcul.

!fn -3 4 -3 6 1 1 x^2 ~sqrt(x)@0:4 | Trait plein : le carré, une parabole. Pointillés : la racine carrée, une demi-parabole couchée.

!fn -4 4 -4 4 1 1 1/x x=0 | L’inverse, une hyperbole en deux branches qui ne touchent jamais les axes.

## Comparer sans calculer
Une fonction croissante **garde** l’ordre, une fonction décroissante le **renverse**.

- 2,1 < 2,5, donc 2,1² < 2,5².
- −4 < −3, donc (−4)² > (−3)².
- 0,7 < 0,8, donc {1//0,7} > {1//0,8}.

Avant de conclure, vérifie que les deux nombres sont dans le **même** intervalle de variation. Pour −5 et 2, compare 25 et 4 directement.

## Démontrer les variations du carré
::: Sur [0 ; +∞[
? Soit 0 ≤ a < b.
b² − a² = (b − a)(b + a)
b − a > 0 et b + a > 0
Donc b² − a² > 0, soit a² < b²
= Le carré est croissant sur [0 ; +∞[
:::

Sur ]−∞ ; 0], b + a est négatif : le signe change, la fonction décroît.

## Démontrer celles de l’inverse
Pour 0 < a < b : {1/a} − {1/b} = {b − a//ab}, positif. Donc {1/a} > {1/b}. Pareil pour deux négatifs. Mais pas à travers zéro : −1 < 1 et pourtant {1//−1} < {1/1}. « Décroissante sur ℝ privé de 0 » est donc **faux**.

## Équations et inéquations
| Énoncé | Solution |
| x² = 7 | −√7 et √7 |
| x² ≤ 9 | [−3 ; 3] |
| x² > 9 | ]−∞ ; −3[ ∪ ]3 ; +∞[ |
| √x < 5 | [0 ; 25[ |
| x³ = −8 | −2 |
| {1/x} ≥ 2 | ]0 ; {1/2}] |

La dernière piège presque tout le monde : les x négatifs donnent un inverse négatif, ils ne conviennent pas.

## Encadrer une image
::: −2 ≤ x ≤ 6
? Encadre x² au mieux.
Le carré décroît puis croît : le minimum 0 est dans l’intervalle
(−2)² = 4 et 6² = 36
= 0 ≤ x² ≤ 36
:::

Écrire 4 ≤ x² ≤ 36 oublie que x peut valoir 0,5.

## Positions relatives
Sur [0 ; 1], x² ≤ x ≤ √x. Au-delà de 1, l’ordre s’inverse. Toutes ces courbes passent par (0 ; 0) et (1 ; 1). Preuve pour x² et x : x² − x = x(x − 1).

## Qui gagne à long terme ?
Compare √x, x, x² et x³ pour x = 100 : 10, 100, 10 000 et 1 000 000. Imagine quatre contrats d’argent de poche pour le jour numéro x. Au jour 1, ils se valent tous. Demande à ta famille lequel choisir sans donner les chiffres : la plupart hésitent. Puis montre les courbes. Et si quelqu’un propose 2ˣ centimes ? Au jour 30, cela fait plus de dix millions d’euros. Cette fonction t’attend en première.
