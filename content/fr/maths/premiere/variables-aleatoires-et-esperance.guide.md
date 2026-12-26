## Transformer le hasard en nombres
Une variable aléatoire X associe un nombre à chaque issue. Lancer deux dés donne un couple ; X peut être la somme, le plus grand, ou le gain d’un jeu. Une même expérience porte plusieurs variables.

« X = 7 » est un **événement** : l’ensemble des issues où la somme vaut 7. On peut donc écrire P(X = 7) = {6/36}.

## Dresser la loi
::: Un sac : 5 jetons à 0 €, 3 à 2 €, 2 à 10 €. On paie 3 €, on tire un jeton. X : gain algébrique
? Loi de X ?
Valeurs : 0 − 3 = −3, 2 − 3 = −1, 10 − 3 = 7
Probabilités : 0,5, 0,3, 0,2
Somme : 1
= La loi est complète
:::

| x | −3 | −1 | 7 |
| P(X = x) | 0,5 | 0,3 | 0,2 |

Le mot **algébrique** signifie qu’on retire la mise. L’oublier rend tout l’exercice faux.

## Inégalités
P(X ≤ −1) = 0,8 ; P(X < −1) = 0,5 ; P(X > 0) = 0,2. Surveille le trait sous le signe. Souvent, le contraire est plus court : P(X ≥ −1) = 1 − 0,5.

## L’espérance, moyenne à long terme
> E(X) = x₁p₁ + x₂p₂ + … + x_n p_n

E(X) = −3 × 0,5 − 1 × 0,3 + 7 × 0,2 = −1,5 − 0,3 + 1,4 = **−0,4**.

On perd en moyenne 40 centimes par partie. On n’obtient jamais −0,40 € en une partie : l’espérance n’est pas une valeur « attendue » au prochain coup, mais la moyenne d’un très grand nombre de parties.

!graph 2 6 −3:5 −1:3 7:2 | Imagine 10 parties typiques : 5, 3 et 2 fois. Total des gains : −15 − 3 + 14 = −4 €, soit −0,40 € par partie.

## Jeu équitable
E = 0 : équitable. E > 0 : favorable au joueur. E < 0 : favorable à l’organisateur.

> Quelle mise m rend le jeu équitable ?

Gain moyen brut : 0 × 0,5 + 2 × 0,3 + 10 × 0,2 = 2,60 €. Il faut donc miser 2,60 €.

## Linéarité
E(aX + b) = aE(X) + b. Si l’on double tous les lots et la mise : E devient −0,8. Si l’on offre 1 € à chacun : −0,4 + 1 = 0,6. Inutile de refaire le tableau.

## Trouver une probabilité inconnue
Une loi : P(X = 1) = p, P(X = 2) = 2p, P(X = 3) = 0,4. La somme vaut 1 : 3p + 0,4 = 1, p = 0,2. C’est toujours la **première** équation à écrire.

## Simuler
```py n
from random import randint, seed
seed(5)

def partie():
    j = randint(1, 10)
    if j <= 5:
        return -3
    elif j <= 8:
        return -1
    else:
        return 7

moyenne = sum(partie() for k in range(100000)) / 100000
print(-0.45 < moyenne < -0.35)
---
True
```

## Décider avec l’espérance ?
Une assurance coûte 60 € par an pour un téléphone de 600 € qui a 5 % de risque d’être cassé. Perte moyenne sans assurance : 30 €. L’assureur gagne en moyenne 30 € par client. Est-ce une mauvaise affaire ? En moyenne, oui. Mais si tu ne peux pas payer 600 € d’un coup, tu achètes de la **tranquillité**. L’espérance éclaire une décision, elle ne la prend pas à ta place.

## Au lycée, tiens la caisse
Invente un stand pour une fête : roue, dés ou jetons. Fixe les lots et la mise pour que l’organisateur gagne en moyenne 0,50 € par partie, au profit d’un voyage scolaire. Calcule la recette espérée pour 200 joueurs. Teste 30 parties avec tes proches : ton bénéfice réel est-il proche ? S’il est très différent, ce n’est pas forcément une erreur : le prochain chapitre, la variance, mesure justement ces écarts.
