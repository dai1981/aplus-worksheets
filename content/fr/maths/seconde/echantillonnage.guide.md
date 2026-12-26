## Le hasard a ses limites
Lance 100 fois une pièce équilibrée : tu n’obtiendras presque jamais exactement 50 piles. 47, 55, 52… La fréquence **fluctue**. Mais 80 piles ? Presque impossible. La question de ce chapitre : où finit la fluctuation normale, où commence l’anomalie ?

## Un ordre de grandeur : 1/√n
Quand on répète n fois une expérience de probabilité p, la fréquence f s’écarte de p d’au plus {1//√n} dans la grande majorité des cas, au moins 95 % environ.

| n | 1/√n | Pour p = 0,5 |
| 25 | 0,2 | entre 0,3 et 0,7 |
| 100 | 0,1 | entre 0,4 et 0,6 |
| 400 | 0,05 | entre 0,45 et 0,55 |
| 10 000 | 0,01 | entre 0,49 et 0,51 |

Pour diviser l’incertitude par 2, il faut **quatre** fois plus d’essais. Cette racine carrée rend la précision très coûteuse.

## Première utilisation : juger
::: Une roue annonce « 1 chance sur 4 »
? En 400 tours, on gagne 62 fois. Que penser ?
f = 62 ÷ 400 = 0,155
Écart : 0,25 − 0,155 = 0,095
1/√400 = 0,05 : l’écart est presque deux fois plus grand
= On a de bonnes raisons de mettre en doute l’annonce
:::

On ne dit pas « c’est prouvé » : dans un petit nombre de cas, le hasard seul produit de tels écarts.

## Seconde utilisation : estimer
On ne connaît pas p, mais on observe f. Alors p est probablement dans [f − 1/√n ; f + 1/√n].

::: Un sondage sur 900 personnes, 52 % de « oui »
? Que peut-on dire ?
1/√900 = 1/30 ≈ 0,033
0,52 − 0,033 = 0,487 et 0,52 + 0,033 = 0,553
= Entre 48,7 % et 55,3 % : la majorité n’est pas assurée
:::

Et cela suppose un échantillon tiré **au hasard**. Interroger ses amis ne vaut rien, même s’ils sont 900.

## Simuler avec Python
```py n
from random import random, seed
seed(3)

def frequence(n, p):
    succes = 0
    for i in range(n):
        if random() < p:
            succes = succes + 1
    return succes / n

ecarts = [abs(frequence(400, 0.5) - 0.5) for k in range(1000)]
print(len([e for e in ecarts if e <= 0.05]) / 1000 >= 0.95)
---
True
```

`random() < p` est vrai avec la probabilité p : c’est la brique de toutes les simulations.

## La loi des grands nombres, sans formule
Quand n devient grand, f se rapproche de p. Le programme demande de l’**observer** par simulation. Ce n’est pas une compensation : après dix faces, la pièce n’a aucune mémoire. Les dix faces sont simplement noyées dans la masse des lancers suivants.

## Trois confusions
- 1/n au lieu de 1/√n.
- Croire que la taille de la population compte : pour 1 000 personnes interrogées, la précision est la même en France et en Islande.
- Prendre l’intervalle pour une certitude.

## Combien d’essais ?
> On veut une précision de 0,02.

1/√n = 0,02 donne √n = 50, donc n = 2 500.

## L’oreille de punaise
Lance une punaise 100 fois : tombe-t-elle sur le dos ou sur le côté ? Aucune symétrie ne permet de calculer p. Estime-la avec un intervalle. Un ami fait la même chose. Vos intervalles se chevauchent-ils ? Mettez vos 200 lancers en commun : la fourchette passe de ± 0,1 à environ ± 0,07. Recommencez avec un autre modèle de punaise : si les intervalles sont séparés, la forme change vraiment le hasard.
