## Pourquoi un chapitre sur « si » et « donc » ?
Ce vocabulaire n’a pas de chapitre à lui dans le programme : il sert **partout**, du second degré aux probabilités. Une copie de première est jugée sur l’enchaînement autant que sur le calcul.

## Une implication est une promesse
« Si P, alors Q » n’affirme pas que P est vraie. Elle promet seulement : chaque fois que P est vraie, Q l’est aussi. Pour la casser, il suffit d’**un** cas où P est vraie et Q fausse : un contre-exemple.

| À partir de P ⇒ Q | S’écrit | Même vérité ? |
| réciproque | Q ⇒ P | pas forcément |
| contraposée | non Q ⇒ non P | toujours |
| négation | P **et** non Q | contraire |

::: « Si un quadrilatère est un carré, alors ses diagonales sont égales »
? Écris les trois phrases et juge-les.
Réciproque : diagonales égales ⇒ carré. Fausse : pense au rectangle
Contraposée : diagonales inégales ⇒ pas un carré. Vraie
Négation : c’est un carré et ses diagonales sont inégales. Fausse
= L’implication de départ est vraie
:::

## Nécessaire, suffisant
!draw 340 170 ; e 170 88 150 74 L B ; e 128 94 74 44 H G ; t 128 100 "P" 24 G ; t 262 94 "Q" 24 B | P ⇒ Q : être dans P **suffit** pour être dans Q. Être dans Q est **nécessaire** pour être dans P.

- « x > 5 » suffit pour « x > 2 », mais n’est pas nécessaire (x = 3).
- « ab = 0 » est nécessaire et suffisant pour « a = 0 ou b = 0 » : c’est une **équivalence**, ⇔.

## Le « ou » des mathématiques
Il inclut le cas « les deux ». La négation échange les connecteurs :

- non (A et B) : non A **ou** non B ;
- non (A ou B) : non A **et** non B.

Négation de « 2 < x ≤ 7 » : x ≤ 2 ou x > 7. Et négation de « toutes les suites croissantes tendent vers l’infini » : **il existe** une suite croissante qui n’y tend pas.

## Trois raisonnements à maîtriser
1. **Contraposée** : pour « n² impair ⇒ n impair », prouve « n pair ⇒ n² pair ». Facile : (2k)² = 2 × 2k².
2. **Absurde** : suppose le contraire de ce que tu veux, cherche une contradiction.
3. **Disjonction de cas** : traite toutes les situations possibles, sans oubli.

::: Montre que n² + n + 1 est impair pour tout entier n
? Disjonction.
n² + n = n(n + 1) : l’un des deux facteurs est pair
Donc n² + n est pair
= n² + n + 1 est impair
:::

## Ensembles : cardinal et produit cartésien
A × B est l’ensemble des **couples** (a ; b). Si A a 3 éléments et B en a 5, alors A × B en a 15. Lancer deux dés, c’est choisir un élément d’un ensemble à 36 couples, où (2 ; 5) et (5 ; 2) sont différents.

Pour une réunion : card(A ∪ B) = card(A) + card(B) − card(A ∩ B).

## Dans tes copies
- « ⇔ » ne remplace pas « donc ». Si tu n’as pas vérifié le retour, écris « donc ».
- En élevant au carré, on perd l’équivalence : √x = x − 2 donne x = 1 ou x = 4, mais 1 ne convient pas.
- Un exemple n’est jamais une preuve ; un contre-exemple en est toujours une.

## Quatre cartes sur la table
Chaque carte porte une lettre d’un côté, un nombre de l’autre. Tu vois A, D, 4 et 7. Règle à tester : « s’il y a une voyelle, alors le nombre est pair ». Quelles cartes faut-il **obligatoirement** retourner ? Pose l’énigme à ta famille avant de lire : il faut A (test direct) et 7 (contraposée). La plupart des gens répondent A et 4. Retourner 4 ne sert à rien, puisque la règle ne dit rien des consonnes.
