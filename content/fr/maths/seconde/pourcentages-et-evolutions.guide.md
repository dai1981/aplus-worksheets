## Variation absolue, variation relative
Un loyer passe de 500 à 540 €, une baguette de 1,00 à 1,20 €. Le loyer augmente de 40 €, la baguette de 20 centimes. Mais en proportion : 8 % contre 20 %. Pour comparer, il faut **diviser par le départ**.

- Variation absolue : V₂ − V₁.
- Taux d’évolution : t = {V₂ − V₁//V₁}.
- Coefficient multiplicateur : CM = {V₂//V₁} = 1 + t.

| t | CM |
| + 4 % | 1,04 |
| − 4 % | 0,96 |
| + 0,3 % | 1,003 |
| + 200 % | 3 |

« Augmenter de 200 % », c’est tripler, pas doubler.

## Proportion de proportion
Dans un lycée, 55 % des élèves sont en seconde ou en première, et 40 % de ceux-ci apprennent l’espagnol. 0,55 × 0,4 = 0,22 : 22 % de **tous** les élèves. On multiplie les proportions quand la seconde porte sur la première.

## Évolutions successives
::: + 20 %, puis − 35 %, puis + 50 %
? Taux global ?
1,2 × 0,65 × 1,5 = 1,17
= + 17 %
:::

!flow V₁ ; × 1,2 ; × 0,65 ; × 1,5 | On multiplie les coefficients, jamais on n’ajoute les taux.

## Évolution réciproque
::: Après − 20 %, comment revenir au départ ?
? Cherche le coefficient.
{1//0,8} = 1,25
= + 25 %
:::

Une hausse de t % n’est jamais annulée par une baisse de t % : (1 + t)(1 − t) = 1 − t², toujours inférieur à 1. L’identité remarquable explique d’un coup pourquoi « + 10 %, − 10 % » fait perdre 1 %.

## Taux moyen
Deux ans, + 21 % au total. Par an ? Pas 10,5 %. On cherche CM² = 1,21, donc CM = 1,1 : 10 % par an.

## Points de pourcentage
Un taux de chômage passe de 8 % à 7 % : il baisse de **1 point**, mais de 12,5 % en valeur relative (7 ÷ 8 = 0,875). Un article sérieux précise lequel.

## Indices base 100
| Année | 2020 | 2022 | 2024 |
| Prix (€) | 40 | 46 | 50 |
| Indice | 100 | 115 | 125 |

L’indice 125 signifie + 25 % depuis 2020. De 2022 à 2024 : 125 ÷ 115 ≈ 1,087, soit + 8,7 %, et non + 10 %.

## Épreuve anticipée : les automatismes
En première, tous les élèves passent une épreuve de mathématiques, avec des questions sans calculatrice. Prix après 5 % de hausse, coefficient de − 15 %, 30 % de 80 : ces réponses doivent venir en quelques secondes. Cinq minutes par jour valent mieux qu’une soirée avant l’examen.

## Seuil, avec Python
Une ville de 10 000 habitants grandit de 2,5 % par an. Quand dépassera-t-elle 15 000 ?

```py n
pop, annee = 10000, 0
while pop <= 15000:
    pop = pop * 1.025
    annee = annee + 1
print(annee, round(pop))
---
17 15216
```

## Shrinkflation
Compare un ancien et un nouvel emballage : 250 g à 3 €, puis 220 g à 3,20 €. Le prix du paquet monte de 6,7 %. Et le prix **au kilogramme** ? De 12 € à 14,55 €, soit + 21 %. Le coefficient est 1,0667 ÷ 0,88. Cherche un vrai exemple au supermarché : l’étiquette de rayon donne le prix au kilo, en petits caractères. Désormais, tu sais où regarder.
