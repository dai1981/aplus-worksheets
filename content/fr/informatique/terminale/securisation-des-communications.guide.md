## Le cadenas ouvert de la poste

Tu veux recevoir un secret d’une inconnue, dans un pays où toutes les boîtes sont ouvertes au passage. Solution : tu lui envoies un **cadenas ouvert**, tu gardes la clé. Elle met son message dans une boîte, referme ton cadenas. Même elle ne peut plus l’ouvrir. Voilà le chiffrement asymétrique.

## Symétrique : une seule clé pour deux

La même clé ferme et ouvre. C’est rapide, même pour un film entier. Reste une question gênante : comment se mettre d’accord sur la clé sans qu’on l’entende ?

!bits 01101010 | Le message, un octet.

Avec un **xor**, on combine chaque bit du message à un bit de la clé. Appliquer deux fois la même clé redonne l’original.

```py
def chiffre(texte, cle):
    res = []
    for i in range(len(texte)):
        k = cle[i % len(cle)]
        x = ord(texte[i])
        res.append(x ^ ord(k))
    return res

c = chiffre("BAC", "K")
print(c)
k = ord("K")
print("".join(chr(x ^ k) for x in c))
---
[9, 10, 8]
BAC
```

::: Pourquoi cela revient-il ?
? Montrer que (m xor k) xor k redonne m, pour un bit.
Si k = 0, xor ne change rien, deux fois de suite.
Si k = 1, xor inverse le bit, puis l’inverse encore.
= Dans les deux cas, on retrouve m.
:::

## Une clé courte se trahit

César n’a que 25 décalages utiles. Même une substitution quelconque de l’alphabet cède à l’**analyse des fréquences** : en français, le E est la lettre la plus courante. Au 9e siècle, al-Kindi l’avait déjà décrite. La sécurité ne doit pas reposer sur le secret de la méthode, mais uniquement sur celui de la clé : c’est le principe de **Kerckhoffs**, énoncé en 1883.

## Asymétrique : deux clés liées

| Clé | Qui la connaît | Elle sert à |
| publique | tout le monde | chiffrer pour toi, vérifier ta signature |
| privée | toi seul | déchiffrer, signer |

::: Quelle clé prendre ?
? Alice écrit à Bob un message confidentiel. Quelle clé utilise-t-elle ? Et Bob pour lire ?
Seul Bob doit pouvoir lire.
Alice chiffre donc avec la clé **publique de Bob**.
Bob déchiffre avec sa clé privée.
= Aucune clé d’Alice n’intervient ici.
:::

RSA repose sur un fait simple : multiplier deux grands nombres premiers est facile, retrouver les deux facteurs est hors de portée des ordinateurs actuels quand le nombre a plusieurs centaines de chiffres.

## HTTPS : le meilleur des deux

L’asymétrique est lent. On l’utilise juste assez pour se mettre d’accord sur une clé symétrique, puis on passe au rapide.

1. Le navigateur contacte le serveur.
2. Le serveur envoie son **certificat**, qui contient sa clé publique.
3. Le navigateur vérifie le certificat.
4. Les deux établissent une clé de session commune.
5. Toute la suite est chiffrée avec cette clé.

Dans les versions récentes du protocole, l’étape 4 utilise un échange de type Diffie-Hellman, et la clé du serveur sert à **signer**. Le schéma simplifié du programme, où le navigateur chiffre une clé avec la clé publique, reste celui que l’on attend de toi.

## L’homme du milieu

Mallory intercepte le cadenas de Bob et envoie **le sien** à la place. Alice chiffre avec entrain… pour Mallory. Il lit, rechiffre avec le vrai cadenas de Bob, et personne ne s’en aperçoit.

La parade, c’est le certificat : une **autorité de certification** garantit que cette clé publique appartient bien à ce site. D’où l’alerte rouge de ton navigateur quand un certificat est périmé ou inconnu. Ne clique pas sur « continuer quand même » pour ta banque.

## Ce que HTTPS ne promet pas

- Que le site est honnête : un escroc peut obtenir un certificat pour **son** domaine.
- Que personne ne sait quel site tu visites : le nom du domaine peut rester visible.
- Que tes données sont bien gardées une fois arrivées.

## Deux cadenas et une boîte

Avec une boîte et deux cadenas différents, trouvez comment Alice peut envoyer un objet à Bob sans jamais partager de clé, et sans envoyer de cadenas ouvert. Indice : la boîte fait trois voyages. Alice met son cadenas, Bob ajoute le sien, Alice retire le sien, Bob retire le sien. Demandez ensuite : comment Alice sait-elle que le second cadenas est vraiment celui de Bob ? Vous revoilà devant le besoin d’un certificat.
