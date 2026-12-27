## De Chalon-sur-Saône au capteur

Vers 1827, **Nicéphore Niépce** obtient, près de Chalon-sur-Saône, la plus ancienne photographie d’après nature conservée. La pose dure des heures, peut-être des jours. En 1975, le premier appareil numérique produit une image de 0,01 mégapixel. La lumière tombe toujours sur une surface sensible ; seulement, cette surface **compte**.

## Un damier de filtres

Un capteur est une grille de **photosites**. Chacun mesure une quantité de lumière, sans connaître la couleur. On pose donc devant chacun un filtre rouge, vert ou bleu.

!pixel GRGRGR BGBGBG GRGRGR BGBGBG | La matrice de Bayer : deux verts pour un rouge et un bleu, car notre œil est plus sensible au vert.

Chaque photosite ignore deux couleurs sur trois. Un algorithme, le **dématriçage**, les devine à partir des voisins. Même la photo « non retouchée » est donc déjà calculée.

## Nommer une couleur

Un pixel est décrit par trois nombres de 0 à 255.

| Code (R, V, B) | Couleur |
| (0, 0, 0) | noir |
| (255, 255, 255) | blanc |
| (120, 120, 120) | gris |
| (255, 255, 0) | jaune |

Le jaune surprend ceux qui pensent à la peinture. Ici on ajoute des **lumières** : rouge et vert ensemble donnent du jaune, et les trois à fond donnent du blanc.

::: Passer en gris
? Un pixel vaut (90, 150, 30). Quel gris obtient-on avec la moyenne simple ?
Somme : 90 + 150 + 30 = 270.
Moyenne : 270 ÷ 3 = 90.
= (90, 90, 90)
:::

Dans la pratique, on donne un poids plus fort au vert, pour que l’image grise paraisse plus naturelle.

## Un filtre, c’est une boucle

```py
image = [[10, 200], [90, 255]]
negatif = []
for ligne in image:
    nouvelle = []
    for p in ligne:
        nouvelle.append(255 - p)
    negatif.append(nouvelle)
print(negatif)
---
[[245, 55], [165, 0]]
```

Le programme visite chaque pixel et applique le même calcul. Un filtre d’application fait la même chose, sur des millions de pixels.

## Définition, résolution, taille

- La **définition** est un nombre de pixels : 4 000 × 3 000, soit 12 mégapixels.
- La **résolution** est une densité : pixels par pouce, quand on imprime ou que l’on affiche.

::: Imprimer une affiche
? On imprime une image de 3 000 pixels de large à 150 pixels par pouce. Quelle largeur, avec 1 pouce = 2,54 cm ?
3 000 ÷ 150 = 20 pouces.
20 × 2,54 = 50,8 cm.
= Environ 51 cm de large.
:::

À 300 pixels par pouce, la même photo ne ferait plus que la moitié : 25,4 cm. L’image n’a pas changé, seul l’espacement des pixels a changé.

## Compresser : avec ou sans perte

Un fichier **brut** garde tout et pèse lourd. Le **JPEG** jette des nuances que l’œil distingue mal : très efficace pour une photo, laid pour un texte, qui se borde de petites taches. Le **PNG** ne perd rien et convient aux schémas. Réenregistrer dix fois un JPEG l’abîme un peu plus à chaque fois.

## Ce que la photo raconte en cachette

Les métadonnées **EXIF** peuvent contenir la date, le modèle de l’appareil, les réglages, et parfois la position GPS. Avant de publier la photo d’un vélo à vendre prise dans ta cour, vérifie que la position n’y est pas. Beaucoup de réseaux sociaux effacent ces données à l’affichage, mais un fichier envoyé par courriel les garde.

## Voir n’est plus croire

Ton téléphone assemble plusieurs clichés, éclaircit les visages, lisse le ciel. D’autres outils fabriquent une scène entière. Trois questions devant une image frappante : d’où vient-elle, qui l’a publiée en premier, que montrent les photos prises du même endroit ?

## Pixel par pixel

Sur du papier quadrillé, dessine une icône de 12 × 12 cases avec quatre couleurs au plus. Numérote les couleurs de 0 à 3 et écris le tableau de nombres. Deux bits par pixel suffisent : 144 × 2 = 288 bits, donc 36 octets. Donne seulement les nombres à quelqu’un : retrouvera-t-il ton dessin ? Puis demande-lui de réaliser la version « miroir » en lisant chaque ligne à l’envers.
