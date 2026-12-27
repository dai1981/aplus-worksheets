## Un compteur kilométrique qui recule

Imagine un vieux compteur à trois chiffres, sur 000. On recule d’un kilomètre : il affiche 999. Ce 999 représente donc −1. Le **complément à deux** applique exactement cette idée aux bits : sur 8 bits, un cran avant 00000000 se trouve 11111111.

## La roue des 8 bits

Les 256 motifs sont partagés en deux moitiés.

| Motif | Valeur |
| 00000000 | 0 |
| 01111111 | 127 |
| 10000000 | −128 |
| 11111111 | −1 |

Le bit de gauche indique le signe, mais ce n’est pas un simple « moins » posé devant. Il a un **poids négatif** : −128.

!bits 11101100 | Sans signe, ce motif vaut 236. En complément à deux : 236 − 256 = −20.

## Deux méthodes, un résultat

::: Coder −20 sur 8 bits
? Par inversion, puis par la formule.
20 s’écrit 00010100.
On inverse chaque bit : 11101011. On ajoute 1 : 11101100.
Autre voie : 256 − 20 = 236, qui s’écrit aussi 11101100.
= 11101100
:::

Raccourci à la main : recopie depuis la droite jusqu’au premier 1 compris, puis inverse tout le reste.

## Pourquoi pas un simple bit de signe ?

Avec un bit de signe seul, zéro aurait deux écritures (+0 et −0), et l’addition demanderait un circuit spécial. Avec le complément à deux, le même additionneur sert pour tous les signes : 5 + (−3) se calcule comme une addition ordinaire, et la retenue qui sort à gauche est abandonnée.

## Quand la roue fait un tour de trop

Sur 8 bits, 100 + 60 donnerait 160, qui dépasse 127. Le motif obtenu se lit −96. C’est un **dépassement**. Symptôme : deux positifs dont la somme est négative.

En Python, les entiers s’agrandissent autant que nécessaire, et cela n’arrive pas. Ils sont en revanche limités dans beaucoup d’autres langages et dans les bases de données.

## Les flottants : une écriture scientifique en base 2

Un nombre comme 6,02 × 10²³ a un signe, des chiffres significatifs, un exposant. Un **flottant** fait pareil, en puissances de 2. Les chiffres significatifs sont en nombre limité, donc la plupart des décimaux sont arrondis.

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(0.5 + 0.25 == 0.75)
---
0.30000000000000004
False
True
```

Pourquoi la dernière ligne est-elle vraie ? Parce que 0,5 et 0,25 sont des puissances de 2 : leur écriture binaire est finie. Celle de 0,1 ne l’est pas, comme {1//3} en base 10.

::: L’écriture binaire de 0,625
? Convertir 0,625 en base 2.
0,625 × 2 = 1,25 : on note 1, il reste 0,25.
0,25 × 2 = 0,5 : on note 0.
0,5 × 2 = 1 : on note 1, il ne reste rien.
= 0,101 en base 2, soit 0,5 + 0,125.
:::

Avec 0,1, tu verrais les restes tourner en rond sans jamais s’arrêter.

## Comparer deux flottants

On n’écrit pas `a == b`, mais on regarde si l’écart est très petit :

```py
a = 0.1 + 0.2
b = 0.3
print(abs(a - b) < 1e-9)
---
True
```

Le seuil dépend du problème : un millimètre suffit pour une maison, pas pour une puce électronique.

## Une erreur qui a coûté cher

Le 4 juin 1996, le premier vol d’**Ariane 5** se termine après moins de quarante secondes. Un flottant de 64 bits avait été converti en entier de 16 bits, trop petit pour lui. Le code venait d’Ariane 4, où la valeur ne pouvait pas devenir aussi grande. Retiens la leçon pour tes projets : un code juste dans un contexte doit être retesté dans un autre.

## À faire sur une bande de papier

Découpe une bande de 16 cases, écris dedans les motifs de 4 bits dans l’ordre, puis colle-la en anneau. Place les valeurs de −8 à 7. Pour calculer 5 + (−3), pars de 5 et recule de 3 crans, ou avance de 13 : tu tombes au même endroit. Le complément à deux n’a plus de secret.
