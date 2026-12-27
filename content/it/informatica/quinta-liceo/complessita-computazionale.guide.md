## I chicchi sulla scacchiera

Un chicco sulla prima casella, due sulla seconda, quattro sulla terza, sempre il doppio. All’ultima delle 64 caselle ne servono più di nove miliardi di miliardi. Un algoritmo O(2ⁿ) si comporta così: con n = 10 sembra innocuo, con n = 64 è finita.

## Quanto dura, davvero

Supponiamo un miliardo di operazioni al secondo.

| n | n² | 2ⁿ |
| 20 | meno di un millesimo di secondo | circa un millesimo |
| 40 | meno di un millesimo | circa 18 minuti |
| 60 | meno di un millesimo | oltre 36 anni |

Un computer mille volte più veloce sposta il limite da 40 a circa 50. Non è un problema di macchine: è un problema di **crescita**.

## Contare senza cronometro

Quante volte si esegue l’istruzione più interna?

```py
def conta(n):
    a = b = c = 0
    for i in range(n):
        for j in range(i):
            a = a + 1
    k = n
    while k > 1:
        k = k // 2
        b = b + 1
    for i in range(n):
        k = n
        while k > 1:
            k = k // 2
            c = c + 1
    return a, b, c

print(conta(16), conta(32))
---
(120, 4, 64) (496, 5, 160)
```

Il primo blocco fa n(n − 1)/2 giri, il secondo log₂ n, il terzo n · log₂ n.

- Raddoppiando n il primo diventa circa 4 volte più grande: O(n²).
- Il secondo aumenta di 1: O(log n).
- Il terzo cresce un po’ più del doppio: O(n log n).

## Le regole per semplificare

1. Tieni solo il termine che cresce di più: 3n² + 50n + 7 diventa O(n²).
2. Butta le costanti: O(3n²) è O(n²).
3. Blocchi in fila: vince il più lento. Blocchi annidati: si moltiplicano.

Attento, però: O nasconde le costanti ma non le cancella. Con n = 10, un algoritmo da 2n² operazioni batte uno da 500n.

::: Previsione da misure
? Un programma impiega 0,3 s con n = 2000 e 2,4 s con n = 4000. Di che ordine è?
n raddoppia, il tempo cresce di 2,4 : 0,3 = 8 volte.
8 = 2³
= Circa O(n³), probabilmente tre cicli annidati
:::

## P, NP e un milione di dollari

Un problema è in **P** se si risolve in tempo polinomiale. È in **NP** se una soluzione proposta si **verifica** in tempo polinomiale.

Pensa al sudoku generalizzato: controllare una griglia compilata è facile, compilarla può essere durissimo. NP non significa «non polinomiale»: è l’errore più diffuso. Ogni problema di P è anche in NP.

Vale il contrario? Se verificare è facile, lo è anche trovare? Nessuno lo sa. Il Clay Institute offre dal 2000 un milione di dollari a chi lo dimostra, in un senso o nell’altro.

## Il commesso viaggiatore

Visitare tutte le città una volta e tornare a casa per la via più corta. Con 5 città i giri diversi sono 12, con 10 sono 181 440, con 20 già circa sessanta milioni di miliardi. Provare tutto non è un’opzione. Che cosa si fa?

- **Euristica**: vai sempre alla città più vicina. Veloce, di solito discreta, non sempre ottima.
- **Approssimazione**: un metodo con garanzia, per esempio «mai peggio del doppio».
- **Casi piccoli**: si esplora scartando presto i rami senza speranza.

Rinunciare all’ottimo, sapendo quanto si perde, è una scelta matura.

## Tempo in cambio di memoria

Salvare i risultati già calcolati, come nella memoizzazione, può trasformare un esponenziale in un lineare. Si paga in spazio: anche la memoria ha la sua O.

## Il giro dei capoluoghi

Scegli sei capoluoghi della tua regione o di quelle vicine e trova le distanze su una mappa. Costruisci il giro con la regola del più vicino, partendo da due città diverse. I risultati sono uguali? Poi cerca di migliorarli scambiando due tappe. Quanti giri diversi esistono con sei città? Se hai tempo, scrivi un programma che li provi tutti e misura quanto impiega con 6, 8 e 10.
