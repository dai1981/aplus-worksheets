## De Cassini au téléphone

Au 18e siècle, la famille Cassini met des décennies à dresser la première carte générale du royaume, triangle après triangle. Aujourd’hui, l’**IGN** publie Géoportail, des bénévoles du monde entier complètent **OpenStreetMap**, et ton téléphone te place dessus en quelques secondes. Le principe de base est resté : mesurer des distances depuis des points connus.

## Des satellites qui donnent l’heure

Un satellite ne sait pas où tu es. Il répète : « je suis ici, il est telle heure ». Ton récepteur compare avec son heure à lui et en déduit le temps de trajet. Comme le signal voyage à la vitesse de la lumière, il calcule la distance.

::: Un millionième de seconde
? L’horloge se trompe d’un millionième de seconde. Quelle erreur sur la distance ? (vitesse : 300 000 km/s)
300 000 km/s, c’est 300 000 000 m par seconde.
En un millionième de seconde : 300 000 000 ÷ 1 000 000 = 300 m.
= 300 mètres d’erreur !
:::

C’est pourquoi les satellites embarquent des horloges atomiques. Ton téléphone n’en a pas : un **quatrième** satellite sert à corriger son horloge.

## Trois sphères, un point

Une distance te place sur une sphère. Deux sphères se coupent selon un cercle, trois en deux points. L’un des deux est généralement loin de la surface terrestre : on l’élimine.

!draw 360 190 ; c B 2.5 "M67,80A58,58 0 1 0 183,80A58,58 0 1 0 67,80" ; c O 2.5 "M175,84A60,60 0 1 0 295,84A60,60 0 1 0 175,84" ; c G 2.5 "M133,132A45,45 0 1 0 223,132A45,45 0 1 0 133,132" ; o 125 80 5 B ; o 235 84 5 O ; o 178 132 5 G ; t 106 74 "S1" 14 B ; t 254 78 "S2" 14 O ; t 178 158 "S3" 14 G ; o 179 88 6 R ; - 180,42 179,80 R 1.5 ; t 180 36 "toi" 14 R | À plat, trois cercles suffisent à trouver le point commun.

Le GPS est américain. L’Europe a son propre système, **Galileo**, et la plupart des téléphones écoutent plusieurs systèmes à la fois.

## Lire des coordonnées

| Ville | Latitude | Longitude |
| Paris | 48,86° N | 2,35° E |
| Brest | 48,39° N | 4,49° O |
| Fort-de-France | 14,60° N | 61,07° O |

La **latitude** est comptée depuis l’équateur, la **longitude** depuis le méridien de Greenwich. En écriture décimale, l’ouest et le sud portent un signe moins : Brest a pour longitude −4,49.

## Une trame NMEA

Le récepteur transmet des lignes de texte normalisées, comme celle-ci, raccourcie :

```text
$GPGGA,064036,4836.53,N,00740.93,E
```

- 064036 : il est 6 h 40 min 36 s, en temps universel.
- 4836.53,N : 48° et 36,53 minutes nord.
- 00740.93,E : 7° et 40,93 minutes est, donc à Strasbourg.

::: Des minutes aux degrés décimaux
? Convertir 48° 36,53′ en degrés décimaux.
Un degré vaut 60 minutes.
36,53 ÷ 60 ≈ 0,609.
= Environ 48,609°.
:::

L’erreur habituelle est de lire 48,3653°. Une minute n’est pas un centième !

## Le plus court chemin n’est pas le plus direct

Une carte routière est un graphe : les carrefours sont les sommets, les routes sont les arêtes, avec un poids qui peut être une distance, une durée ou un coût. L’algorithme de **Dijkstra** explore toujours le carrefour le plus proche du départ parmi ceux qui restent. Change le poids, et l’itinéraire change : *le plus rapide*, *le plus court*, *sans péage*, *à vélo*.

## Couches et échelle

Une carte numérique superpose des **couches** : relief, routes, bâtiments, noms. En zoomant, tu ne grossis pas une image, tu demandes d’autres données, plus détaillées.

## Où étais-tu mardi ?

Les applications gardent parfois l’historique de tes positions. Deux points suffisent souvent à désigner quelqu’un : là où il dort, là où il étudie. Va voir dans les réglages de ton téléphone la liste des applications autorisées à te localiser « toujours ». Pour chacune, demande-toi si « seulement pendant l’utilisation » ne suffirait pas.

## Contribue à la carte du monde

Ouvre OpenStreetMap et regarde ton quartier. Le banc devant la boulangerie y est-il ? La rampe d’accès du gymnase ? L’arrêt de bus déplacé l’an dernier ? Note trois informations manquantes. Avec un compte et l’accord de tes parents, tu peux les ajouter toi-même : la carte appartient à ceux qui la font.
