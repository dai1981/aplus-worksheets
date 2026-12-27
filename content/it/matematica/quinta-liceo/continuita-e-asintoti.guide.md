## «Senza staccare la penna», ma con precisione
Continua in x₀: il limite esiste, il valore esiste, e sono **uguali**. Tre controlli. L’immagine della penna funziona su un intervallo, ma {1/x} è continua in tutto il suo dominio: 0 non ne fa parte.
| Che cosa si rompe | Specie | Aspetto |
| limiti laterali finiti diversi | prima | salto |
| almeno uno infinito o inesistente | seconda | asintoto o oscillazione |
| limite finito, ma valore diverso o assente | terza | buco che si può tappare |
## Raccordare due tratti
Imposta l’uguaglianza dei due valori nel punto di raccordo. Con un parametro ottieni un’equazione, con due servono due condizioni (per esempio anche la derivabilità, nel prossimo capitolo).
## Tre teoremi di esistenza
Dicono che qualcosa **c’è**, non dove.
- **Zeri**: segno diverso agli estremi, almeno uno zero.
- **Valori intermedi**: si passa per tutti i valori tra minimo e massimo.
- **Weierstrass**: su un intervallo chiuso e limitato massimo e minimo esistono.
Controlla le ipotesi! {1/x} in [−1; 1] ha segni diversi agli estremi e nessuno zero: non è continua lì.
## Bisezione: dal teorema al numero
::: Trovare una radice
? x³ + x − 1 = 0 in [0; 1]
f(0) = −1, f(1) = 1: c’è una radice
f(0,5) = −0,375: sta in [0,5; 1]
f(0,75) ≈ 0,17: sta in [0,5; 0,75]
f(0,625) ≈ −0,13: sta in [0,625; 0,75]
= circa 0,68 dopo pochi altri passi
:::
Ogni passo dimezza l’incertezza: dopo 10 passi è un millesimo. È anche un ottimo esercizio di programmazione. L’unicità si prova a parte: f è crescente.
## Asintoti: il comportamento da lontano
!fn -5 7 -8 12 1 2 (x^2+1)/(x-1)@-5:0.95 (x^2+1)/(x-1)@1.05:7 x+1 x=1 | f(x) = {x² + 1//x − 1}: asintoti x = 1 e y = x + 1 (blu).
**Verticali**: candidati sono gli zeri del denominatore e i bordi del dominio. Va controllato il limite: {x² − 1//x − 1} in 1 ha solo un buco.
**Orizzontali e obliqui**: si guardano i due lati **separatamente**. eˣ ha y = 0 solo a sinistra. Da una stessa parte non possono convivere.
Con i polinomi fai la divisione: x² + 1 = (x − 1)(x + 1) + 2, quindi f(x) = x + 1 + {2//x − 1}. La parte intera **è** l’asintoto, e il resto dice se la curva sta sopra o sotto.
## La curva può tagliare l’asintoto?
Quello verticale no. Quello orizzontale sì, anche infinite volte: {sen x//x} attraversa y = 0 per sempre, sempre più vicino.
## Attenzione alle radici
f(x) = √(x² + 1): per x → +∞ l’asintoto è y = x, per x → −∞ è y = −x. Se calcoli un solo m, ne perdi uno.
## Quando non c’è l’obliquo
Se {f(x)//x} → ∞ (parabole, eˣ) niente. Se m esiste ma q è infinito, come in x + ln x, ancora niente: la direzione c’è, la retta no.
## Prova: la montagna in due giorni
Sabato sali una montagna dalle 8 alle 18. Domenica scendi per lo stesso sentiero, dalle 8 alle 18. Dimostra che c’è un punto in cui ti trovi alla **stessa ora** nei due giorni. Quale teorema usi, e su quale funzione?
