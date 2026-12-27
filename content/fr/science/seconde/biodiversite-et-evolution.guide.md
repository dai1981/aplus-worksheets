## La sécheresse de 1977
Sur Daphne Major, un îlot des Galápagos, Peter et Rosemary Grant mesurent chaque pinson depuis des années. En 1977, il ne pleut presque pas. Les petites graines tendres disparaissent. Il reste les grosses, dures.

Hauteur moyenne du bec avant : 9,4 mm. Chez les survivants : 10,1 mm. Un an plus tard, les **petits** ont eux aussi un bec plus épais. Des humains venaient d’observer l’évolution en direct.

## Une biodiversité à trois étages
| Étage | On compte… | Exemple |
| écosystèmes | des milieux | forêt, tourbière, estuaire |
| espèces | des espèces | 160 oiseaux dans une vallée |
| génétique | des allèles | groupes A, B, O |

Environ deux millions d’espèces sont décrites ; il en existe probablement huit à dix millions.

Une **espèce** est difficile à définir : ressemblance, interfécondité, ADN. On parle d’un ensemble d’individus suffisamment isolé des autres populations. Elle a une naissance et une fin.

## Compter les allèles
Chaque individu diploïde porte **deux** allèles d’un gène.

::: De la photo au nombre
? 40 individus : 18 (A//A), 16 (A//a), 6 (a//a). Fréquence de l’allèle a ?
Nombre total d’allèles : 2 × 40 = 80
Allèles a : 16 + 2 × 6 = 28
28 ÷ 80 = 0,35
= f(a) = 0,35 et f(A) = 0,65
:::

## Force 1 : la sélection
Des allèles qui donnent un avantage **dans un milieu donné** se répandent. Elle réduit la diversité, mais dans une direction prévisible.

La **sélection sexuelle** en est un cas : la queue du paon attire les femelles… et les prédateurs. L’allèle se maintient parce que ces mâles ont plus de descendants.

## Force 2 : la dérive
C’est le hasard du tirage à chaque génération. Suivons une population avec deux allèles à 50 % :

!trend 0 25 100 0:50 5:62 10:41 15:70 20:88 25:100 | Une population de 20 individus. L’allèle varie au hasard, puis se fixe à 100 %.

Avec 2 000 individus, la courbe resterait proche de 50 % pendant longtemps. **Plus la population est petite, plus la dérive est forte.** Un petit groupe fondateur emporte des allèles au hasard : **effet fondateur**.

```py
import random
random.seed(4)

def generation(f, n):
    a = 0
    for _ in range(2 * n):
        if random.random() < f:
            a = a + 1
    return a / (2 * n)

for n in [10, 1000]:
    f = 0.5
    for _ in range(20):
        f = generation(f, n)
    if abs(f - 0.5) > 0.1:
        print(n, "-> écart fort")
    else:
        print(n, "-> écart faible")
---
10 -> écart fort
1000 -> écart faible
```

## Sélection ou dérive ? L’arbre de décision
1. L’allèle donne-t-il un avantage mesurable ? → **sélection**.
2. Toutes les populations de milieux semblables évoluent-elles dans le même sens ? → plutôt **sélection**.
3. Des résultats différents d’une petite population à l’autre ? → plutôt **dérive**.

::: Le rat des moissons
? Trois petites îles identiques, même effectif de départ. Allèle clair à 50 %. Cent ans après : 100 %, 0 % et 80 %. Que penser ?
Le milieu est le même, mais les résultats sont opposés.
= La dérive génétique explique mieux ces différences que la sélection.
:::

## Communiquer, c’est aussi évoluer
Le chant d’un rougegorge porte un message : émetteur, signal, récepteur, réponse. Si deux populations ne « parlent » plus la même langue, elles ne se reproduisent plus ensemble : une nouvelle espèce peut naître. Le mimétisme exploite ces signaux : le syrphe, inoffensif, porte la tenue de la guêpe.

## Les crises du passé
Cinq extinctions massives en 500 millions d’années. Après chacune, les groupes survivants se **diversifient**. Il faut quelques millions d’années. La crise actuelle est due à la destruction des habitats, à la surexploitation, au climat, aux pollutions, aux espèces introduites.

## Les formulations qui coûtent cher
- « Le bec a grandi pour casser les graines. » → Les individus au bec épais ont mieux survécu.
- « La dérive est une sélection au hasard. » → Il n’y a **pas** de sélection.
- « f(A) = 18 ÷ 40 » → on divise par le nombre d’**allèles**.

## Compteur de quartier
Installe-toi trente minutes près d’un parc avec une application de reconnaissance (Pl@ntNet, BirdNET). Compte les espèces de plantes sur 1 m² de pelouse tondue et sur 1 m² de talus. Quel étage de la biodiversité mesures-tu ? Lequel ne peux-tu pas voir ?
