## Le problème des goûters mouillés
À l’école d’Anaïs, les sacs restent sous un auvent trop court. Quand il pleut, les goûters sont trempés. Les CM2 décident de fabriquer un **abri à sacs**.

Par où commencer ? Pas par les vis !

!flow besoin ; idées et croquis ; maquette ; test | Après le test, on revient souvent en arrière pour améliorer.

## Écrire les contraintes
| Contrainte | Question à se poser |
| protéger | la pluie passe-t-elle ? |
| résister | tient-il avec 20 sacs ? |
| dimensions | tient-il sous l’auvent ? |
| coût | peut-on utiliser des matériaux récupérés ? |
| sécurité | y a-t-il des bords coupants ? |

Cette liste s’appelle un **cahier des charges**. On la relira au moment de juger le résultat.

## Choisir le matériau
| Matériau | Il est… | Mais… |
| carton | léger, facile à couper | il craint l’eau |
| bois | solide, réparable | il faut le protéger |
| plastique | étanche, léger | il se recycle mal parfois |
| acier | très résistant | lourd, il rouille |
| aluminium | léger, ne rouille pas | plus cher, il se plie |

Pour choisir, on **teste** : dix gouttes d’eau sur chaque échantillon, puis cinq minutes d’attente.

## La forme compte autant
Une feuille à plat entre deux livres se courbe sous une gomme. Pliée en accordéon, la même feuille porte une trousse. Avec des **triangles**, un pont en pailles ne se déforme plus.

!draw 360 140 ; - 30,30 130,30 K 4 ; - 30,30 50,100 K 4 ; - 130,30 150,100 K 4 ; - 50,100 150,100 K 4 ; - 220,30 320,30 K 4 ; - 220,30 220,100 K 4 ; - 320,30 320,100 K 4 ; - 220,100 320,100 K 4 ; - 220,100 320,30 G 5 ; t 90 126 "il se déforme" 13 R ; t 270 126 "il tient" 13 G | Une diagonale crée deux triangles : le cadre devient rigide.

!pic fr-pont | Sur un pont suspendu, le câble tire, le pylône pousse vers le sol.

## Tester, comparer, décider
Trois équipes, trois maquettes :

| | Équipe A | Équipe B | Équipe C |
| charge avant rupture | 400 g | 950 g | 900 g |
| eau à l’intérieur | aucune | aucune | quelques gouttes |
| masse | 60 g | 210 g | 90 g |

::: Le choix de la classe
? Il faut au moins 800 g et aucune fuite. Quelle maquette retenir ?
A ne supporte pas assez.
C porte assez, mais elle fuit.
B respecte les deux contraintes.
= B, ou bien C si l’on répare la fuite
:::

Un test raté n’est pas un échec : il dit *quoi* changer. On ne modifie qu’une chose à la fois.

## Ajouter un peu d’intelligence
Et si l’abri s’éclairait tout seul à la tombée du jour ?

```blocks
quand le programme démarre
répéter indéfiniment
  si luminosité < 30 alors
    mettre lampe à allumée
  sinon
    mettre lampe à éteinte
```

La **boucle** surveille sans arrêt. La **condition** choisit. Si la lampe clignote le soir, c’est peut-être qu’elle éclaire son propre capteur ! Que ferais-tu ?

Sans la boucle, le programme ne regarderait la lumière qu’une seule fois, au démarrage.

## Et après ?
Un bon objet dure, se répare et se démonte pour être recyclé. En France, l’**indice de réparabilité** note certains appareils sur 10. Compare deux téléphones avant d’acheter : la beauté n’est qu’un critère.

## Le pont de l’étagère
Avec dix feuilles A4 et 1 m de ruban adhésif, chaque membre de la famille construit un pont de 30 cm entre deux chaises. On pose des pièces dans un gobelet, une par une. Notez la charge de chacun, puis accordez dix minutes pour améliorer. Qui a le plus progressé ?
