## Une idée née aussi en France

En 1969, le réseau américain ARPANET relie ses premières universités. Au début des années 1970, l’ingénieur français **Louis Pouzin** construit Cyclades et propose de laisser voyager des *datagrammes* : des paquets indépendants, sans chemin réservé. Vinton Cerf et Robert Kahn reprennent ce principe dans TCP/IP. En SNT, cette histoire fait partie des repères à connaître.

## Le contrat entre deux protocoles

Un **protocole** est un ensemble de règles communes. Internet en superpose deux principaux, et chacun ignore le travail de l’autre.

| | IP | TCP |
| Son affaire | l’adresse et la route | le dialogue de bout en bout |
| Il promet | de faire de son mieux | que tout arrive, dans l’ordre |
| Il travaille | sur chaque routeur | aux deux extrémités |

IP peut perdre un paquet sans prévenir. C’est TCP qui s’aperçoit du trou, parce qu’aucun **accusé de réception** n’est revenu, et qui renvoie.

1. L’émetteur découpe le fichier et numérote les morceaux.
2. Le destinataire accuse réception.
3. L’émetteur renvoie ce qui manque.
4. Le destinataire remet tout en ordre.

## Le chemin n’est écrit nulle part

Aucun routeur ne connaît la route entière. Chacun consulte sa table et passe le paquet au **voisin** qui lui semble le mieux placé, comme on demande sa direction à chaque carrefour. Si une liaison tombe, les tables changent et les paquets suivants passent ailleurs.

!net A=30,90,Toi R1=120,40 R2=120,150 R3=230,40 R4=230,150 S=315,90,Serveur A-R1 A-R2 R1-R3 R2-R4 R1-R4 R3-S R4-S 360x190 | Plusieurs routes possibles : couper une seule liaison entre routeurs n’isole pas le serveur.

## Du nom à l’adresse

Personne ne retient 203.0.113.80. Le **DNS** est l’annuaire : il transforme un nom comme *www.lycee.example* en adresse IP. Si le DNS tombe, le réseau fonctionne, mais plus aucun nom ne répond : on a l’impression que tout est en panne.

::: Lire un nom de domaine
? Dans www.sciences.univ.example, que lit-on en premier : la gauche ou la droite ?
Le serveur racine s’occupe de la fin : example.
Celui-ci connaît univ.example.
Lequel connaît sciences, puis www.
= On lit de droite à gauche, du plus général au plus précis.
:::

## Combien d’adresses ?

Une adresse IPv4 a 4 octets, donc 32 bits, soit environ 4,3 milliards de possibilités. C’est moins qu’il n’y a d’humains sur Terre. D’où **IPv6**, sur 128 bits. En attendant, ta box partage une seule adresse publique entre tous les appareils de la maison.

## Débit et unités : deux réflexes

1. Convertis les octets en bits, en multipliant par 8.
2. Écris les unités dans le calcul ; elles se simplifient comme des nombres.

::: Regarder en direct
? Une vidéo demande 5 Mbit/s. Quel volume de données pour un film de 2 heures ?
2 h = 7 200 s.
5 × 7 200 = 36 000 Mbit.
36 000 ÷ 8 = 4 500 Mo.
= 4,5 Go environ.
:::

Attention, le débit ne dit pas tout : la **latence** est le temps que met un paquet pour l’aller-retour. Un jeu en ligne a besoin d’une latence faible ; un gros téléchargement, d’un grand débit.

## Pair-à-pair ou client-serveur

Dans le modèle **client-serveur**, tout le monde demande à la même machine. En **pair-à-pair**, chaque ordinateur qui télécharge un morceau le redistribue aux autres : plus il y a de monde, plus cela va vite. La technique est légale et sert, par exemple, à diffuser des logiciels libres. Partager une œuvre sans autorisation ne l’est pas.

## Questions de société

La **neutralité du Net** veut que tous les paquets soient traités de la même façon, qu’ils viennent d’un géant ou d’un petit site. Un règlement européen de 2015 la protège. Prépare un argument pour et un contre : faudrait-il une voie rapide pour la télémédecine ?

## Suivre un paquet à la trace

Sur un ordinateur, la commande *tracert* (Windows) ou *traceroute* (Linux, macOS), suivie d’un nom de site, affiche les routeurs traversés. Lance-la deux fois, vers un site français puis vers une université lointaine. Compare le nombre d’étapes et repère où le temps augmente brusquement : c’est souvent le passage d’un océan.
