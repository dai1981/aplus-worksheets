## Dis-moi qui sont tes voisins

Tu trouves un champignon inconnu. Tu le compares à ceux d’un carnet, tu repères les cinq qui lui ressemblent le plus : quatre sont comestibles, un est toxique. L’algorithme répondrait « comestible ». Tu devines déjà deux choses : il est simple, et il peut se tromper dangereusement.

## Les ingrédients

1. Des données **déjà étiquetées** : on connaît leur classe.
2. Une **distance**, qui mesure la ressemblance.
3. Un nombre **k** de voisins à consulter.

Aucun calcul n’a lieu à l’avance. L’algorithme garde tout, et travaille au moment de la question. C’est une première forme d’**apprentissage automatique**.

## Un point entre deux camps

!draw 360 220 ; - 30,190 340,190 K 2 ; - 30,190 30,16 K 2 ; o 80 60 7 G ; o 110 90 7 G ; o 90 120 7 G ; o 150 80 7 G ; o 240 150 7 O ; o 280 120 7 O ; o 260 90 7 O ; o 210 115 7 O ; o 182 108 9 R ; t 182 136 "?" 18 R ; t 90 38 "chat" 15 G ; t 275 66 "renard" 15 O ; t 300 210 "masse" 14 S ; t 78 20 "longueur" 14 S | Le voisin le plus proche du point rouge est un renard ; parmi les trois plus proches, il y a déjà un chat.

## Mesurer la distance

Pour deux points (x₁ ; y₁) et (x₂ ; y₂), la distance **euclidienne** vient du théorème de Pythagore. La distance de **Manhattan** additionne les écarts, comme un taxi dans une ville quadrillée.

::: Deux distances, deux réponses
? Point à classer : (0 ; 0). A est en (3 ; 3), B en (0 ; 5). Quel est le plus proche ?
Euclidienne : A est à √18, environ 4,24 ; B est à 5.
Manhattan : A est à 3 + 3 = 6 ; B est à 5.
= A avec la première, B avec la seconde.
:::

Le choix de la distance fait donc partie du modèle. Il se justifie, il ne se devine pas.

## Le programme en quelques lignes

```py
def classer(points, p, k):
    def dist(q):
        dx, dy = q[0] - p[0], q[1] - p[1]
        return dx * dx + dy * dy
    tri = sorted(points, key=dist)
    votes = {}
    for q in tri[:k]:
        c = q[2]
        votes[c] = votes.get(c, 0) + 1
    return max(votes, key=votes.get)

pts = [(1, 1, "chat"), (2, 3, "chat"),
       (6, 5, "renard"), (7, 7, "renard"),
       (5, 4, "renard")]
print(classer(pts, (4, 4), 1))
print(classer(pts, (2, 2), 3))
---
renard
chat
```

On compare les **carrés** des distances : l’ordre est le même, et l’on évite la racine. `votes.get(c, 0)` renvoie 0 quand la classe n’a pas encore de vote.

## Choisir k

| k trop petit | k trop grand |
| un seul point mal étiqueté décide | la classe la plus nombreuse gagne toujours |

Avec deux classes, prends k impair pour éviter les égalités. Et pour choisir vraiment, on **mesure** : on met de côté une partie des données, on fait deviner l’algorithme, et l’on compte les bonnes réponses pour k = 1, 3, 5, 7…

::: Taux de réussite
? Sur 40 animaux de test, 34 sont bien classés avec k = 3 et 31 avec k = 9. Que conclure ?
k = 3 : 34 ÷ 40 = 0,85.
k = 9 : 31 ÷ 40 = 0,775.
= k = 3 est meilleur sur ces données, avec 85 % de réussite.
:::

Ne teste jamais sur les données apprises : avec k = 1, chaque point serait son propre voisin, et le score vaudrait 100 %, sans rien prouver.

## Le piège des unités

Une taille en mètres varie de 1,5 à 2, une masse en grammes de 50 000 à 90 000. La masse écrase tout, et la taille ne compte plus. On ramène donc chaque grandeur à la même échelle, par exemple entre 0 et 1, avant de calculer.

## Des données, donc des biais

L’algorithme reproduit le passé. S’il apprend sur des embauches où presque tous les ingénieurs étaient des hommes, il classera moins bien les candidates, sans qu’aucune ligne de code ne parle de sexe. Demande toujours : qui a étiqueté ces données, et qui en est absent ?

## Voisins de chambre

Mesure cinq livres et cinq bandes dessinées : hauteur et épaisseur. Place les dix points sur du papier quadrillé. Prends un onzième ouvrage, demande à quelqu’un de le classer **seulement avec le graphique**, pour k = 1 puis k = 3. L’algorithme s’est-il trompé ? Cherche alors la grandeur qui aurait aidé : le nombre de pages, la quantité de couleur sur la couverture…
