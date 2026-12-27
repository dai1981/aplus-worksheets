## Repère le refrain

Dans une chanson, on ne recopie pas le refrain à chaque fois : on écrit « refrain ». Une boucle fait la même chose pour un programme. Avant d’écrire, cherche le morceau qui revient, et entoure-le une seule fois.

Avancer, tourner, avancer, tourner, avancer, tourner : le refrain est « avancer, tourner », chanté 3 fois.

## Marche autour d’une table carrée

Fais le tour d’une table en longeant les bords. À chaque coin, tu pivotes d’un quart de tour. Quand tu reviens au départ, tu as fait **un tour complet sur toi-même**, donc 360°.

C’est vrai pour toutes les figures fermées comme le triangle, le carré ou l’hexagone. Les coins se partagent toujours les mêmes 360°.

!draw 360 190 ; p #eef6ff 90,40 90,150 200,150 200,40 ; - 90,150 200,150 200,40 90,40 90,150 K 3 ; ~ 200,150 290,150 S 2 ; > 200,150 200,96 R ; c R 3 "M240,150A40,40 0 0 0 200,110" ; t 252 122 "90°" 18 R ; t 145 172 "avancer" 14 K ; t 304 166 "tout droit" 14 S | Au coin, le lutin quitte la direction « tout droit » et tourne de 90°.

## De 3 à 10 côtés

| Figure | Tours de boucle | Angle à chaque coin |
| triangle équilatéral | 3 | 120° |
| carré | 4 | 90° |
| pentagone régulier | 5 | 72° |
| hexagone régulier | 6 | 60° |
| décagone régulier | 10 | 36° |

Plus il y a de côtés, moins on tourne à chaque fois. Dans chaque ligne, le produit des deux nombres fait 360.

## Le piège du triangle

Beaucoup d’élèves écrivent 60° pour le triangle équilatéral, car ses angles mesurent 60°. Mais le lutin ne mesure pas l’angle **à l’intérieur** : il quitte sa ligne droite et tourne **vers l’extérieur**. Pour le triangle, il tourne de 180 − 60 = 120 degrés. Teste avec tes pieds, tu verras que 60° ne suffit pas.

## Ce qui est dans la boucle, ce qui est dehors

```blocks
quand le drapeau vert est cliqué
répéter 4 fois
  avancer de 50 pas
  tourner à droite de 90 degrés
dire Fini !
| « Fini ! » est sous la boucle : le lutin le dit une seule fois.
```

Glisse le bloc « dire » d’un cran vers le haut, à l’intérieur : le lutin parle quatre fois. Regarde donc toujours où passe le bord orange.

::: Combien de blocs exécutés ?
? Dans ce script, combien d’instructions bleues ou violettes sont exécutées en tout ?
Dans la boucle, il y a 2 blocs, exécutés 4 fois : 4 × 2 = 8.
Après la boucle, il y a 1 bloc : 8 + 1 = 9.
= 9 instructions.
:::

## Une boucle dans une boucle

Pour dessiner une rangée de 3 carrés, on répète 3 fois « dessine un carré, puis décale-toi ». Et dessiner un carré, c’est déjà une boucle.

- Boucle du dehors : 3 tours.
- Boucle du dedans : 4 côtés à chaque tour.
- En tout : 3 × 4 = 12 côtés tracés.

Pense à une horloge : la petite aiguille avance lentement, la grande fait un tour complet à chaque heure.

## Du carré à la rosace

Répète 12 fois : dessiner un carré, puis tourner de 30°. Comme 12 × 30 = 360, les carrés se placent tout autour d’un point et la rosace se referme. Avec 10 carrés, de combien faut-il tourner ? 360 ÷ 10 = 36 degrés.

## Sans ordinateur

Prends une règle et un rapporteur. Suis à la main la boucle « répéter 5 fois : tracer 4 cm, tourner de 72° ». Si le dernier trait rejoint exactement le premier, ton pentagone est réussi. Sinon, l’écart te montre combien une petite erreur d’angle grandit quand on la répète.
