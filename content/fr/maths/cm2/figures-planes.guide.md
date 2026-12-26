## Prouver avec des mots
Au CM2, on ne dit plus « ça se voit ». On dit : « **Je sais que** les quatre côtés sont égaux et qu’il y a un angle droit, **donc** c’est un carré. »

!flow Ce que je lis sur le codage ; Une propriété ; Ma conclusion | Trois morceaux pour une phrase solide.

## Les triangles ont deux cartes d’identité
Une pour les côtés, une pour les angles. Un triangle peut avoir les deux : **rectangle et isocèle**, comme la moitié d’un carré coupé en diagonale.

| | 2 côtés égaux | 3 côtés égaux |
| Nom | isocèle | équilatéral |
| Angles | 2 angles égaux | 3 angles égaux |
| Axes | 1 | 3 |

Un triangle équilatéral peut-il être rectangle ? Non, car ses trois angles sont égaux et il n’y a pas la place pour trois angles droits.

## Un nouveau quadrilatère : le trapèze
!poly 0,3;1,0;4,0;6,3=trapèze 8,3;8,0;10,0;12,3=trapèze_rectangle | Deux côtés parallèles suffisent. Le second a aussi deux angles droits.

Le trapèze a deux côtés **parallèles**. On le voit dans les abat-jour, les sacs à main, certaines tables d’école qui se mettent en hexagone.

## Trier en posant des questions
::: Quelle est cette figure ?
? 4 côtés. Les diagonales ont la même longueur, mais ne sont pas perpendiculaires. Il y a 4 angles droits.
4 angles droits : rectangle ou carré
Diagonales non perpendiculaires : ce n’est pas un carré
= Un rectangle non carré
:::

## Perpendiculaire à une perpendiculaire
Trace une droite (d). Trace deux droites perpendiculaires à (d). Que remarques-tu ? Ces deux droites sont **parallèles** entre elles, comme deux barreaux d’échelle. C’est une façon sûre de tracer des parallèles.

!draw 320 140 ; - 20,110 300,110 D 3 ; - 100,15 100,130 B 3 ; - 220,15 220,130 B 3 ; r 100 97 13 13 none 0 ; r 220 97 13 13 none 0 ; t 290 130 "(d)" 15 D | Deux perpendiculaires à la même droite sont parallèles.

## Le cercle comme réponse à une question
« Trouve tous les points à 3 cm de A et à 4 cm de B. » Trace le cercle de centre A, rayon 3 cm. Trace celui de centre B, rayon 4 cm. Les points cherchés sont aux **croisements** : deux points, un seul, ou aucun si A et B sont trop loin.

C’est exactement ce qu’on fait pour construire un triangle au compas. Et cela explique pourquoi un triangle de côtés 2 cm, 3 cm et 8 cm n’existe pas : les arcs ne se touchent jamais.

## Lire un programme de construction
1. Trace un segment [AB] de 6 cm.
2. Place son milieu O.
3. Trace le cercle de centre O qui passe par A.
4. Place un point C sur le cercle et trace le triangle ABC.

Essaie avec trois points C différents et vérifie l’angle en C avec l’équerre. Il est toujours droit ! Tu viens de découvrir une propriété que l’on démontrera au collège.

## Écrire son propre programme
Un bon programme donne un ordre par ligne, nomme chaque point et précise les longueurs. L’enfant invente une figure avec un losange et deux cercles, écrit les étapes, puis vous les suivez **à la lettre**. S’il manque une information, arrêtez-vous et attendez. C’est amusant, un peu cruel, et très efficace pour apprendre la précision qu’attend la 6ᵉ.
