## Un cuisinier, six commandes

Un seul cuisinier prépare six plats. Il met l’eau à chauffer, épluche en attendant, surveille le four. Il ne fait jamais deux gestes à la fois, mais les clients ont l’impression que tout avance ensemble. Un cœur de processeur fait la même chose avec les **processus**.

## Programme ou processus ?

Le **programme** est la recette, un fichier sur le disque. Le **processus** est la recette en train d’être exécutée, avec sa mémoire, son point d’avancement et son numéro, le **PID**. Ouvre deux fois le même éditeur : un programme, deux processus.

## Trois états

!net P=60,100,Prêt E=180,40,Élu B=300,100,Bloqué P>E E>B B>P 360x150 | Un processus bloqué ne repasse jamais directement à l’état élu.

- **Prêt → élu** : l’ordonnanceur lui donne le processeur.
- **Élu → bloqué** : il attend une frappe au clavier, un fichier, un message.
- **Bloqué → prêt** : ce qu’il attendait est arrivé ; il reprend la queue.
- **Élu → prêt** : son temps est écoulé.

## Dresser le diagramme

Pour chaque processus : une arrivée, une durée. On mesure souvent le **temps de séjour**, c’est-à-dire la fin moins l’arrivée.

::: Trois processus arrivés ensemble
? P1 dure 6, P2 dure 2, P3 dure 1, tous arrivés à 0. Comparer premier arrivé (P1, P2, P3) et plus court d’abord.
Premier arrivé : fins à 6, 8 et 9. Moyenne : 23 ÷ 3, environ 7,7.
Plus court d’abord : P3 finit à 1, P2 à 3, P1 à 9.
Moyenne : 13 ÷ 3, environ 4,3.
= Le plus court d’abord réduit beaucoup l’attente moyenne.
:::

Son défaut : si de petits processus arrivent sans cesse, le gros n’est **jamais** servi. On parle de famine.

## Le tourniquet

Chacun reçoit un petit temps, le **quantum**, puis retourne au bout de la file. Avec un quantum de 2 :

!cells noidx P1 P1 P2 P2 P3 P1 P1 P1 P1 | Durées 6, 2 et 1 : P3 rend la main avant la fin de son quantum.

Un quantum trop grand ressemble au premier arrivé, premier servi. Un quantum trop petit gaspille le temps en changements de processus.

## L’étreinte fatale

Aya a le stylo et attend la règle. Tom a la règle et attend le stylo. Aucun ne lâche : c’est l’**interblocage**.

::: Le voir sur un tableau
? P1 tient R1 et demande R2. P2 tient R2 et demande R3. P3 tient R3 et demande R1. Y a-t-il interblocage ?
P1 attend P2.
P2 attend P3.
P3 attend P1 : la boucle est fermée.
= Oui.
:::

Remède simple : tout le monde demande les ressources **dans le même ordre**, R1 avant R2 avant R3. Alors P3 aurait dû demander R1 avant de tenir R3, et la boucle ne peut plus se former.

## Sous Linux, à la main

| Commande | Rôle |
| ps -ef | liste des processus, avec PID et PPID |
| top | les plus gourmands, en direct |
| kill 4312 | demander à un processus de s’arrêter |

Le **PPID** est le numéro du parent : les processus forment un arbre dont la racine porte le numéro 1.

## Un ordinateur entier dans une puce

Dans un téléphone, processeur, circuit graphique, modem et accélérateurs sont réunis sur un seul **système sur puce** (SoC).

- Avantages : peu de place, trajets courts, moins d’énergie.
- Inconvénients : impossible de changer un seul élément, conception très coûteuse.

Le programme te demande de savoir identifier ces composants sur un schéma et d’argumenter.

## La cuisine à deux couverts

Jouez-le à table : trois convives, deux fourchettes, deux couteaux, et il faut les deux pour manger. Chacun prend un couvert à la fois, en silence, sans rendre ce qu’il tient. Combien de tours avant le blocage ? Recommencez avec la règle « fourchette d’abord, toujours ». Le blocage a disparu, et vous venez de résoudre un problème étudié depuis les années 1960.
