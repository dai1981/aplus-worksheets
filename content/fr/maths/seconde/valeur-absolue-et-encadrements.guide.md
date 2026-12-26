## Avant tout, une distance
La valeur absolue |x| est la distance entre x et 0. De même, |x − a| est la distance entre x et a. Toute la théorie est là ; les formules viennent ensuite.

!line -6 6 2 -4 4 | |−4| = 4 et |4| = 4 : deux points à la même distance de zéro.

Ainsi |7 − 3| = |3 − 7| = 4 : la distance de Lyon à Paris est celle de Paris à Lyon.

## La définition par cas
On a |x| = x si x ≥ 0, et |x| = −x si x < 0. « −x » est alors positif : pour x = −5, −x = 5. Une valeur absolue n’est jamais négative, mais elle peut très bien contenir un signe −.

::: |3 − √11|
? Écris sans valeur absolue.
√11 > √9 = 3, donc 3 − √11 est négatif
On prend l’opposé
= √11 − 3
:::

## Équations et inéquations
| Énoncé | Traduction | Solution |
| \|x − 2\| = 5 | à 5 unités de 2 | −3 et 7 |
| \|x − 2\| ≤ 5 | à 5 unités au plus de 2 | [−3 ; 7] |
| \|x + 4\| < 1 | \|x − (−4)\| < 1 | ]−5 ; −3[ |
| \|x\| = −2 | distance négative | aucune |

Le changement de signe dans x + 4 est l’erreur numéro un : le centre est **−4**.

## D’un intervalle à une valeur absolue
::: [3 ; 11]
? Écris sous la forme |x − a| ≤ r.
Centre : (3 + 11) ÷ 2 = 7
Rayon : (11 − 3) ÷ 2 = 4
= |x − 7| ≤ 4
:::

## √(x²) = |x|
√((−6)²) = √36 = 6 = |−6|. Écrire √(x²) = x n’est vrai que pour x positif. Cette égalité explique les deux solutions de x² = 36 : elle devient |x| = 6.

## Arrondir, tronquer, encadrer
| | √7 ≈ 2,645 75… |
| encadrement à 10^−2 | 2,64 < √7 < 2,65 |
| troncature à 10^−2 | 2,64 |
| arrondi à 10^−2 | 2,65 |

L’arrondi est celle des deux bornes qui est la plus proche. L’erreur commise est inférieure à la **moitié** de la précision.

## Précision d’une mesure
« 1,54 m à 0,01 m près » se traduit par |t − 1,54| ≤ 0,01, donc t ∈ [1,53 ; 1,55]. Dans l’industrie, on écrit 20 mm ± 0,05 : la pièce est acceptée si |d − 20| ≤ 0,05. Une pièce de 20,06 mm est refusée.

## Vérifier avec Python
```py n
def acceptee(d, cible, tolerance):
    return abs(d - cible) <= tolerance

print(acceptee(20.03, 20, 0.05))
print(acceptee(20.06, 20, 0.05))
---
True
False
```

La fonction `abs` est la valeur absolue. On l’utilise aussi pour comparer deux nombres à virgule : `abs(a - b) < 1e-9` est plus sûr que `a == b`.

## Ce qui change au lycée
Depuis la rentrée 2026, le programme de seconde insiste sur la valeur absolue comme **distance**. Les calculs longs avec plusieurs valeurs absolues ne sont pas l’objectif.

## Rendez-vous à mi-chemin
Une rue droite, trois amis aux numéros 4, 10 et 25. Où se retrouver pour que la **somme** des trois distances soit la plus petite ? Calcule |x − 4| + |x − 10| + |x − 25| pour x = 4, 10, 13, 25. Le minimum est atteint en 10, au numéro du milieu, et non à la moyenne 13. Tu viens de découvrir une propriété de la médiane. Ajoute un quatrième ami et recommence : que se passe-t-il ?
