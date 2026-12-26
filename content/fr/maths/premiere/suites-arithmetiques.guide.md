## Ajouter toujours le même nombre
u_(n+1) = u_n + r. Une plante qui gagne 3 cm par semaine, un abonnement à 12 € par mois : évolution **absolue** constante. On parle de croissance linéaire.

!graph 5 25 u₀:4 u₁:8 u₂:12 u₃:16 u₄:20 u₅:24 | u₀ = 4 et r = 4. Les sommets des barres sont alignés.

## Le terme général, démontré
::: Pourquoi u_n = u₀ + nr ?
? Écris les n premières égalités.
u₁ = u₀ + r
u₂ = u₁ + r
…
u_n = u_(n−1) + r
On les additionne : u₁, u₂, …, u_(n−1) apparaissent des deux côtés et s’éliminent
= u_n = u₀ + nr
:::

Cette somme **télescopique** est une démonstration du programme. Plus généralement : u_n = u_p + (n − p)r. Une seule formule, valable quel que soit le premier indice.

## Trouver r et u₀
::: u₄ = 19 et u₁₁ = 54
? Raison et premier terme ?
De 4 à 11, il y a 7 pas : 7r = 54 − 19 = 35
r = 5
u₀ = u₄ − 4r = 19 − 20 = −1
= u_n = −1 + 5n
:::

## Prouver qu’une suite est arithmétique
Calcule u_(n+1) − u_n et montre que le résultat **ne dépend pas de n**.

- u_n = 7 − 2n : la différence vaut −2. Oui.
- u_n = n² : la différence vaut 2n + 1. Non.

Pour prouver que non, trois termes suffisent : 0, 1, 4 ont pour écarts 1 et 3.

## Variation et fonction affine
r > 0 : croissante ; r < 0 : décroissante ; r = 0 : constante. Les points (n ; u_n) sont sur la droite y = rx + u₀, mais entre deux points… il n’y a rien : n est entier.

## Un problème de seuil
> Un réservoir de 900 L perd 35 L par jour. Quand contient-il moins de 200 L ?

u_n = 900 − 35n < 200, donc 35n > 700, n > 20. À partir du **21e** jour. Au jour 20, il en reste exactement 200 : le mot « moins de » compte.

## Trois nombres en progression
Si a, b, c se suivent, alors b est la moyenne de a et c : 2b = a + c. Un triangle rectangle a des côtés en progression arithmétique : a − r, a, a + r. Pythagore : (a − r)² + a² = (a + r)², donc a² = 4ar, a = 4r. Les côtés sont 3r, 4r, 5r. Le triangle 3-4-5, et lui seul !

## Pièges
- u_n = u₁ + (n − 1)r, mais u_n = u₀ + **n**r.
- « Augmenter de 5 % par an » n’est pas arithmétique.
- Une suite définie par u_(n+1) = u_n + n n’est pas arithmétique : l’ajout change.

## Sans calculatrice
L’épreuve anticipée se passe **sans calculatrice**. Entraîne-toi sur des formes simples : u₀ = 7, r = −3, donne u₁₀ (−23) ; u₂ = 5 et u₆ = 17, donne r (3). Cinq de ces questions par jour, en moins de deux minutes.

## Le calendrier perpétuel
Dans un mois, les dates de tous les mardis forment une suite arithmétique de raison 7. Sur un calendrier, encadre un carré de 9 dates (3 sur 3). Demande la somme à quelqu’un, qui la calcule péniblement ; toi, tu la donnes aussitôt : 9 fois la date du **centre**. Démontre-le en notant le centre c et ses voisins c ± 1, c ± 7, c ± 6, c ± 8.
