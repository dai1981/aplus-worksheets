## L’enquête du sapin
Deux guirlandes. Je dévisse une ampoule de la première : tout s’éteint. Je dévisse une ampoule de la seconde : les autres continuent de briller.

Sans ouvrir le boîtier, tu peux deviner le schéma des deux guirlandes. Le comportement **révèle** le montage.

## Compter les chemins
Suis le courant avec ton doigt, du + au − du générateur.

!draw 360 200 ; - 20,40 60,40 K 3 ; - 96,40 124,40 K 3 ; - 160,40 170,40 K 3 ; o 78 40 18 W+K ; - 65,27 91,53 K 2 ; - 91,27 65,53 K 2 ; o 142 40 18 W+K ; - 129,27 155,53 K 2 ; - 155,27 129,53 K 2 ; - 20,40 20,150 K 3 ; - 170,40 170,150 K 3 ; - 20,150 88,150 K 3 ; - 88,134 88,166 K 3 ; - 100,141 100,159 K 7 ; - 100,150 170,150 K 3 ; t 95 190 "en série" 14 K ; - 210,40 262,40 K 3 ; - 298,40 350,40 K 3 ; o 280 40 18 W+K ; - 267,27 293,53 K 2 ; - 293,27 267,53 K 2 ; - 210,96 262,96 K 3 ; - 298,96 350,96 K 3 ; o 280 96 18 W+K ; - 267,83 293,109 K 2 ; - 293,83 267,109 K 2 ; - 210,40 210,150 K 3 ; - 350,40 350,150 K 3 ; - 210,150 272,150 K 3 ; - 272,134 272,166 K 3 ; - 284,141 284,159 K 7 ; - 284,150 350,150 K 3 ; o 210 96 5 O ; o 350 96 5 O ; t 280 190 "en dérivation" 14 K | À gauche, une seule boucle. À droite, deux boucles qui se séparent aux points orange, les nœuds.

- **Série** : un seul chemin, aucun nœud.
- **Dérivation** : plusieurs chemins, donc des **nœuds** où au moins trois fils se rejoignent.

Ne te fie pas à la position des lampes sur la feuille : deux lampes côte à côte peuvent être en série ou en dérivation. Compte les boucles.

## Le tableau des comportements
| Je fais… | En série | En dérivation |
| dévisser une lampe | tout s’éteint | les autres restent |
| ajouter une lampe | toutes brillent moins | même éclat |
| changer l’ordre | rien ne change | rien ne change |

L’éclat plus faible en série ne vient pas d’un courant « usé » par la première lampe : les deux lampes identiques brillent **pareil**.

::: Le dessin de Tom
? Un interrupteur est placé dans la branche de la lampe L2 seulement. L1 est dans une autre branche. On l’ouvre. Que se passe-t-il ?
La boucle de L2 est coupée.
Celle de L1 passe directement du + au −.
= L2 s’éteint, L1 reste allumée
:::

Pour commander tout le circuit, l’interrupteur doit être dans la branche du **générateur**.

## Un sens pour le courant
Dehors, du + vers le − : c’est le **sens conventionnel**. La lampe s’en moque. La **DEL**, non : c’est une diode, elle ne laisse passer le courant que dans le sens de la flèche de son symbole. Un moteur branché à l’envers tourne… à l’envers.

## Pourquoi la maison est en dérivation
Chaque appareil doit fonctionner seul et recevoir 230 V. Revers de la médaille : chaque appareil ajouté augmente l’intensité dans les fils principaux.

::: La multiprise en danger
? Une multiprise supporte 16 A. On y branche un radiateur (9 A), une bouilloire (9 A) et une lampe (0,1 A). Est-ce possible ?
En dérivation, les intensités s’additionnent.
9 + 9 + 0,1 = 18,1
= Non : 18,1 A dépassent 16 A. Les fils peuvent fondre.
:::

## Deux courts-circuits, deux dangers
- **Court-circuit d’une lampe** : un fil relie ses deux bornes. Le courant l’évite, elle s’éteint. Les autres brillent davantage.
- **Court-circuit du générateur** : un fil relie le + au −. L’intensité devient énorme. Incendie possible.

Le **fusible** fond, le **disjoncteur** saute : le circuit s’ouvre avant la catastrophe. Quant à l’électrocution, un **disjoncteur différentiel** coupe en une fraction de seconde si du courant fuit par un corps ou par la terre.

## Trouve la panne
Une boucle en série avec pile, interrupteur, deux lampes. Rien ne brille. On relie les bornes de L1 avec un fil : L2 s’allume. Conclusion ? L1 est **grillée** : le fil la remplace dans la boucle.

## Le plan électrique de ta chambre
Dessine la pièce vue du dessus avec prises et lampes. À côté, propose un schéma en dérivation. Avec un adulte, coupez au tableau le disjoncteur « chambre » : quels appareils s’arrêtent ? Lesquels sont donc sur la même ligne ?
