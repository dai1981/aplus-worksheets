## Quatre milliards d’années dans un grain de sable
En Australie, un minuscule **zircon** a été daté de 4,4 milliards d’années. Il est plus vieux que toutes les roches connues ! Comment un grain peut-il être plus âgé que la roche qui le contient ? La réponse résume tout le chapitre.

## Relatif : mettre dans l’ordre
| Principe | Ce qu’il dit |
| superposition | dessus = plus récent |
| recoupement | ce qui coupe est plus récent |
| inclusion | l’objet inclus est plus **ancien** |
| identité paléontologique | mêmes fossiles stratigraphiques, même âge |

!draw 360 200 ; r 20 120 320 60 #c9a27a+K ; p #e8d3a8+K 20,70 340,70 340,120 20,120 ; p #f0894a+K 150,180 174,180 186,70 160,70 ; r 20 34 320 36 #bcd9c2+K ; o 90 54 8 #f0894a+K ; o 212 56 8 #f0894a+K ; - 268,34 300,180 K 5 ; t 60 152 "A" 18 K ; t 60 98 "B" 18 K ; t 204 140 "granite G" 13 K ; t 40 54 "C" 18 K ; t 318 160 "F" 17 K | Coupe à interpréter : couches A, B, C, granite G, faille F.

::: Raconter la coupe
? Range A, B, C, G et F.
B est sur A : A puis B.
G recoupe A et B, mais s’arrête sous C ; C contient des galets de G.
F coupe tout.
= A, B, G, (érosion), C, F
:::

Un bon **fossile stratigraphique** : large répartition, abondant, et courte durée de vie de l’espèce. Un requin est mauvais, une ammonite excellente.

## Absolu : donner un âge
Un système se **ferme** (cristallisation, mort), puis l’isotope père se transforme à un rythme connu.

| Chronomètre | Demi-vie | Bon pour |
| ¹⁴C | 5 730 ans | jusqu’à 50 000 ans |
| K-Ar | 1,25 Ga | laves |
| Rb-Sr | 49 Ga | vieux granites |
| U-Pb | 0,7 et 4,5 Ga | zircons |

Règle de choix : l’âge attendu doit être compris entre un centième et dix fois la demi-vie, environ.

## Une droite qui donne l’heure : rubidium-strontium
On ne connaît ni la quantité initiale de ⁸⁷Rb, ni celle de ⁸⁷Sr. L’astuce : mesurer **plusieurs minéraux** d’une même roche. Les points s’alignent sur une **isochrone**, dont la pente a = e^(λt) − 1.

!fn 0 4 0.7 0.73 1 0.01 0.705+0.0043*x .m1,0.5,0.7072 .m2,1.8,0.7127 .m3,3.4,0.7196 | ⁸⁷Sr/⁸⁶Sr selon ⁸⁷Rb/⁸⁶Sr pour trois minéraux d’un granite. L’ordonnée à l’origine est le rapport initial.

::: Âge d’un granite breton
? a = 0,0043 et λ = 1,42 × 10⁻¹¹ par an. Âge ?
t = ln(a + 1) ÷ λ
ln 1,0043 ≈ 0,00429
0,00429 ÷ (1,42 × 10⁻¹¹) ≈ 3,02 × 10⁸
= environ 302 millions d’années : la fin du Carbonifère
:::

Plus la roche est vieille, plus la droite **se redresse**.

Le zircon combine deux horloges uranium-plomb. Si elles donnent le même âge, le point tombe sur la courbe **Concordia** : le système est resté fermé.

## Que date-t-on exactement ?
La **fermeture** : cristallisation d’un granite, refroidissement d’un minéral. On ne date pas un grès par ses zircons : ils sont plus vieux que lui. Revoilà l’énigme australienne.

## Combiner pour l’échelle des temps
Les coupures (étages, ères) sont définies par des crises et des faunes ; les laves intercalées fournissent les **âges**.

::: Encadrer une couche
? Un calcaire à ammonites est posé sur une lave de 165 Ma et recouvert par une cendre de 161 Ma. Âge du calcaire ?
Plus récent que 165, plus ancien que 161.
= Entre 165 et 161 millions d’années
:::

## Des cicatrices sur les continents
Une chaîne de montagnes ancienne laisse des **ophiolites** (morceaux d’océan) et des racines. En France : la chaîne **varisque** (300 Ma : Bretagne, Massif central, Vosges) et la chaîne **alpine** (moins de 60 Ma). Les continents se sont rassemblés (Pangée) puis dispersés : un **cycle orogénique**.

!steps Rifting : failles normales, fossé ; Océanisation : dorsale ; Subduction : l’océan se ferme ; Collision : montagnes | Le film complet, lu dans les roches des Alpes.

## Fautes fréquentes
- Dater un granite au carbone 14 : ni organique, ni assez jeune.
- « L’isochrone passe par l’origine. » Non.
- Mélanger Ma et Ga.
- Oublier de citer **le principe** qui justifie l’ordre.

## Carte de France sous les pieds
Sur *Géoportail* ou *InfoTerre*, affiche la carte géologique au 1/50 000 de ta commune. Relève la couleur, la notation, l’âge. Construis en cinq lignes l’histoire de ton sol : mer, désert, volcan ?
