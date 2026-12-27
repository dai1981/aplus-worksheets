## Un tour de rond-point

Un cycliste fait le tour d’un rond-point en forme d’hexagone. À chaque coin, il donne le même petit coup de guidon. Quand il reprend sa rue, son vélo a pivoté de 360° en tout. Six coins identiques : chacun vaut 360 ÷ 6 = 60 degrés.

Cette idée remplace toutes les formules : **partager un tour complet en parts égales**.

## Un script, trois paramètres

```blocks
quand le drapeau vert est cliqué
stylo en position d’écriture
répéter 6 fois
  avancer de 50 pas
  tourner à droite de 60 degrés
| L’hexagone régulier de côté 50.
```

| Paramètre | Ce qu’il règle |
| 6 | le nombre de côtés |
| 50 | la taille |
| 60 | l’ouverture de la figure |

Changer 50 agrandit la figure sans la déformer. Changer 6 tout seul ne donne **pas** un autre polygone : avec 5 tours de 60°, il manque un côté.

## Lire la figure dans l’autre sens

::: Quel polygone se cache ici ?
? Un script répète 9 fois : avancer de 30, tourner de 40°. Que dessine-t-il ?
On vérifie le tour : 9 × 40 = 360. La figure se ferme.
Il y a 9 côtés de 30 pas.
Le périmètre vaut 9 × 30 = 270.
= Un polygone régulier à 9 côtés, de périmètre 270 pas.
:::

## Et si le total dépasse 360 ?

Avec « répéter 5 fois : avancer, tourner de 144° », le total est 5 × 144 = 720, soit **deux** tours. La figure se ferme quand même, mais elle se croise : c’est une étoile à cinq branches.

!draw 360 200 ; - 180,20 223,156 109,72 251,72 137,156 180,20 O 4 ; o 180 20 6 R ; t 226 24 "départ" 14 R | Cinq traits, deux tours complets : l’étoile.

Avec un total de 300°, au contraire, le lutin ne revient pas au départ.

## Angle du lutin, angle de la figure

Au collège, tu sais que deux angles posés sur une droite font 180°. L’angle où l’on **tourne** et l’angle **dans** la figure sont dans ce cas.

| Polygone | On tourne de | Angle intérieur |
| carré | 90° | 90° |
| pentagone | 72° | 108° |
| octogone | 45° | 135° |

Le carré est trompeur, car les deux angles y sont égaux. Ne généralise jamais à partir de lui !

## Presque un cercle

Répète 36 fois : avancer de 5, tourner de 10°. L’œil voit un cercle, le lutin trace un polygone à 36 côtés. Son périmètre vaut 36 × 5 = 180 pas. Avec 360 côtés, plus personne ne voit la différence.

## Frise ou rosace ?

- Après chaque motif, tu **avances** : tu obtiens une frise.
- Après chaque motif, tu **tournes** : tu obtiens une rosace.

::: Régler la rosace
? On veut 8 carrés de côté 40 autour d’un point. De combien tourner après chaque carré, et quelle longueur de trait en tout ?
Rotation : 360 ÷ 8 = 45 degrés.
Un carré : 4 × 40 = 160 pas.
Huit carrés : 8 × 160 = 1 280 pas.
= Tourner de 45°, pour 1 280 pas de trait.
:::

## Si la figure est ratée

1. Le trait n’apparaît pas : le stylo est resté relevé.
2. La figure ne se ferme pas : multiplie le nombre de tours par l’angle.
3. Elle sort de la scène : réduis la longueur ou déplace le départ.
4. Un vieux dessin gêne : ajoute « effacer tout » au début.

## Défi sans écran

Avec une ficelle et des punaises sur un carton, place les sommets d’un polygone régulier de ton choix. Mesure l’angle dont la ficelle tourne à chaque punaise. Additionne-les tous : si tu trouves environ 360, tes mesures sont bonnes. Le petit écart vient du rapporteur, pas de la règle.
