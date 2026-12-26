## De l’intuition à la définition
En première, on observait. Maintenant, on **définit**.

- u_n tend vers +∞ : quel que soit A, tous les termes dépassent A à partir d’un certain rang.
- u_n tend vers ℓ : tout intervalle ouvert contenant ℓ contient tous les termes à partir d’un certain rang.

« À partir d’un certain rang » est la clé : les premiers termes n’ont aucune importance.

## Opérations et formes indéterminées
Les limites s’ajoutent et se multiplient comme on l’imagine, sauf dans quatre cas où l’on ne peut rien conclure directement.

| Forme | Exemple | Limite réelle |
| ∞ − ∞ | n² − n | +∞ |
| 0 × ∞ | {1/n} × n | 1 |
| ∞ ÷ ∞ | {2n + 1//n} | 2 |
| 0 ÷ 0 | {1/n} ÷ {1//n²} | +∞ |

« Indéterminée » ne veut pas dire « sans limite », mais « il faut travailler ».

::: u_n = {5n² − 3n + 1//2n² + 7}
? Limite ?
On factorise par n² en haut et en bas
{5 − 3÷n + 1÷n²//2 + 7÷n²}
Le haut tend vers 5, le bas vers 2
= 2,5
:::

Avec des racines, multiplie par la quantité conjuguée : √(n + 1) − √n = {1//√(n + 1) + √n}, qui tend vers 0.

## Comparer
| Théorème | Hypothèse | Conclusion |
| comparaison | u_n ≥ v_n et v_n → +∞ | u_n → +∞ |
| gendarmes | v_n ≤ u_n ≤ w_n, même limite ℓ | u_n → ℓ |

::: u_n = 3n + (−1)ⁿ
? Limite ?
(−1)ⁿ ≥ −1, donc u_n ≥ 3n − 1
3n − 1 tend vers +∞
= u_n tend vers +∞
:::

Pour cos n ou sin n divisé par n : gendarmes.

## Suites géométriques
q > 1 : qⁿ → +∞. −1 < q < 1 : qⁿ → 0. q ≤ −1 : pas de limite. Démonstration du premier cas : q = 1 + a, Bernoulli donne qⁿ ≥ 1 + na, puis comparaison.

Conséquence : pour −1 < q < 1, la somme 1 + q + … + qⁿ tend vers {1//1 − q}.

## Convergence monotone
Toute suite croissante **majorée** converge (théorème admis). Toute suite croissante non majorée tend vers +∞, ce que tu dois savoir démontrer : soit A ; A n’est pas un majorant, donc un terme u_p dépasse A ; comme la suite croît, tous les suivants aussi.

Attention : le théorème affirme que la limite **existe**, il ne donne pas sa valeur. Une suite croissante majorée par 3 peut converger vers 2.

## Trouver la valeur : le point fixe
Si u_(n+1) = f(u_n), si u_n → ℓ et si f est continue, alors ℓ = f(ℓ).

::: u_(n+1) = √(u_n + 6), croissante et majorée par 3, positive
? Limite ?
Elle converge vers ℓ ≥ 0
ℓ = √(ℓ + 6), donc ℓ² − ℓ − 6 = 0
ℓ = 3 ou ℓ = −2, et ℓ est positif
= ℓ = 3
:::

## Un seuil, avec Python
```py n
n, u = 0, 1
while abs(u - 3) > 0.001:
    u = (u + 6) ** 0.5
    n = n + 1
print(n)
---
5
```

La convergence est ici très rapide. Pour la somme 1 + {1/2} + {1/3} + …, elle est désespérément lente… vers +∞.

## Contresens à éviter
- Bornée n’implique pas convergente : (−1)ⁿ.
- « Tend vers 0 » n’implique pas « décroissante ».
- On écrit « lim u_n = +∞ », jamais « u_n = +∞ ».

## La méthode de Héron
Pour trouver √10, pars d’une valeur, par exemple 3. Remplace x par la moyenne de x et {10/x}. 3 → 3,1667 → 3,16228. Deux étapes à la main, cinq décimales justes ! Explique pourquoi : si x est trop grand, {10/x} est trop petit, et la moyenne est meilleure que les deux. Résous ℓ = {1/2}(ℓ + {10//ℓ}) pour trouver la limite. Cette recette est attribuée à Héron d’Alexandrie, au Ier siècle ; des machines l’utilisent encore.
