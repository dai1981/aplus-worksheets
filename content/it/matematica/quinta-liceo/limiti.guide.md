## Avvicinarsi senza toccare
f(x) = {x² − 1//x − 1} in x = 1 non esiste. Ma con x = 1,01 vale 2,01; con 0,999 vale 1,999. Tutti gli indizi portano a 2. Il **limite** dice dove sta andando la funzione, non dove si trova. Può esistere anche se nel punto non c’è niente.
!fn -1 3 -1 4 1 1 x+1@-1:0.95 x+1@1.05:3 .L,1,2 | In x = 1 la retta ha un buco: il punto L non appartiene al grafico, ma indica il limite, 2.
## La definizione, tradotta
Un gioco a due. Tu scegli una tolleranza ε intorno a ℓ, piccola quanto vuoi. Io devo trovare un intorno di x₀ in cui f(x) resta dentro la tua tolleranza. Se vinco **sempre**, il limite è ℓ.
Verificare lim 2x + 1 = 7 per x → 3: |2x + 1 − 7| < ε diventa |x − 3| < {ε//2}. Ho trovato l’intorno: basta δ = {ε//2}.
## Destra e sinistra
Un limite esiste solo se i due laterali coincidono. {1//x − 2} in 2: da sinistra −∞, da destra +∞. Per il segno, prova un numero vicinissimo: 1,99 dà −100, 2,01 dà +100. Più sicuro di qualsiasi regola.
## L’aritmetica dell’infinito
∞ non è un numero, è un comportamento.
| Sicuro | Indeterminato |
| ∞ + ∞ = ∞ | ∞ − ∞ |
| ∞ · ∞ = ∞ | 0 · ∞ |
| {k//∞} = 0 | {∞//∞}, {0/0} |
| k > 1: k^∞ = ∞ | 1^∞, 0⁰, ∞⁰ |
«Indeterminato» non vuol dire «non esiste»: vuol dire che **dipende**. x² − x, x − x², (x + 5) − x sono tutti ∞ − ∞, e fanno +∞, −∞ e 5.
## All’infinito comanda il più forte
In 3x² − 100x per x = 1000 il primo termine vale 3 000 000, il secondo 100 000. Il termine di grado massimo decide.
::: Confronto dei gradi
? lim per x → −∞ di {2x³ − 5x//4 − x²}
Numeratore come 2x³, denominatore come −x²
Quoziente come −2x
Per x → −∞, −2x → +∞
= +∞
:::
Grado sopra minore: 0. Uguale: rapporto dei coefficienti. Maggiore: ±∞, e il segno si controlla.
## I due teoremi che si usano di nascosto
**Confronto** (dei carabinieri): se f sta tra due funzioni che vanno a ℓ, ci va anche lei. {sen x//x} per x → +∞: tra −{1/x} e {1/x}, quindi 0.
**Permanenza del segno**: se il limite è positivo, vicino a x₀ la funzione è positiva.
E sen x per x → +∞? Oscilla per sempre: il limite **non esiste**.
## Achille e la tartaruga
{1/2} + {1/4} + {1/8} + …: infiniti passi, somma 1. La successione delle somme parziali 1 − {1//2ⁿ} ha limite 1. Zenone vedeva un paradosso; il concetto di limite lo scioglie: infiniti addendi possono avere una somma finita.
## Prova: calcolatrice e fiducia
Calcola (1 + {1/x})ˣ con x = 10, 1000, 10⁶, 10¹⁶. Alcune calcolatrici alla fine danno 1. Perché? Che cosa insegna sull’uso dei numeri per «vedere» un limite?
