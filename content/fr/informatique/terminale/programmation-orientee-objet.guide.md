## Ranger ensemble ce qui va ensemble

Un chronomètre a un temps écoulé et sait démarrer, s’arrêter, se remettre à zéro. Avec des variables séparées et des fonctions dispersées, rien ne dit que ces éléments forment un tout. Un **objet** réunit les données (les **attributs**) et les actions (les **méthodes**).

## Le moule et les gâteaux

La **classe** est le moule, l’**instance** est un gâteau. Un seul moule, autant de gâteaux que l’on veut, et chacun son glaçage.

```py
class Billet:
    def __init__(self, nom, trajets):
        self.nom = nom
        self.trajets = trajets

    def valider(self):
        if self.trajets == 0:
            return False
        self.trajets = self.trajets - 1
        return True

a = Billet("Inès", 1)
b = Billet("Hugo", 10)
print(a.valider(), a.valider())
print(a.trajets, b.trajets)
---
True False
0 10
```

Valider le billet d’Inès n’a rien changé pour Hugo : chaque instance a ses propres attributs.

## self, le mot qui intrigue

`a.valider()` est une autre façon d’écrire `Billet.valider(a)`. L’objet placé avant le point devient le premier paramètre, que l’on nomme **self** par convention. Voilà pourquoi la définition a un paramètre de plus que l’appel.

::: Compter les paramètres
? Une méthode est définie par `def crediter(self, n):`. Comment ajouter 5 trajets au billet b ?
self recevra b, l’objet avant le point.
Il reste un seul paramètre à fournir : n.
= b.crediter(5)
:::

## Deux oublis, deux symptômes

| Oubli | Ce que l’on voit |
| self dans la définition | TypeError : un argument de trop |
| self devant l’attribut | NameError, ou un attribut qui ne change pas |

Dans une méthode, écrire `trajets = 5` crée une variable locale qui meurt à la fin. Il faut `self.trajets = 5`.

## Deux noms pour un objet

`c = b` ne fabrique pas un second billet. Les deux noms désignent le même objet, et valider c vide aussi b. Pour en créer un nouveau, il faut rappeler le constructeur.

## Les objets qui en contiennent d’autres

```py
class Carte:
    def __init__(self, valeur, couleur):
        self.valeur = valeur
        self.couleur = couleur

class Main:
    def __init__(self):
        self.cartes = []

    def ajouter(self, c):
        self.cartes.append(c)

    def total(self):
        s = 0
        for c in self.cartes:
            s = s + c.valeur
        return s

m = Main()
m.ajouter(Carte(7, "pique"))
m.ajouter(Carte(10, "coeur"))
print(m.total())
---
17
```

Lis `c.valeur` de droite à gauche : « la valeur de la carte c ». Les piles, les listes chaînées et les arbres de cette année sont tous bâtis ainsi : des objets qui en tiennent d’autres par la main.

## L’interface d’abord

Celui qui utilise Billet a besoin de connaître `valider`, pas la façon dont les trajets sont stockés. On peut changer l’intérieur sans casser les programmes des autres. Cette séparation entre **interface** et **implémentation** traverse tout le programme de terminale. Par prudence, on évite de modifier un attribut depuis l’extérieur quand une méthode existe pour cela.

## Ce que l’on n’attend pas de toi

L’héritage et le polymorphisme existent dans tous les grands langages à objets, mais ils ne sont pas exigibles en NSI. Consacre ton énergie à lire une classe inconnue, à la compléter et à écrire une méthode de cinq lignes.

## Du carton à la classe

Prends un jeu de société. Choisis trois sortes d’objets : un joueur, une case, un dé. Pour chacun, une fiche en deux colonnes : *ce qu’il a*, *ce qu’il sait faire*. Si une action concerne deux objets, par exemple « le joueur arrive sur la case », décide à qui appartient la méthode. Il n’y a pas toujours une seule bonne réponse, et cette discussion **est** le travail de conception.
