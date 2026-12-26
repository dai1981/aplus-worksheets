## Une coordonnée de plus, et des surprises
Dans le plan, deux droites non parallèles se coupent. Dans l’espace, non : l’arête du plafond et une arête du sol, perpendiculaire, ne se rencontrent jamais et ne sont pas parallèles.

!pic fr_espace | Un repère de l’espace : trois axes, trois coordonnées (x ; y ; z).

| Deux droites | Coplanaires ? | Points communs |
| sécantes | oui | un |
| parallèles | oui | aucun ou tous |
| ni l’un ni l’autre | non | aucun |

## Les vecteurs s’adaptent sans effort
§AB(x_B − x_A ; y_B − y_A ; z_B − z_A). Milieu, somme, produit par k : une ligne de plus, c’est tout. Mais le **déterminant** à deux coordonnées ne marche plus. Pour la colinéarité, cherche k.

::: §u(2 ; −1 ; 3) et §v(−4 ; 2 ; −6)
? Colinéaires ?
−4 = −2 × 2, 2 = −2 × (−1), −6 = −2 × 3
= Oui, §v = −2§u
:::

## Vecteurs coplanaires, base
Trois vecteurs sont **coplanaires** si l’un s’écrit avec les deux autres : §w = a§u + b§v. Trois vecteurs non coplanaires forment une **base** : tout vecteur de l’espace s’écrit alors d’une seule façon avec eux.

::: §u(1 ; 0 ; 2), §v(0 ; 1 ; −1), §w(2 ; 3 ; 1)
? Coplanaires ?
Première coordonnée : a = 2. Deuxième : b = 3
Troisième : 2a − b = 4 − 3 = 1
= Oui, §w = 2§u + 3§v
:::

Si la troisième équation avait échoué, ils auraient formé une base.

## Représentation paramétrique d’une droite
Un point A et un vecteur directeur §u : le paramètre t est comme une **heure**, le point avance.

> d : x = 1 + 2t ; y = −3 + t ; z = 4 − t, avec t réel

Lecture : A(1 ; −3 ; 4), à t = 0 ; §u(2 ; 1 ; −1), les coefficients de t. Une même droite a une infinité de représentations : on peut partir d’un autre point, à une autre vitesse.

::: M(5 ; −1 ; 2) est-il sur d ?
? Cherche t.
1 + 2t = 5 donne t = 2<!--wrong-->
y : −3 + 2 = −1, bon. z : 4 − 2 = 2, bon
= Oui, à t = 2
:::

Les **trois** équations doivent donner le même t.

## Position de deux droites
1. Vecteurs directeurs colinéaires ? Alors parallèles ou confondues.
2. Sinon, résous le système avec **deux lettres différentes**, t et s.
3. Une solution : sécantes. Aucune : non coplanaires.

::: d : (1 + t ; 2 − t ; t) et d′ : (3 + s ; 1 + s ; 2 + 2s)
? Se coupent-elles ?
1 + t = 3 + s et 2 − t = 1 + s
On additionne : 3 = 4 + 2s, s = −0,5, puis t = 1,5
Troisième coordonnée : 1,5 pour d, mais 1 pour d′. Différents
= Non : elles ne sont pas coplanaires
:::

Utiliser la même lettre pour les deux droites reviendrait à exiger que deux avions se croisent au même **instant**.

## Droite et plan
Une droite est parallèle à un plan si son vecteur directeur s’écrit avec deux vecteurs du plan. Sinon, elle le perce en un point.

Pour montrer que quatre points A, B, C, D sont coplanaires : §AD = a§AB + b§AC.

## Travailler dans un cube
Beaucoup de sujets de bac se placent dans un cube ABCDEFGH avec le repère (A ; §AB, §AD, §AE). Écris d’abord les **huit** sommets : B(1 ; 0 ; 0), G(1 ; 1 ; 1), H(0 ; 1 ; 1)… Dix lignes de préparation, et tout le reste devient du calcul.

## Pièges
- Point et vecteur se notent presque pareil ; leur rôle diffère.
- « x = 2 » est un plan, pas une droite.
- Sur un dessin en perspective, deux droites peuvent sembler se couper. Méfie-toi de tes yeux.

## Construis ta boîte à preuves
Prends une boîte à chaussures, deux pailles et de la ficelle. Tends la ficelle entre deux sommets opposés, pique une paille ailleurs. Mesure les coordonnées des extrémités, en centimètres, à partir d’un coin. Écris les deux représentations paramétriques et résous. Le calcul annonce-t-il un croisement ? Regarde dans la boîte sous plusieurs angles : d’un côté, les droites se croisent ; de l’autre, elles sont loin. Le calcul, lui, ne change pas d’avis.
