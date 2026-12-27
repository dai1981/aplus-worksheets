## Lancer mille dés en une seconde

À la main, mille lancers prennent une bonne heure, et l’on finit par se tromper dans les croix. Un ordinateur le fait pendant que tu clignes des yeux. C’est l’intérêt d’une **simulation** : imiter une expérience pour en observer beaucoup.

## Le hasard en boîte

Le bloc **nombre aléatoire entre 1 et 6** donne un entier, bornes comprises. Chaque valeur a la même chance.

| Expérience | Tirage |
| pile ou face | entre 1 et 2 |
| dé à 6 faces | entre 1 et 6 |
| une boule sur 5 est rouge | entre 1 et 5, rouge si 1 |

Une remarque de spécialiste : l’ordinateur calcule ces nombres avec une formule. On les appelle *pseudo-aléatoires*. Pour jouer ou faire des statistiques, ils conviennent très bien.

## La recette en quatre temps

```blocks
mettre succès à 0
répéter 1000 fois
  mettre dé à nombre aléatoire entre 1 et 6
  si dé > 4 alors
    ajouter 1 à succès
dire succès / 1000
| Compteur à zéro, boucle, test, puis division.
```

La division est **après** la boucle : on calcule la fréquence une fois tous les lancers terminés.

## Fréquence et probabilité

La **probabilité** se calcule sans lancer : deux faces gagnantes (5 et 6) sur six, donc {2//6} = {1//3}. La **fréquence** se mesure : 338 succès sur 1 000 donnent 0,338.

!graph 10 60 10_lancers:60 50:44 200:37 1000:34 | Fréquence en pourcentage : elle bouge beaucoup au début, puis s’approche d’un tiers.

Plus le nombre de lancers est grand, plus la fréquence a tendance à être proche de la probabilité. « A tendance » : personne ne garantit l’égalité.

## Le dé n’a pas de mémoire

::: Après cinq 6 de suite
? Un dé équilibré vient de donner cinq fois 6. Quelle est la probabilité d’obtenir 6 au lancer suivant ?
Le dé ne se souvient de rien.
Il a toujours 6 faces, une seule porte le 6.
= {1//6}, comme d’habitude.
:::

La fréquence se rapproche de {1//6} parce que les lancers suivants **noient** le début, pas parce que le dé se rattrape.

## Un problème où l’intuition se trompe

On lance deux dés et l’on fait la somme. Il y a onze sommes possibles, de 2 à 12. Ont-elles toutes la même chance ? Non.

| Somme | Façons sur 36 |
| 7 | 6 |
| 6 ou 8 | 5 chacune |
| 5 ou 9 | 4 chacune |
| 4 ou 10 | 3 chacune |
| 3 ou 11 | 2 chacune |
| 2 ou 12 | 1 chacune |

On obtient 7 de six façons, 2 d’une seule. La probabilité d’un 7 est donc {6//36} = {1//6}. Pour simuler, il faut **deux** tirages entre 1 et 6 que l’on ajoute, et surtout pas un tirage entre 2 et 12.

## Et si le dé était truqué ?

Une simulation sert aussi de juge. On lance un dé suspect 600 fois et l’on compte 160 fois le 6, au lieu de 100 environ. On simule alors un dé honnête, 600 lancers, cent fois de suite. S’il ne dépasse presque jamais 130, l’hypothèse du dé honnête devient difficile à croire.

## Les pièges du script

- Un seul tirage **avant** la boucle : mille fois le même résultat.
- Deux « nombre aléatoire » dans deux tests : ce sont deux dés différents ! Range le tirage dans une variable.
- Compteur non remis à zéro : la fréquence peut dépasser 1.

## La punaise

Une punaise tombe sur le dos ou sur le côté. Personne ne connaît la probabilité par le calcul. Lancez-en vingt ensemble dans une boîte à chaussures, cinq fois : vous avez cent essais. Notez la fréquence, puis recommencez. Les deux valeurs se ressemblent-elles ? Vous venez de faire ce que l’ordinateur ne peut pas faire à votre place : l’expérience réelle.
