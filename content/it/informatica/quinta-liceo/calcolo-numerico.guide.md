## Perché approssimare?

L’equazione cos x = x ha una soluzione, il grafico la mostra, eppure nessuna formula la fornisce. In ingegneria è la regola, non l’eccezione. Si rinuncia al valore esatto e si chiede: **quanto sto sbagliando, al massimo?** Un numero senza questa risposta vale poco.

## Due tipi di errore

| | Errore di arrotondamento | Errore di troncamento |
| nasce da | cifre finite | passi finiti |
| esempio | 1/3 scritto 0,333 | fermarsi al quinto passo |
| si riduce | con più cifre | con più passi |

E l’errore assoluto da solo inganna: sbagliare di 1 cm la misura di una stanza va bene, sbagliare di 1 cm un anello no. Il relativo racconta la verità: 1 cm su 5 m è 0,2%, su 2 cm è 50%.

## Cancellazione: quando le cifre spariscono

Con sei cifre significative, 1,23457 − 1,23456 dà 0,00001: di sei cifre buone ne è rimasta **una**. Sottrarre numeri quasi uguali è pericoloso. Spesso basta riscrivere la formula: √(x + 1) − √x equivale a 1 : (√(x + 1) + √x).

```py
from math import sqrt
x = 1e15
print(round(sqrt(x + 1) - sqrt(x), 10))
print(round(1 / (sqrt(x + 1) + sqrt(x)), 10))
---
1.86e-08
1.58e-08
```

La matematica è la stessa, il computer no. Il valore buono è il secondo.

## Bisezione: lenta e fedele

Cerchiamo la soluzione di x³ + x − 5 = 0. In 1 vale −3, in 2 vale 5: c’è uno zero in mezzo, perché la funzione è continua (teorema degli zeri).

| Intervallo | Punto medio | f nel punto medio |
| [1; 2] | 1,5 | −0,125 |
| [1,5; 2] | 1,75 | 2,109… |
| [1,5; 1,75] | 1,625 | 0,916… |

A ogni riga si tiene la metà con segni opposti. Il bello: il numero di passi si conosce **prima** di partire.

::: Quanti passi?
? L’intervallo è lungo 1 e voglio un’ampiezza minore di 0,001. Quante bisezioni?
Dopo n passi l’ampiezza è 1 : 2ⁿ.
Serve 2ⁿ > 1000; 2⁹ vale 512 e 2¹⁰ vale 1024.
= 10 passi
:::

## Newton: veloce e capriccioso

Sostituisce la curva con la sua tangente e guarda dove questa taglia l’asse.

```py
f = lambda x: x**3 + x - 5
d = lambda x: 3 * x**2 + 1
x = 2
for k in range(4):
    x = x - f(x) / d(x)
    print(k + 1, round(x, 8))
---
1 1.61538462
2 1.52129305
3 1.51599643
4 1.51598023
```

Al quarto passo le cifre sono quasi tutte stabili: vicino alla radice il numero di cifre giuste circa **raddoppia** a ogni passo. La bisezione, in quattro passi, ne avrebbe garantita solo una.

Quando fallisce? Se la derivata è quasi zero la tangente è quasi orizzontale e manda lontanissimo; se il punto di partenza è scelto male i valori possono saltare avanti e indietro. Strategia da professionisti: qualche bisezione per avvicinarsi, poi Newton.

## Quando fermarsi

- quando due valori successivi differiscono meno della tolleranza;
- quando |f(x)| è abbastanza piccolo;
- **sempre** anche dopo un numero massimo di passi.

Mai `while f(x) != 0`: per colpa degli arrotondamenti potrebbe non accadere mai.

## La radice dei Babilonesi

Per √a, Newton diventa: fai la media tra x e a : x. Lo sapevano già i Babilonesi. Calcola a mano √10 partendo da 3: ottieni 3,1666…, poi 3,1622…. Scrivi il programma, stampa l’errore relativo a ogni passo e conta le cifre corrette. Poi parti da 1000: quanti passi in più? Rappresenta gli errori in un grafico e descrivi la forma che vedi.
