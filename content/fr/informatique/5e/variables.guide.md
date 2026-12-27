## Le tableau d’affichage du gymnase

Pendant un match, le panneau indique « Locaux 14 ». Le nom ne change pas, le nombre si. Quand l’équipe marque, on n’écrit pas un nouveau panneau à côté : on **remplace** 14 par 16. L’ancien score est oublié. Une variable, c’est cela : un nom, une valeur, et une seule à la fois.

## Où en est le programme ?

Depuis la rentrée 2026, le programme de mathématiques de 5e se limite à la variable « réponse », celle qui garde ce que l’on tape. La variable que l’on crée soi-même arrive en 4e. En technologie, tu en croises pourtant dès maintenant, par exemple quand un robot compte ses tours de roue.

```blocks
demander Ton nombre ? et attendre
dire réponse + 10
| « réponse » contient ce que tu as tapé.
```

## Mettre, ajouter : fais le tableau

Pour ne jamais te tromper, dessine une colonne par variable et une ligne par instruction.

::: Suivre deux variables
? mettre a à 7 ; mettre b à 2 ; ajouter 3 à a ; mettre b à a ; ajouter 1 à a. Que valent a et b ?
Après les deux premières : a = 7 et b = 2.
Ajouter 3 à a : a passe à 10.
Mettre b à a : b reçoit une copie, 10.
Ajouter 1 à a : a passe à 11, et b ne bouge pas.
= a = 11 et b = 10.
:::

La quatrième étape surprend souvent. **Mettre b à a** recopie la valeur de ce moment-là. Ensuite, les deux variables vivent leur vie.

## Choisir un bon nom

| Nom | Ce qu’on comprend |
| v | rien du tout |
| nombre | un nombre, mais lequel ? |
| vies restantes | tout, sans explication |

Un programme se lit plus souvent qu’il ne s’écrit. Un nom clair évite un commentaire.

## Compter et additionner

Deux recettes reviennent dans presque tous les jeux.

- Un **compteur** : on part de 0 et l’on ajoute toujours 1. Exemple : le nombre d’essais.
- Un **total** : on part de 0 et l’on ajoute une valeur qui change. Exemple : le prix du panier.

::: Le panier
? total est mis à 0, puis on ajoute 4, puis 9, puis 2. Quelles valeurs prend-il ?
0, puis 0 + 4 = 4.
Puis 4 + 9 = 13.
Puis 13 + 2 = 15.
= total vaut 15 à la fin.
:::

## Le premier bloc oublié

Un jeu démarre avec un score de 37 ? C’est celui de la partie d’avant. Scratch garde la valeur quand le programme s’arrête. Mets toujours la variable à sa valeur de départ, juste après le drapeau vert, et surtout **avant** la boucle. Si tu la mets **dans** la boucle, elle retombe à 0 à chaque tour.

## Une valeur qui descend

Ajouter un nombre négatif, c’est enlever. Pour un compte à rebours, on met *temps* à 10, puis on répète 10 fois : attendre une seconde, ajouter −1 à *temps*. Combien vaut *temps* à la fin ? Dix fois −1, donc 0. Et si l’on répète 12 fois ? Il vaut −2 : le programme continue sans se plaindre.

!graph 2 10 départ:10 1_s:9 2_s:8 3_s:7 4_s:6 5_s:5 | La valeur baisse de 1 à chaque seconde.

## Échanger deux boîtes

Tu veux échanger les valeurs de a et b. Si tu écris « mettre a à b » puis « mettre b à a », l’une des deux est perdue. Il faut une troisième boîte, comme il faut un verre vide pour échanger le jus et l’eau de deux verres. Fais l’expérience à l’évier : c’est l’exercice le plus parlant du chapitre.
