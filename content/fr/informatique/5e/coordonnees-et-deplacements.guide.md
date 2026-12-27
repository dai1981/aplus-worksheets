## Bataille navale, version Scratch

À la bataille navale, « C4 » désigne une case. Sur la scène de Scratch, ce sont deux nombres : (x ; y). L’ordre compte. (30 ; −50) et (−50 ; 30) sont deux endroits très éloignés. En 5e, tu apprends en même temps à te repérer dans le plan en mathématiques : c’est exactement le même outil.

## Quatre régions, quatre couples de signes

!draw 360 200 ; r 180 14 160 86 #fff1d6 0 ; r 20 14 160 86 #e6f4e6 0 ; r 20 100 160 86 #e6eefb 0 ; r 180 100 160 86 #fbe6e6 0 ; - 20,100 340,100 K 2 ; - 180,14 180,186 K 2 ; t 262 48 "x > 0, y > 0" 15 K ; t 98 48 "x < 0, y > 0" 15 K ; t 98 152 "x < 0, y < 0" 15 K ; t 262 152 "x > 0, y < 0" 15 K | Avant tout calcul, les signes disent déjà dans quel coin se trouve le lutin.

## Avancer ou ajouter à x ?

**Avancer** suit la direction du lutin. S’il regarde vers le haut, avancer de 40 change y, pas x. **Ajouter 40 à x** le déplace vers la droite, où qu’il regarde. Scratch mesure les directions ainsi : 90 vers la droite, 0 vers le haut, −90 vers la gauche, 180 vers le bas.

::: Une seule différence
? Le lutin est en (10 ; 10), direction 0. Où arrive-t-il avec « avancer de 40 » ? Et avec « ajouter 40 à x » ?
Direction 0 : vers le haut, donc y devient 10 + 40 = 50.
Avec « ajouter 40 à x », x devient 50 et y reste 10.
= (10 ; 50) dans le premier cas, (50 ; 10) dans le second.
:::

## Descendre un escalier

```blocks
quand le drapeau vert est cliqué
aller à x : −100 y : 80
répéter 4 fois
  ajouter 30 à x
  ajouter −25 à y
| Une marche par tour de boucle.
```

Plutôt que de suivre les huit déplacements, sépare les deux coordonnées :

- pour x : quatre fois 30 font 120, et −100 + 120 = 20 ;
- pour y : quatre fois 25 font 100, et 80 − 100 = −20.

Le lutin s’arrête en (20 ; −20). Cette méthode marche pour toutes les boucles où l’on ajoute toujours la même chose.

## Attention au bord

La scène s’arrête à 240 à droite et à −180 en bas. Un calcul qui donne x = 310 signale un problème : le lutin sera coincé au bord. Avant de lancer, compare toujours ton résultat à ces limites.

## Changer un nombre, prévoir l’effet

Le programme de 5e demande d’**analyser un programme simple et de modifier ses paramètres**. Entraîne-toi sur l’escalier :

| Modification | Effet prévu |
| −25 devient 25 | l’escalier monte |
| 30 devient 60 | les marches sont deux fois plus longues |
| 4 devient 2 | il ne reste que deux marches |
| 30 devient 0 | le lutin descend tout droit |

Écris ta prévision, puis lance. L’écart entre les deux t’apprend plus que la bonne réponse.

## Retrouver le point de départ

::: Le film à l’envers
? Après « répéter 5 fois : ajouter −12 à x », le lutin est à x = 40. D’où venait-il ?
Le déplacement total est de −60.
Pour revenir en arrière, on fait l’opération contraire : 40 + 60 = 100.
= Il partait de x = 100.
:::

## Une initiale en quatre points

Choisis une lettre faite de segments, comme L, N ou Z. Place-la sur une feuille quadrillée, où un carreau vaut 20. Note les coordonnées de chaque sommet, puis écris un script avec « stylo en position d’écriture » et des « aller à ». Pour vérifier sans ordinateur, dicte les coordonnées à quelqu’un : s’il obtient ta lettre, ton script est juste.
