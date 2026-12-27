## Una domanda di un matematico

Nel 1936 non esistevano computer come i nostri. Alan Turing si chiese: che cosa significa «calcolare seguendo una regola»? Per rispondere immaginò una persona con un foglio a quadretti, una matita e delle istruzioni, e la ridusse all’osso. Ne uscì una macchina di carta che può fare tutto ciò che fa il tuo portatile, solo molto più piano.

## Prima gli automi: memoria zero

Il tornello della metropolitana ha due stati: bloccato e libero. Una validazione lo sblocca, un passaggio lo blocca di nuovo. Non ricorda quante persone sono passate: conosce solo lo **stato attuale**.

Ecco un automa che accetta i numeri binari divisibili per 3. Lo stato è il resto.

| Stato | Leggo 0 | Leggo 1 |
| R0, iniziale e finale | R0 | R1 |
| R1 | R2 | R0 |
| R2 | R1 | R2 |

::: Prova con 1001
? L’automa accetta 1001?
R0, leggo 1: vado in R1.
R1, leggo 0: vado in R2.
R2, leggo 0: vado in R1.
R1, leggo 1: vado in R0, stato finale.
= Sì: 1001 è 9, divisibile per 3
:::

Perché funziona? Aggiungere una cifra a destra raddoppia il numero e somma la cifra: il nuovo resto dipende **solo** dal vecchio resto.

## Dove l’automa si arrende

Riconoscere parole con tante a quante b, come aaabbb, è impossibile per un automa finito: dovrebbe contare le a, ma ha un numero fisso di stati e basta una parola abbastanza lunga per confonderlo. Con una pila ci si riesce. Con un nastro si riesce a fare molto di più.

## Una macchina di Turing che aggiunge 1

La testina parte dall’ultima cifra a destra di un numero binario.

| Leggo | Scrivo | Mi sposto e poi |
| 1 | 0 | sinistra, continuo (riporto) |
| 0 | 1 | mi fermo |
| vuoto | 1 | mi fermo |

!cells noidx Inizio: _ 1 0 1 1* / Passo_1: _ 1 0 1* 0 / Passo_2: _ 1 0* 0 0 / Passo_3: _ 1 1* 0 0 | La casella verde è la testina: 1011 diventa 1100.

È l’addizione con il riporto, detta senza la parola «riporto». E da 1011 a 1100 si passa da 11 a 12.

## La macchina universale

L’idea più potente: le regole di una macchina si possono scrivere **sul nastro** di un’altra, che le legge e le imita. Una sola macchina per tutti i compiti: basta cambiare il testo sul nastro. È la nascita del software.

La **tesi di Church-Turing** dice che tutto ciò che intuitivamente è calcolabile lo è con una macchina di Turing. Non è un teorema: «intuitivamente» non si dimostra. Ma in quasi un secolo ogni altro modello proposto si è rivelato equivalente.

## Il problema della fermata

Esiste un programma che, dato un altro programma, dica sempre se si fermerà? Supponiamo di sì e chiamiamolo `si_ferma`.

```py norun
def dispetto(p):
    if si_ferma(p, p):
        while True:
            pass
    return "finito"
```

Ora chiediamo: `dispetto(dispetto)` si ferma?

- Se `si_ferma` dice sì, dispetto entra nel ciclo infinito: non si ferma.
- Se dice no, dispetto restituisce «finito»: si ferma.

In entrambi i casi `si_ferma` ha mentito. Quindi non può esistere. Non «non l’abbiamo ancora trovato»: **non può**.

## Che cosa non significa

Per molti programmi si vede benissimo se terminano. È indecidibile rispondere **per tutti** con un solo metodo. Per lo stesso motivo nessun antivirus può riconoscere con certezza ogni programma dannoso, e nessun correttore automatico può garantire che due programmi qualsiasi facciano la stessa cosa.

## Una macchina di carta

Ritaglia un nastro con quindici caselle e usa una graffetta come testina. Costruisci le regole per **raddoppiare** un numero binario: basta una regola sola, quale? Poi una macchina che controlli se una parola di 0 e 1 contiene un numero pari di 1. Fai eseguire le regole a un compagno che non sa a che cosa servono: se il risultato è giusto, hai appena visto che calcolare non richiede di capire.
