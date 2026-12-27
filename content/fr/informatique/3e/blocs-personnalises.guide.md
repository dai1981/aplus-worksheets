## Apprendre un nouveau mot au lutin

Le lutin connaît « avancer » et « tourner ». Il ne connaît pas « triangle ». Avec un **bloc personnalisé**, tu lui apprends ce mot une fois pour toutes. Dans d’autres langages, on dit *fonction* ou *sous-programme*.

## Définir, puis appeler

```blocks
définir triangle (côté)
  stylo en position d’écriture
  répéter 3 fois
    avancer de côté
    tourner à gauche de 120 degrés
  relever le stylo
| La définition : elle explique, mais ne dessine rien toute seule.
```

```blocks
quand le drapeau vert est cliqué
triangle 40
avancer de 60 pas
triangle 90
| Deux appels, deux tailles.
```

La définition est la recette, l’appel est la commande. Une recette rangée dans un tiroir n’a jamais nourri personne : sans appel, rien ne se passe.

## Le paramètre, une case à remplir

*côté* n’a pas de valeur dans la définition. Il prend 40 au premier appel, 90 au second.

::: Suivre deux paramètres
? Le bloc rectangle (long) (large) trace un rectangle. On appelle « rectangle 80 30 ». Combien de pas de crayon ?
long prend la valeur 80, large la valeur 30, dans cet ordre.
Demi-tour : 80 + 30 = 110.
Tour complet : 2 × 110 = 220.
= 220 pas.
:::

Si l’on inverse les nombres, le rectangle a le même périmètre, mais il est debout au lieu d’être couché.

## Un seul bloc pour tous les polygones

Au lieu de créer *triangle*, *carré*, *pentagone*, crée **polygone (n) (côté)**. L’angle ne doit pas être écrit en dur : c’est 360 / n, calculé par le bloc.

| Appel | Angle calculé | Longueur tracée |
| polygone 3 60 | 120° | 180 |
| polygone 6 30 | 60° | 180 |
| polygone 9 20 | 40° | 180 |

Trois figures très différentes, la même longueur de trait.

## Décomposer une grande scène

Un village, c’est cinq maisons. Une maison, c’est un carré, un toit et une porte. Un toit, c’est un triangle.

!tree village(maison(carré,toit(triangle)),arbre) | Chaque bloc appelle des blocs plus simples que lui.

On programme et l’on teste **du bas vers le haut** : d’abord le triangle, puis le toit, puis la maison. Quand le village est raté, on sait que l’erreur est dans le dernier étage ajouté.

## Rendre la place propre

Après « toit », le lutin est au sommet, tourné de travers, et la porte part de travers aussi. Convention utile : **chaque bloc laisse le lutin là où il l’a trouvé**, dans la même direction, stylo relevé. C’est la politesse des sous-programmes.

## Pourquoi pas un copier-coller ?

Imagine dix maisons copiées. Tu veux agrandir les portes : dix corrections, et neuf chances d’en oublier une. Avec un bloc, une seule correction met tout le village à jour.

!graph 5 20 copier-coller:20 avec_un_bloc:9 | Lignes à écrire pour quatre triangles : 4 × 5 = 20 en recopiant, 5 + 4 = 9 avec une définition et quatre appels.

## Questions de fin d’année

En 3e, on attend que tu saches **structurer** un programme. Devant un script, vérifie :

1. Quels sont les noms des blocs définis ?
2. Combien de fois chacun est-il appelé ?
3. Avec quelles valeurs ?
4. Dans quel état est le lutin entre deux appels ?

## La chorégraphie

Inventez en famille trois mouvements courts et donnez-leur un nom : *vague (n)*, *tour*, *clap (n)*. La danse complète s’écrit alors en une ligne : vague 2, tour, clap 3, vague 1. Changez un seul mouvement : toute la danse change, sans réécrire la ligne. Voilà l’intérêt d’un bloc personnalisé.
