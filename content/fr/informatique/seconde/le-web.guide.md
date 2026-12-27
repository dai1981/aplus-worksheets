## Trois inventions en une

Entre 1989 et 1991, au CERN, près de Genève, **Tim Berners-Lee** réunit trois idées pour que les physiciens partagent leurs documents :

- une **adresse** pour chaque ressource : l’URL ;
- un **langage** pour décrire la page : HTML ;
- un **protocole** pour la demander : HTTP.

Le CERN met ensuite cette technologie à la disposition de tous, gratuitement. Internet, lui, existait déjà depuis des années.

## Anatomie d’une URL

*https://www.musee.example/salles/monet.html?langue=fr*

| Morceau | Rôle |
| https | protocole, ici chiffré |
| www.musee.example | nom de domaine |
| /salles/monet.html | chemin sur le serveur |
| ?langue=fr | paramètre transmis |

Avant de cliquer, lis le domaine. Tout le reste peut être inventé par quelqu’un qui veut te tromper.

## Une page minuscule, mais complète

```html
<h1>Mes randonnées</h1>
<p>Le <a href="puy.html">puy de Dôme</a>
en novembre.</p>
<img src="puy.jpg" alt="Le volcan">
```

- Une balise **ouvrante** a presque toujours une **fermante**.
- href indique où mène le lien, src où se trouve l’image.
- alt décrit l’image pour les lecteurs d’écran : une page sans alt est muette pour une personne aveugle.

## La même page, habillée autrement

```text
h1 { color: darkgreen; }
p  { font-size: 18px; }
a  { color: orange; }
```

Une règle CSS se compose d’un **sélecteur** et, entre accolades, de propriétés avec leur valeur. Un seul fichier CSS peut habiller mille pages : on change *darkgreen* une fois, et tout le site suit.

::: Qui est responsable ?
? Le titre est trop petit. Le lien mène à une page introuvable. Dans quel fichier corriger ?
La taille est une question d’apparence : CSS.
La destination est dans l’attribut href : HTML.
= CSS pour le titre, HTML pour le lien.
:::

## La conversation client-serveur

!flow requête GET ; le serveur cherche ; réponse 200 ; affichage | Le navigateur pose une question, le serveur répond, puis chaque image déclenche une nouvelle requête.

La réponse commence par un code : **200** tout va bien, **301** la page a déménagé, **404** elle est introuvable, **500** le serveur a eu un problème. Le 404 est *ta* demande ou un lien mort ; le 500 n’est pas ta faute.

## Comment un moteur classe-t-il ?

Des robots suivent les liens et recopient les mots dans un **index**. Vient ensuite le classement. L’idée fondatrice de PageRank : un lien est un vote, et le vote d’une page elle-même très citée compte davantage.

::: Un mini-Web
? A pointe vers B et C. B pointe vers C. C pointe vers A. Quelle page est la plus citée ?
A reçoit un lien, venu de C.
B reçoit un lien, venu de A.
C reçoit deux liens, venus de A et de B.
= C est en tête.
:::

La popularité n’est pas la vérité, et le classement tient aussi compte de ta langue, de ta position, de ton historique.

## Cookies : la mémoire du Web

HTTP oublie tout entre deux requêtes. Un **cookie** est un petit texte que le site dépose dans ton navigateur pour te reconnaître : utile pour garder un panier. Le cookie **tiers**, déposé par une régie publicitaire présente sur de nombreux sites, permet de suivre ta navigation. En Europe, tu dois pouvoir refuser aussi facilement qu’accepter.

## Ouvre le capot

Sur n’importe quelle page, fais un clic droit puis *Inspecter*. Double-clique sur le titre et change-le. Rassure-toi : tu modifies seulement ta copie. Cette expérience a une leçon sérieuse : une capture d’écran d’un site ne prouve rien, puisqu’on peut lui faire dire n’importe quoi en dix secondes.
