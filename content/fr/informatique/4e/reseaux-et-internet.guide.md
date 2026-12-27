## De ta chambre au serveur

Tu lances une vidéo. En une fraction de seconde, ta demande passe par le Wi-Fi, la box, un câble dans la rue, plusieurs centraux, parfois un câble sous l’océan, puis un bâtiment rempli d’ordinateurs. La réponse fait le chemin inverse, en petits morceaux.

## Qui fait quoi dans la salle informatique ?

!net PC1=50,50 PC2=50,150,Imprimante SW=170,100,Commutateur R=290,100,Routeur N=330,30,Internet PC1-SW PC2-SW SW-R R-N 380x190 | Le commutateur relie les machines du collège, le routeur ouvre la porte vers l’extérieur.

- Un **terminal** est à un bout : ordinateur, tablette, imprimante.
- Un **commutateur** relie les terminaux d’un même réseau local.
- Un **routeur** relie deux réseaux différents.
- Une **borne Wi-Fi** remplace le câble par des ondes.

À la maison, la box est un peu tout cela à la fois.

## L’adresse IP, une adresse postale

Chaque appareil reçoit une adresse. En version 4, ce sont quatre nombres de 0 à 255, comme 192.168.1.20. Dans un petit réseau, le début est souvent commun (le nom de la rue) et la fin est propre à chaque machine (le numéro).

::: Un capteur muet
? Le thermomètre de la serre a l’adresse 192.168.1.20 et l’ordinateur aussi. Que se passe-t-il ?
Deux maisons portent le même numéro : le facteur hésite.
Les messages se perdent ou arrivent au mauvais appareil.
= Il faut donner une autre fin au capteur, par exemple 192.168.1.21.
:::

En technologie, tu peux régler toi-même l’adresse fixe d’un objet connecté, ou essayer dans un simulateur.

## Des paquets, pas un long train

Un fichier est découpé en **paquets** numérotés. Ils peuvent prendre des routes différentes et arriver dans le désordre. Le destinataire les remet en ordre et réclame ceux qui manquent. Avantage : si une route est coupée, les suivants passent ailleurs.

## Web et Internet

| Internet | Le Web |
| le réseau de réseaux | un service parmi d’autres |
| les routes | les pages reliées par des liens |
| sert aussi aux courriels, aux jeux, aux appels | se visite avec un navigateur |

Dire « je vais sur Internet » pour ouvrir une page est courant, mais le mot précis est **Web**.

## Combien de temps ?

Le débit est en **bits** par seconde, la taille en **octets**. Avant de diviser, multiplie par 8.

::: Une mise à jour de console
? Le fichier pèse 3 Go, le débit est de 50 Mbit/s. Combien de temps, au mieux ?
3 Go = 3 000 Mo.
3 000 × 8 = 24 000 Mbit.
24 000 ÷ 50 = 480 secondes.
480 ÷ 60 = 8 minutes.
= 8 minutes environ.
:::

En vrai, c’est souvent plus long : le débit se partage entre tous ceux de la maison, et le Wi-Fi faiblit derrière un mur épais.

## « Internet ne marche pas » : enquête

1. Les autres appareils ont-ils le même problème ? Si non, c’est le tien.
2. Le Wi-Fi est-il connecté ? Si oui, la box répond.
3. Une autre page s’ouvre-t-elle ? Si oui, c’est le site qui est en panne.
4. Rien ne passe ? Regarde les voyants de la box.

On avance du plus proche vers le plus lointain, comme un technicien.

## La carte du réseau familial

Dessine ta box au centre. Relie chaque appareil : trait plein pour un câble, pointillé pour le Wi-Fi. N’oublie pas la télévision, la montre et l’enceinte. Combien de terminaux ? La plupart des familles en oublient deux ou trois. Demande ensuite : lesquels ont vraiment besoin d’être connectés la nuit ?
