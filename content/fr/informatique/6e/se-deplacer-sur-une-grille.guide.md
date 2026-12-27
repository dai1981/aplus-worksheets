## Colle une flèche sur ta gomme

Prends une feuille à petits carreaux et une gomme. Dessine une flèche sur la gomme : c’est ton robot. À chaque **avancer**, tu la fais glisser d’un carreau dans le sens de la flèche. À chaque **tourner**, tu la fais pivoter sans la déplacer. Avec cet objet sous les doigts, presque toutes les erreurs disparaissent.

## Deux informations à surveiller

La position du robot se résume à deux choses : la **case** où il est, et la **direction** où il regarde.

| Instruction | La case | La direction |
| avancer | change | reste |
| tourner à droite | reste | change |
| tourner à gauche | reste | change |

!robot 6 4 1,3,R F3 TL F2 TR F1 | Départ colonne 1, ligne 3. Le robot avance de 3, tourne à gauche, avance de 2, tourne à droite, avance de 1.

## Le quart de tour, comme sur une boussole

Tourner à droite, c’est suivre l’ordre **nord, est, sud, ouest**, puis revenir au nord. Tourner à gauche, c’est lire cette liste à l’envers.

::: Vers où regarde-t-il ?
? Le robot regarde vers l’ouest. Il exécute : droite, droite, gauche.
Droite : ouest devient nord.
Droite : nord devient est.
Gauche : est redevient nord.
= Il regarde vers le nord.
:::

Astuce : une droite et une gauche s’annulent. Ici il reste une seule rotation à droite, de l’ouest vers le nord.

## Quand le robot vient vers toi

S’il regarde vers le bas de la feuille, sa droite est à **ta** gauche. C’est comme quelqu’un en face de toi qui lève le bras droit. Fais pivoter la feuille jusqu’à ce que le robot te tourne le dos : sa droite et la tienne sont alors du même côté.

## Compter les cases, ou compter la distance

Additionner tous les « avancer » donne la longueur du **chemin**. Mais le robot peut revenir sur ses pas.

::: Chemin ou écart ?
? Le robot avance de 4, fait demi-tour, avance de 3. Combien de cases a-t-il parcourues ? À combien de cases est-il du départ ?
Chemin : 4 + 3 = 7 cases.
Il est revenu en arrière : 4 − 3 = 1 case.
= Il a parcouru 7 cases, mais il n’est qu’à 1 case du départ.
:::

## Contourner un mur

Avant d’écrire le programme, trace le trajet au crayon. Ensuite seulement, traduis chaque morceau : un segment devient « avancer de… », un coin devient « tourner à… ».

!robot 6 4 1,2,R F1 TR F1 TL F3 TL F1 goal=5,2 wall=3,2 | Le mur occupe la colonne 3, ligne 2. Le robot passe par la ligne du dessous.

Il existe souvent plusieurs programmes justes. Le meilleur est celui qui a le moins d’instructions, ou celui qui est le plus facile à relire : à toi de choisir ton critère.

## Dessiner un carré en répétant

Avancer de 3, tourner à droite, avancer de 3, tourner à droite… Le même morceau revient quatre fois. On écrit : **répéter 4 fois : avancer de 3, tourner à droite**. À la fin, le robot est revenu dans sa case et regarde comme au début. La quatrième rotation semble inutile, mais elle permet de repartir du bon pied.

## Vérifie comme un pro

1. Écris la direction de départ dans la marge.
2. Raye chaque instruction dès qu’elle est exécutée.
3. Relis à partir de la fin : en inversant tout, tu dois retomber sur le départ.

## Une grille grandeur nature

Sur un carrelage, cachez un trésor sur un carreau. Le programmeur écrit toute la liste d’avance, puis se tait. Le robot, les yeux sur la feuille, l’exécute. Si le trésor est manqué d’un carreau, on ne crie pas « à gauche ! » : on reprend la liste et on cherche la ligne fausse.
