## Du vocabulaire précis
**Résoudre dans ℝ**, c’est donner l’ensemble S de toutes les solutions. S peut être &#123;3&#125;, &#123;−2 ; 5&#125;, un intervalle, ∅ ou ℝ entier. La rédaction change : on termine toujours par « S = … ».

## Des équivalences, pas des phrases en l’air
::: 7x + 10 = −x + 74
? Résous dans ℝ.
7x + x = 74 − 10
8x = 64
x = 8
= S = &#123;8&#125;
:::

Entre deux lignes, on sous-entend ⇔ : chaque ligne a **exactement** les mêmes solutions que la précédente. Multiplier par 0 ou élever au carré casse cette équivalence.

## Choisir la bonne stratégie
| Équation | Méthode |
| x seul au premier degré | isoler |
| x² = a | ± √a, selon le signe de a |
| produit = 0 | chaque facteur |
| {A/B} = 0 | A = 0 **et** B ≠ 0 |
| x² − 5x = 0 | factoriser par x |
| (x − 1)² = 9 | x − 1 = 3 ou x − 1 = −3 |

::: {x² − 4//x − 2} = 0
? Attention au dénominateur.
Valeur interdite : 2
x² − 4 = 0 donne x = 2 ou x = −2
2 est interdite
= S = &#123;−2&#125;
:::

## Inéquations du premier degré
::: 5 − 2x ≤ 11
? Résous et représente.
−2x ≤ 6
x ≥ −3, le sens change
= S = [−3 ; +∞[
:::

!ineq -6 4 >= -3 | Le crochet en −3 est fermé, l’infini est ouvert.

Un test : x = 0 donne 5 ≤ 11, vrai, et 0 ∈ S. Bon signe.

## Opérations sur les inégalités
Si 2 ≤ x ≤ 5, alors :

- 7 ≤ x + 5 ≤ 10 ;
- −15 ≤ −3x ≤ −6 : l’ordre s’inverse ;
- {1/5} ≤ {1/x} ≤ {1/2} : l’inverse retourne l’ordre des nombres strictement positifs ;
- 4 ≤ x² ≤ 25, car tout est positif.

On peut **ajouter** deux encadrements. On ne peut pas les soustraire directement : pour x − y, encadre d’abord −y.

## Mettre un problème en inéquation
> Un rectangle a une longueur égale à sa largeur ℓ plus 4 cm. Son périmètre ne doit pas dépasser 48 cm.

2(ℓ + ℓ + 4) ≤ 48, donc 4ℓ + 8 ≤ 48, ℓ ≤ 10. Mais ℓ est une longueur : 0 < ℓ. Réponse complète : ℓ ∈ ]0 ; 10]. Le contexte ajoute **toujours** ses propres contraintes.

## Quand la solution n’est pas exacte
L’équation x³ + x = 3 ne se résout pas avec tes outils. Mais tu peux l’approcher par **dichotomie** : couper en deux l’intervalle où la solution se cache.

```py n
a, b = 1, 2
while b - a > 0.001:
    m = (a + b) / 2
    if m ** 3 + m < 3:
        a = m
    else:
        b = m
print(round(a, 3), round(b, 3))
---
1.213 1.214
```

Dix tours ont suffi. À chaque tour, l’incertitude est divisée par 2.

## Le bon abonnement
Relève les tarifs d’une salle d’escalade : entrée à l’unité, carte de 10, abonnement annuel. Écris une fonction de coût pour chacun. À partir de combien de séances l’abonnement est-il gagnant ? Compare avec le nombre de fois où tu iras **réellement**. Une inéquation bien résolue peut faire économiser plus que le prix de la calculatrice.
