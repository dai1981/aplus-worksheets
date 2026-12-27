## Deux matières, un seul langage

En seconde, Python sert dans tous les thèmes de SNT **et** en mathématiques. La bonne nouvelle : le même petit groupe d’outils revient partout. Variables, tests, deux boucles, fonctions. C’est tout.

## Une affectation se lit de droite à gauche

```py
prix = 40
prix = prix * 1.2
prix = prix - 8
print(prix)
---
40.0
```

Python calcule à droite, puis range à gauche. Le résultat est 40.0, avec un point : c’est un **flottant**, un nombre à virgule. En Python, la virgule sépare des valeurs ; elle ne sert jamais aux décimales.

::: Le tableau d’état
? a = 4, b = 10, puis a = b − a, puis b = b + a. Que valent a et b ?
Au départ a = 4 et b = 10.
a = b − a donne 10 − 4 = 6.
b = b + a utilise le **nouveau** a, donc 10 + 6 = 16.
= a vaut 6, b vaut 16.
:::

Une colonne par variable, une ligne par instruction : ce tableau évite presque toutes les erreurs de lecture.

## Une seule branche

```py
note = 13
if note >= 16:
    print("très bien")
elif note >= 12:
    print("assez bien ou bien")
elif note >= 10:
    print("passable")
else:
    print("à retravailler")
---
assez bien ou bien
```

Une note de 13 vérifie aussi « note >= 10 », mais Python s’est déjà arrêté. Si l’on remplace chaque **elif** par **if**, deux messages s’affichent.

## for ou while ?

- **for** : je connais le nombre de tours, ou je parcours une liste.
- **while** : je continue *tant que* quelque chose est vrai.

```py
capital = 1000
annees = 0
while capital < 1200:
    capital = capital * 1.05
    annees = annees + 1
print(annees)
---
4
```

Avec 5 % par an, il faut quatre ans pour dépasser 1 200 €. Aucune formule nécessaire. Attention : si le corps de la boucle ne change pas *capital*, le programme tourne sans fin.

## Une fonction répond, elle ne crie pas

```py
def imc(masse, taille):
    return masse / taille ** 2

def polygone(n):
    return (n - 2) * 180 / n

print(polygone(6))
---
120.0
```

**return** donne la valeur à celui qui a appelé ; **print** se contente de l’afficher. Une fonction qui affiche ne peut pas servir dans un calcul : `2 * f(3)` échoue si f ne renvoie rien. Remarque aussi que *imc* est définie sans être appelée : elle ne produit aucun affichage.

## Les bornes de range

| Écriture | Valeurs de i |
| range(4) | 0, 1, 2, 3 |
| range(2, 6) | 2, 3, 4, 5 |
| range(1, 10, 3) | 1, 4, 7 |

La borne de droite n’est jamais atteinte. Le nombre de tours de range(a, b) est b − a : très commode à vérifier.

::: Somme des carrés
? s = 0, puis for i in range(1, 5) : s = s + i × i. Que vaut s ?
i prend 1, 2, 3, 4.
On ajoute 1, 4, 9 et 16.
1 + 4 + 9 + 16 = 30.
= s vaut 30.
:::

## Déboguer avec méthode

1. Lis la **dernière** ligne du message : elle donne le type d’erreur.
2. Va à la ligne indiquée, et regarde aussi celle d’avant.
3. Ajoute un print pour voir une variable au milieu du calcul.
4. Teste avec un cas dont tu connais la réponse.

Le programme qui s’exécute mais se trompe est le plus dangereux : aucun message ne t’avertit. Seul un cas connu le démasque.

## Un petit projet utile

Programme la conversion de tes notes, un tirage au sort d’équipes ou le calcul d’un pourboire partagé. Commence sur papier par trois lignes : *ce qui entre*, *ce qui sort*, *un exemple calculé à la main*. Écris une seule fonction, teste ton exemple, puis un cas limite, par exemple zéro personne. Le programme répond-il par une erreur ? Parfait : tu sais maintenant quelle condition ajouter.
