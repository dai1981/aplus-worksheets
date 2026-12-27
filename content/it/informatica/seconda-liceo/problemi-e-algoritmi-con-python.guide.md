## La pagina bianca

Hai il testo dell’esercizio e il cursore lampeggia. Non cominciare a scrivere codice: comincia da quattro domande.

1. Che cosa mi viene **dato**?
2. Che cosa devo **produrre**?
3. Come lo farei **a mano** con un esempio piccolo?
4. Quali casi **strani** possono capitare?

## Un problema dall’inizio alla fine

«Un campo di pallavolo si affitta a ore. Si conoscono l’inizio e la fine di ogni prenotazione. Trova la pausa più lunga tra due prenotazioni.»

**Dato**: una lista di coppie (inizio, fine), già in ordine. **Produrre**: un numero di ore. **A mano**: 9–10, 12–14, 15–18. Le pause sono 2 e 1, la più lunga è 2.

**Casi strani**: una sola prenotazione (nessuna pausa, rispondo 0); prenotazioni attaccate (pausa 0).

```py
def pausa_max(pren):
    migliore = 0
    for i in range(1, len(pren)):
        pausa = pren[i][0] - pren[i - 1][1]
        if pausa > migliore:
            migliore = pausa
    return migliore

print(pausa_max([(9, 10), (12, 14), (15, 18)]))
print(pausa_max([(9, 10)]), pausa_max([(9, 10), (10, 11)]))
---
2
0 0
```

I casi strani sono diventati i collaudi. Quando il programma è finito, li hai già pronti.

## Attrezzi che tornano sempre

| Schema | Partenza | A ogni passo |
| contare | c = 0 | se serve, c + 1 |
| sommare | s = 0 | s + x |
| cercare il minimo | primo elemento | se x è più piccolo, lo tengo |
| esiste almeno uno? | trovato = False | se lo vedo, True |
| sono tutti così? | ok = True | se uno non va, False |

Moltissimi esercizi del biennio sono due di questi schemi uniti insieme.

## Perché il minimo non parte da zero

```py
def minimo_male(t):
    m = 0
    for x in t:
        if x < m:
            m = x
    return m

print(minimo_male([-4, -9, -2]), minimo_male([7, 3, 5]))
---
-9 0
```

Con le temperature di gennaio in montagna funziona, con quelle di Palermo no: 0 non è nemmeno nella lista. Un programma che dà un risultato giusto **può essere sbagliato**. Si parte da `t[0]`, che è di sicuro un elemento.

## Raffinare a passi

Problema: la parola più lunga di una frase, senza contare la punteggiatura. Prima versione, a parole:

- pulisci la frase
- dividila in parole
- cerca la più lunga

Ogni riga diventa una funzione o poche istruzioni.

```py
def pulisci(frase):
    for segno in ".,;:!?":
        frase = frase.replace(segno, "")
    return frase

def piu_lunga(frase):
    scelta = ""
    for p in pulisci(frase).split():
        if len(p) > len(scelta):
            scelta = p
    return scelta

print(piu_lunga("Ieri, a Trieste, soffiava la bora!"))
---
soffiava
```

E a parità di lunghezza? Con `>` vince la prima, con `>=` l’ultima. Il testo dell’esercizio deve dirlo; se non lo dice, scrivi tu quale scelta hai fatto.

::: Trova l’errore
? Un programma calcola la media con totale / len(voti). Con [6, 7, 8] stampa 7.0. Quale dato lo fa fermare?
Provo un solo voto, [9]: dà 9.0, va bene.
Provo voti uguali: va bene.
Provo la lista vuota: len vale 0 e si divide per zero.
= [], la lista vuota: serve un if prima della divisione
:::

## L’oca di gomma

Molti programmatori spiegano il codice, riga per riga, a un’anatra di gomma sulla scrivania. Mentre spieghi «qui i parte da 1 perché…» ti accorgi che non è vero. Funziona anche con un compagno o con il gatto.

## Il problema della settimana

Hai la lista dei minuti di ritardo di un treno per trenta giorni, inventala. Rispondi con tre funzioni: ritardo medio, numero di giorni puntuali, la serie più lunga di giorni consecutivi puntuali. L’ultima è la più difficile: ti servono **due** variabili, la serie in corso e la migliore. Prima risolvila a mano su dieci giorni, poi scrivi il codice.
