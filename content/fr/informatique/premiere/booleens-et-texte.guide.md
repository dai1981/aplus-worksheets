## De Boole au silicium

Vers 1850, le mathématicien George Boole traite le vrai et le faux comme des nombres que l’on calcule. En 1937, Claude Shannon remarque que des interrupteurs obéissent aux mêmes règles. Depuis, un circuit et une phrase logique sont deux dessins du même objet.

## Construire une table sans oubli

Pour n variables, il y a 2ⁿ lignes. Écris-les dans l’ordre du comptage binaire : 00, 01, 10, 11.

::: La table de a and not b
? Pour quelles valeurs l’expression est-elle vraie ?
On ajoute une colonne pour not b.
a = 0 : le « et » échoue tout de suite.
a = 1 et b = 0 : not b vaut 1, donc vrai.
a = 1 et b = 1 : not b vaut 0, donc faux.
= Une seule ligne vraie : a vrai, b faux.
:::

| a | b | a xor b |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Le **ou exclusif** répond à la question « sont-ils différents ? ». Il servira aussi à chiffrer, en terminale.

## Priorités : not, puis and, puis or

`not a or b and c` se lit `(not a) or (b and c)`. En cas de doute, ajoute des parenthèses : elles ne coûtent rien, et ton correcteur te remerciera.

Méfie-toi aussi du français : `x == 1 or 2` ne veut pas dire « x vaut 1 ou 2 ». Python lit `(x == 1) or 2`, et 2 est considéré comme vrai. Écris `x == 1 or x == 2`.

## L’évaluation paresseuse

Python s’arrête dès que le résultat est certain. Avec **and**, un premier membre faux suffit.

```py
t = [5, 8]
i = 2
if i < len(t) and t[i] > 0:
    print("positif")
else:
    print("hors du tableau, ou négatif")
---
hors du tableau, ou négatif
```

Inverse les deux conditions, et le programme plante : t[2] n’existe pas. L’ordre protège.

## Additionner avec des portes

Pour ajouter deux bits, la somme est un xor, la retenue un and : c’est le **demi-additionneur**. 1 et 1 donnent 0, et l’on retient 1. En reliant huit additionneurs, on ajoute deux octets. Un processeur n’est, au fond, qu’une immense quantité de petites portes.

## Du caractère au nombre

L’ordinateur ne stocke que des nombres ; il faut donc un tableau de correspondance.

| Norme | Ce qu’elle apporte |
| ASCII (années 1960) | 128 caractères, sans accents |
| ISO 8859-1 | les accents d’Europe de l’Ouest |
| Unicode | un numéro pour chaque caractère du monde |

En ASCII, les majuscules commencent à 65 et les minuscules à 97. L’écart est de 32, ce qui permet de passer de l’une à l’autre.

```py
print(ord("A"), ord("é"), chr(9731))
mot = "été"
print(len(mot), len(mot.encode("utf-8")))
---
65 233 ☃
3 5
```

Trois caractères, mais cinq octets : en **UTF-8**, chaque « é » en occupe deux, le « t » un seul.

## Le mystère de « Ã© »

Tu ouvres un fichier et tu lis « Ã©tÃ© ». Le fichier était en UTF-8, le logiciel l’a lu en ISO 8859-1 : les deux octets du « é » sont devenus deux caractères. Le contenu n’est pas abîmé. Il suffit de le rouvrir avec le bon codage, par exemple `open("notes.txt", encoding="utf-8")`.

## Pourquoi UTF-8 a gagné

- Un vieux fichier ASCII est déjà un fichier UTF-8 valide.
- Les caractères fréquents en anglais n’occupent qu’un octet.
- Toutes les écritures, et même les émojis, y ont leur place, sur un à quatre octets.

## Poids d’une copie

Estime la taille d’un texte de 3 000 caractères dont 5 % sont accentués. Il y a 150 caractères de deux octets et 2 850 d’un octet, soit 300 + 2 850 = 3 150 octets. Vérifie ensuite l’idée sur un vrai document enregistré en texte brut, puis compare avec le même au format .odt : pourquoi le second est-il si différent ? Il contient la mise en page, et il est compressé.
