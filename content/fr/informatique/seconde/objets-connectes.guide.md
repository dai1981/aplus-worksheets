## L’ordinateur que l’on ne voit pas

Dans une voiture récente, des dizaines de microcontrôleurs surveillent les freins, le moteur, les airbags. On parle d’**informatique embarquée** : un programme enfermé dans un objet, qui dialogue avec le monde réel. Pas d’écran de veille ni de bouton Redémarrer : il doit fonctionner, tout de suite, toujours.

## La boucle qui ne finit jamais

Presque tous ces programmes ont la même forme.

```py
mesures = [18, 19, 21, 22, 20, 18]
chauffe = False
for t in mesures:
    if t < 19:
        chauffe = True
    elif t > 21:
        chauffe = False
    print(t, chauffe)
---
18 True
19 True
21 True
22 False
20 False
18 True
```

Ici, une liste remplace le vrai capteur. Regarde les lignes 20 et 21 : à 21 °C le chauffage est allumé, à 20 °C il est éteint ! L’état dépend aussi du **passé**, parce qu’entre 19 et 21, aucun test n’est vrai et *chauffe* garde sa valeur.

## Capteur, actionneur : pose la bonne question

L’information **entre**-t-elle dans le programme ? Capteur. L’énergie **sort**-elle vers le monde ? Actionneur.

| Objet | Capteurs | Actionneurs |
| ABS | vitesse des roues | valves de frein |
| drone | gyroscope, altimètre | hélices |
| sonnette vidéo | bouton, caméra | haut-parleur |

Un écran tactile compte deux fois : l’affichage agit, la dalle capte.

## L’ABS au ralenti

Freiner fort bloque les roues, et une roue bloquée glisse. Le calculateur compare en permanence la vitesse de la roue à celle de la voiture. Si la roue ralentit beaucoup trop, il relâche le frein un court instant, puis le resserre, plusieurs fois par seconde.

::: Le retard compte
? À 90 km/h, combien de mètres parcourt-on pendant 10 ms, le temps d’une décision ?
90 km/h, c’est 90 ÷ 3,6 = 25 m/s.
10 ms = 0,01 s.
25 × 0,01 = 0,25 m.
= 25 cm. À 1 seconde de réaction, ce seraient 25 mètres.
:::

Un programme juste mais trop lent serait dangereux. C’est ce qu’on appelle une contrainte de **temps réel**.

## L’interface homme-machine

Un bouton, une voix, un geste, une vibration : l’**IHM** est la façon dont nous parlons à l’objet. Une bonne interface montre l’état actuel. Un four qui bipe sans dire pourquoi oblige à deviner. Pour la tester, observe quelqu’un qui découvre l’objet, sans l’aider, et note où il hésite.

## Pourquoi le connecter ?

La connexion ajoute la commande à distance, les mises à jour, les statistiques. Elle ajoute aussi une porte d’entrée.

- Un mot de passe d’usine laissé tel quel.
- Un fabricant qui cesse les mises à jour.
- Des données de santé ou d’horaires envoyées loin de chez toi.

En 2016, le réseau de machines piratées **Mirai**, composé surtout de caméras et de routeurs mal protégés, a servi à rendre de grands sites inaccessibles. Leurs propriétaires n’avaient rien remarqué.

## Qui est responsable ?

Une voiture autonome doit choisir en une fraction de seconde. Si elle se trompe, faut-il se tourner vers le conducteur, le constructeur, l’auteur du programme, le gestionnaire de la route ? Le débat du chapitre n’a pas de réponse unique : on attend de toi des arguments, des exemples, et l’envie d’écouter l’avis contraire.

## Un objet pour le lycée

Choisis un problème réel : le bruit au CDI, les vélos volés, les plantes du hall. Décris ton objet en cinq lignes : grandeur mesurée, seuils, action, message à l’utilisateur, données gardées. Puis écris la règle avec **if / elif / else** et vérifie-la avec six mesures inventées, dont deux exactement sur les seuils. Une carte micro:bit suffit ensuite pour en faire un prototype.
