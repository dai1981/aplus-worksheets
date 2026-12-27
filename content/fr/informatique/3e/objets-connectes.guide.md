## Un volet qui réfléchit

Il fait 31 °C, le soleil tape sur la vitre, le volet descend tout seul. Trois questions dévoilent n’importe quel objet automatique : que **mesure**-t-il, que **décide**-t-il, que **fait**-il ?

!flow lumière et chaleur ; carte programmée ; moteur du volet | Acquérir, traiter, agir.

## Deux chaînes, pas une

En technologie, tu distingues la chaîne d’**information** et la chaîne d’**énergie**. La première transporte des messages, la seconde transporte de quoi faire l’effort.

| Fonction | Dans le volet |
| acquérir | capteur de lumière |
| traiter | microcontrôleur |
| communiquer | module radio |
| alimenter, distribuer | secteur, relais |
| convertir | moteur |
| transmettre | axe et tablier |

Le microcontrôleur ne fait pas tourner le moteur avec son propre courant : il commande un **relais**, comme un doigt appuie sur un interrupteur.

## Du monde réel au nombre

Un capteur de température donne une tension qui varie de façon continue : c’est un signal **analogique**. L’ordinateur veut des nombres. Un convertisseur mesure la tension à intervalles réguliers et la remplace par un entier.

::: Sur 10 bits
? Une carte convertit une tension de 0 à 5 V en un entier de 0 à 1 023. Que vaut environ la tension si l’on lit 512 ?
512 est à peu près la moitié de 1 023.
La moitié de 5 V est 2,5 V.
= Environ 2,5 V.
:::

Un bouton, lui, ne connaît que deux états : c’est un capteur **logique**.

## Écrire la décision

```blocks
répéter indéfiniment
  mettre lum à lire capteur de lumière
  si (lum > 700) et (temp > 26) alors
    descendre le volet
  sinon
    si lum < 200 alors
      monter le volet
  attendre 60 secondes
| Deux seuils différents : entre 200 et 700, le volet ne bouge pas.
```

Pourquoi deux seuils ? Avec un seul, un nuage qui passe ferait monter et descendre le volet sans arrêt. Cet écart s’appelle l’**hystérésis**, et ton radiateur l’utilise aussi.

## Connecté à quoi ?

- **Bluetooth** : quelques mètres, une montre et un téléphone.
- **Wi-Fi** : toute la maison, mais gourmand en énergie.
- **Réseaux à longue portée** : quelques octets, plusieurs kilomètres, une pile pendant des années. Idéal pour un compteur d’eau.

Un objet **automatique** n’est pas forcément **connecté**. Le détecteur de lumière d’un lampadaire marche sans aucun réseau.

## Vérifier avant de fabriquer

Pour chaque règle, imagine un tableau d’essais, avec les valeurs limites.

| Lumière | Température | Volet attendu |
| 900 | 30 | descend |
| 900 | 20 | ne bouge pas |
| 100 | 30 | monte |

Puis simule, et enfin teste l’objet réel. Une différence entre les trois ? Le programme peut être juste et le capteur mal placé, derrière un rideau par exemple.

## Ce que l’objet sait de toi

Un compteur, une serrure ou une enceinte finissent par connaître tes horaires. Avant l’achat, on se demande :

1. Les données restent-elles dans la maison ou partent-elles sur un serveur ?
2. L’objet fonctionne-t-il encore si le fabricant ferme son service ?
3. Peut-on changer le mot de passe d’usine ?

Une caméra dont le mot de passe est resté « admin » est une fenêtre ouverte sur ta chambre.

## Concours d’inventions utiles

Cherche un petit agacement du quotidien : la plante oubliée, la lumière restée allumée au garage, le facteur que l’on n’entend pas. Propose un objet avec un capteur, une décision, un actionneur. Fais le schéma des deux chaînes, écris la règle avec un **si**, puis réponds à la question la plus difficile : un simple papier collé sur la porte ne ferait-il pas aussi bien ?
