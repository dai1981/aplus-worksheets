## La pente d’une courbe
Une droite a une seule pente. Une courbe en change à chaque point. Comment parler de **la** pente en un point ? En zoomant : une courbe lisse, vue de très près, ressemble à une droite. Cette droite est la tangente.

!fn -1 4 -2 9 1 2 x^2 ~4*x-4 .A,2,4 | Au point A(2 ; 4), la tangente à y = x² a pour pente 4.

## De la sécante à la tangente
Entre A(a ; f(a)) et M(a + h ; f(a + h)), la pente de la sécante est le **taux de variation** :

> {f(a + h) − f(a)//h}

Quand h se rapproche de 0, M glisse vers A et la sécante bascule vers la tangente. Si le taux tend vers un nombre, ce nombre est f′(a).

::: f(x) = x², en a = 2
? Calcule f′(2) par la définition.
f(2 + h) − f(2) = 4 + 4h + h² − 4 = 4h + h²
Taux = {4h + h²//h} = 4 + h, pour h ≠ 0
Quand h tend vers 0, 4 + h tend vers 4
= f′(2) = 4
:::

On ne remplace jamais h par 0 **avant** d’avoir simplifié : on obtiendrait 0 ÷ 0.

## Voir la convergence
```py n
def f(x):
    return x ** 3

for h in [1, 0.1, 0.01, 0.001]:
    print(h, round((f(2 + h) - f(2)) / h, 3))
---
1 19.0
0.1 12.61
0.01 12.06
0.001 12.006
```

Tout indique f′(2) = 12. Le programme suggère, le calcul démontre.

## L’équation de la tangente, démontrée
::: Tangente en A(a ; f(a))
? Trouve son équation.
Pente f′(a), donc y = f′(a)x + p
Elle passe par A : f(a) = f′(a) × a + p
p = f(a) − f′(a) × a
y = f′(a)x − f′(a)a + f(a)
= y = f′(a)(x − a) + f(a)
:::

Exemple : f(3) = 5 et f′(3) = −2 donnent y = −2(x − 3) + 5 = −2x + 11.

## Lire sur un graphique
- **f(a)** : la hauteur du point.
- **f′(a)** : la pente de la tangente. Choisis deux points de la **tangente**, pas de la courbe.
- Tangente horizontale : f′(a) = 0.
- Tangente qui descend : f′(a) < 0.

## L’approximation affine
Nouveauté mise en avant depuis 2026 : près de a, la courbe se confond avec sa tangente.

> f(a + h) ≈ f(a) + h × f′(a)

::: √4,1 sans calculatrice
? On admet que la dérivée de √x en 4 vaut {1/4}.
√(4 + 0,1) ≈ 2 + 0,1 × 0,25
= 2,025 (la valeur exacte commence par 2,0248)
:::

## Quand il n’y a pas de dérivée
La fonction |x| en 0 : le taux vaut 1 à droite, −1 à gauche. La courbe a un **angle**. Pour √x en 0, le taux {√h//h} = {1//√h} devient immense : tangente verticale, pas de nombre dérivé. Cette seconde démonstration est au programme.

## Vitesse et coût marginal
Si d(t) est la distance, le taux de variation est une vitesse moyenne et d′(t) la vitesse **instantanée**, celle du compteur. En économie, C′(q) estime le coût d’un objet supplémentaire. Physique, SES, SVT : le même nombre change de nom.

## Confusions
- f′(a) n’est pas (f(a))′, qui vaudrait 0.
- Taux : variation de **f** en haut, variation de **x** en bas.
- « Une tangente touche en un seul point » : faux, celle de x³ en 1 recoupe la courbe en −2.

## La règle sur le vase
Pose une règle contre un vase, un bol, une bouteille, et regarde de profil. En la faisant rouler, tu vois la tangente changer de pente. Trouve l’endroit où elle est verticale, celui où elle est parallèle à la table. Dessine le profil, puis esquisse à côté la courbe des pentes, du haut vers le bas. Tu viens de tracer à la main une **fonction dérivée**.
