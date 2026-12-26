## La seconde épreuve dépend-elle de la première ?
Une urne : 3 boules rouges, 2 bleues. Tu tires, tu gardes la boule, tu tires encore. Le contenu a **changé**. Toute la difficulté de l’année tient dans cette phrase.

!draw 340 200 ; - 30,100 130,52 R 3 ; - 30,100 130,148 B 3 ; - 148,46 240,24 R 3 ; - 148,56 240,76 B 3 ; - 148,142 240,124 R 3 ; - 148,152 240,176 B 3 ; t 139 58 "R" 17 R ; t 139 154 "B" 17 B ; t 251 30 "R" 17 R ; t 251 82 "B" 17 B ; t 251 130 "R" 17 R ; t 251 182 "B" 17 B ; t 72 62 "3/5" 14 R ; t 72 146 "2/5" 14 B ; t 190 22 "2/4" 13 R ; t 200 58 "2/4" 13 B ; t 190 122 "3/4" 13 R ; t 200 158 "1/4" 13 B ; t 304 30 "6/20" 14 D ; t 304 82 "6/20" 14 D ; t 304 130 "6/20" 14 D ; t 304 182 "2/20" 14 D | Tirage **sans remise** : au second tour, il ne reste que 4 boules.

Contrôle : 6 + 6 + 6 + 2 = 20. Les quatre chemins couvrent toutes les possibilités.

## Avec ou sans remise
| | Second dénominateur | P(deux rouges) |
| avec remise | 5 | {3/5} × {3/5} = {9/25} |
| sans remise | 4 | {3/5} × {2/4} = {3/10} |

Mots qui trahissent « sans remise » : *successivement*, *simultanément*, *on garde*, *deux élèves différents*. Tirer deux cartes d’un seul geste revient à tirer sans remise.

## Deux couleurs différentes
::: Rouge puis bleue, ou bleue puis rouge
? Probabilité ?
Chemin RB : {3/5} × {2/4} = {6/20}
Chemin BR : {2/5} × {3/4} = {6/20}
Total : {12/20}
= {3/5}
:::

On multiplie **le long** d’un chemin, on additionne **entre** les chemins. Oublier un des deux ordres divise la réponse par deux.

## Union et intersection
> P(A ou B) + P(A et B) = P(A) + P(B)

Dans une classe de 30 : 18 font du sport, 12 de la musique, 7 les deux. Sport ou musique : 18 + 12 − 7 = 23. Probabilité {23/30}. Les 7 seraient comptés deux fois sinon.

| | Musique | Pas de musique | Total |
| Sport | 7 | 11 | 18 |
| Pas de sport | 5 | 7 | 12 |
| Total | 12 | 18 | 30 |

## « Au moins un »
::: Deux tirs indépendants, réussis avec les probabilités {3/5} et {1/3}
? Au moins un réussi ?
Aucun : {2/5} × {2/3} = {4/15}
1 − {4/15}
= {11/15}
:::

## Simuler
Dans un tableur, `=ALEA.ENTRE.BORNES(1;6)` lance un dé. Recopie sur 1 000 lignes, compte avec `=NB.SI(A1:A1000;6)`, divise par 1 000. Appuie sur F9 : tout recommence. La fréquence varie, mais reste proche de {1/6} ≈ 0,167.

Plus il y a d’essais, plus la fréquence se **stabilise**. Elle ne devient pas égale à la probabilité, et elle ne « rattrape » rien.

## Le problème des trois portes
Une voiture derrière une porte, des chèvres derrière les deux autres. Tu choisis une porte. L’animateur, qui sait tout, ouvre une **autre** porte avec une chèvre. Faut-il changer ? Oui ! En gardant, tu gagnes une fois sur trois ; en changeant, deux fois sur trois. Prends trois gobelets et une pièce, joue 30 parties « je garde » et 30 « je change », note les résultats. Puis explique avec un arbre. Des mathématiciens célèbres s’y sont trompés.
