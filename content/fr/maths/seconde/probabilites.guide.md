## La nouveauté de l’année : « sachant que »
Depuis 2026, les probabilités **conditionnelles** s’étudient dès la seconde. L’idée est simple : une information réduit l’univers.

> Un dé est lancé. On te dit que le résultat est pair. Quelle est la probabilité d’un 6 ?

Il ne reste que 2, 4, 6. Réponse : {1/3}, et non {1/6}.

## Union, intersection, contraire
| Notation | Se lit | Formule |
| Ā | non A | 1 − P(A) |
| A ∩ B | A et B | |
| A ∪ B | A ou B | P(A) + P(B) − P(A ∩ B) |

## Avec un tableau
| | Vélo | Bus | Total |
| Moins de 3 km | 34 | 16 | 50 |
| Plus de 3 km | 38 | 32 | 70 |
| Total | 72 | 48 | 120 |

- P(Vélo) = {72/120} = 0,6.
- P(Vélo ∩ Moins de 3 km) = {34/120} ≈ 0,28.
- Sachant « moins de 3 km » : {34/50} = 0,68.
- Sachant « vélo », probabilité d’habiter à moins de 3 km : {34/72} ≈ 0,47.

Les deux dernières ne se valent pas. Le mot après « sachant » donne le **dénominateur**.

## La formule
P_A(B) = {P(A ∩ B)//P(A)}, si P(A) ≠ 0. On en tire P(A ∩ B) = P(A) × P_A(B) : le produit le long d’un arbre.

!draw 340 190 ; - 30,95 130,50 B 3 ; - 30,95 130,140 O 3 ; - 152,44 240,24 B 3 ; - 152,54 240,74 B 3 ; - 152,134 240,114 O 3 ; - 152,144 240,166 O 3 ; t 141 56 "A" 17 B ; t 141 146 "Ā" 17 O ; t 252 30 "B" 16 B ; t 252 80 "B̄" 16 B ; t 252 120 "B" 16 O ; t 252 172 "B̄" 16 O ; t 72 60 "0,4" 14 B ; t 72 138 "0,6" 14 O ; t 190 22 "0,3" 13 B ; t 200 56 "0,7" 13 B ; t 190 114 "0,5" 13 O ; t 200 148 "0,5" 13 O ; t 304 30 "0,12" 14 D ; t 304 80 "0,28" 14 D ; t 304 120 "0,30" 14 D ; t 304 172 "0,30" 14 D | Première série de branches : P(A). Seconde série : probabilités **sachant** ce qui précède. À droite : les intersections.

Contrôles : somme des branches d’un nœud = 1, somme de la dernière colonne = 1.

## Construire un arbre depuis un texte
::: Un atelier
? 40 % des pièces viennent de la machine A, 5 % de ses pièces ont un défaut. Pour la machine B, 2 %. Quelle proportion de toutes les pièces vient de A et a un défaut ?
0,4 × 0,05
= 0,02, soit 2 %
:::

« 5 % **de ses** pièces » est une conditionnelle ; elle se place sur la seconde branche. « 5 % des pièces viennent de A et ont un défaut » serait une intersection.

La formule des probabilités totales, elle, attend la première.

## Test médical : une surprise
Sur 10 000 personnes, 100 sont malades. Le test détecte 95 malades, mais il est aussi positif chez 495 personnes saines. Parmi les 590 positifs, seulement 95 sont malades : 16 %. Le test n’est pas mauvais ; la maladie est **rare**. Raisonner avec des effectifs rend le résultat évident.

## Modéliser avant de calculer
Deux enfants, au moins un garçon. Quelle est la probabilité que l’autre soit une fille ? Univers : GG, GF, FG (FF exclu). Réponse {2/3}, si les quatre cas de départ sont équiprobables. Écrire l’univers est toujours la première ligne.

## Le jeu des deux sacs
Sac 1 : 3 billes rouges, 1 bleue. Sac 2 : 1 rouge, 3 bleues. Une personne choisit un sac en secret et tire une bille rouge. De quel sac vient-elle, à ton avis ? Joue 40 fois et note le vrai sac chaque fois que la bille est rouge. La fréquence du sac 1 approche 0,75. Tu fais ce que fait un médecin ou un enquêteur : remonter d’un **indice** à sa cause la plus probable.
