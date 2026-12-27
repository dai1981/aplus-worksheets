## Des poupées russes

Tu écris une lettre. Tu la mets dans une enveloppe, l’enveloppe dans un sac, le sac dans un camion. À l’arrivée, on ouvre dans l’ordre inverse. Les protocoles font la même chose : chaque couche ajoute son **en-tête** autour de ce qu’elle reçoit. C’est l’**encapsulation**.

| Couche | Exemple | Unité |
| application | HTTP, DNS | message |
| transport | TCP, UDP | segment |
| réseau | IP | paquet |
| accès réseau | Ethernet, Wi-Fi | trame |

Une couche ne regarde jamais à l’intérieur du paquet de la couche supérieure. On peut donc remplacer le câble par le Wi-Fi sans changer le navigateur.

## Deux adresses, deux rôles

L’adresse **MAC** est liée à la carte réseau ; elle sert à livrer dans la même pièce. L’adresse **IP** dépend de l’endroit où tu es connecté ; elle sert à traverser le monde. À chaque routeur, la trame est refaite avec de nouvelles adresses MAC, mais les adresses IP de départ et d’arrivée restent les mêmes.

## Le masque coupe l’adresse en deux

/26 signifie : les 26 premiers bits désignent le réseau, les 6 autres la machine.

::: Voisins ou pas ?
? 192.168.1.70 et 192.168.1.130 avec le masque /26 : même réseau ?
Avec 6 bits pour la machine, les réseaux vont par tranches de 64.
Tranches : 0 à 63, 64 à 127, 128 à 191, 192 à 255.
70 est dans la deuxième, 130 dans la troisième.
= Non : elles doivent passer par un routeur.
:::

Combien de machines par tranche ? 2⁶ − 2 = 62, car la première adresse nomme le réseau et la dernière sert à la **diffusion** vers tous.

## Le facteur prudent : le bit alterné

Comment être sûr qu’un message est arrivé, sur une ligne qui perd des courriers ? L’émetteur ajoute un bit, 0 ou 1, et attend l’accusé portant le même bit. Sans réponse, il recommence.

!draw 366 236 ; t 60 20 "Émetteur" 15 G ; t 306 20 "Récepteur" 15 G ; - 60,30 60,226 K 2 ; - 306,30 306,226 K 2 ; > 62,46 304,66 B "message A, 0" ; > 304,80 62,100 G "reçu 0" ; > 62,114 180,124 R "" ; t 236 130 "B, 1 : perdu" 14 R ; > 62,160 304,180 B "message B, 1" ; > 304,194 62,214 G "reçu 1" | Le deuxième message se perd : l’émetteur attend un peu, puis renvoie.

Et si c’est l’**accusé** qui se perd ? Le message B arrive deux fois. Le récepteur voit deux fois le bit 1, comprend que c’est un doublon, jette la copie, mais renvoie l’accusé. Sans ce bit, il croirait à un nouveau message.

## TCP et UDP

TCP généralise l’idée avec de grands numéros et plusieurs segments envoyés à la fois. UDP ne vérifie rien : en visioconférence, une image arrivée trop tard ne sert plus à personne ; mieux vaut passer à la suivante.

## Le délai, plus subtil qu’il n’y paraît

::: Envoyer 1 Mo
? Débit 20 Mbit/s, trajet de 30 ms. Combien de temps jusqu’au dernier bit reçu ?
1 Mo = 8 Mbit.
Émission : 8 ÷ 20 = 0,4 s.
Trajet du dernier bit : 0,03 s.
= 0,43 s.
:::

Pour un tout petit message, le trajet domine. Pour un gros fichier, c’est le débit.

## Outils de diagnostic

- `ip a` ou `ipconfig` : quelle est mon adresse ?
- `ping 192.168.1.1` : la box répond-elle ?
- `traceroute` : par où passe-t-on ?

Commence toujours près de toi. Si la box ne répond pas, inutile d’accuser le site.

## Le jeu des enveloppes

Quatre joueurs en ligne. Le premier écrit un message, le deuxième l’emballe avec un numéro, le troisième ajoute l’adresse, le quatrième le transporte. Une cinquième personne, le « réseau », peut confisquer un message sur quatre. Appliquez le bit alterné avec deux jetons de couleur. Combien d’envois pour transmettre une phrase de cinq mots ?
