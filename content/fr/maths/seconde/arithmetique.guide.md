## Traduire en lettres pour prouver
En seconde, vérifier dix exemples ne suffit plus. Il faut une écriture qui représente **tous** les entiers d’un certain type.

| Phrase | Écriture (k entier) |
| n est pair | n = 2k |
| n est impair | n = 2k + 1 |
| n est multiple de 7 | n = 7k |
| le suivant de n | n + 1 |

« 7 divise 91 », « 91 est un multiple de 7 », « 91 = 7 × 13 » : trois façons de dire la même chose.

## Deux démonstrations à savoir refaire
::: La somme de deux multiples de a est un multiple de a
? Démontre.
Soit m et n deux multiples de a : m = ak et n = ak′, avec k et k′ entiers
m + n = ak + ak′ = a(k + k′)
k + k′ est un entier
= m + n est un multiple de a
:::

::: Le carré d’un nombre impair est impair
? Démontre.
n = 2k + 1
n² = 4k² + 4k + 1 = 2(2k² + 2k) + 1
2k² + 2k est un entier
= n² est impair
:::

La phrase « … est un entier » n’est pas décorative : c’est elle qui termine la preuve.

Remarque le choix des lettres : k et k′. Prendre deux fois k reviendrait à supposer m = n.

## Reconnaître un nombre premier
Un nombre premier a exactement deux diviseurs. Pour tester n, on cherche un diviseur premier p tel que p² ≤ n. Si aucun ne convient, n est premier.

::: 221 est-il premier ?
? 15² = 225, donc on s’arrête à 13.
Ni 2, ni 3, ni 5, ni 7, ni 11
221 = 13 × 17
= Non
:::

Pourquoi s’arrêter à la racine carrée ? Si n = a × b avec a ≤ b, alors a² ≤ n. Un petit diviseur existe toujours s’il y en a un grand.

## Décomposer et utiliser
360 = 2³ × 3² × 5 et 84 = 2² × 3 × 7. Le plus grand diviseur commun est 2² × 3 = 12. La fraction {84/360} vaut {7/30}.

Une fraction irréductible est un nombre **décimal** exactement quand son dénominateur n’a que des 2 et des 5 : {7/40} oui, {7/30} non.

## Raisonner par disjonction de cas
« n(n + 1) est toujours pair. » Si n est pair, c’est fini. Si n est impair, n + 1 est pair. Dans les **deux** cas, le produit contient un facteur pair. On a couvert tous les entiers.

## En Python
```py n
def est_premier(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True

print(est_premier(221), est_premier(223))
---
False True
```

`n % d` donne le reste de la division euclidienne. La condition `d * d <= n` est exactement le théorème ci-dessus.

## Pièges de copie
- 1 n’est pas premier.
- Une réciproque se vérifie : « si 6 divise n, alors 3 divise n » est vrai, l’inverse est faux (n = 9).
- « n² pair, donc n pair » est vrai ; prouve-le par **contraposée**, avec la deuxième démonstration.

## Un mystère encore ouvert
Tout nombre pair supérieur à 2 semble être la somme de deux nombres premiers : 10 = 3 + 7, 28 = 5 + 23. Écris un programme qui cherche une décomposition pour chaque pair jusqu’à 1 000. Il en trouvera toujours une. Pourtant, personne n’a **démontré** la conjecture de Goldbach depuis 1742. Tu tiens là la plus belle illustration de la différence entre vérifier et prouver.
