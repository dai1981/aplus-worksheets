## Du messager au message
Pour prévenir quelqu’un au loin, on a envoyé un cavalier, allumé des feux, utilisé des drapeaux. En 1794, le télégraphe de Claude Chappe transmet des signes de tour en tour entre Paris et Lille. Ensuite viennent le télégraphe électrique, le téléphone, puis le mobile.

Le **besoin** est resté le même : communiquer. Les **techniques** ont changé.

| Besoin | Autrefois | Aujourd’hui |
| s’éclairer | chandelle, lampe à huile | lampe à DEL |
| laver le linge | lavoir et battoir | lave-linge |
| conserver les aliments | glacière avec un bloc de glace | réfrigérateur |
| écrire à plusieurs | copie à la main | imprimante |

Un objet nouveau n’est pas toujours meilleur en tout. Il peut consommer plus d’énergie ou être plus difficile à réparer.

## Regarder un casque de vélo en technicien
Un **croquis légendé** montre les pièces utiles, sans décorer. On écrit le nom de la pièce et sa fonction.

| Pièce | Fonction |
| coque dure | répartir le choc |
| mousse intérieure | s’écraser à la place de la tête |
| sangle et boucle | tenir le casque en place |
| trous | laisser passer l’air |

La **fonction** du casque : protéger la tête. La **solution** choisie : une mousse sous une coque.

!pic fr-velo | Sur le vélo aussi, chaque composant a une fonction.

::: Trouve la pièce
? Quel ensemble de pièces transmet le mouvement des pieds à la roue arrière ?
Le pied pousse la pédale, qui fait tourner le plateau.
Le plateau entraîne la chaîne, la chaîne entraîne le pignon.
= plateau, chaîne et pignon
:::

## Lire un programme en français
Avant de le lancer, on traduit chaque bloc avec des mots.

```blocks
quand le drapeau vert est cliqué
répéter 6 fois
  avancer de 10 cm
  si obstacle détecté alors
    tourner à droite de 90°
stop
```

En français : « Au départ, le robot fait six fois ceci : il avance de 10 cm, puis, s’il voit un obstacle, il tourne à droite. À la fin, il s’arrête. »

- **répéter** est une *boucle* : elle évite de copier les blocs.
- **si… alors** est une *condition* : l’action ne se fait que dans un cas.

Que se passe-t-il s’il n’y a aucun obstacle ? Il avance de 6 × 10 = 60 cm tout droit.

## Deux programmes, un seul but
Le robot doit aller de la case de départ à l’étoile.

!robot 6 4 1,4,U F3 TR F5 TR F1 goal=6,2 wall=3,4;3,3 | Trajet A : 9 avancées et 2 virages.

!robot 6 4 1,4,U F2 TR F5 goal=6,2 wall=3,4;3,3 | Trajet B : 7 avancées et 1 virage.

Chaque avancée prend 2 s et chaque virage 1 s.

| | Trajet A | Trajet B |
| avancées | 9 × 2 = 18 s | 7 × 2 = 14 s |
| virages | 2 s | 1 s |
| total | 20 s | **15 s** |

Les deux programmes sont justes. Le B est plus rapide. S’il fallait passer par le coin pour ramasser un objet, le A deviendrait le bon choix : tout dépend du **cahier des charges**.

## Pannes de débutant
- Le bloc est **hors** de la boucle : il ne s’exécute qu’une fois.
- « Tourner » est placé avant « avancer » : le robot part de travers.
- La droite du robot n’est plus la tienne quand il te fait face.

Pour trouver l’erreur, joue le robot avec un pion, bloc après bloc.

## Le musée des grands-parents
Demandez à un grand-parent un objet de son enfance : moulin à café, téléphone à cadran, cassette. L’enfant le dessine, légende trois pièces et trouve l’objet actuel qui répond au même besoin. Qu’a-t-on gagné ? Qu’a-t-on perdu ?
