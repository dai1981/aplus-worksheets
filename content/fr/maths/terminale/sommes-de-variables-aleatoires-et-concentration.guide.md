## Du hasard d’un seul à la régularité d’une foule
Un lancer de dé est imprévisible. La moyenne de 10 000 lancers ne l’est presque plus. Ce chapitre explique **pourquoi**, et de combien.

## Additionner des variables
| Règle | Condition |
| E(X + Y) = E(X) + E(Y) | toujours |
| E(aX) = aE(X) | toujours |
| V(X + Y) = V(X) + V(Y) | X et Y **indépendantes** |
| V(aX) = a²V(X) | toujours |

::: X et Y indépendantes, V(X) = 9, V(Y) = 16
? Écart type de X + Y ? de X − Y ?
V(X + Y) = 25
V(X − Y) = V(X) + V(−Y) = 9 + 16 = 25
= 5 dans les deux cas
:::

Les écarts types ne s’additionnent pas : 3 et 4 donnent 5, comme dans un triangle rectangle. Et soustraire deux hasards **ajoute** de l’incertitude.

## 2X n’est pas X₁ + X₂
Doubler un dé, ou lancer deux dés : même espérance, 7. Mais V(2X) = 4V, et V(X₁ + X₂) = 2V. Deux dés se compensent ; un dé doublé amplifie sa chance ou sa malchance. Pour une épargne, on appelle cela **diversifier**.

## Échantillon : somme et moyenne
X₁, …, Xₙ indépendantes, de même loi, d’espérance μ et de variance V.

- S_n = X₁ + … + X_n : E = nμ, variance nV.
- M_n = S_n ÷ n : E = μ, variance {V/n}, écart type {σ//√n}.

!graph 5 20 n_=_1:17 4:8.5 16:4.3 64:2.1 | Écart type de la moyenne de n dés, en dixièmes. Quatre fois plus de lancers, deux fois moins de dispersion.

## Bienaymé-Tchebychev
> P(|X − μ| ≥ δ) ≤ {V//δ²}, pour tout δ > 0

Elle vaut pour **toutes** les lois. En contrepartie, elle est peu précise.

::: X d’espérance 50 et de variance 4
? Minore P(45 < X < 55).
C’est P(|X − 50| < 5)
P(|X − 50| ≥ 5) ≤ {4/25} = 0,16
= Au moins 0,84
:::

Trois pièges : l’intervalle doit être **centré** en μ ; passer au contraire ; si {V//δ²} dépasse 1, l’inégalité ne dit rien.

## Inégalité de concentration
Appliquée à la moyenne :

> P(|M_n − μ| ≥ δ) ≤ {V//nδ²}

Quand n → +∞, le membre de droite tend vers 0. Donc la probabilité que la moyenne s’écarte de μ de plus de δ tend vers 0, aussi petit que soit δ. C’est la **loi des grands nombres**, démontrée.

## Choisir la taille d’un échantillon
::: On veut estimer p à 0,05 près, avec un risque d’au plus 5 %
? Quelle taille n ?
Variable de Bernoulli : V = p(1 − p) ≤ {1/4}
{0,25//n × 0,0025} ≤ 0,05
n ≥ 0,25 ÷ 0,000125
= n ≥ 2 000
:::

Pourquoi p(1 − p) ≤ {1/4} ? C’est un trinôme, de sommet en p = {1/2}. Les instituts de sondage se contentent d’environ 1 000 personnes : ils utilisent des résultats plus fins, vus dans le supérieur.

## Comparer borne et réalité
```py n
from random import randint, seed
seed(6)
n, N, loin = 100, 2000, 0
for k in range(N):
    m = sum(randint(1, 6) for i in range(n)) / n
    if abs(m - 3.5) >= 0.4:
        loin = loin + 1
print(round(35 / 12 / (n * 0.16), 3), loin / N < 0.05)
---
0.182 True
```

La borne garantit moins de 18,2 % ; la simulation donne environ 2 %. La borne est vraie, mais prudente.

## Ce que la loi ne dit pas
Après huit faces de suite, pile n’est pas « en retard ». La moyenne se rapproche de {1/2} parce que ces huit lancers seront **dilués** dans les milliers suivants, pas parce que la pièce compense. Des fortunes ont été perdues sur ce contresens, au casino de Monte-Carlo, une nuit d’août 1913, où le noir est sorti 26 fois de suite.

## La sagesse de la foule
Remplis un bocal de pois chiches, compte-les, fais estimer leur nombre à trente personnes, **sans** qu’elles se parlent. Calcule la moyenne des réponses et compare-la à la vérité, puis à l’erreur moyenne d’une personne seule. La moyenne fait souvent bien mieux que la plupart des participants. Recommence en laissant les gens discuter : les estimations deviennent dépendantes, et le miracle s’affaiblit. L’hypothèse d’**indépendance** n’était donc pas une formalité.
