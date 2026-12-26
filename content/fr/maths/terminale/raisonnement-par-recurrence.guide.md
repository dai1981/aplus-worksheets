## Des dominos pour une infinité de cas
Pour prouver qu’une propriété P(n) est vraie pour **tous** les entiers, impossible de les vérifier un par un. La récurrence y parvient en deux gestes.

!draw 340 130 ; - 10,110 330,110 D 2 ; r 40 40 14 70 #9fd0b4 2 ; r 90 40 14 70 #9fd0b4 2 ; r 140 40 14 70 #9fd0b4 2 ; r 190 40 14 70 #9fd0b4 2 ; r 240 40 14 70 #9fd0b4 2 ; > 10,52 36,52 R ; > 58,52 86,52 O ; > 108,52 136,52 O ; > 158,52 186,52 O ; > 208,52 236,52 O ; t 47 28 "P(0)" 13 D ; t 97 28 "P(1)" 13 D ; t 147 28 "P(2)" 13 D ; t 197 28 "P(3)" 13 D ; t 247 28 "P(4)" 13 D ; t 292 80 "…" 22 D | Flèche rouge : on pousse le premier domino (initialisation). Flèches orange : chacun fait tomber le suivant (hérédité).

## Une rédaction qui ne bouge jamais
1. **Énoncer** P(n), en toutes lettres.
2. **Initialisation** : vérifier P au premier rang.
3. **Hérédité** : « Soit n un entier tel que P(n) est vraie. Montrons P(n + 1). »
4. **Conclusion** : « P est vraie au premier rang et héréditaire, donc vraie pour tout n. »

::: u₀ = 5 et u_(n+1) = 3u_n − 4. Montrer que u_n = 2 + 3^(n+1)
? Rédige.
P(n) : « u_n = 2 + 3^(n+1) »
Initialisation : 2 + 3¹ = 5 = u₀
Hérédité : u_(n+1) = 3(2 + 3^(n+1)) − 4
u_(n+1) = 6 + 3^(n+2) − 4 = 2 + 3^(n+2) : c’est P(n + 1)
= P(n) est vraie pour tout entier n
:::

Écris au brouillon ce que tu **veux** obtenir, P(n + 1), avant de commencer le calcul. Tu sauras où aller.

## Les deux moitiés sont indispensables
« 10ⁿ + 1 est divisible par 9 » : supposons-le vrai au rang n, alors 10^(n+1) + 1 = 10(10ⁿ + 1) − 9 l’est aussi. L’hérédité marche ! Pourtant, 10⁰ + 1 = 2 : aucun domino ne tombe jamais. Sans initialisation, on « prouve » des choses fausses.

## Encadrer et étudier les variations
Le modèle le plus fréquent au bac : u_(n+1) = f(u_n), avec f **croissante**.

::: u₀ = 1, u_(n+1) = √(u_n + 6). Montrer que 0 ≤ u_n ≤ u_(n+1) ≤ 3
? Hérédité.
Au rang 0 : u₁ = √7 ≈ 2,65, donc 0 ≤ 1 ≤ √7 ≤ 3
On suppose 0 ≤ u_n ≤ u_(n+1) ≤ 3
On ajoute 6 : 6 ≤ u_n + 6 ≤ u_(n+1) + 6 ≤ 9
La racine est croissante : √6 ≤ u_(n+1) ≤ u_(n+2) ≤ 3
= La suite est croissante et majorée par 3
:::

D’un seul coup : croissance **et** majoration. Le chapitre suivant en déduira la convergence.

## L’inégalité de Bernoulli
Pour a > 0 : (1 + a)ⁿ ≥ 1 + na. Hérédité : (1 + a)^(n+1) ≥ (1 + na)(1 + a) = 1 + (n + 1)a + na² ≥ 1 + (n + 1)a. Cette démonstration est au programme, car elle sert à prouver que qⁿ tend vers +∞ quand q > 1.

## Fautes de rédaction sanctionnées
- « Supposons P(n) vraie **pour tout n** » : c’est supposer la conclusion.
- Utiliser P(n + 1) pour la démontrer.
- Écrire « P(n) = 2 + 3ⁿ » : P(n) est une phrase, pas un nombre.
- Oublier de dire où l’hypothèse de récurrence intervient.

## Quand ne pas l’utiliser
Pour montrer que n² + n est pair, une ligne suffit : n(n + 1). La récurrence est un outil, pas un réflexe. Elle prouve une formule que l’on a déjà **devinée** ; elle ne la trouve pas.

## Les tours de Hanoï
Trois tiges, des disques de tailles différentes, un seul déplacement à la fois, jamais un grand sur un petit. Joue avec des pièces de monnaie : 1 disque, 1 coup ; 2 disques, 3 coups ; 3 disques, 7 coups. Conjecture : 2ⁿ − 1. Explique l’hérédité avec les mains : déplacer n disques, puis le plus grand, puis de nouveau les n disques. Donc h_(n+1) = 2h_n + 1. Avec 64 disques et un coup par seconde, il faudrait plus de 500 milliards d’années.
