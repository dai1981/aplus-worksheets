## Une lampe, deux messages

Allumée ou éteinte : une lampe permet de dire « oui » ou « non ». Avec deux lampes, il y a quatre combinaisons. Avec trois, huit. Les circuits d’un ordinateur sont des milliards de minuscules interrupteurs, et chacun porte un **bit** : 0 ou 1.

## Peser avec des poids

Pour lire un nombre binaire, donne un poids à chaque place, en doublant depuis la droite : 1, 2, 4, 8, 16, 32. Puis additionne les poids des 1.

!bits 010011 | 16 + 2 + 1 = 19.

::: Dans l’autre sens
? Écrire 22 en binaire.
Le plus grand poids possible est 16. Il reste 22 − 16 = 6.
8 est trop grand : on écrit 0.
4 passe, il reste 2. Le poids 2 passe, il reste 0. Le poids 1 ne sert pas.
= 10110
:::

Vérification rapide : un nombre pair se termine toujours par 0, un nombre impair par 1.

## Compter sur ses doigts jusqu’à 31

Avec une seule main, donne à tes doigts les poids 1, 2, 4, 8, 16. Doigt levé : 1. Doigt plié : 0. Tu peux compter jusqu’à 31, alors que d’habitude tu t’arrêtes à 5.

## Lettres, images, sons

Le binaire ne sait compter que des nombres. Il faut donc une **convention** pour tout le reste.

| Contenu | Convention |
| lettre | chaque caractère a un numéro : A est 65 |
| image | chaque pixel a un numéro de couleur |
| son | on mesure le signal des milliers de fois par seconde |

Le même octet 01000001 peut être la lettre A ou une nuance de gris. C’est le format du fichier qui dit comment le lire.

!pixel 01110 10001 11111 10001 10001 | 5 lignes de 5 pixels, 25 bits : la lettre A dessinée.

## Bits et octets, l’éternelle confusion

Un **octet** contient 8 bits. Les tailles de fichiers se donnent en octets (Mo), les débits en bits par seconde (Mbit/s). En français, l’octet s’écrit avec un petit **o**, ce qui évite la confusion entre b et B de l’anglais.

1 ko vaut 1 000 octets, 1 Mo vaut 1 000 ko, 1 Go vaut 1 000 Mo. Tu verras parfois 1 024 : cette valeur porte un autre nom, le *kibioctet*.

::: Le poids d’une photo
? Une photo a 2 000 × 1 500 pixels, avec 3 octets par pixel. Quelle taille sans compression ?
Pixels : 2 000 × 1 500 = 3 000 000.
Octets : 3 000 000 × 3 = 9 000 000.
= 9 Mo.
:::

Ton téléphone affiche peut-être 2 Mo pour la même image : le format JPEG a **compressé** les données, en supprimant des détails que l’œil remarque peu.

## Trois erreurs à éviter

1. Lire 101 comme « cent un ». Dis plutôt « un, zéro, un » : c’est 5.
2. Écrire les poids depuis la gauche. Le poids 1 est toujours à droite.
3. Croire que 10 bits donnent 20 possibilités. On double à chaque bit : 1 024.

## Le message aux perles

Choisis deux couleurs de perles, une pour 0, une pour 1. Attribue un numéro à chaque lettre : A = 1, B = 2, jusqu’à Z = 26. Cinq perles suffisent par lettre, car 5 bits donnent 32 possibilités. Code ton prénom sur un fil, et laisse quelqu’un le décoder avec la table des poids.
