## Vingt-cinq élèves, vingt-cinq variables ?

Pour garder la note de toute une classe, tu pourrais créer note1, note2, note3… puis écrire vingt-cinq fois le même bloc. Une **liste** range toutes ces valeurs sous un seul nom, dans des cases numérotées.

!cells noidx prénoms: Ana Bilal Chloé Driss | Une liste de quatre éléments : le numéro 1 est Ana, le numéro 4 est Driss.

## Le numéro et le contenu

Ne confonds pas la **place** et la **valeur**. Dans la liste [7, 3, 7], le nombre 7 est à la place 1 et à la place 3. « Élément 3 de la liste » donne 7 ; « numéro de 3 dans la liste » donne 2.

Scratch compte à partir de **1**. Python, que tu verras au lycée, compte à partir de 0. Aucun des deux n’a tort, mais il faut savoir avec qui l’on parle.

## Ce que l’on peut faire à une liste

| Bloc | Sur [5, 8, 2] | Résultat |
| ajouter 9 | à la fin | [5, 8, 2, 9] |
| insérer 9 en 1 | au début | [9, 5, 8, 2] |
| supprimer 2 | la place 2 | [5, 2] |
| remplacer 2 par 6 | la place 2 | [5, 6, 2] |

Regarde la ligne « supprimer 2 » : c’est la **place** 2 qui part, donc le 8. Les éléments suivants avancent d’un cran.

::: Une suite d’opérations
? Liste : [4, 1]. On ajoute 6, on insère 9 en place 2, on supprime la place 1. Quelle liste obtient-on ?
Après l’ajout : [4, 1, 6].
Après l’insertion : [4, 9, 1, 6].
Après la suppression : [9, 1, 6].
= [9, 1, 6], de longueur 3.
:::

## Parcourir du premier au dernier

```blocks
mettre i à 1
répéter longueur de notes fois
  dire élément i de notes
  ajouter 1 à i
| i désigne tour à tour chaque place.
```

La variable **i** est un doigt posé sur une case. On utilise la *longueur* plutôt qu’un nombre fixe : si un nouvel élève arrive, le programme fonctionne sans changement.

## La somme, puis la moyenne

::: Quatre notes
? notes = [11, 14, 8, 15]. Comment le programme calcule-t-il la moyenne ?
total part de 0, puis vaut 11, 25, 33 et 48.
On divise par la longueur : 48 ÷ 4 = 12.
= La moyenne est 12.
:::

Tu connais ce calcul en mathématiques. Ici, le total avance d’une note à chaque tour.

## Chercher le plus grand

On garde le meilleur score vu jusqu’ici. Au départ, c’est **le premier élément**, pas zéro.

- [3, 9, 4, 12] : le meilleur passe de 3 à 9, puis reste 9, puis devient 12.
- Pourquoi pas zéro ? Pour des températures comme [−5, −2, −8], zéro gagnerait, alors qu’il n’est même pas dans la liste.

## Deux listes qui marchent ensemble

Un carnet peut avoir une liste *prénoms* et une liste *âges*. La place 3 de l’une correspond à la place 3 de l’autre. Si tu supprimes un prénom, supprime l’âge **à la même place**, sinon tout se décale et Chloé prend l’âge de Driss.

## Avec des boîtes d’œufs

Prends une boîte de six et des objets : bouton, bille, trombone. Numérote les alvéoles. Une personne lit des ordres : « ajoute », « insère en 2 », « supprime 3 ». L’autre déplace les objets, en respectant la règle : jamais de trou au milieu. Terminez par la question piège : quel objet est maintenant à la place 2 ?
