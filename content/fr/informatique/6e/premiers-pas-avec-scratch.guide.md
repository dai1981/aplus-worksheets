## Trois zones à reconnaître

En ouvrant Scratch, ne regarde pas tout à la fois.

- À gauche, la **réserve de blocs**, rangés par couleur.
- Au milieu, la **zone de script**, où l’on assemble.
- À droite, la **scène**, où le lutin joue.

La couleur aide à retrouver un bloc : bleu pour les mouvements, violet pour l’apparence, orange foncé pour les variables, jaune pour les événements.

## Le bloc qui a un chapeau

Un script commence par un bloc au sommet arrondi. Rien ne peut s’emboîter au-dessus : c’est lui qui donne le départ.

```blocks
quand le drapeau vert est cliqué
aller à x : 0 y : 0
dire Bonjour ! pendant 2 secondes
avancer de 50 pas
| Quatre blocs, exécutés de haut en bas.
```

Si tu décolles le premier bloc, le reste est toujours là, mais cliquer sur le drapeau ne fait plus rien.

## La scène est un plan repéré

Le centre de la scène est le point (0 ; 0). La scène va de −240 à 240 en largeur et de −180 à 180 en hauteur.

!draw 360 200 ; r 20 14 320 172 #eef6ff 4 ; - 20,100 340,100 S 2 ; - 180,14 180,186 S 2 ; o 180 100 5 K ; t 226 116 "x = 0, y = 0" 14 K ; o 280 50 6 R ; t 280 34 "x = 150, y = 90" 14 R ; o 80 150 6 B ; t 92 174 "x = −150, y = −90" 14 B ; t 326 90 "x" 16 K ; t 192 28 "y" 16 K | x dit où l’on est entre la gauche et la droite, y dit où l’on est entre le bas et le haut.

En 6e, les nombres négatifs sont encore nouveaux. Retiens simplement : à gauche du centre, x porte un signe moins ; en dessous, c’est y.

## « Mettre » n’est pas « ajouter »

```blocks
quand le drapeau vert est cliqué
mettre x à 20
ajouter 30 à x
ajouter 30 à x
| Où est le lutin à la fin ?
```

::: On suit x à la trace
? Que vaut x après chaque bloc ?
Mettre x à 20 : x vaut 20, quoi qu’il valait avant.
On ajoute 30, donc 20 + 30 = 50.
On ajoute encore 30, donc 50 + 30 = 80.
= À la fin, x vaut 80.
:::

**Mettre** téléporte. **Ajouter** déplace à partir de l’endroit actuel.

## Pourquoi toujours « réinitialiser » ?

Tu cliques une deuxième fois sur le drapeau, et le lutin disparaît par la droite. Normal : il est reparti de l’endroit où il s’était arrêté. Place donc, juste sous le bloc jaune, tout ce qui remet la scène en ordre : la position, le costume, la direction.

## Trop rapide pour l’œil

Un script de déplacement s’exécute en un clin d’œil. Pour voir ce qui se passe, glisse un **attendre 1 seconde** entre deux blocs, ou clique sur les blocs un par un : Scratch exécute alors seulement celui-là. C’est le meilleur moyen de découvrir ce que fait un bloc inconnu.

## Lire avant de cliquer

Prends l’habitude d’annoncer le résultat **avant** de lancer. Tu te trompes ? Tant mieux, tu viens de trouver ce qu’il faut relire.

1. Quel événement lance le script ?
2. Où est le lutin au début ?
3. Que change chaque bloc : sa place, son apparence, rien du tout ?

## Un premier projet en dix minutes

Fais entrer un personnage par la gauche, fais-lui dire son prénom, puis fais-le sortir par la droite. Il te faut un bloc jaune, un « aller à », deux « glisser » et un « dire ». Dessine d’abord trois vignettes de bande dessinée sur une feuille : chaque vignette deviendra un groupe de blocs. On peut aussi s’entraîner sans ordinateur, avec des blocs découpés dans du papier : le programme de 6e le prévoit.
