## Deux conditions en même temps
« x + y = 10 » a une infinité de couples solutions : (0 ; 10), (4 ; 6), (7,5 ; 2,5)… « x − y = 4 » aussi. Un **système** demande le couple qui vérifie les deux à la fois.

!fn 0 10 -2 10 1 2 10-x x-4 .S,7,3 | Chaque équation est une droite. La solution est leur point commun S(7 ; 3).

## Substitution
À choisir quand une inconnue est déjà seule, ou de coefficient 1 ou −1.

::: y = −2x + 9 et 4x − 3y = 33
? Résous.
4x − 3(−2x + 9) = 33
4x + 6x − 27 = 33
10x = 60, donc x = 6
y = −12 + 9 = −3
= S = &#123;(6 ; −3)&#125;
:::

Les parenthèses autour de (−2x + 9) sont obligatoires : le −3 multiplie les deux termes.

## Combinaison
À choisir quand aucun coefficient ne vaut 1.

::: 3x + 2y = 16 et 5x − 3y = 14
? Élimine y.
Première ligne × 3 : 9x + 6y = 48
Seconde ligne × 2 : 10x − 6y = 28
Somme : 19x = 76, donc x = 4
12 + 2y = 16, donc y = 2
= S = &#123;(4 ; 2)&#125;
:::

On multiplie **toute** la ligne, second membre compris.

## Combien de solutions ?
| Droites | Déterminant ab′ − a′b | Solutions |
| sécantes | non nul | une |
| strictement parallèles | nul | aucune |
| confondues | nul | une infinité |

Calcule-le **avant** de te lancer : 3x + 5y = 8 et 6x + 10y = 16 donnent 30 − 30 = 0, et la seconde est le double de la première. Infinité. Pendant les calculs, cela apparaît sous la forme 0 = 0. Une égalité fausse, comme « 0 égale 5 », signalerait l’absence de solution.

## Vérifier, c’est deux fois
(4 ; 2) : 12 + 4 = 16 et 20 − 6 = 14. Une seule équation vérifiée ne prouve rien.

## Mettre en système
> Une tirelire contient 10 pièces, de 1 € et de 2 €, pour 13 €.

Soit x le nombre de pièces de 1 € et y celui de 2 €. x + y = 10 (les pièces), x + 2y = 13 (les euros). Par différence : y = 3, x = 7. Une équation compte des **objets**, l’autre des **valeurs** : ne mélange pas.

## Programme
```py n
def resoudre(a, b, c, d, e, f):
    # ax + by = c  et  dx + ey = f
    delta = a * e - b * d
    if delta == 0:
        return "pas de solution unique"
    return (c * e - b * f) / delta, (a * f - c * d) / delta

print(resoudre(3, 2, 16, 5, -3, 14))
---
(4.0, 2.0)
```

Obtiens ces deux formules en faisant la combinaison avec des lettres : excellent exercice.

## Situations typiques
- Tarifs adulte et enfant, deux familles.
- Mélanges : volumes d’un côté, quantités de sucre de l’autre.
- Vitesses : avec et contre le courant.

Bateau : 24 km/h avec le courant, 16 km/h contre. v + c = 24, v − c = 16 : v = 20, c = 4.

## Poules et lapins
Une énigme chinoise vieille d’environ 1 500 ans : 35 têtes, 94 pattes. Combien de poules, combien de lapins ? Résous-la par système. Puis lis la solution ancienne : « Si tous étaient des poules, il y aurait 70 pattes. Il en manque 24 ; chaque lapin en ajoute 2. Donc 12 lapins. » Retrouve chaque étape de ce raisonnement dans ta combinaison. Il n’y avait ni x ni y, mais l’idée était déjà là.
