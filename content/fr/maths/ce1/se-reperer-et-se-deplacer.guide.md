## La bataille navale t’a déjà tout appris
« B3 ! » Touché ! Dans ce jeu, chaque case a une **adresse**. La lettre dit la colonne, le nombre dit la ligne.

!cases 5 4 star:B3 tree:D1 | L’étoile est en B3. L’arbre est en D1.

1. Je pose un doigt sur la lettre et je monte tout droit.
2. Je pose un autre doigt sur le nombre et j’avance tout droit.
3. Mes doigts se rencontrent sur la case.

On écrit toujours **la lettre d’abord** : B3, et pas 3B. Tout le monde utilise le même ordre, sinon le facteur se tromperait de porte.

## Voisins de case
Autour de B3, il y a A3 à gauche, C3 à droite, B4 au-dessus et B2 en dessous. À gauche ou à droite, la lettre change. En haut ou en bas, le nombre change.

## Un message en flèches
→ une case à droite, ← une case à gauche, ↑ une case vers le haut, ↓ une case vers le bas.

::: Suivre un code
? Je pars de A1 et je lis → → ↑. Où suis-je ?
→ : B1
→ : C1
↑ : C2
= C2
:::

!cases 5 4 A1>C1>C2 | De A1, deux cases à droite puis une vers le haut : C2.

Écris la case après chaque flèche. Si tu te trompes, tu retrouves tout de suite l’endroit.

::: Écrire un code
? Comment aller de E3 à C1 ?
De E à C : 2 cases vers la gauche
De 3 à 1 : 2 cases vers le bas
= ← ← ↓ ↓
:::

Il y a d’autres chemins : ↓ ↓ ← ← marche aussi, et ← ↓ ← ↓ également. Ils ont tous 4 flèches.

## Le robot ne pense pas comme nous
Pour une flèche, « droite » veut toujours dire la droite de la feuille. Pour un robot, « tourne à droite » veut dire **sa** droite à lui !

!robot 5 4 1,4,U F2 TR F3 | Le robot regarde vers le haut. Il avance de 2, pivote à droite, puis avance de 3.

« Pivoter d’un quart de tour », c’est tourner sur place comme la grande aiguille quand elle va de 12 à 3. Quatre quarts de tour, et le robot regarde de nouveau au même endroit.

Astuce : tourne la feuille pour que le robot regarde devant toi. Sa droite devient la tienne.

## Corriger un programme
Le robot devait arriver au trésor et il est dans la mare. Que faire ? Ne recommence pas tout. Joue le programme **instruction par instruction** avec un pion, et arrête-toi à la première case bizarre. L’erreur est juste là.

## Un plan de l’école ou du quartier
Sur un plan, on voit tout d’en haut. Le nom des rues, des symboles et parfois une **légende** aident à lire. Avant de partir, tourne le plan pour que la rue du dessin soit dans la même direction que la vraie rue.

::: Raconter un trajet
? Comment aller du portail à la cantine ?
Sors du portail et avance jusqu’au préau
Tourne à gauche
Passe devant la bibliothèque
= La cantine est la deuxième porte à droite
:::

Un bon trajet donne des **repères** : « le préau », « la bibliothèque ». « Tu vas par là » ne sert à rien au téléphone.

## La chasse au trésor codée
Tracez une grille de 6 cases sur 6 et cachez-y un trésor sans le dire. L’enfant part de A1 et vous lui donnez un code de flèches. Il inverse ensuite les rôles. En classe, les élèves vont jusqu’à une quinzaine d’instructions avec quatre virages au plus. Commencez avec six : c’est déjà un vrai programme !
