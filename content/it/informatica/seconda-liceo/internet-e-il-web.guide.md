## Strade e corrieri

Internet è la rete stradale. Il Web, la posta elettronica, le videochiamate e i giochi in linea sono i veicoli che ci passano sopra. La strada è nata intorno al 1970, il Web circa vent’anni dopo, al CERN di Ginevra: Tim Berners-Lee cercava un modo per collegare i documenti dei fisici.

## Smontare un indirizzo

`https://www.museo.example/mostre/oggi.html?lingua=it#orari`

| Pezzo | Nome | Che cosa dice |
| https | protocollo | come parlare |
| www.museo.example | nome del server | con chi parlare |
| /mostre/oggi.html | percorso | quale risorsa |
| ?lingua=it | parametri | quali opzioni |
| #orari | frammento | quale punto della pagina |

Il nome del sito si legge **da destra**: la parte decisiva è quella subito prima della prima barra. In `banca.it.premi-veri.example` il vero padrone è premi-veri.example. Chi inventa truffe conta proprio su chi legge da sinistra.

## Il DNS, una rubrica divisa in uffici

Nessun computer conosce tutti i nomi del mondo. La domanda passa da un ufficio all’altro.

1. Il tuo dispositivo chiede al risolutore, di solito quello del gestore.
2. Il risolutore chiede a un server radice: «chi si occupa di .it?».
3. Chiede al server di .it: «chi si occupa di questo dominio?».
4. Chiede al server del dominio e riceve l’indirizzo IP.
5. Lo conserva per un po’: la prossima volta risponderà subito.

Se scrivendo l’IP il sito si apre e scrivendo il nome no, il guasto è nel DNS.

## La conversazione HTTP

Il browser chiede: `GET /mostre/oggi.html`. Il server risponde con un codice.

- **200**: ecco la pagina.
- **301**: si è trasferita, vai là.
- **404**: il server c’è, la pagina no.
- **500**: mi sono rotto io, il server.

Guarda la prima cifra: 4 è un errore nella richiesta, 5 un errore del server.

Una pagina non arriva in un colpo solo. Prima arriva l’HTML; leggendolo, il browser scopre che servono immagini, stili e programmi, e chiede ognuno con una nuova richiesta.

## HTML: che cosa è, non come appare

```html
<h1>Biblioteca comunale</h1>
<p>Aperta dal <strong>lunedì</strong> al sabato.</p>
<ul>
  <li>Prestito gratuito</li>
  <li>Sala studio</li>
</ul>
<a href="orari.html">Guarda gli orari</a>
```

I tag si aprono e si chiudono come parentesi, l’ultimo aperto è il primo chiuso. HTML dice «questo è un titolo»; quanto è grande e di che colore lo dice il CSS:

```css
h1 { color: darkgreen; font-size: 28px; }
```

Separare le due cose conviene: con un solo foglio di stile cambi l’aspetto di cento pagine. E chi non vede usa un lettore di schermo, che ha bisogno proprio dei titoli e degli elenchi veri.

## Il lucchetto: che cosa promette

HTTPS garantisce che nessuno per strada legga o modifichi i dati e che stai parlando con **quel** dominio. Non promette che il dominio sia onesto. Anche un sito truffa può avere il lucchetto.

::: Perché non si apre?
? Un compagno dice: «Internet non va». La posta sul telefono arriva, un sito dà 404, tutti gli altri si aprono. Dov’è il problema?
La posta arriva: la connessione funziona.
Gli altri siti si aprono: funziona anche il DNS.
404: quel server risponde, ma la pagina è stata spostata o l’indirizzo è sbagliato.
= Il problema è solo l’indirizzo di quella pagina
:::

## I cookie in due righe

HTTP dimentica tutto tra una richiesta e l’altra. Un cookie è un biglietto che il sito ti consegna e che il browser rimostra ogni volta: così il carrello resta pieno. Alcuni cookie, però, servono a seguirti da un sito all’altro: per quelli ti si deve chiedere il consenso.

## La tua prima pagina

Con un editor di testo semplice crea `ricetta.html`: un titolo, un elenco di ingredienti, un elenco numerato di passaggi e un collegamento. Aprila nel browser. Poi togli apposta la chiusura di un tag e osserva: il browser non protesta, prova a indovinare. Annota che cosa ha indovinato male.
