## Trecento compiti da mettere in ordine alfabetico

Da solo ci metti un pomeriggio. Meglio dare metà pacco a un collega: ognuno ordina il suo e alla fine unite i due mucchi, prendendo sempre il foglio che viene prima tra i due in cima. E il collega? Fa lo stesso: divide a metà. Quando a qualcuno resta un solo foglio, è già in ordine.

Il motto «divide et impera» si presta bene: **dividi**, **risolvi**, **combina**.

## La fusione, il cuore di tutto

Uniamo [4, 9, 15] e [1, 10, 11, 20]. Due dita, una per lista.

| Confronto | Vince | Risultato fin qui |
| 4 e 1 | 1 | 1 |
| 4 e 10 | 4 | 1 4 |
| 9 e 10 | 9 | 1 4 9 |
| 15 e 10 | 10 | 1 4 9 10 |
| 15 e 11 | 11 | 1 4 9 10 11 |
| 15 e 20 | 15 | 1 4 9 10 11 15 |

La prima lista è finita: il 20 si copia **senza confronti**. Sette elementi, sei confronti. In generale al massimo uno in meno degli elementi.

## Il codice

```py
def fondi(a, b):
    r = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            r.append(a[i])
            i = i + 1
        else:
            r.append(b[j])
            j = j + 1
    return r + a[i:] + b[j:]

def merge_sort(t):
    if len(t) <= 1:
        return t
    m = len(t) // 2
    return fondi(merge_sort(t[:m]), merge_sort(t[m:]))

print(merge_sort([12, 5, 9, 1, 14, 3, 8]))
---
[1, 3, 5, 8, 9, 12, 14]
```

- `<=` e non `<`: a parità passa prima l’elemento di sinistra, quindi l’ordinamento è **stabile**.
- `a[i:] + b[j:]`: una delle due è vuota, l’altra contiene gli avanzi. Dimenticarla fa sparire elementi.
- Il caso base è `<= 1`, non `== 1`: così funziona anche la lista vuota.

## Vederlo tutto insieme

!cells noidx diviso: 12 5 9 1 / a_coppie: 5* 12* 1* 9* / fuso: 1* 5* 9* 12* | Quattro elementi: due livelli di fusione.

## Perché n log n?

Con 8 elementi i pezzi hanno lunghezza 8, 4, 2, 1: tre livelli di fusione. A ogni livello passano tutti e 8 gli elementi. Totale circa 8 × 3 = 24 operazioni.

| n | n² | n × log₂ n, circa |
| 8 | 64 | 24 |
| 1000 | 1 000 000 | 10 000 |
| 1 000 000 | mille miliardi | 20 milioni |

Con un milione di dati la differenza è tra pochi secondi e molte ore.

## Il prezzo da pagare

Il merge sort usa una seconda lista grande come la prima. Il **quicksort**, un altro divide et impera, ne fa a meno: sceglie un perno, mette i minori a sinistra e i maggiori a destra, poi ripete. In media è O(n log n), ma con perni sfortunati scende a O(n²). Nel merge sort la fatica è nel combinare; nel quicksort, nel dividere.

## Divide et impera non è solo ordinare

::: Potenze veloci
? Quante moltiplicazioni servono per 3¹⁶?
Un ciclo ne farebbe 15.
Invece 3², poi il suo quadrato 3⁴, poi 3⁸, poi 3¹⁶.
Ogni passo raddoppia l’esponente.
= 4 moltiplicazioni
:::

Attenzione: dividere conviene solo se i pezzi sono **indipendenti**. Fibonacci ricorsivo divide in due, ma i due pezzi si ripetono e il risultato è lentissimo.

## In diretta con quattordici persone

Quattordici compagni in fila tengono un numero. Dividete la fila a metà finché ognuno è solo, poi fondete: a ogni confronto uno fa un passo avanti nella nuova fila. Un arbitro conta i confronti. Le fusioni di gruppi diversi possono avvenire **nello stesso momento**: quanti turni servono in tutto? Ecco perché il merge sort piace ai computer con molti processori.
