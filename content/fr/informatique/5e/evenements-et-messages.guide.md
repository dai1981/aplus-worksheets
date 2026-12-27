## La sonnette plutôt que la surveillance

Pour savoir si un ami arrive, tu peux ouvrir la porte toutes les dix secondes. Ou attendre la sonnette. Les programmes préfèrent la sonnette : ils dorment, et un **événement** les réveille.

| Événement | Ce qui se réveille |
| drapeau vert cliqué | la mise en place |
| flèche haut pressée | le saut |
| lutin cliqué | sa réponse |
| message reçu | la scène suivante |

## Plusieurs scripts à la fois

Un lutin peut avoir trois scripts, et chaque lutin a les siens. Quand tu cliques sur le drapeau vert, **tous** ceux qui commencent par ce bloc partent ensemble. La musique joue pendant que le chat marche et que les nuages défilent. Tu n’as pas besoin d’un script géant : un petit script par action est plus facile à relire.

## Le message, un coup de sifflet

Un message n’est pas un texte affiché à l’écran. C’est un signal invisible, entendu par tous les lutins et par la scène. Seuls réagissent ceux qui ont un bloc **quand je reçois**.

::: Un dialogue bien réglé
? Le chat doit parler, puis le chien. Que met-on dans chaque lutin ?
Chat : quand le drapeau vert est cliqué, dire « Quel temps ! » pendant 2 secondes, envoyer « au chien ».
Chien : quand je reçois « au chien », dire « Prends ton manteau ».
= Le chien parle exactement quand le chat a fini.
:::

On pourrait aussi demander au chien d’attendre 2 secondes. Mais si tu allonges la phrase du chat, il faut corriger le chien. Avec un message, rien à changer.

## Envoyer, ou envoyer et attendre

- **envoyer** : le lutin continue tout de suite sa route.
- **envoyer et attendre** : il patiente jusqu’à ce que tous les scripts réveillés aient fini.

La seconde version sert pour les décors. On attend que le rideau soit fermé avant de changer de scène.

## Les capteurs donnent des réponses

Les blocs bleu clair ne font rien bouger. Ils **renseignent** : distance de la souris, touche pressée, réponse tapée. Certains ont une forme pointue : ils répondent vrai ou faux et entrent dans un « si ». D’autres sont arrondis et donnent une valeur : ils entrent dans un calcul ou dans un « dire ».

!flow on clique ; un message part ; le lutin réagit | Un événement extérieur déclenche une suite de réactions.

## Le même principe dans les objets

En technologie, tu retrouves cette organisation. Un portail ne calcule pas toute la journée : l’appui sur la télécommande est un événement. Un casque détecte qu’on le pose sur la tête et relance la musique. Un micro-ondes réagit à l’ouverture de sa porte, même au milieu de la cuisson.

## Trois pannes classiques

1. *Rien ne se passe* : le nom du message envoyé n’est pas celui du message attendu.
2. *Tout part en même temps* : deux scripts commencent par le drapeau vert alors que l’un devrait attendre.
3. *Cela ne marche qu’une fois* : le test n’est pas dans une boucle, ou l’événement n’est pas le bon.

Pour chercher, fais dire « ici ! » au lutin au début de chaque script. Tu sauras lesquels se réveillent.

## Mets-le en scène

À quatre, distribuez les rôles : un drapeau, un chat, un chien, une porte. Chacun reçoit une carte avec un seul script, par exemple « quand j’entends *toc*, je m’ouvre et je dis *entrez* ». Jouez la scène sans parler d’avance. Si quelqu’un reste figé, relisez sa carte : quel signal attend-il, et qui l’envoie ?
