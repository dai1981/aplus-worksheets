## Qui décide du chemin ?

En première, tu as vu que chaque routeur consulte une table. Mais qui la remplit ? À la main, c’est possible pour cinq routeurs, impensable pour des milliers. Des **protocoles de routage** font discuter les routeurs entre eux, et la table se met à jour toute seule.

## La table, ligne par ligne

| Destination | Prochain saut | Coût |
| 10.1.0.0/16 | direct | 0 |
| 10.2.0.0/16 | R3 | 1 |
| 10.5.0.0/16 | R3 | 4 |

Elle ne donne pas le chemin entier, seulement le **prochain** routeur. La suite est l’affaire de R3.

## RIP : le téléphone arabe des distances

Toutes les 30 secondes, chaque routeur envoie sa table à ses voisins. Chacun se dit : « si mon voisin est à 2 sauts de ce réseau, moi, j’y suis à 3 en passant par lui ».

::: Mettre à jour une table
? R1 connaît le réseau N avec un coût de 5 par R2. Son voisin R4 annonce N avec un coût de 2. Que fait R1 ?
Par R4 : 2 + 1 = 3 sauts.
3 est meilleur que 5.
= R1 remplace la ligne : prochain saut R4, coût 3.
:::

Les distances sont limitées à 15. À 16, le réseau est déclaré inaccessible. RIP convient donc aux petits réseaux.

## OSPF : tout le monde a la carte

Avec OSPF, chaque routeur décrit ses liaisons à **tous** les autres. Chacun reconstitue la carte complète, puis y applique l’algorithme de Dijkstra. Le coût d’une liaison dépend de son débit. Dans les sujets, on trouve souvent la formule

coût = 10⁸ ÷ débit, avec le débit en bit/s.

::: Une fibre et un vieux câble
? Quel est le coût d’une liaison à 100 Mbit/s ? à 10 Mbit/s ?
100 Mbit/s = 10⁸ bit/s, donc un coût de 1.
10 Mbit/s = 10⁷ bit/s, donc un coût de 10.
= Dix fois moins de débit, dix fois plus cher.
:::

## Même réseau, deux avis

!net A=40,100 B=140,40 C=260,40 D=330,100 E=190,160 A-B:1 B-C:1 C-D:1 A-E:10 E-D:10 370x200 | De A à D : deux sauts en bas, trois en haut.

- RIP choisit A–E–D : 2 sauts, mais un coût de 20.
- OSPF choisit A–B–C–D : 3 sauts, mais un coût de 3.

Aucun ne se trompe. Ils n’optimisent pas la même chose.

## Dijkstra sans panique

On fait une colonne par sommet et l’on barre celui que l’on fixe. À chaque ligne, on fixe le sommet non barré le plus proche de A.

| Fixé | B | C | D | E |
| A (0) | 1 | – | – | 10 |
| B (1) | | 2 | – | 10 |
| C (2) | | | 3 | 10 |
| D (3) | | | | 10 |

D est fixé avec 3. E sera fixé ensuite avec 10, et ne pourra plus améliorer personne.

Faute courante : additionner le coût au mauvais prédécesseur. Écris-le entre parenthèses à côté du nombre.

## Et si un câble est coupé ?

Supprime la liaison B–C. OSPF prévient tout le monde rapidement, chacun recalcule. RIP attend les prochains échanges et peut, pendant un moment, faire tourner des paquets en rond. Heureusement, chaque paquet IP a une **durée de vie** (TTL) : elle diminue de 1 à chaque routeur, et à zéro, le paquet est détruit.

## Réviser l’adresse d’abord

Avant d’appliquer la table, le routeur calcule le réseau du destinataire avec le masque. Si plusieurs lignes conviennent, la plus précise gagne, et s’il n’y en a aucune, on suit la **route par défaut**, 0.0.0.0/0.

## Le réseau dans le salon

Cinq personnes sont des routeurs, des ficelles sont les liaisons, avec un coût écrit sur une étiquette. Phase RIP : chacun ne parle qu’à ses voisins et complète sa table. Phase OSPF : chacun annonce à voix haute ses liaisons, et tout le monde dessine la carte. Comparez les tables obtenues. Puis coupez une ficelle, et chronométrez le retour à une situation correcte.
