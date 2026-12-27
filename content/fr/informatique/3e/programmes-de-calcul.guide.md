## Le même exercice, trois écritures

Au brevet, un programme de calcul peut arriver sous trois costumes : une liste de phrases, un script Scratch, une expression avec x. Savoir passer de l’un à l’autre, c’est souvent la moitié des points.

| Phrase | Script | Avec x |
| choisir un nombre | mettre x à réponse | x |
| le doubler | mettre y à 2 * x | 2x |
| ajouter 7 | ajouter 7 à y | 2x + 7 |

!flow choisir x ; × 2 ; + 7 | On lit la chaîne de gauche à droite.

## Descendre la chaîne

::: Avec un nombre négatif
? Choisir −4. Le doubler. Ajouter 7. Quel résultat ?
Le double de −4 est −8.
−8 + 7 = −1.
= −1
:::

Écris chaque étape sur sa propre ligne. La faute la plus fréquente est la « fausse chaîne d’égalités », du type 5 × 2 = 10 + 7 = 17. <!--wrong-->

Le début, 5 × 2, n’est pas égal à 17. Deux lignes valent mieux qu’une.

## Remonter la chaîne

Pour retrouver le nombre de départ, inverse **les opérations et l’ordre**. On enlève d’abord les chaussures, puis les chaussettes.

::: Quel nombre au départ ?
? Doubler, puis ajouter 7. On a obtenu 31.
On défait l’ajout : 31 − 7 = 24.
On défait le double : 24 ÷ 2 = 12.
Vérification : 12 × 2 = 24, puis 24 + 7 = 31.
= On avait choisi 12.
:::

Cela revient à résoudre l’équation 2x + 7 = 31.

## Quand x revient deux fois

« Choisir un nombre, lui ajouter 5, multiplier le résultat **par le nombre de départ**. » La remontée ne marche plus, car x sert deux fois. En Scratch, il faut **deux variables** : si l’on écrase x à la première étape, on perd le nombre de départ.

```blocks
demander Un nombre ? et attendre
mettre x à réponse
mettre y à x + 5
mettre y à y * x
dire y
| x garde le nombre de départ, y reçoit les résultats successifs.
```

L’expression est x(x + 5) = x² + 5x. Avec x = 3 : 3 × 8 = 24, et 9 + 15 = 24. Les deux formes donnent bien la même chose.

## Deux programmes, un duel

::: Pour quel nombre sont-ils à égalité ?
? A : multiplier par 5, soustraire 6. B : multiplier par 2, ajouter 9.
On écrit 5x − 6 = 2x + 9.
On regroupe : 3x = 15.
On divise : x = 5.
Vérification : 25 − 6 = 19 et 10 + 9 = 19.
= Les deux programmes donnent 19 pour x = 5.
:::

Un tableur donne la même réponse en deux colonnes : il suffit de repérer la ligne où elles se croisent. Mais si la solution est 2,37, le tableur risque de la manquer.

## Prouver, pas seulement constater

« Choisir un nombre, ajouter 3, multiplier par 2, soustraire le double du nombre de départ. » On essaie 1, puis 10, puis −4 : toujours 6. Trois exemples ne prouvent rien. Le calcul littéral, si : 2(x + 3) − 2x = 2x + 6 − 2x = 6.

À l’inverse, **un seul contre-exemple** suffit pour dire « c’est faux ».

## Relire comme un correcteur

- Le bloc utilise-t-il x, ou l’ancienne réponse ?
- Y a-t-il des parenthèses à ajouter ? « Ajouter 3 puis doubler » s’écrit 2(x + 3), pas 2x + 3.
- La question demande-t-elle le résultat, ou le nombre choisi ?

## Le tour du devin

Demande à quelqu’un : « Pense à un nombre. Ajoute 8. Double. Enlève 6. Divise par 2. Enlève ton nombre de départ. » Annonce : « Il te reste 5 ! » Puis montre pourquoi, ligne par ligne, avec x. Ensuite, inventez votre propre tour. La règle : faire disparaître x au bon moment.
