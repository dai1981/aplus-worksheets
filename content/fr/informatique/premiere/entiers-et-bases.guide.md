## Pourquoi trois façons d’écrire un même nombre ?

Tu écris en base 10 parce que tu as dix doigts. La machine utilise la base 2, plus facile à réaliser avec des circuits. L’informaticien, lui, préfère la base 16 : elle résume quatre bits en un seul symbole. Le nombre, lui, ne change pas. Seul son costume change.

## Lire avec les puissances

En base 10, 507 signifie 5 centaines, 0 dizaine, 7 unités. Dans une base b, la colonne de droite vaut 1, la suivante b, puis b × b.

| Écriture | Poids des colonnes | Valeur |
| 1011 en base 2 | 8, 4, 2, 1 | 11 |
| 2F en base 16 | 16, 1 | 47 |
| 203 en base 5 | 25, 5, 1 | 53 |

Le programme demande de savoir le faire dans une base quelconque, d’où la dernière ligne.

## Des restes lus à l’envers

Diviser par 2 donne le bit de **droite** en premier. Il faut donc lire les restes en remontant.

::: Écrire 41 en base 2
? Quelles divisions poser, et comment lire le résultat ?
41 donne 20, reste 1. 20 donne 10, reste 0.
10 donne 5, reste 0. 5 donne 2, reste 1.
2 donne 1, reste 0. 1 donne 0, reste 1.
On remonte : 1, 0, 1, 0, 0, 1.
= 101001, et 32 + 8 + 1 = 41.
:::

```py
def en_base(n, b):
    symboles = "0123456789ABCDEF"
    ch = ""
    while n > 0:
        r = n % b
        ch = symboles[r] + ch
        n = n // b
    return ch

print(en_base(41, 2), en_base(41, 16))
---
101001 29
```

Le nouveau chiffre est ajouté **devant** : c’est la version programmée de « lire à l’envers ». Essaie avec n = 0 : la fonction renvoie une chaîne vide. Voilà un cas limite à traiter.

## Le raccourci par paquets de quatre

Un chiffre hexadécimal vaut exactement quatre bits. On passe donc de 2 à 16 sans aucun calcul.

!flow 1011 0110 ; B et 6 ; B6 | On découpe depuis la droite, puis on traduit chaque paquet.

Si le dernier paquet est incomplet, ajoute des zéros **à gauche** : 11 1010 devient 0011 1010, donc 3A.

## Combien de bits faut-il ?

Avec n bits, on compte de 0 à 2ⁿ − 1. Pour savoir combien de bits demande un entier, encadre-le par deux puissances de 2.

::: Numéroter les élèves
? Un lycée a 1 300 élèves. Combien de bits au minimum pour donner un numéro à chacun ?
Avec 10 bits : 1 024 numéros, ce n’est pas assez.
Avec 11 bits : 2 048 numéros, c’est suffisant.
= 11 bits.
:::

Pour une somme, prévois large : l’addition de deux entiers de n bits peut demander n + 1 bits.

## Additionner comme à l’école primaire

En base 2, la retenue arrive dès que l’on atteint 2.

| | | | | | |
| retenues | 1 | 1 | 1 | | |
| 13 | | 1 | 1 | 0 | 1 |
| + 6 | | 0 | 1 | 1 | 0 |
| 19 | 1 | 0 | 0 | 1 | 1 |

Le résultat a cinq bits, alors que les deux nombres en avaient quatre.

## En Python

- `bin(41)` renvoie la **chaîne** `0b101001`, avec le préfixe 0b.
- `hex(41)` renvoie la chaîne `0x29`.
- `int("101001", 2)` fait le chemin inverse et donne 41.

Au baccalauréat, on te demandera souvent d’écrire toi-même la conversion. Garde ces fonctions pour vérifier.

## Où rencontre-t-on la base 16 ?

La couleur #FF8000 d’une page Web, c’est rouge 255, vert 128, bleu 0 : un orange. Les adresses IPv6, les adresses MAC et le contenu brut d’un fichier s’écrivent aussi en hexadécimal. Prends une couleur au hasard sur un site, convertis ses trois octets de tête, et dis si elle tire plutôt vers le rouge, le vert ou le bleu **avant** de la regarder.
