## Diviser par un nombre à virgule
4,5 ÷ 0,5 veut dire : combien de fois 0,5 dans 4,5 ? Neuf fois. Le résultat est **plus grand** que 4,5, et c’est normal.

::: Pourquoi peut-on déplacer les deux virgules ?
? 4,5 ÷ 0,5
{4,5//0,5} : je multiplie en haut et en bas par 10
{45/5}
= 9
:::

On multiplie dividende et diviseur par 10, 100… jusqu’à ce que le **diviseur** soit entier. Le dividende peut garder une virgule : 7,38 ÷ 0,6 devient 73,8 ÷ 6 = 12,3.

## Lire la structure avant de calculer
Dans 14 + 7 × (6 − 3), quelle est la dernière opération ? Une addition. L’expression est donc une **somme** de deux termes : 14 et 7 × (6 − 3). Repérer la dernière opération, c’est comprendre l’expression.

::: 14 + 7 × (6 − 3)
? Calcule.
14 + 7 × 3
14 + 21
= 35
:::

## Du programme à l’expression
> Choisis un nombre ; ajoute 4 ; multiplie par 3 ; enlève 5.

!flow 2 ; + 4 ; × 3 ; − 5 | Avec 2 : 6, puis 18, puis 13.

En une seule ligne : (2 + 4) × 3 − 5 = 13. Les parenthèses sont obligatoires, car l’addition se fait **avant** la multiplication.

## La distributivité, d’abord avec des nombres
!area 100 8 x 7 | 7 × 108 : 700 et 56.

- 7 × 108 = 7 × 100 + 7 × 8 = 756.
- 7 × 99 = 7 × 100 − 7 × 1 = 693.
- 17 × 9 = 17 × 10 − 17 = 153.

Dans l’autre sens : 37 × 6 + 37 × 4 = 37 × 10 = 370. On a mis 37 **en facteur**. Une ligne, aucun calcul difficile.

## Divisibilité et nombres premiers
| Nombre | Décomposition |
| 60 | 2 × 2 × 3 × 5 |
| 84 | 2 × 2 × 3 × 7 |
| 90 | 2 × 3 × 3 × 5 |

On divise par 2 tant que c’est possible, puis par 3, puis par 5… Chaque entier n’a qu’une seule décomposition, à l’ordre près. C’est un des plus beaux résultats de l’arithmétique.

## Un problème, une expression
> 2 cahiers à 7,84 € et une règle à 1,81 €, payés avec un billet de 20 €.

20 − (2 × 7,84 + 1,81) = 20 − 17,49 = 2,51 €. Écrire toute la situation en une expression montre que tu as **compris** l’ordre des opérations.

## Écrire proprement
Un signe = par ligne, aligné avec le précédent. Souligne ce que tu calcules. Recopie le reste, même s’il ne change pas. La plupart des fautes de 5ᵉ sont des oublis de recopie.

## En Scratch
Un bloc « 14 + 7 × 3 » se construit par **emboîtement** : le bloc × va dans le bloc +. L’ordinateur n’a pas besoin de priorités, car les blocs sont des parenthèses. Construis (5 + 3) × 2, puis 5 + 3 × 2, et compare.

## Quatre 4
Avec quatre fois le chiffre 4 et les opérations de ton choix, fabrique tous les nombres de 0 à 10. Pour 1 : 44 ÷ 44. Pour 3 : (4 + 4 + 4) ÷ 4. Pour 7 : 44 ÷ 4 − 4. Affiche la liste sur le frigo et complète-la en famille. Le 10 résiste un peu : (44 − 4) ÷ 4. Tu manies parenthèses et priorités avec un vrai but.
