## Reprendre de l’élan
Le « sachant que » a commencé en seconde. En première, on l’utilise pour **remonter le temps** : d’un résultat observé vers sa cause probable. C’est le cœur des diagnostics, des filtres anti-spam et des enquêtes.

> P_A(B) = {P(A ∩ B)//P(A)}

## Trois probabilités, une même histoire
Dans un club, 60 % des membres nagent. Parmi les nageurs, 25 % font aussi du vélo. Parmi les autres, 50 %.

| Question | Notation | Valeur |
| nageur **et** cycliste | P(N ∩ V) | 0,15 |
| cycliste, sachant nageur | P_N(V) | 0,25 |
| nageur, sachant cycliste | P_V(N) | à calculer |

L’épreuve anticipée demande souvent de distinguer ces trois lignes, dès la partie des automatismes.

## Construire l’arbre
!draw 340 190 ; - 30,95 130,50 B 3 ; - 30,95 130,140 O 3 ; - 154,44 240,24 B 3 ; - 154,54 240,74 B 3 ; - 154,134 240,114 O 3 ; - 154,144 240,166 O 3 ; t 142 56 "N" 17 B ; t 142 146 "N̄" 17 O ; t 252 30 "V" 16 B ; t 252 80 "V̄" 16 B ; t 252 120 "V" 16 O ; t 252 172 "V̄" 16 O ; t 72 60 "0,6" 14 B ; t 72 138 "0,4" 14 O ; t 190 22 "0,25" 13 B ; t 202 56 "0,75" 13 B ; t 190 114 "0,5" 13 O ; t 200 148 "0,5" 13 O ; t 304 30 "0,15" 14 D ; t 304 80 "0,45" 14 D ; t 304 120 "0,20" 14 D ; t 304 172 "0,20" 14 D | Chemin N puis V : 0,6 × 0,25 = 0,15.

1. Première étape : l’événement dont on connaît la probabilité **sans condition**.
2. Seconde étape : les conditionnelles.
3. Somme 1 à chaque nœud.
4. Produit le long d’un chemin.

## Inverser le conditionnement
::: Une personne fait du vélo. Quelle est la probabilité qu’elle nage ?
? Calcule P_V(N).
P(V) = 0,15 + 0,20 = 0,35 (les deux chemins qui mènent à V)
P_V(N) = 0,15 ÷ 0,35
= Environ 0,43
:::

Avant l’information : 0,6. Après : 0,43. Savoir qu’elle fait du vélo a **diminué** nos chances de tomber sur un nageur.

## Faux positifs : raisonner avec 10 000 personnes
Une maladie touche 1 % de la population. Le test est positif chez 98 % des malades, et chez 3 % des personnes saines.

| | Positif | Négatif | Total |
| Malades | 98 | 2 | 100 |
| Sains | 297 | 9 603 | 9 900 |
| Total | 395 | 9 605 | 10 000 |

Sachant le test positif : 98 ÷ 395 ≈ 0,25. Trois positifs sur quatre ne sont pas malades ! Le programme cite explicitement cette situation. On fait alors un second test, sur ce petit groupe.

## Quand on te donne P(B)
Si P(B) est connue mais qu’une branche manque sur l’arbre, note-la x et résous. Exemple : P(A) = 0,7, P_A(B) = 0,5, P(B) = 0,47. 0,35 + 0,3x = 0,47, donc x = 0,4.

## Traduire les phrases
- « 30 % **des** filles » : conditionnelle.
- « 30 % des élèves **sont** des filles demi-pensionnaires » : intersection.
- « Parmi », « sachant », « lorsque » : conditionnelle.

## Deux erreurs graves
- Confondre P_A(B) et P_B(A). « La plupart des accidents ont lieu près de chez soi » ne veut pas dire que rouler près de chez soi est plus dangereux.
- Additionner le long d’un chemin.

## Le détecteur de menteur
Prépare 20 papiers : 18 « vérité », 2 « mensonge ». Un joueur en tire un et répond honnêtement ou non. Un « détecteur » le juge en lançant un dé : il se trompe sur un 6. Joue 60 fois (chacun son tour) et note les accusations. Quelle proportion des accusés mentait vraiment ? La théorie donne environ 36 %. Un appareil fiable à 83 % accuse surtout des innocents, quand les menteurs sont rares.
