## Sans lever le crayon
f est continue en a si f(x) tend vers **f(a)** quand x tend vers a. Géométriquement, pas de saut. Toutes les fonctions usuelles (polynômes, exponentielle, ln, racine, cos, sin) sont continues sur leurs intervalles de définition. Le tarif de la Poste, lui, saute à chaque seuil de poids.

!fn -1 6 -1 7 1 1 0.5*x+1@-1:3 ~x+1.5@3:5.5 .A,3,2.5 | Un saut en 3 : à gauche, la valeur approche 2,5 ; à droite, 4,5. La fonction n’est pas continue.

::: f(x) = x² + 1 si x < 2, f(x) = 3x + k si x ≥ 2
? Pour quel k est-elle continue en 2 ?
À gauche : limite 5
f(2) = 6 + k
6 + k = 5
= k = −1
:::

## Dérivable ⇒ continue
La réciproque est fausse : |x| est continue en 0, mais non dérivable. Le trait ne se casse pas, il fait un angle.

## Le théorème des valeurs intermédiaires
Si f est **continue** sur [a ; b], alors toute valeur comprise entre f(a) et f(b) est atteinte **au moins** une fois. Pour passer de 4 °C à 11 °C, le thermomètre passe forcément par 7 °C.

Si, de plus, f est **strictement monotone**, elle est atteinte **exactement** une fois.

::: x³ + 2x − 7 = 0 sur [1 ; 2]
? Combien de solutions ?
f′(x) = 3x² + 2 > 0 : f strictement croissante
f est continue (polynôme)
f(1) = −4 et f(2) = 5 : 0 est entre les deux
= Une unique solution α dans [1 ; 2]
:::

Trois mots obligatoires : **continue, strictement monotone, comprise entre**. Chacun vaut des points.

## Avec un tableau de variations
On applique le théorème sur chaque intervalle où f est monotone, puis on additionne. Si f croît de −3 à 5, puis décroît de 5 à 1, l’équation f(x) = 2 a deux solutions, f(x) = 0 une seule, f(x) = 6 aucune.

Sur un intervalle ouvert ou infini, on remplace f(a) par la **limite**.

## Encadrer α par dichotomie
```py n
def f(x):
    return x ** 3 + 2 * x - 7

a, b = 1, 2
while b - a > 0.001:
    m = (a + b) / 2
    if f(a) * f(m) <= 0:
        b = m
    else:
        a = m
print(round(a, 3), round(b, 3))
---
1.568 1.569
```

Le produit f(a) × f(m) est négatif quand la solution est dans la moitié gauche. Méthodes de Newton et de la sécante : plus rapides, moins sûres.

## Utiliser α sans le connaître
Souvent, α est l’abscisse d’un extremum. On sait que α³ + 2α − 7 = 0, donc α³ = 7 − 2α. Cette **relation** permet de simplifier f(α) sans calculatrice, un classique du bac.

## Suites et continuité
Si u_n → ℓ et f est continue en ℓ, alors f(u_n) → f(ℓ). D’où l’équation ℓ = f(ℓ). Elle peut avoir plusieurs solutions : les encadrements obtenus par récurrence désignent la bonne.

## Fautes récurrentes
- Écrire « d’après le TVI, il existe une **unique** solution » sans la monotonie.
- L’appliquer à {1/x} sur [−1 ; 1] : f(−1) = −1, f(1) = 1, et pourtant 0 n’est jamais atteint.
- Confondre f(α) = 0 et α = 0.

## Le randonneur et la table bancale
Tu montes un sentier de 8 h à 14 h, tu dors au refuge, tu redescends le lendemain de 8 h à 14 h par le même chemin. Existe-t-il un lieu où tu passes à la **même heure** les deux jours ? Oui, à coup sûr. Considère la différence des altitudes selon l’heure : négative à 8 h, positive à 14 h, continue. Même idée pour une table carrée à quatre pieds qui boite sur un sol irrégulier : en la faisant pivoter d’un quart de tour au plus, on la stabilise. Essaie au café.
