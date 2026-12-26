## Le problème des sachets
> 16 billes rouges et 24 billes bleues. Je veux des sachets tous identiques, sans reste. Combien de sachets au maximum ?

Le nombre de sachets doit diviser 16 **et** 24. Nous cherchons un **diviseur commun**.

| Diviseurs de 16 | Diviseurs de 24 |
| 1, 2, 4, 8, 16 | 1, 2, 3, 4, 6, 8, 12, 24 |

Communs : 1, 2, 4, 8. Le plus grand est 8. On fait 8 sachets de 2 rouges et 3 bleues.

::: Vérifier la réponse
? 8 sachets : le compte est-il bon ?
Rouges : 8 × 2 = 16
Bleues : 8 × 3 = 24
= Oui, et il ne reste rien
:::

## Le problème des deux phares
> Un phare s’allume toutes les 6 secondes, un autre toutes les 8 secondes. Ils viennent de s’allumer ensemble. Quand cela se reproduira-t-il ?

Cette fois, on cherche un **multiple commun**.

!line 0 48 2 6 12 18 24 30 36 42 48 | Les multiples de 6. Ceux de 8 sont 8, 16, 24, 32, 40, 48. Rendez-vous à 24, puis à 48.

Réponse : dans 24 secondes.

## Diviseur ou multiple : comment choisir ?
!flow Je partage, je coupe ; Diviseur | On découpe une quantité connue en parts égales.

!flow Je répète, j’attends ; Multiple | On ajoute toujours la même quantité jusqu’à une rencontre.

## Ce que tu dois savoir par cœur
Les critères pour 2, 5 et 10 (on regarde les unités). Pour les autres nombres, on utilise les tables ou une division : 15 076 est-il un multiple de 4 ? 15 076 ÷ 4 = 3 769, reste 0. Oui.

Et la « règle de 3 » où l’on additionne les chiffres ? Elle existe, mais elle s’apprend en 6ᵉ.

## Trouver tous les diviseurs
::: Les diviseurs de 28
? Quels sont-ils ?
1 × 28, 2 × 14, 4 × 7
3, 5 et 6 ne marchent pas
Après 7, on retrouve les mêmes paires
= 1, 2, 4, 7, 14, 28
:::

28 cache une surprise : 1 + 2 + 4 + 7 + 14 = 28. On dit que c’est un nombre **parfait**. Le plus petit est 6, car 1 + 2 + 3 = 6.

## Des nombres qui n’ont que deux diviseurs
Essaie de ranger 13 jetons en rectangle : seulement 1 × 13. Son seul rangement est une ligne. 2, 3, 5, 7, 11, 13, 17, 19… sont dans ce cas. Tu apprendras plus tard leur nom et leur importance.

## Utiliser un résultat connu
Si 12 est un diviseur d’un nombre, alors 2, 3, 4 et 6 le sont aussi : une boîte de 12 se partage toujours en paquets de 3. L’inverse n’est pas vrai : 18 est multiple de 2 et de 3, mais pas de 12.

## Le plan de table
Vous attendez 30 invités et 42 petits-fours. Peut-on faire des tables égales avec autant de petits-fours par personne ? L’enfant liste les diviseurs de 30, puis réfléchit. Changez les nombres jusqu’à ce que tout tombe juste : 36 invités et 72 petits-fours. Préparer une fête met en jeu diviseurs, partages et bon sens ; le programme limite d’ailleurs ces recherches à de petits nombres, justement pour que l’on raisonne au lieu de calculer longtemps.
