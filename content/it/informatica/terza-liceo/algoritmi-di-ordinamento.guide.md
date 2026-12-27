## Perché mettere in ordine?

Prova a cercare un cognome in un elenco mescolato di mille persone, poi in un elenco alfabetico. Ordinare costa una volta sola; cercare, dopo, è un regalo a ogni ricerca. Ecco perché l’ordinamento è forse il problema più studiato dell’informatica.

## Inserimento: la mano di scopa

Tieni le carte già ordinate nella sinistra, ne peschi una e la infili al posto giusto facendo scorrere le altre. Partiamo da 7, 3, 9, 4.

!cells noidx Inizio: 7 3 9 4 / Prendo_3: 3* 7 9 4 / Prendo_9: 3 7 9* 4 / Prendo_4: 3 4* 7 9 | In verde l’elemento appena inserito.

Il 9 non si è mosso: un solo confronto. Il 4 ha scavalcato due carte. Il lavoro dipende da **quanto è disordinata** la lista.

```py
def inserimento(t):
    for i in range(1, len(t)):
        x = t[i]
        j = i - 1
        while j >= 0 and t[j] > x:
            t[j + 1] = t[j]
            j = j - 1
        t[j + 1] = x
    return t

print(inserimento([7, 3, 9, 4]))
---
[3, 4, 7, 9]
```

Attenzione all’ordine nella condizione: `j >= 0` va scritto per primo. Se è falso, Python non guarda nemmeno `t[j]`; altrimenti con j = −1 leggerebbe l’ultimo elemento.

## Bolle: i vicini si scambiano

!cells noidx Inizio: 6 2 8 5 1 / Passata_1: 2 6 5 1 8* / Passata_2: 2 5 1 6* 8* / Passata_3: 2 1 5* 6* 8* / Passata_4: 1* 2* 5* 6* 8* | Dopo ogni passata un altro elemento è al suo posto finale.

L’1 era in fondo e ha fatto un solo passo a sinistra per volta: gli elementi piccoli in coda sono lenti come tartarughe. Una miglioria: se in una passata non c’è nessuno scambio, la lista è ordinata e ci si può fermare.

## Selezione: pochi scambi

La selezione confronta sempre tutto, anche se la lista è già in ordine, ma fa al massimo n − 1 scambi. Se spostare un elemento costa caro, per esempio un armadio, è una buona scelta.

## Confronto su tre situazioni

Numero di confronti con n = 10:

| Lista | Selezione | Inserimento |
| già ordinata | 45 | 9 |
| al contrario | 45 | 45 |
| quasi ordinata | 45 | poco più di 9 |

Il 45 nasce da 9 + 8 + 7 + … + 1, cioè n(n − 1)/2. Con n = 1000 diventa 499 500: per questo si dice O(n²).

::: Riconosci l’algoritmo
? Una lista era 5, 9, 1, 7, 3. Dopo due passi del ciclo principale è 1, 5, 9, 7, 3. Selezione o inserimento?
Con la selezione, dopo due passi avrei i due più piccoli: 1 e 3.
Qui i primi tre numeri sono 1, 5, 9: ordinati tra loro, ma non sono i più piccoli.
Gli ultimi due, 7 e 3, non sono mai stati toccati.
= Inserimento
:::

## Stabile o no?

Ordini gli atleti per tempo; due hanno lo stesso tempo e prima erano in ordine alfabetico. Un algoritmo **stabile** li lascia in quell’ordine. Inserimento e bolle sono stabili; la selezione con gli scambi può scavalcare un elemento uguale. Conta quando si ordina due volte, prima per nome e poi per voto.

## E in pratica?

`t.sort()` ordina la lista, `sorted(t)` ne crea una nuova. Il metodo di Python si chiama Timsort: unisce la fusione, che vedrai in quarta, e proprio l’inserimento per i pezzetti corti. Un algoritmo O(n²) dentro uno dei migliori ordinamenti del mondo: sulle liste brevi è imbattibile.

## Torneo con le carte

Mescola dieci carte. Una persona ordina con la selezione, una con l’inserimento, una terza conta i confronti. Ripetete con le carte già in ordine e con le carte al contrario. Riportate i numeri in una tabella: corrispondono alla formula? Dove no, qualcuno ha confrontato con gli occhi e non se ne è accorto.
