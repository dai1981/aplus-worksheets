## Du tableur au programme

En seconde, tu filtrais en cliquant. En première, tu écris le filtre. L’avantage se voit la deuxième fois : le mois suivant, avec un nouveau fichier, le programme refait tout en une seconde, sans oublier une ligne.

## La forme retenue : un tableau de dictionnaires

Chaque ligne du fichier devient un dictionnaire, chaque colonne une clé.

```py
import csv
from io import StringIO

texte = """nom,ligne,minutes
Lila,A,25
Omar,B,40
Jean,A,15"""

f = StringIO(texte)
table = list(csv.DictReader(f))
print(table[1]["nom"])
print(table[1])
---
Omar
{'nom': 'Omar', 'ligne': 'B', 'minutes': '40'}
```

Avec un vrai fichier, on remplace StringIO par `open("trajets.csv", encoding="utf-8")`.

Regarde bien : 40 est entre apostrophes. **Tout arrive en texte.** Avant de calculer, convertis avec int ou float.

## Valider avant de croire

Un vrai fichier contient des trous, des doublons, des valeurs absurdes. On teste :

- la colonne est-elle vide ?
- le nombre est-il dans un intervalle plausible ?
- deux lignes ont-elles le même identifiant ?

::: Un doublon peut en cacher un autre
? Une table contient ("Lila", "A") et ("lila ", "A"). Est-ce un doublon ?
Pour Python, les chaînes sont différentes : majuscule et espace final.
On normalise d’abord : retirer les espaces, passer en minuscules.
Après nettoyage, les deux valent ("lila", "a").
= Oui, une fois les données nettoyées.
:::

## Sélectionner, projeter

| Opération | En Python |
| garder des lignes | `[e for e in table if e["ligne"] == "A"]` |
| garder une colonne | `[e["nom"] for e in table]` |

On peut faire les deux à la fois : `[e["nom"] for e in table if e["ligne"] == "A"]`. Le filtre est à la fin, ce que l’on garde est au début.

## Trier avec une clé

`sorted` a besoin de savoir **selon quoi** comparer deux dictionnaires. On lui donne une fonction.

```py
def duree(e):
    return int(e["minutes"])

table = [{"nom": "Lila", "minutes": "25"},
         {"nom": "Omar", "minutes": "140"},
         {"nom": "Jean", "minutes": "15"}]
for e in sorted(table, key=duree):
    print(e["nom"])
---
Jean
Lila
Omar
```

Sans le int, Omar passerait devant Lila : dans l’ordre du dictionnaire, "140" précède "25". Pour l’ordre décroissant, ajoute `reverse=True`.

## Fusionner deux tables

Une première table donne la ligne de bus de chaque élève, une seconde donne la couleur de chaque ligne. La colonne commune, *ligne*, sert de charnière.

::: Combien de lignes à l’arrivée ?
? 3 élèves (A, B, A) et 2 couleurs (A rouge, C verte). On garde les paires qui coïncident. Que reste-t-il ?
Lila (A) trouve rouge. Jean (A) trouve rouge.
Omar (B) ne trouve rien. La couleur C ne sert à personne.
= 2 lignes : Omar a disparu.
:::

Une fusion peut donc **perdre** des données. Compte toujours les lignes avant et après. En terminale, SQL fera ce travail avec JOIN.

## Moyenne, mais de quoi ?

Une moyenne cache les écarts. Trois trajets de 5, 5 et 80 minutes donnent 30 minutes, alors que personne ne met 30 minutes. Affiche aussi le minimum, le maximum et l’effectif.

## Ton enquête en données ouvertes

Sur *data.gouv.fr*, télécharge un petit fichier de ta commune ou de ta région. Avant toute programmation, réponds sur papier : combien de descripteurs, quel type pour chacun, quelle unité, quelle année ? Écris ensuite trois questions, de la plus facile à la plus difficile. Si la troisième demande de croiser deux fichiers, tu tiens un excellent mini-projet.
