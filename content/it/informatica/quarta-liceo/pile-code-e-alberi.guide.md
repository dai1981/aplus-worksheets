## Dove le hai già incontrate

- **Pila**: Annulla in un editor, il tasto Indietro del browser.
- **Coda**: i documenti che aspettano la stampante, i pezzi in ascolto.
- **Albero**: le cartelle, il tabellone di un torneo.

La struttura giusta non rende solo il programma ordinato: rende **impossibili** certe confusioni.

## La pila controlla le parentesi

Come fa Python a dirti che manca una parentesi? Usa una pila. Ogni apertura entra; a ogni chiusura si toglie la cima e si controlla che sia la compagna giusta.

```py
def ben_chiusa(s):
    coppia = {")": "(", "]": "["}
    pila = []
    for c in s:
        if c in "([":
            pila.append(c)
        elif c in coppia:
            if not pila or pila.pop() != coppia[c]:
                return False
    return len(pila) == 0

print(ben_chiusa("(a[2] + 1)"), ben_chiusa("(a[2)]"), ben_chiusa("((a)"))
---
True False False
```

Contare le parentesi non basterebbe: in `(a[2)]` i conti tornano, ma l’ordine è sbagliato. E l’ultima riga della funzione serve per il terzo caso: qualcosa è rimasto aperto.

## La coda, fatta bene

Con una lista `t.pop(0)` toglie il primo, ma tutti gli altri devono scalare di un posto: O(n). Python offre `deque`, che lavora ai due estremi in un colpo solo.

```py
from collections import deque
coda = deque(["Rita", "Ugo", "Pia"])
primo = coda.popleft()
coda.append("Zoe")
print(primo, list(coda))
---
Rita ['Ugo', 'Pia', 'Zoe']
```

## Alberi: le parole giuste

!tree 50(30(20,40),70(60,90)) | Un albero binario di ricerca: a sinistra i minori, a destra i maggiori.

50 è la **radice**; 30 e 70 sono suoi **figli**; 20, 40, 60 e 90 sono **foglie**. L’altezza è 2: tanti sono i passi dalla radice alla foglia più lontana.

Per cercare 60: 60 > 50, vado a destra; 60 < 70, vado a sinistra; trovato. Tre confronti su sette nodi. È la ricerca binaria diventata disegno.

## Inserire in un albero di ricerca

Per aggiungere 45 si finge di cercarlo: sinistra di 50, destra di 30, destra di 40. Lì c’è il vuoto: ecco il suo posto.

Attenzione però. Se inserisci 1, 2, 3, 4, 5 in quest’ordine, ogni numero va a destra del precedente. L’albero diventa una fila e la ricerca torna O(n). La forma dipende dall’**ordine di arrivo**.

## Tre modi di visitare

| Visita | Ordine | Sull’albero di sopra |
| anticipata | radice, sinistra, destra | 50 30 20 40 70 60 90 |
| simmetrica | sinistra, radice, destra | 20 30 40 50 60 70 90 |
| posticipata | sinistra, destra, radice | 20 40 30 60 90 70 50 |

Il nome dice **quando** tocca alla radice. La visita simmetrica di un albero di ricerca dà sempre i valori in ordine crescente: un ordinamento gratis, e anche un ottimo collaudo.

## Lista o lista concatenata?

In una lista concatenata ogni nodo conosce solo il successivo, come in una caccia al tesoro. Inserire in testa è immediato; raggiungere il centesimo elemento costringe a passare dai primi novantanove. Nella lista di Python è il contrario.

::: Quale struttura?
? Un pronto soccorso serve prima i casi più gravi, non chi è arrivato prima. Va bene una coda?
Una coda guarda solo l’ordine di arrivo.
Qui conta la gravità; l’arrivo decide solo a parità.
= Serve una coda con priorità
:::

## L’indovina-animale

Costruisci un albero di domande sì/no: ogni nodo interno è una domanda, ogni foglia un animale. Parti da «Vive in acqua?». Con quattro livelli di domande, quanti animali puoi distinguere al massimo? Fai giocare qualcuno; quando l’albero sbaglia, inventa una domanda nuova e trasforma la foglia sbagliata in un nodo. Dopo dieci partite il tuo albero sarà molto più bravo.
