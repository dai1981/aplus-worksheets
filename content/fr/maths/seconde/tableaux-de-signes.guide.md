## Une carte du positif et du négatif
Résoudre (x − 1)(x + 3) < 0, c’est savoir où ce produit est négatif. Inutile de développer. On étudie chaque facteur, puis on applique la règle des signes, zone par zone.

!fn -5 4 -6 8 1 2 (x-1)*(x+3) .A,-3,0 .B,1,0 | La courbe est sous l’axe entre −3 et 1 : le produit y est négatif.

## Signe de ax + b
::: −2x + 6
? Étudie son signe.
Il s’annule pour x = 3
a = −2 est négatif : la fonction décroît
Donc positive **avant** 3, négative après
= + sur ]−∞ ; 3[ et − sur ]3 ; +∞[
:::

Ne récite pas « signe de a à droite » sans image : pense à une droite qui monte ou qui descend.

## Construire le tableau
!draw 340 190 ; r 10 10 320 170 #ffffff ; - 90,10 90,180 D 2 ; - 10,50 330,50 D 2 ; - 10,92 330,92 D 1.4 ; - 10,134 330,134 D 2 ; - 170,50 170,180 #999999 1.4 ; - 250,50 250,180 #999999 1.4 ; t 50 36 "x" 16 D ; t 106 36 "−∞" 15 D ; t 170 36 "−3" 15 D ; t 250 36 "1" 15 D ; t 314 36 "+∞" 15 D ; t 50 77 "x − 1" 15 B ; t 50 119 "x + 3" 15 G ; t 50 163 "produit" 15 O ; t 130 77 "−" 20 D ; t 210 77 "−" 20 D ; t 290 77 "+" 20 D ; t 130 119 "−" 20 D ; t 210 119 "+" 20 D ; t 290 119 "+" 20 D ; t 130 163 "+" 20 R ; t 210 163 "−" 20 R ; t 290 163 "+" 20 R ; t 250 77 "0" 15 B ; t 170 119 "0" 15 G ; t 170 163 "0" 15 O ; t 250 163 "0" 15 O | Une ligne par facteur, une ligne pour le produit. S = ]−3 ; 1[ pour « < 0 ».

1. Chercher les valeurs qui annulent chaque facteur.
2. Les ranger dans l’ordre **croissant** sur la première ligne.
3. Remplir ligne par ligne, puis colonne par colonne.
4. Lire la réponse, en soignant les crochets.

## Quotient : la double barre
::: {x − 3//x + 2} ≥ 0
? Résous.
Valeur interdite : −2 (double barre)
Le quotient a le signe du produit (x − 3)(x + 2)
Positif avant −2 et après 3
3 convient, −2 est exclu
= S = ]−∞ ; −2[ ∪ [3 ; +∞[
:::

## Se ramener à zéro
Pour {2x + 1//x − 1} > 1, surtout ne multiplie pas par x − 1 : tu ignores son signe. Soustrais 1 : {2x + 1 − (x − 1)//x − 1} > 0, soit {x + 2//x − 1} > 0. **Alors** tableau.

## x² ≤ 9 et x² > 2x
- x² − 9 ≤ 0, (x − 3)(x + 3) ≤ 0 : S = [−3 ; 3].
- x² − 2x > 0, x(x − 2) > 0 : S = ]−∞ ; 0[ ∪ ]2 ; +∞[.

Simplifier par x dans la seconde inéquation ferait perdre tous les négatifs.

## Un carré dans un produit
(x − 4)² est toujours positif ou nul. Dans (x − 4)²(x + 1) > 0, il ne change jamais le signe, mais il annule le produit en 4 : S = ]−1 ; 4[ ∪ ]4 ; +∞[. Oublier d’enlever 4 est subtil et fréquent.

## Contrôle en dix secondes
Choisis un nombre facile dans chaque zone. x = 0 dans (x − 1)(x + 3) : −3, négatif. Le tableau annonce −. Bien.

## Une activité rentable ?
Un club organise un tournoi. Recette : x participants à (30 − x) €, car le tarif baisse quand le nombre augmente. Coût fixe : 200 €. Bénéfice : x(30 − x) − 200 = −(x − 10)(x − 20). Développe pour vérifier, dresse le tableau de signes et conseille le club : combien de participants pour ne pas perdre d’argent ? Le tableau répond d’un seul coup d’œil, ce qu’une liste de calculs ne ferait pas.
