## Compter sans énumérer
Combien de mots de passe, de podiums, de grilles de loto ? Deux questions suffisent presque toujours : **l’ordre compte-t-il ? Peut-on répéter ?**

| | Avec répétition | Sans répétition |
| ordre | nᵏ (k-uplets) | n(n − 1)… (k facteurs) |
| sans ordre | hors programme | (k parmi n) |

## Deux principes
- **Et** : on multiplie. 3 entrées, 5 plats, 2 desserts : 30 menus.
- **Ou**, sans recouvrement : on additionne. Un menu avec entrée **ou** avec dessert : 3 × 5 + 5 × 2 = 25.

L’ensemble des menus est un produit cartésien : un menu est un triplet.

## Trois situations, trois calculs
::: Un club de 12 personnes
? Un code à 4 lettres parmi 26 ? Un bureau président-secrétaire-trésorier ? Une délégation de 3 ?
Code : répétition permise, ordre : 26⁴ = 456 976
Bureau : ordre, sans répétition : 12 × 11 × 10 = 1 320
Délégation : sans ordre : 1 320 ÷ 6
= 456 976 ; 1 320 ; 220
:::

Pourquoi diviser par 6 ? Chaque délégation de 3 personnes a été comptée 3! = 6 fois, une par ordre possible.

## Factorielle et combinaisons
n! = n × (n − 1) × … × 1 compte les ordres de n objets ; 0! = 1.

> (k parmi n) = {n!//k!(n − k)!}

Calcul rapide : k facteurs en descendant depuis n, divisés par k!. (3 parmi 8) = {8 × 7 × 6//3 × 2 × 1} = 56.

**Symétrie** : (3 parmi 8) = (5 parmi 8). Choisir trois présents, c’est choisir cinq absents.

## La relation de Pascal
!draw 330 180 ; t 165 24 "1" 17 D ; t 142 52 "1" 17 D ; t 188 52 "1" 17 D ; t 119 80 "1" 17 D ; t 165 80 "2" 17 D ; t 211 80 "1" 17 D ; t 96 108 "1" 17 D ; t 142 108 "3" 17 D ; t 188 108 "3" 17 D ; t 234 108 "1" 17 D ; t 73 136 "1" 17 D ; t 119 136 "4" 17 G ; t 165 136 "6" 17 G ; t 211 136 "4" 17 D ; t 257 136 "1" 17 D ; t 50 164 "1" 17 D ; t 96 164 "5" 17 D ; t 142 164 "10" 18 R ; t 188 164 "10" 17 D ; t 234 164 "5" 17 D ; t 280 164 "1" 17 D ; > 122,142 135,152 O ; > 162,142 149,152 O | Chaque nombre est la somme des deux au-dessus : 4 + 6 = 10.

::: (k parmi n) + (k + 1 parmi n) = (k + 1 parmi n + 1)
? Démontre par le sens.
Dans un groupe de n + 1 personnes, isole Zoé
Équipes de k + 1 personnes **avec** Zoé : (k parmi n)
Équipes **sans** Zoé : (k + 1 parmi n)
= On additionne les deux cas
:::

Le programme demande cette preuve **et** la preuve par le calcul des factorielles.

## Parties d’un ensemble
Un ensemble à n éléments a **2ⁿ** parties : pour chaque élément, dedans ou dehors. Donc la somme d’une ligne du triangle vaut 2ⁿ : 1 + 4 + 6 + 4 + 1 = 16.

## Cartes, le grand classique
Main de 5 cartes dans un jeu de 32 : (5 parmi 32) = 201 376.

- Exactement 2 rois : (2 parmi 4) × (3 parmi 28) = 6 × 3 276 = 19 656.
- Au moins un roi : total − mains sans roi = 201 376 − (5 parmi 28) = 201 376 − 98 280 = 103 096.

« Au moins un » appelle le **contraire**. Et vérifie : en haut 2 + 3 = 5, en bas 4 + 28 = 32.

## Anagrammes
MARS : 4! = 24. ANANAS a trois A et deux N : {6!//3! × 2!} = 60. On divise par les échanges invisibles.

## Python
```py n
def ligne_suivante(L):
    return [1] + [L[k] + L[k + 1] for k in range(len(L) - 1)] + [1]

L = [1]
for n in range(6):
    L = ligne_suivante(L)
print(L, sum(L))
---
[1, 6, 15, 20, 15, 6, 1] 64
```

## Le mélange unique
Mélange bien un jeu de 52 cartes, étale-le. L’ordre que tu regardes n’est probablement **jamais** apparu dans l’histoire. 52! ≈ 8 × 10⁶⁷. Même si dix milliards de personnes avaient mélangé un jeu par seconde depuis le Big Bang, on n’aurait vu que 4 × 10²⁷ ordres. Vérifie ce calcul : 13,8 milliards d’années font environ 4,4 × 10¹⁷ secondes. Le quotient est si petit qu’il n’a pas de nom.
