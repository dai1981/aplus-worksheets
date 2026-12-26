## Le plan du quartier
Sur un plan de ville, les bords portent des lettres et des nombres. L’index dit : « Piscine, D4 ». Ton doigt descend la colonne D, suit la ligne 4, et la piscine est là.

!cases 6 5 house:B2 tree:D4 star:F1 | La maison est en B2, le parc en D4, l’étoile en F1.

::: Se tromper d’ordre
? Lucas cherche « D4 » et regarde la ligne D. Que s’est-il passé ?
Ici, les lettres nomment les colonnes
Les nombres nomment les lignes
= Il faut toujours lire les bords avant de chercher
:::

## Coder et décoder
!cases 6 5 A1>D1>D3>E3 | De A1 à E3 : → → → ↑ ↑ →.

Pour raccourcir, on peut écrire 3 → 2 ↑ 1 →. C’est le même trajet. Les informaticiens font pareil avec le mot **répéter**.

::: Retrouver l’arrivée
? Je pars de C4 et je suis → → → ↓. Où suis-je ?
Trois pas à droite : D, E, F
Un pas vers le bas : 4 devient 3
= F3
:::

On note les cases au fur et à mesure : C4, D4, E4, F4, F3. Cinq cases, mais **quatre** déplacements. La case de départ ne compte pas comme un pas.

## Deux façons de tourner
| « Va à droite » | « Pivote à droite » |
| je change de case | je reste sur ma case |
| droite de la feuille | droite du robot |

!robot 6 5 1,5,U F2 TR F3 TL F2 | Le robot part en bas et regarde vers le haut. Il avance de 2, pivote à droite, avance de 3, pivote à gauche, avance de 2.

Après deux pivots à droite, le robot regarde derrière lui. Après quatre, il a fait un tour complet.

## Le chemin le plus court
De B2 à D4, il faut aller 2 fois à droite et 2 fois en haut : 4 pas au minimum. L’ordre des pas est libre. Peux-tu trouver les **six** chemins possibles ?

S’il y a un mur en C3, certains chemins disparaissent. Barre-les : il en reste deux, ceux qui longent les bords.

## Trouver l’erreur d’un programme
> Départ A1, arrivée voulue C3. Programme : → → ↑ → 

On suit : B1, C1, C2, D2. À partir du quatrième ordre, ça ne va plus. Il fallait ↑. On corrige **une seule** flèche, pas tout le programme.

## Faire le chemin à l’envers
Pour revenir, on lit le code en commençant par la fin et on retourne chaque flèche. L’aller → → ↑ devient ↓ ← ←.

## Décrire sans montrer du doigt
« Près de », « en face de », « au bout de », « à l’angle de » : ces mots remplacent le doigt au téléphone. Une bonne description donne un départ, une direction et un repère : « Depuis la boulangerie, prends la rue vers l’église, et tourne à la deuxième à gauche. »

## Explorateur du samedi
Imprimez le plan de votre quartier et tracez une grille par-dessus avec des lettres et des nombres. L’enfant y place cinq lieux et écrit leur case. Pendant la promenade, il tient le plan **orienté** et guide la famille. Laissez-le se tromper d’une rue : retrouver sa position sur le plan est l’exercice le plus utile de toute la journée.
