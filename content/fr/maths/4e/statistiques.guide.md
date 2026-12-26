## Trois résumés, trois questions
| Indicateur | Question |
| moyenne | combien chacun, si l’on partageait ? |
| médiane | quelle valeur coupe le groupe en deux ? |
| étendue | quel écart entre les extrêmes ? |

Les deux premiers indiquent une **position**, le troisième une **dispersion**.

## La médiane, pas à pas
!draw 330 100 ; t 30 40 "2" 17 D ; t 75 40 "7" 17 D ; t 120 40 "11" 17 D ; r 146 20 38 30 Y 6 ; t 165 40 "14" 17 D ; t 210 40 "16" 17 D ; t 255 40 "18" 17 D ; t 300 40 "20" 17 D ; - 20,62 130,62 B 3 ; - 200,62 310,62 O 3 ; t 75 84 "3 valeurs" 14 B ; t 255 84 "3 valeurs" 14 O | Sept valeurs **rangées** : la quatrième est la médiane.

::: 10 valeurs : 2 ; 7 ; 11 ; 11 ; 14 ; 16 ; 18 ; 19 ; 19 ; 20
? Médiane ?
Nombre pair : il y a deux valeurs centrales, la 5ᵉ et la 6ᵉ
(14 + 16) ÷ 2
= 15
:::

Interprétation à écrire : « Au moins la moitié des valeurs sont inférieures ou égales à 15, et au moins la moitié sont supérieures ou égales à 15. »

## Avec un tableau d’effectifs
| Note | 7 | 9 | 12 | 13 |
| Effectif | 2 | 6 | 8 | 4 |
| Cumul | 2 | 8 | 16 | 20 |

20 notes : on cherche la 10ᵉ et la 11ᵉ. Le cumul passe de 8 à 16 sur la note 12, donc toutes deux valent 12. La médiane est 12. Prendre le milieu de 7, 9, 12, 13 serait oublier les effectifs.

## Moyenne pondérée
::: 18 (coefficient 1), 14 (coefficient 2), 18 (coefficient 2)
? Moyenne ?
18 × 1 + 14 × 2 + 18 × 2 = 82
Somme des coefficients : 5
82 ÷ 5
= 16,4
:::

On divise par la somme des **coefficients**, pas par le nombre de notes.

## L’intrus qui change tout
Salaires de cinq employés : 1 500, 1 600, 1 700, 1 800, 1 900 €. Moyenne 1 700, médiane 1 700. Le patron, à 12 000 €, entre dans la liste. Moyenne : environ 3 417 €. Médiane : 1 750 €. La médiane résiste, la moyenne s’envole. Le programme de 4ᵉ insiste sur cette différence.

## Lire un écart
En France, on parle souvent du salaire moyen et du salaire médian. Le premier est nettement plus élevé. Conclusion : quelques salaires très hauts tirent la moyenne. Un écart entre moyenne et médiane est une **information**, pas une erreur.

## Même moyenne, étendues différentes
Température à Brest et à Strasbourg sur une année : moyennes voisines, mais l’étendue est bien plus grande à Strasbourg. Pour choisir une valise, l’étendue est plus utile.

## Au tableur
`=MOYENNE(A1:A30)`, `=MEDIANE(A1:A30)`, `=MAX(A1:A30)-MIN(A1:A30)`. Change une seule valeur et observe laquelle des trois réagit le plus.

## Le tour du quartier en baskets
Demande la pointure à une quinzaine de personnes d’âges variés. Calcule moyenne, médiane, étendue. Si tu étais vendeur, laquelle t’aiderait à commander ? Aucune des trois, peut-être : tu voudrais la pointure la plus **fréquente**. Apprendre les statistiques, c’est aussi reconnaître quand un indicateur ne répond pas à la question posée.
