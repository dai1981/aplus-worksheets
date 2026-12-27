## Une page qui réagit

En seconde, la page était une affiche. En première, elle devient un guichet : tu cliques, tu écris, elle répond. Trois langages se partagent le travail.

| Langage | Sa question |
| HTML | qu’y a-t-il sur la page ? |
| CSS | à quoi cela ressemble-t-il ? |
| JavaScript | que se passe-t-il quand… ? |

## Un bouton, un événement

```html
<button id="plus">Ajouter</button>
<p>Total : <span id="n">0</span></p>
<script>
let n = 0;
let b = document.getElementById("plus");
b.addEventListener("click", function () {
  n = n + 1;
  let z = document.getElementById("n");
  z.textContent = n;
});
</script>
```

Lis-le comme une phrase : « sur ce bouton, quand il y a un clic, exécute cette fonction ». La fonction n’est pas exécutée au chargement ; elle attend. C’est la **programmation événementielle**.

En NSI, tu dois savoir **analyser et modifier** un tel code, pas devenir expert en JavaScript.

## Qui calcule, et où ?

!flow navigateur : HTML, CSS, JavaScript ; requête HTTP ; serveur : Python ou PHP ; page renvoyée | Le clic du compteur reste à gauche, l’inscription à un club passe par la droite.

- Compter des clics, ouvrir un menu : côté **client**, sans réseau.
- Vérifier un mot de passe, enregistrer une commande : côté **serveur**.

Pourquoi pas tout chez le client ? Parce que l’utilisateur peut lire et modifier le JavaScript de sa page. Un contrôle fait dans le navigateur est un confort, jamais une protection.

## Le formulaire, pièce par pièce

```html
<form action="/recherche" method="get">
  <input type="text" name="q">
  <input type="number" name="page" value="1">
  <input type="submit" value="Chercher">
</form>
```

- **action** : à qui envoyer.
- **method** : comment.
- **name** : le nom du paramètre. Sans name, le champ n’est pas envoyé !

::: Prévoir l’URL
? On tape « tour eiffel » dans ce formulaire et l’on valide. Quelle URL apparaît ?
Le chemin vient d’action : /recherche.
Un point d’interrogation sépare le chemin et les paramètres.
Le signe & relie les paramètres, l’espace est remplacé.
= /recherche?q=tour+eiffel&page=1
:::

## GET ou POST ?

| | GET | POST |
| Paramètres | dans l’URL | dans le corps |
| Lien à partager | oui | non |
| Historique | les garde | non |
| Usage | lire, chercher | créer, envoyer |

Attention à l’idée reçue : POST ne **chiffre** pas. Il cache seulement le texte de la barre d’adresse. C’est HTTPS qui chiffre, pour GET comme pour POST.

## Ne jamais croire l’utilisateur

Un champ âge avec `min="0"` peut quand même recevoir −5 : il suffit d’écrire l’URL à la main. Le serveur doit tout revérifier. S’il recopie sans précaution un commentaire dans la page, un visiteur peut y glisser une balise script et faire exécuter son code chez les autres.

## Lire une panne

- Le clic ne fait rien : ouvre la console avec F12, l’erreur y est en rouge.
- « null » dans le message : l’identifiant cherché n’existe pas, ou le script est placé avant l’élément.
- Le total affiche 11 au lieu de 2 : tu as collé deux textes, "1" + "1". Convertis avec `Number(...)`.

## Le guichet humain

À trois, jouez un formulaire. Le navigateur remplit une fiche avec les noms des champs, le facteur l’emporte, le serveur vérifie et rédige la réponse. Refaites la scène en GET : le facteur lit la fiche à voix haute dans le couloir. Puis en POST : la fiche est pliée, mais pas sous enveloppe. Et HTTPS ? Une mallette fermée à clé. Tout le monde comprend alors la différence.
